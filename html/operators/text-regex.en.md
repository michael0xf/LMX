# Regular expressions

Regular expressions — the PCRE2 library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `text\regex`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| PCRE2 | [Help](../../docs/core_catalog/bindings/knowledge_extra_pcre2.help.lm2) · [Example](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#example) | [Adapters](../../docs/core_catalog/bindings/text.lm2#L4015) | Compile and match regular expressions with explicit match contexts, match-data storage and code-unit width. |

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

- [`text\regex\pcre2_compile_16`](../../docs/core_catalog/bindings/text.lm2#L4123)

  **Call shape [`pcre2_compile_16`](../../docs/core_catalog/bindings/text.lm2#L4123):**

  ```lm2
  text\regex\pcre2\pcre2_compile_16(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6)
  ```

  **C implementation:** [pcre2_compile.c:10308 (pcre2_compile)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=en#line-10308)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:4108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4108) · [pcre2_compile.c:10308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=en#line-10308)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_fc5693ebe692ac93).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_compile_32`](../../docs/core_catalog/bindings/text.lm2#L4165)

  **Call shape [`pcre2_compile_32`](../../docs/core_catalog/bindings/text.lm2#L4165):**

  ```lm2
  text\regex\pcre2\pcre2_compile_32(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6)
  ```

  **C implementation:** [pcre2_compile.c:10308 (pcre2_compile)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=en#line-10308)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:4150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4150) · [pcre2_compile.c:10308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=en#line-10308)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_ce1271ec749975fd).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_compile_8`](../../docs/core_catalog/bindings/text.lm2#L4207)

  **Call shape [`pcre2_compile_8`](../../docs/core_catalog/bindings/text.lm2#L4207):**

  ```lm2
  text\regex\pcre2\pcre2_compile_8(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6)
  ```

  **C implementation:** [pcre2_compile.c:10308 (pcre2_compile)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=en#line-10308)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:4192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4192) · [pcre2_compile.c:10308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=en#line-10308)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_3b42b079f6eddae4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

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
          int: error
          size_t: offset
          @text\regex\pcre2\pcre2_code_8: pattern := text\regex\pcre2_compile_8((cast: (text\regex\pcre2\PCRE2_SPTR8) "^([a-z]+)=([0-9]+)$"), Pcre2Native\PCRE2_ZERO_TERMINATED(), 0, @error, @offset, 0)
          Standard\assert(pattern != 0)
          @text\regex\pcre2\pcre2_match_data_8: match := text\regex\pcre2_match_data_create_from_pattern_8(pattern, 0)
          Standard\assert(match != 0)
          Standard\assert(text\regex\pcre2_match_8(pattern, (cast: (text\regex\pcre2\PCRE2_SPTR8) "item=42"), 7, 0, 0, match, 0) = 3)
          @size_t: bounds := text\regex\pcre2_get_ovector_pointer_8(match)
          Standard\assert(bounds[2] = 0 && bounds[3] = 4 && bounds[4] = 5 && bounds[5] = 7)
          Standard\assert(text\regex\pcre2_match_8(pattern, (cast: (text\regex\pcre2\PCRE2_SPTR8) "item=x"), 6, 0, 0, match, 0) = Pcre2Native\PCRE2_ERROR_NOMATCH())
          text\regex\pcre2_match_data_free_8(match)
          text\regex\pcre2_code_free_8(pattern)
          Standard\puts("capture groups: item, 42; invalid record rejected")
          return: 0
  ```

  The match contains the whole record and two groups, item and 42. Check their offsets and rejection of item=x, then free match data and the compiled pattern.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_pcre2_capture.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_pcre2_capture.lm3&lang=en&ref=main#line-1)

- [`text\regex\pcre2_compile_context_copy_16`](../../docs/core_catalog/bindings/text.lm2#L6777)

  **Call shape [`pcre2_compile_context_copy_16`](../../docs/core_catalog/bindings/text.lm2#L6777):**

  ```lm2
  text\regex\pcre2\pcre2_compile_context_copy_16(input_arg1)
  ```

  **C implementation:** [pcre2_context.c:243 (pcre2_compile_context_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-243)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:6772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6772) · [pcre2_context.c:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-243)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_6ede87d66fae9b64).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_compile_context_copy_32`](../../docs/core_catalog/bindings/text.lm2#L6795)

  **Call shape [`pcre2_compile_context_copy_32`](../../docs/core_catalog/bindings/text.lm2#L6795):**

  ```lm2
  text\regex\pcre2\pcre2_compile_context_copy_32(input_arg1)
  ```

  **C implementation:** [pcre2_context.c:243 (pcre2_compile_context_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-243)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:6790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6790) · [pcre2_context.c:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-243)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_68066e09cc1fb0a9).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_compile_context_copy_8`](../../docs/core_catalog/bindings/text.lm2#L6813)

  **Call shape [`pcre2_compile_context_copy_8`](../../docs/core_catalog/bindings/text.lm2#L6813):**

  ```lm2
  text\regex\pcre2\pcre2_compile_context_copy_8(input_arg1)
  ```

  **C implementation:** [pcre2_context.c:243 (pcre2_compile_context_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-243)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:6808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6808) · [pcre2_context.c:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-243)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_f6da28bd15752f43).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_compile_context_create_16`](../../docs/core_catalog/bindings/text.lm2#L6909)

  **Call shape [`pcre2_compile_context_create_16`](../../docs/core_catalog/bindings/text.lm2#L6909):**

  ```lm2
  text\regex\pcre2\pcre2_compile_context_create_16(input_arg1)
  ```

  **C implementation:** [pcre2_context.c:148 (pcre2_compile_context_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-148)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:6904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6904) · [pcre2_context.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-148)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_1c183883f0c6e9ab).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_compile_context_create_32`](../../docs/core_catalog/bindings/text.lm2#L6968)

  **Call shape [`pcre2_compile_context_create_32`](../../docs/core_catalog/bindings/text.lm2#L6968):**

  ```lm2
  text\regex\pcre2\pcre2_compile_context_create_32(input_arg1)
  ```

  **C implementation:** [pcre2_context.c:148 (pcre2_compile_context_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-148)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:6963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6963) · [pcre2_context.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-148)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_4a7b424a6c29ddcf).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_compile_context_create_8`](../../docs/core_catalog/bindings/text.lm2#L7027)

  **Call shape [`pcre2_compile_context_create_8`](../../docs/core_catalog/bindings/text.lm2#L7027):**

  ```lm2
  text\regex\pcre2\pcre2_compile_context_create_8(input_arg1)
  ```

  **C implementation:** [pcre2_context.c:148 (pcre2_compile_context_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-148)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:7022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-7022) · [pcre2_context.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-148)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_cd811deca7129799).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_compile_context_free_16`](../../docs/core_catalog/bindings/text.lm2#L6785)

  **Call shape [`pcre2_compile_context_free_16`](../../docs/core_catalog/bindings/text.lm2#L6785):**

  ```lm2
  text\regex\pcre2\pcre2_compile_context_free_16(input_arg1)
  ```

  **C implementation:** [pcre2_context.c:291 (pcre2_compile_context_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-291)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:6781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6781) · [pcre2_context.c:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-291)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_f424479c390a09fd).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_compile_context_free_32`](../../docs/core_catalog/bindings/text.lm2#L6803)

  **Call shape [`pcre2_compile_context_free_32`](../../docs/core_catalog/bindings/text.lm2#L6803):**

  ```lm2
  text\regex\pcre2\pcre2_compile_context_free_32(input_arg1)
  ```

  **C implementation:** [pcre2_context.c:291 (pcre2_compile_context_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-291)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:6799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6799) · [pcre2_context.c:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-291)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_171c2d389011cb72).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_compile_context_free_8`](../../docs/core_catalog/bindings/text.lm2#L6821)

  **Call shape [`pcre2_compile_context_free_8`](../../docs/core_catalog/bindings/text.lm2#L6821):**

  ```lm2
  text\regex\pcre2\pcre2_compile_context_free_8(input_arg1)
  ```

  **C implementation:** [pcre2_context.c:291 (pcre2_compile_context_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-291)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:6817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6817) · [pcre2_context.c:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-291)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_4b712599bfae9ec0).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_config_16`](../../docs/core_catalog/bindings/text.lm2#L6095)

  **Call shape [`pcre2_config_16`](../../docs/core_catalog/bindings/text.lm2#L6095):**

  ```lm2
  text\regex\pcre2\pcre2_config_16(input_arg1 input_arg2)
  ```

  **C implementation — source variants:** [pcre2_config.c:71 (pcre2_config)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_config.c&lang=en#line-71) · [pcre2test.c:2952 (pcre2_config)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2test.c&lang=en#line-2952)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:6088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6088) · [pcre2_config.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_config.c&lang=en#line-71)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_cf97f661c9b673d3).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_config_32`](../../docs/core_catalog/bindings/text.lm2#L6101)

  **Call shape [`pcre2_config_32`](../../docs/core_catalog/bindings/text.lm2#L6101):**

  ```lm2
  text\regex\pcre2\pcre2_config_32(input_arg1 input_arg2)
  ```

  **C implementation — source variants:** [pcre2_config.c:71 (pcre2_config)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_config.c&lang=en#line-71) · [pcre2test.c:2952 (pcre2_config)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2test.c&lang=en#line-2952)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:6088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6088) · [pcre2_config.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_config.c&lang=en#line-71)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_c4df4574e8800ee9).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_config_8`](../../docs/core_catalog/bindings/text.lm2#L6107)

  **Call shape [`pcre2_config_8`](../../docs/core_catalog/bindings/text.lm2#L6107):**

  ```lm2
  text\regex\pcre2\pcre2_config_8(input_arg1 input_arg2)
  ```

  **C implementation — source variants:** [pcre2_config.c:71 (pcre2_config)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_config.c&lang=en#line-71) · [pcre2test.c:2952 (pcre2_config)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2test.c&lang=en#line-2952)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:6088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6088) · [pcre2_config.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_config.c&lang=en#line-71)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_ab92873387d05efc).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_converted_pattern_free_16`](../../docs/core_catalog/bindings/text.lm2#L6662)

  **Call shape [`pcre2_converted_pattern_free_16`](../../docs/core_catalog/bindings/text.lm2#L6662):**

  ```lm2
  text\regex\pcre2\pcre2_converted_pattern_free_16(input_arg1)
  ```

  **C implementation:** [pcre2_convert.c:1253 (pcre2_converted_pattern_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_convert.c&lang=en#line-1253)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:6658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6658) · [pcre2_convert.c:1253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_convert.c&lang=en#line-1253)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_a43970af5c7b0ff4).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_converted_pattern_free_32`](../../docs/core_catalog/bindings/text.lm2#L6676)

  **Call shape [`pcre2_converted_pattern_free_32`](../../docs/core_catalog/bindings/text.lm2#L6676):**

  ```lm2
  text\regex\pcre2\pcre2_converted_pattern_free_32(input_arg1)
  ```

  **C implementation:** [pcre2_convert.c:1253 (pcre2_converted_pattern_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_convert.c&lang=en#line-1253)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:6672](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6672) · [pcre2_convert.c:1253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_convert.c&lang=en#line-1253)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_e6da2839c8eddf66).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_converted_pattern_free_8`](../../docs/core_catalog/bindings/text.lm2#L6690)

  **Call shape [`pcre2_converted_pattern_free_8`](../../docs/core_catalog/bindings/text.lm2#L6690):**

  ```lm2
  text\regex\pcre2\pcre2_converted_pattern_free_8(input_arg1)
  ```

  **C implementation:** [pcre2_convert.c:1253 (pcre2_converted_pattern_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_convert.c&lang=en#line-1253)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:6686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6686) · [pcre2_convert.c:1253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_convert.c&lang=en#line-1253)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_1a6f2081b677227b).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_jit_compile_16`](../../docs/core_catalog/bindings/text.lm2#L4838)

  **Call shape [`pcre2_jit_compile_16`](../../docs/core_catalog/bindings/text.lm2#L4838):**

  ```lm2
  text\regex\pcre2\pcre2_jit_compile_16(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_jit_compile.c:14304 (pcre2_jit_compile)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_compile.c&lang=en#line-14304)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:4831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4831) · [pcre2_jit_compile.c:14304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_compile.c&lang=en#line-14304)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_d81d981a45a38bb0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_jit_compile_32`](../../docs/core_catalog/bindings/text.lm2#L4850)

  **Call shape [`pcre2_jit_compile_32`](../../docs/core_catalog/bindings/text.lm2#L4850):**

  ```lm2
  text\regex\pcre2\pcre2_jit_compile_32(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_jit_compile.c:14304 (pcre2_jit_compile)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_compile.c&lang=en#line-14304)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:4843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4843) · [pcre2_jit_compile.c:14304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_compile.c&lang=en#line-14304)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_f0d7c374e7d1e521).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_jit_compile_8`](../../docs/core_catalog/bindings/text.lm2#L4862)

  **Call shape [`pcre2_jit_compile_8`](../../docs/core_catalog/bindings/text.lm2#L4862):**

  ```lm2
  text\regex\pcre2\pcre2_jit_compile_8(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_jit_compile.c:14304 (pcre2_jit_compile)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_compile.c&lang=en#line-14304)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:4855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4855) · [pcre2_jit_compile.c:14304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_compile.c&lang=en#line-14304)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_89a5671808c26ade).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_match_data_create_from_pattern_16`](../../docs/core_catalog/bindings/text.lm2#L4476)

  **Call shape [`pcre2_match_data_create_from_pattern_16`](../../docs/core_catalog/bindings/text.lm2#L4476):**

  ```lm2
  text\regex\pcre2\pcre2_match_data_create_from_pattern_16(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_match_data.c:81 (pcre2_match_data_create_from_pattern)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-81)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:4469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4469) · [pcre2_match_data.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-81)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_d6c188e5237e52d5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_match_data_create_from_pattern_32`](../../docs/core_catalog/bindings/text.lm2#L4635)

  **Call shape [`pcre2_match_data_create_from_pattern_32`](../../docs/core_catalog/bindings/text.lm2#L4635):**

  ```lm2
  text\regex\pcre2\pcre2_match_data_create_from_pattern_32(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_match_data.c:81 (pcre2_match_data_create_from_pattern)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-81)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:4628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4628) · [pcre2_match_data.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-81)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_c30f2d594cbcce4d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_match_data_create_from_pattern_8`](../../docs/core_catalog/bindings/text.lm2#L4794)

  **Call shape [`pcre2_match_data_create_from_pattern_8`](../../docs/core_catalog/bindings/text.lm2#L4794):**

  ```lm2
  text\regex\pcre2\pcre2_match_data_create_from_pattern_8(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_match_data.c:81 (pcre2_match_data_create_from_pattern)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-81)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:4787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4787) · [pcre2_match_data.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-81)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_ac29cc71216764c1).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_pattern_convert_16`](../../docs/core_catalog/bindings/text.lm2#L4145)

  **Call shape [`pcre2_pattern_convert_16`](../../docs/core_catalog/bindings/text.lm2#L4145):**

  ```lm2
  text\regex\pcre2\pcre2_pattern_convert_16(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6)
  ```

  **C implementation:** [pcre2_convert.c:1117 (pcre2_pattern_convert)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_convert.c&lang=en#line-1117)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:4128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4128) · [pcre2_convert.c:1117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_convert.c&lang=en#line-1117)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_03ea177f25055600).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_pattern_convert_32`](../../docs/core_catalog/bindings/text.lm2#L4187)

  **Call shape [`pcre2_pattern_convert_32`](../../docs/core_catalog/bindings/text.lm2#L4187):**

  ```lm2
  text\regex\pcre2\pcre2_pattern_convert_32(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6)
  ```

  **C implementation:** [pcre2_convert.c:1117 (pcre2_pattern_convert)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_convert.c&lang=en#line-1117)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:4170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4170) · [pcre2_convert.c:1117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_convert.c&lang=en#line-1117)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_0b2eb0eda85950fc).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_pattern_convert_8`](../../docs/core_catalog/bindings/text.lm2#L4229)

  **Call shape [`pcre2_pattern_convert_8`](../../docs/core_catalog/bindings/text.lm2#L4229):**

  ```lm2
  text\regex\pcre2\pcre2_pattern_convert_8(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6)
  ```

  **C implementation:** [pcre2_convert.c:1117 (pcre2_pattern_convert)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_convert.c&lang=en#line-1117)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:4212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4212) · [pcre2_convert.c:1117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_convert.c&lang=en#line-1117)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_db93798dad2d1afa).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_pattern_info_16`](../../docs/core_catalog/bindings/text.lm2#L4490)

  **Call shape [`pcre2_pattern_info_16`](../../docs/core_catalog/bindings/text.lm2#L4490):**

  ```lm2
  text\regex\pcre2\pcre2_pattern_info_16(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [pcre2_pattern_info.c:62 (pcre2_pattern_info)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_pattern_info.c&lang=en#line-62)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:4481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4481) · [pcre2_pattern_info.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_pattern_info.c&lang=en#line-62)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_4b1f487807b4b552).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_pattern_info_32`](../../docs/core_catalog/bindings/text.lm2#L4649)

  **Call shape [`pcre2_pattern_info_32`](../../docs/core_catalog/bindings/text.lm2#L4649):**

  ```lm2
  text\regex\pcre2\pcre2_pattern_info_32(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [pcre2_pattern_info.c:62 (pcre2_pattern_info)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_pattern_info.c&lang=en#line-62)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:4640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4640) · [pcre2_pattern_info.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_pattern_info.c&lang=en#line-62)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_70d1d05a90017579).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_pattern_info_8`](../../docs/core_catalog/bindings/text.lm2#L4808)

  **Call shape [`pcre2_pattern_info_8`](../../docs/core_catalog/bindings/text.lm2#L4808):**

  ```lm2
  text\regex\pcre2\pcre2_pattern_info_8(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [pcre2_pattern_info.c:62 (pcre2_pattern_info)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_pattern_info.c&lang=en#line-62)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:4799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4799) · [pcre2_pattern_info.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_pattern_info.c&lang=en#line-62)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_26d6952b33da226d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_compile_extra_options_16`](../../docs/core_catalog/bindings/text.lm2#L4924)

  **Call shape [`pcre2_set_compile_extra_options_16`](../../docs/core_catalog/bindings/text.lm2#L4924):**

  ```lm2
  text\regex\pcre2\pcre2_set_compile_extra_options_16(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_context.c:396 (pcre2_set_compile_extra_options)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-396)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:4911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4911) · [pcre2_context.c:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-396)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_8cf90c6e6a68c0d6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_compile_extra_options_32`](../../docs/core_catalog/bindings/text.lm2#L5010)

  **Call shape [`pcre2_set_compile_extra_options_32`](../../docs/core_catalog/bindings/text.lm2#L5010):**

  ```lm2
  text\regex\pcre2\pcre2_set_compile_extra_options_32(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_context.c:396 (pcre2_set_compile_extra_options)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-396)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:4997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4997) · [pcre2_context.c:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-396)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_b96156a6938dd580).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_compile_extra_options_8`](../../docs/core_catalog/bindings/text.lm2#L5096)

  **Call shape [`pcre2_set_compile_extra_options_8`](../../docs/core_catalog/bindings/text.lm2#L5096):**

  ```lm2
  text\regex\pcre2\pcre2_set_compile_extra_options_8(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_context.c:396 (pcre2_set_compile_extra_options)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-396)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:5083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5083) · [pcre2_context.c:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-396)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_5db72d22ae77a968).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_compile_recursion_guard_16`](../../docs/core_catalog/bindings/text.lm2#L4888)

  **Call shape [`pcre2_set_compile_recursion_guard_16`](../../docs/core_catalog/bindings/text.lm2#L4888):**

  ```lm2
  text\regex\pcre2\pcre2_set_compile_recursion_guard_16(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [pcre2_context.c:403 (pcre2_set_compile_recursion_guard)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-403)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:4879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4879) · [pcre2_context.c:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-403)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_7c49024b02f75c18).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_compile_recursion_guard_32`](../../docs/core_catalog/bindings/text.lm2#L4974)

  **Call shape [`pcre2_set_compile_recursion_guard_32`](../../docs/core_catalog/bindings/text.lm2#L4974):**

  ```lm2
  text\regex\pcre2\pcre2_set_compile_recursion_guard_32(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [pcre2_context.c:403 (pcre2_set_compile_recursion_guard)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-403)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:4965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4965) · [pcre2_context.c:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-403)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_00da55609757d16b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_compile_recursion_guard_8`](../../docs/core_catalog/bindings/text.lm2#L5060)

  **Call shape [`pcre2_set_compile_recursion_guard_8`](../../docs/core_catalog/bindings/text.lm2#L5060):**

  ```lm2
  text\regex\pcre2\pcre2_set_compile_recursion_guard_8(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [pcre2_context.c:403 (pcre2_set_compile_recursion_guard)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-403)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:5051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5051) · [pcre2_context.c:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-403)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_171ccba2d2d648fa).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_max_pattern_compiled_length_16`](../../docs/core_catalog/bindings/text.lm2#L4900)

  **Call shape [`pcre2_set_max_pattern_compiled_length_16`](../../docs/core_catalog/bindings/text.lm2#L4900):**

  ```lm2
  text\regex\pcre2\pcre2_set_max_pattern_compiled_length_16(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_context.c:356 (pcre2_set_max_pattern_compiled_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-356)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:4893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4893) · [pcre2_context.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-356)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_46396bbee494de13).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_max_pattern_compiled_length_32`](../../docs/core_catalog/bindings/text.lm2#L4986)

  **Call shape [`pcre2_set_max_pattern_compiled_length_32`](../../docs/core_catalog/bindings/text.lm2#L4986):**

  ```lm2
  text\regex\pcre2\pcre2_set_max_pattern_compiled_length_32(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_context.c:356 (pcre2_set_max_pattern_compiled_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-356)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:4979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4979) · [pcre2_context.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-356)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_c07865cc50c58035).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_max_pattern_compiled_length_8`](../../docs/core_catalog/bindings/text.lm2#L5072)

  **Call shape [`pcre2_set_max_pattern_compiled_length_8`](../../docs/core_catalog/bindings/text.lm2#L5072):**

  ```lm2
  text\regex\pcre2\pcre2_set_max_pattern_compiled_length_8(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_context.c:356 (pcre2_set_max_pattern_compiled_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-356)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:5065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5065) · [pcre2_context.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-356)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_fa16763d5afd7f24).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_max_pattern_length_16`](../../docs/core_catalog/bindings/text.lm2#L4906)

  **Call shape [`pcre2_set_max_pattern_length_16`](../../docs/core_catalog/bindings/text.lm2#L4906):**

  ```lm2
  text\regex\pcre2\pcre2_set_max_pattern_length_16(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_context.c:349 (pcre2_set_max_pattern_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-349)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:4893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4893) · [pcre2_context.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-349)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_a2a88fc9cc3fd632).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_max_pattern_length_32`](../../docs/core_catalog/bindings/text.lm2#L4992)

  **Call shape [`pcre2_set_max_pattern_length_32`](../../docs/core_catalog/bindings/text.lm2#L4992):**

  ```lm2
  text\regex\pcre2\pcre2_set_max_pattern_length_32(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_context.c:349 (pcre2_set_max_pattern_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-349)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:4979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4979) · [pcre2_context.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-349)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_39f4b92ab13ecde5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_max_pattern_length_8`](../../docs/core_catalog/bindings/text.lm2#L5078)

  **Call shape [`pcre2_set_max_pattern_length_8`](../../docs/core_catalog/bindings/text.lm2#L5078):**

  ```lm2
  text\regex\pcre2\pcre2_set_max_pattern_length_8(input_arg1 input_arg2)
  ```

  <a id="worked-capi_fe4106436edcfb85"></a>
  **LMX example · `pcre2_set_max_pattern_length_8`**

  Compare the result of `pcre2_set_max_pattern_length_8` with a reference value `expected` of the same type.

  ```lm2
  int: observed := text\regex\pcre2\pcre2_set_max_pattern_length_8(inputPcre2CompileContext81 inputSizeT2)
  int: matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [pcre2_context.c:349 (pcre2_set_max_pattern_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-349)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:5065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5065) · [pcre2_context.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-349)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_fe4106436edcfb85).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_newline_16`](../../docs/core_catalog/bindings/text.lm2#L4936)

  **Call shape [`pcre2_set_newline_16`](../../docs/core_catalog/bindings/text.lm2#L4936):**

  ```lm2
  text\regex\pcre2\pcre2_set_newline_16(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_context.c:363 (pcre2_set_newline)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-363)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:4911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4911) · [pcre2_context.c:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-363)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_d469bf36becdb391).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_newline_32`](../../docs/core_catalog/bindings/text.lm2#L5022)

  **Call shape [`pcre2_set_newline_32`](../../docs/core_catalog/bindings/text.lm2#L5022):**

  ```lm2
  text\regex\pcre2\pcre2_set_newline_32(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_context.c:363 (pcre2_set_newline)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-363)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:4997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4997) · [pcre2_context.c:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-363)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_b76480aab98a0de0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_newline_8`](../../docs/core_catalog/bindings/text.lm2#L5108)

  **Call shape [`pcre2_set_newline_8`](../../docs/core_catalog/bindings/text.lm2#L5108):**

  ```lm2
  text\regex\pcre2\pcre2_set_newline_8(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_context.c:363 (pcre2_set_newline)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-363)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:5083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5083) · [pcre2_context.c:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-363)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_a6eaa0025eff2ac4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

<a id="purpose-matching"></a>
## Searching and matching

Matching takes a compiled pattern, subject text and starting position. Match data stores offset pairs for the match and captures; regular and DFA algorithms have different capabilities.

### Matching contexts and limits

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2` | For match_context_create, arg1 is the general context; for copy/free it is the match context. Set_match_limit takes the match context as arg1 and the match-step limit as arg2. |

- [`text\regex\pcre2_match_context_copy_16`](../../docs/core_catalog/bindings/text.lm2#L7095)

  **Call shape [`pcre2_match_context_copy_16`](../../docs/core_catalog/bindings/text.lm2#L7095):**

  ```lm2
  text\regex\pcre2\pcre2_match_context_copy_16(input_arg1)
  ```

  **C implementation:** [pcre2_context.c:255 (pcre2_match_context_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-255)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:7090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-7090) · [pcre2_context.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-255)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_8c80c14c4047f59d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_match_context_copy_32`](../../docs/core_catalog/bindings/text.lm2#L7113)

  **Call shape [`pcre2_match_context_copy_32`](../../docs/core_catalog/bindings/text.lm2#L7113):**

  ```lm2
  text\regex\pcre2\pcre2_match_context_copy_32(input_arg1)
  ```

  **C implementation:** [pcre2_context.c:255 (pcre2_match_context_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-255)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:7108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-7108) · [pcre2_context.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-255)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_72a8aaf16ee3b2a5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_match_context_copy_8`](../../docs/core_catalog/bindings/text.lm2#L7131)

  **Call shape [`pcre2_match_context_copy_8`](../../docs/core_catalog/bindings/text.lm2#L7131):**

  ```lm2
  text\regex\pcre2\pcre2_match_context_copy_8(input_arg1)
  ```

  **C implementation:** [pcre2_context.c:255 (pcre2_match_context_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-255)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:7126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-7126) · [pcre2_context.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-255)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_aedf370eea21446c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_match_context_create_16`](../../docs/core_catalog/bindings/text.lm2#L6927)

  **Call shape [`pcre2_match_context_create_16`](../../docs/core_catalog/bindings/text.lm2#L6927):**

  ```lm2
  text\regex\pcre2\pcre2_match_context_create_16(input_arg1)
  ```

  **C implementation:** [pcre2_context.c:184 (pcre2_match_context_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-184)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:6922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6922) · [pcre2_context.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-184)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_f7a9daeb558f5359).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_match_context_create_32`](../../docs/core_catalog/bindings/text.lm2#L6986)

  **Call shape [`pcre2_match_context_create_32`](../../docs/core_catalog/bindings/text.lm2#L6986):**

  ```lm2
  text\regex\pcre2\pcre2_match_context_create_32(input_arg1)
  ```

  **C implementation:** [pcre2_context.c:184 (pcre2_match_context_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-184)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:6981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6981) · [pcre2_context.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-184)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_8b166d035b2561c5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_match_context_create_8`](../../docs/core_catalog/bindings/text.lm2#L7045)

  **Call shape [`pcre2_match_context_create_8`](../../docs/core_catalog/bindings/text.lm2#L7045):**

  ```lm2
  text\regex\pcre2\pcre2_match_context_create_8(input_arg1)
  ```

  **C implementation:** [pcre2_context.c:184 (pcre2_match_context_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-184)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:7040](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-7040) · [pcre2_context.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-184)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_ff54efdcaca9aebf).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_match_context_free_16`](../../docs/core_catalog/bindings/text.lm2#L7103)

  **Call shape [`pcre2_match_context_free_16`](../../docs/core_catalog/bindings/text.lm2#L7103):**

  ```lm2
  text\regex\pcre2\pcre2_match_context_free_16(input_arg1)
  ```

  **C implementation:** [pcre2_context.c:299 (pcre2_match_context_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-299)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:7099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-7099) · [pcre2_context.c:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-299)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_d26f31de42929b4e).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_match_context_free_32`](../../docs/core_catalog/bindings/text.lm2#L7121)

  **Call shape [`pcre2_match_context_free_32`](../../docs/core_catalog/bindings/text.lm2#L7121):**

  ```lm2
  text\regex\pcre2\pcre2_match_context_free_32(input_arg1)
  ```

  **C implementation:** [pcre2_context.c:299 (pcre2_match_context_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-299)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:7117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-7117) · [pcre2_context.c:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-299)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_a4506bb53eb73e0b).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_match_context_free_8`](../../docs/core_catalog/bindings/text.lm2#L7139)

  **Call shape [`pcre2_match_context_free_8`](../../docs/core_catalog/bindings/text.lm2#L7139):**

  ```lm2
  text\regex\pcre2\pcre2_match_context_free_8(input_arg1)
  ```

  **C implementation:** [pcre2_context.c:299 (pcre2_match_context_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-299)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:7135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-7135) · [pcre2_context.c:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-299)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_b8536afc82c33f39).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_match_limit_16`](../../docs/core_catalog/bindings/text.lm2#L5323)

  **Call shape [`pcre2_set_match_limit_16`](../../docs/core_catalog/bindings/text.lm2#L5323):**

  ```lm2
  text\regex\pcre2\pcre2_set_match_limit_16(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_context.c:484 (pcre2_set_match_limit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-484)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:5304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5304) · [pcre2_context.c:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-484)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_14792b80377258ca).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_match_limit_32`](../../docs/core_catalog/bindings/text.lm2#L5439)

  **Call shape [`pcre2_set_match_limit_32`](../../docs/core_catalog/bindings/text.lm2#L5439):**

  ```lm2
  text\regex\pcre2\pcre2_set_match_limit_32(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_context.c:484 (pcre2_set_match_limit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-484)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:5420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5420) · [pcre2_context.c:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-484)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_794add0796a1f9f4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_match_limit_8`](../../docs/core_catalog/bindings/text.lm2#L5555)

  **Call shape [`pcre2_set_match_limit_8`](../../docs/core_catalog/bindings/text.lm2#L5555):**

  ```lm2
  text\regex\pcre2\pcre2_set_match_limit_8(input_arg1 input_arg2)
  ```

  <a id="worked-capi_dafba33fdb91c090"></a>
  **LMX example · `pcre2_set_match_limit_8`**

  Compare the result of `pcre2_set_match_limit_8` with a reference value `expected` of the same type.

  ```lm2
  int: observed := text\regex\pcre2\pcre2_set_match_limit_8(inputPcre2MatchContext81 inputUint32T2)
  int: matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [pcre2_context.c:484 (pcre2_set_match_limit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-484)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:5536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5536) · [pcre2_context.c:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-484)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_dafba33fdb91c090).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

### Match-result storage

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2` | For match_data_create, arg1 is the offset-pair count and arg2 the general context. Free and size queries take match data as arg1. |

- [`text\regex\pcre2_get_match_data_heapframes_size_16`](../../docs/core_catalog/bindings/text.lm2#L7167)

  **Call shape [`pcre2_get_match_data_heapframes_size_16`](../../docs/core_catalog/bindings/text.lm2#L7167):**

  ```lm2
  text\regex\pcre2\pcre2_get_match_data_heapframes_size_16(input_arg1)
  ```

  **C implementation:** [pcre2_match_data.c:179 (pcre2_get_match_data_heapframes_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-179)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:7162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-7162) · [pcre2_match_data.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-179)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_31f9dde6373f062a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_get_match_data_heapframes_size_32`](../../docs/core_catalog/bindings/text.lm2#L7222)

  **Call shape [`pcre2_get_match_data_heapframes_size_32`](../../docs/core_catalog/bindings/text.lm2#L7222):**

  ```lm2
  text\regex\pcre2\pcre2_get_match_data_heapframes_size_32(input_arg1)
  ```

  **C implementation:** [pcre2_match_data.c:179 (pcre2_get_match_data_heapframes_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-179)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:7217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-7217) · [pcre2_match_data.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-179)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_9be48b1f610321a3).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_get_match_data_heapframes_size_8`](../../docs/core_catalog/bindings/text.lm2#L7277)

  **Call shape [`pcre2_get_match_data_heapframes_size_8`](../../docs/core_catalog/bindings/text.lm2#L7277):**

  ```lm2
  text\regex\pcre2\pcre2_get_match_data_heapframes_size_8(input_arg1)
  ```

  **C implementation:** [pcre2_match_data.c:179 (pcre2_get_match_data_heapframes_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-179)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:7272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-7272) · [pcre2_match_data.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-179)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_f0782d567b04fc1e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_get_match_data_size_16`](../../docs/core_catalog/bindings/text.lm2#L7172)

  **Call shape [`pcre2_get_match_data_size_16`](../../docs/core_catalog/bindings/text.lm2#L7172):**

  ```lm2
  text\regex\pcre2\pcre2_get_match_data_size_16(input_arg1)
  ```

  **C implementation:** [pcre2_match_data.c:166 (pcre2_get_match_data_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-166)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:7162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-7162) · [pcre2_match_data.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-166)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_fe43963ca63d16fb).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_get_match_data_size_32`](../../docs/core_catalog/bindings/text.lm2#L7227)

  **Call shape [`pcre2_get_match_data_size_32`](../../docs/core_catalog/bindings/text.lm2#L7227):**

  ```lm2
  text\regex\pcre2\pcre2_get_match_data_size_32(input_arg1)
  ```

  **C implementation:** [pcre2_match_data.c:166 (pcre2_get_match_data_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-166)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:7217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-7217) · [pcre2_match_data.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-166)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_4253fa7b7444eed8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_get_match_data_size_8`](../../docs/core_catalog/bindings/text.lm2#L7282)

  **Call shape [`pcre2_get_match_data_size_8`](../../docs/core_catalog/bindings/text.lm2#L7282):**

  ```lm2
  text\regex\pcre2\pcre2_get_match_data_size_8(input_arg1)
  ```

  <a id="worked-capi_007a864eb88ddccb"></a>
  **LMX example · `pcre2_get_match_data_size_8`**

  Compare the result of `pcre2_get_match_data_size_8` with a threshold of 16, including the boundary.

  ```lm2
  size_t: measured := text\regex\pcre2\pcre2_get_match_data_size_8(inputPcre2MatchData81)
  int: atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation:** [pcre2_match_data.c:166 (pcre2_get_match_data_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-166)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:7272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-7272) · [pcre2_match_data.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-166)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_007a864eb88ddccb).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_match_data_create_16`](../../docs/core_catalog/bindings/text.lm2#L6119)

  **Call shape [`pcre2_match_data_create_16`](../../docs/core_catalog/bindings/text.lm2#L6119):**

  ```lm2
  text\regex\pcre2\pcre2_match_data_create_16(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_match_data.c:54 (pcre2_match_data_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-54)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:6112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6112) · [pcre2_match_data.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-54)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_3e4f26e5505e1bb0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_match_data_create_32`](../../docs/core_catalog/bindings/text.lm2#L6131)

  **Call shape [`pcre2_match_data_create_32`](../../docs/core_catalog/bindings/text.lm2#L6131):**

  ```lm2
  text\regex\pcre2\pcre2_match_data_create_32(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_match_data.c:54 (pcre2_match_data_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-54)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:6124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6124) · [pcre2_match_data.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-54)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_aa4cbb0df275ac1c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_match_data_create_8`](../../docs/core_catalog/bindings/text.lm2#L6143)

  **Call shape [`pcre2_match_data_create_8`](../../docs/core_catalog/bindings/text.lm2#L6143):**

  ```lm2
  text\regex\pcre2\pcre2_match_data_create_8(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_match_data.c:54 (pcre2_match_data_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-54)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:6136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6136) · [pcre2_match_data.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-54)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_af8adb9e1d0d062b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_match_data_free_16`](../../docs/core_catalog/bindings/text.lm2#L7194)

  **Call shape [`pcre2_match_data_free_16`](../../docs/core_catalog/bindings/text.lm2#L7194):**

  ```lm2
  text\regex\pcre2\pcre2_match_data_free_16(input_arg1)
  ```

  **C implementation:** [pcre2_match_data.c:97 (pcre2_match_data_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-97)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:7190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-7190) · [pcre2_match_data.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-97)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_f57df5c732d112f8).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_match_data_free_32`](../../docs/core_catalog/bindings/text.lm2#L7249)

  **Call shape [`pcre2_match_data_free_32`](../../docs/core_catalog/bindings/text.lm2#L7249):**

  ```lm2
  text\regex\pcre2\pcre2_match_data_free_32(input_arg1)
  ```

  **C implementation:** [pcre2_match_data.c:97 (pcre2_match_data_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-97)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:7245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-7245) · [pcre2_match_data.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-97)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_35e1b9b029977bc6).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_match_data_free_8`](../../docs/core_catalog/bindings/text.lm2#L7304)

  **Call shape [`pcre2_match_data_free_8`](../../docs/core_catalog/bindings/text.lm2#L7304):**

  ```lm2
  text\regex\pcre2\pcre2_match_data_free_8(input_arg1)
  ```

  **C implementation:** [pcre2_match_data.c:97 (pcre2_match_data_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-97)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:7300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-7300) · [pcre2_match_data.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-97)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_2abd6f533f29fb9f).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

### Finding matches

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2`, `arg3`, `arg4`, `arg5` | For pcre2_match/dfa_match/jit_match: compiled code, subject, length, start offset and matching flags. Length/offset is measured in code units. |
| `arg6`, `arg7`, `arg8`, `arg9` | Arg6 is match data for results; arg7 is the match context. For dfa_match, arg8/arg9 additionally supplies an integer workspace and its element count. |

- [`text\regex\pcre2_dfa_match_16`](../../docs/core_catalog/bindings/text.lm2#L4385)

  **Call shape [`pcre2_dfa_match_16`](../../docs/core_catalog/bindings/text.lm2#L4385):**

  ```lm2
  text\regex\pcre2\pcre2_dfa_match_16(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7 input_arg8 input_arg9)
  ```

  **C implementation:** [pcre2_dfa_match.c:3370 (pcre2_dfa_match)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_dfa_match.c&lang=en#line-3370)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:4364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4364) · [pcre2_dfa_match.c:3370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_dfa_match.c&lang=en#line-3370)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_9053470de16475e8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_dfa_match_32`](../../docs/core_catalog/bindings/text.lm2#L4544)

  **Call shape [`pcre2_dfa_match_32`](../../docs/core_catalog/bindings/text.lm2#L4544):**

  ```lm2
  text\regex\pcre2\pcre2_dfa_match_32(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7 input_arg8 input_arg9)
  ```

  **C implementation:** [pcre2_dfa_match.c:3370 (pcre2_dfa_match)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_dfa_match.c&lang=en#line-3370)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:4523](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4523) · [pcre2_dfa_match.c:3370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_dfa_match.c&lang=en#line-3370)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_9ead8ddccc6541ea).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_dfa_match_8`](../../docs/core_catalog/bindings/text.lm2#L4703)

  **Call shape [`pcre2_dfa_match_8`](../../docs/core_catalog/bindings/text.lm2#L4703):**

  ```lm2
  text\regex\pcre2\pcre2_dfa_match_8(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7 input_arg8 input_arg9)
  ```

  **C implementation:** [pcre2_dfa_match.c:3370 (pcre2_dfa_match)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_dfa_match.c&lang=en#line-3370)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:4682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4682) · [pcre2_dfa_match.c:3370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_dfa_match.c&lang=en#line-3370)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_bdcda5bdfa8e25f2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_jit_match_16`](../../docs/core_catalog/bindings/text.lm2#L4438)

  **Call shape [`pcre2_jit_match_16`](../../docs/core_catalog/bindings/text.lm2#L4438):**

  ```lm2
  text\regex\pcre2\pcre2_jit_match_16(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7)
  ```

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:4421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4421) · [pcre2_jit_match_inc.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_match_inc.h&lang=en#line-91) · [LMX adapter: text.lm2:4421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4421)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_b198d646232f63cc).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_jit_match_32`](../../docs/core_catalog/bindings/text.lm2#L4566)

  **Call shape [`pcre2_jit_match_32`](../../docs/core_catalog/bindings/text.lm2#L4566):**

  ```lm2
  text\regex\pcre2\pcre2_jit_match_32(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7)
  ```

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:4549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4549) · [pcre2_jit_match_inc.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_match_inc.h&lang=en#line-91) · [LMX adapter: text.lm2:4549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4549)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_d119ea276cb4c71e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_jit_match_8`](../../docs/core_catalog/bindings/text.lm2#L4756)

  **Call shape [`pcre2_jit_match_8`](../../docs/core_catalog/bindings/text.lm2#L4756):**

  ```lm2
  text\regex\pcre2\pcre2_jit_match_8(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7)
  ```

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:4739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4739) · [pcre2_jit_match_inc.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_match_inc.h&lang=en#line-91) · [LMX adapter: text.lm2:4739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4739)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_fa5c930b1ba20fd6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_match_16`](../../docs/core_catalog/bindings/text.lm2#L4449)

  **Call shape [`pcre2_match_16`](../../docs/core_catalog/bindings/text.lm2#L4449):**

  ```lm2
  text\regex\pcre2\pcre2_match_16(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7)
  ```

  **C implementation:** [pcre2_match.c:6973 (pcre2_match)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match.c&lang=en#line-6973)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:4421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4421) · [pcre2_match.c:6973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match.c&lang=en#line-6973)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_4802d4b577d9b13c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_match_32`](../../docs/core_catalog/bindings/text.lm2#L4577)

  **Call shape [`pcre2_match_32`](../../docs/core_catalog/bindings/text.lm2#L4577):**

  ```lm2
  text\regex\pcre2\pcre2_match_32(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7)
  ```

  **C implementation:** [pcre2_match.c:6973 (pcre2_match)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match.c&lang=en#line-6973)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:4549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4549) · [pcre2_match.c:6973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match.c&lang=en#line-6973)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_e021647bff5e6038).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_match_8`](../../docs/core_catalog/bindings/text.lm2#L4767)

  **Call shape [`pcre2_match_8`](../../docs/core_catalog/bindings/text.lm2#L4767):**

  ```lm2
  text\regex\pcre2\pcre2_match_8(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7)
  ```

  **C implementation:** [pcre2_match.c:6973 (pcre2_match)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match.c&lang=en#line-6973)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:4739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4739) · [pcre2_match.c:6973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match.c&lang=en#line-6973)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_8a39a9d24fd51cd9).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_next_match_16`](../../docs/core_catalog/bindings/text.lm2#L5635)

  **Call shape [`pcre2_next_match_16`](../../docs/core_catalog/bindings/text.lm2#L5635):**

  ```lm2
  text\regex\pcre2\pcre2_next_match_16(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [pcre2_match_next.c:97 (pcre2_next_match)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_next.c&lang=en#line-97)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:5626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5626) · [pcre2_match_next.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_next.c&lang=en#line-97)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_609165445f4a6786).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_next_match_32`](../../docs/core_catalog/bindings/text.lm2#L5755)

  **Call shape [`pcre2_next_match_32`](../../docs/core_catalog/bindings/text.lm2#L5755):**

  ```lm2
  text\regex\pcre2\pcre2_next_match_32(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [pcre2_match_next.c:97 (pcre2_next_match)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_next.c&lang=en#line-97)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:5746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5746) · [pcre2_match_next.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_next.c&lang=en#line-97)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_8f55d62929f15da6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_next_match_8`](../../docs/core_catalog/bindings/text.lm2#L5875)

  **Call shape [`pcre2_next_match_8`](../../docs/core_catalog/bindings/text.lm2#L5875):**

  ```lm2
  text\regex\pcre2\pcre2_next_match_8(input_arg1 input_arg2 input_arg3)
  ```

  <a id="worked-capi_973b8559d04fec29"></a>
  **LMX example · `pcre2_next_match_8`**

  Compare the result of `pcre2_next_match_8` with a reference value `expected` of the same type.

  ```lm2
  int: observed := text\regex\pcre2\pcre2_next_match_8(inputPcre2MatchData81 inputSizeT2 inputUint32T3)
  int: matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [pcre2_match_next.c:97 (pcre2_next_match)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_next.c&lang=en#line-97)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:5866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5866) · [pcre2_match_next.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_next.c&lang=en#line-97)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_973b8559d04fec29).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_regexec`](../../docs/core_catalog/bindings/text.lm2#L4826)

  **Call shape [`pcre2_regexec`](../../docs/core_catalog/bindings/text.lm2#L4826):**

  ```lm2
  text\regex\pcre2\pcre2_regexec(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  **C implementation:** [pcre2posix.c:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.c&lang=en#line-355)

  Source: [pcre2posix.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.h&lang=en#line-160) · [LMX adapter: text.lm2:4813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4813) · [pcre2posix.c:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.c&lang=en#line-355)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_851a4064028b0379).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

### Named groups

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2`, `arg3`, `arg4` | For substring_*_byname, arg1 is match data and arg2 the group name; copy/get returns text through arg3 and length through arg4. Nametable_scan takes code/name and returns table-entry boundaries. |

- [`text\regex\pcre2_substring_copy_byname_16`](../../docs/core_catalog/bindings/text.lm2#L5577)

  **Call shape [`pcre2_substring_copy_byname_16`](../../docs/core_catalog/bindings/text.lm2#L5577):**

  ```lm2
  text\regex\pcre2\pcre2_substring_copy_byname_16(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [pcre2_substring.c:69 (pcre2_substring_copy_byname)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-69)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:5566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5566) · [pcre2_substring.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-69)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_3807a4a261b55a6b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substring_copy_byname_32`](../../docs/core_catalog/bindings/text.lm2#L5697)

  **Call shape [`pcre2_substring_copy_byname_32`](../../docs/core_catalog/bindings/text.lm2#L5697):**

  ```lm2
  text\regex\pcre2\pcre2_substring_copy_byname_32(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [pcre2_substring.c:69 (pcre2_substring_copy_byname)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-69)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:5686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5686) · [pcre2_substring.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-69)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_d5331cf0ca2f3616).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substring_copy_byname_8`](../../docs/core_catalog/bindings/text.lm2#L5817)

  **Call shape [`pcre2_substring_copy_byname_8`](../../docs/core_catalog/bindings/text.lm2#L5817):**

  ```lm2
  text\regex\pcre2\pcre2_substring_copy_byname_8(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [pcre2_substring.c:69 (pcre2_substring_copy_byname)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-69)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:5806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5806) · [pcre2_substring.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-69)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_a4f866ea8ba60944).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substring_get_byname_16`](../../docs/core_catalog/bindings/text.lm2#L5593)

  **Call shape [`pcre2_substring_get_byname_16`](../../docs/core_catalog/bindings/text.lm2#L5593):**

  ```lm2
  text\regex\pcre2\pcre2_substring_get_byname_16(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [pcre2_substring.c:157 (pcre2_substring_get_byname)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-157)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:5582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5582) · [pcre2_substring.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-157)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_5e33f43f7d1e4681).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substring_get_byname_32`](../../docs/core_catalog/bindings/text.lm2#L5713)

  **Call shape [`pcre2_substring_get_byname_32`](../../docs/core_catalog/bindings/text.lm2#L5713):**

  ```lm2
  text\regex\pcre2\pcre2_substring_get_byname_32(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [pcre2_substring.c:157 (pcre2_substring_get_byname)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-157)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:5702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5702) · [pcre2_substring.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-157)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_c5cddd326851ac8e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substring_get_byname_8`](../../docs/core_catalog/bindings/text.lm2#L5833)

  **Call shape [`pcre2_substring_get_byname_8`](../../docs/core_catalog/bindings/text.lm2#L5833):**

  ```lm2
  text\regex\pcre2\pcre2_substring_get_byname_8(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [pcre2_substring.c:157 (pcre2_substring_get_byname)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-157)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:5822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5822) · [pcre2_substring.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-157)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_b585d7098e0a70dd).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substring_length_byname_16`](../../docs/core_catalog/bindings/text.lm2#L5607)

  **Call shape [`pcre2_substring_length_byname_16`](../../docs/core_catalog/bindings/text.lm2#L5607):**

  ```lm2
  text\regex\pcre2\pcre2_substring_length_byname_16(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [pcre2_substring.c:265 (pcre2_substring_length_byname)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-265)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:5598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5598) · [pcre2_substring.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-265)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_7d76d439a0e19678).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substring_length_byname_32`](../../docs/core_catalog/bindings/text.lm2#L5727)

  **Call shape [`pcre2_substring_length_byname_32`](../../docs/core_catalog/bindings/text.lm2#L5727):**

  ```lm2
  text\regex\pcre2\pcre2_substring_length_byname_32(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [pcre2_substring.c:265 (pcre2_substring_length_byname)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-265)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:5718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5718) · [pcre2_substring.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-265)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_e37280549006a58e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substring_length_byname_8`](../../docs/core_catalog/bindings/text.lm2#L5847)

  **Call shape [`pcre2_substring_length_byname_8`](../../docs/core_catalog/bindings/text.lm2#L5847):**

  ```lm2
  text\regex\pcre2\pcre2_substring_length_byname_8(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [pcre2_substring.c:265 (pcre2_substring_length_byname)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-265)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:5838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5838) · [pcre2_substring.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-265)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_fce6817944f28434).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substring_nametable_scan_16`](../../docs/core_catalog/bindings/text.lm2#L4359)

  **Call shape [`pcre2_substring_nametable_scan_16`](../../docs/core_catalog/bindings/text.lm2#L4359):**

  ```lm2
  text\regex\pcre2\pcre2_substring_nametable_scan_16(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [pcre2_substring.c:487 (pcre2_substring_nametable_scan)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-487)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:4348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4348) · [pcre2_substring.c:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-487)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_8b5bc2b010b24bf9).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substring_nametable_scan_32`](../../docs/core_catalog/bindings/text.lm2#L4518)

  **Call shape [`pcre2_substring_nametable_scan_32`](../../docs/core_catalog/bindings/text.lm2#L4518):**

  ```lm2
  text\regex\pcre2\pcre2_substring_nametable_scan_32(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [pcre2_substring.c:487 (pcre2_substring_nametable_scan)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-487)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:4507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4507) · [pcre2_substring.c:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-487)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_5b23088b2c07b1ad).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substring_nametable_scan_8`](../../docs/core_catalog/bindings/text.lm2#L4677)

  **Call shape [`pcre2_substring_nametable_scan_8`](../../docs/core_catalog/bindings/text.lm2#L4677):**

  ```lm2
  text\regex\pcre2\pcre2_substring_nametable_scan_8(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [pcre2_substring.c:487 (pcre2_substring_nametable_scan)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-487)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:4666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4666) · [pcre2_substring.c:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-487)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_df927dc471012952).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substring_number_from_name_16`](../../docs/core_catalog/bindings/text.lm2#L4343)

  **Call shape [`pcre2_substring_number_from_name_16`](../../docs/core_catalog/bindings/text.lm2#L4343):**

  ```lm2
  text\regex\pcre2\pcre2_substring_number_from_name_16(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_substring.c:548 (pcre2_substring_number_from_name)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-548)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:4336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4336) · [pcre2_substring.c:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-548)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_57188f2bc4aeaa7c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substring_number_from_name_32`](../../docs/core_catalog/bindings/text.lm2#L4502)

  **Call shape [`pcre2_substring_number_from_name_32`](../../docs/core_catalog/bindings/text.lm2#L4502):**

  ```lm2
  text\regex\pcre2\pcre2_substring_number_from_name_32(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_substring.c:548 (pcre2_substring_number_from_name)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-548)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:4495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4495) · [pcre2_substring.c:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-548)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_aeed4339fcea3814).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substring_number_from_name_8`](../../docs/core_catalog/bindings/text.lm2#L4661)

  **Call shape [`pcre2_substring_number_from_name_8`](../../docs/core_catalog/bindings/text.lm2#L4661):**

  ```lm2
  text\regex\pcre2\pcre2_substring_number_from_name_8(input_arg1 input_arg2)
  ```

  <a id="worked-capi_5cae0161a2c56c27"></a>
  **LMX example · `pcre2_substring_number_from_name_8`**

  A capture group in the regular expression has a unique name. Look up its number to retrieve the match later.

  ```lm2
  int: groupNumber := text\regex\pcre2\pcre2_substring_number_from_name_8(pattern groupName)
  int: found := groupNumber > 0
  ```

  A positive result is the group number. A missing name or a name shared by different group numbers yields a negative error code.

  **C implementation:** [pcre2_substring.c:548 (pcre2_substring_number_from_name)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-548)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:4654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4654) · [pcre2_substring.c:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-548)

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

- [`text\regex\pcre2_set_substitute_callout_16`](../../docs/core_catalog/bindings/text.lm2#L5272)

  **Call shape [`pcre2_set_substitute_callout_16`](../../docs/core_catalog/bindings/text.lm2#L5272):**

  ```lm2
  text\regex\pcre2\pcre2_set_substitute_callout_16(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [pcre2_context.c:456 (pcre2_set_substitute_callout)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-456)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:5262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5262) · [pcre2_context.c:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-456)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_6baf620022fe5e7e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_substitute_callout_32`](../../docs/core_catalog/bindings/text.lm2#L5388)

  **Call shape [`pcre2_set_substitute_callout_32`](../../docs/core_catalog/bindings/text.lm2#L5388):**

  ```lm2
  text\regex\pcre2\pcre2_set_substitute_callout_32(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [pcre2_context.c:456 (pcre2_set_substitute_callout)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-456)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:5378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5378) · [pcre2_context.c:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-456)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_281d863ab01039d5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_substitute_callout_8`](../../docs/core_catalog/bindings/text.lm2#L5504)

  **Call shape [`pcre2_set_substitute_callout_8`](../../docs/core_catalog/bindings/text.lm2#L5504):**

  ```lm2
  text\regex\pcre2\pcre2_set_substitute_callout_8(input_arg1 input_arg2 input_arg3)
  ```

  <a id="worked-capi_b56faff9bfddc8d7"></a>
  **LMX example · `pcre2_set_substitute_callout_8`**

  Compare the result of `pcre2_set_substitute_callout_8` with a reference value `expected` of the same type.

  ```lm2
  int: observed := text\regex\pcre2\pcre2_set_substitute_callout_8(inputPcre2MatchContext81 inputPcre2SetSubstituteCallout8Arg2Callback2 arg3)
  int: matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [pcre2_context.c:456 (pcre2_set_substitute_callout)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-456)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:5494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5494) · [pcre2_context.c:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-456)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_b56faff9bfddc8d7).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_substitute_case_callout_16`](../../docs/core_catalog/bindings/text.lm2#L5287)

  **Call shape [`pcre2_set_substitute_case_callout_16`](../../docs/core_catalog/bindings/text.lm2#L5287):**

  ```lm2
  text\regex\pcre2\pcre2_set_substitute_case_callout_16(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [pcre2_context.c:466 (pcre2_set_substitute_case_callout)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-466)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:5277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5277) · [pcre2_context.c:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-466)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_7dae3ef705b226dc).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_substitute_case_callout_32`](../../docs/core_catalog/bindings/text.lm2#L5403)

  **Call shape [`pcre2_set_substitute_case_callout_32`](../../docs/core_catalog/bindings/text.lm2#L5403):**

  ```lm2
  text\regex\pcre2\pcre2_set_substitute_case_callout_32(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [pcre2_context.c:466 (pcre2_set_substitute_case_callout)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-466)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:5393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5393) · [pcre2_context.c:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-466)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_80d25dc5aaa66d68).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_substitute_case_callout_8`](../../docs/core_catalog/bindings/text.lm2#L5519)

  **Call shape [`pcre2_set_substitute_case_callout_8`](../../docs/core_catalog/bindings/text.lm2#L5519):**

  ```lm2
  text\regex\pcre2\pcre2_set_substitute_case_callout_8(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [pcre2_context.c:466 (pcre2_set_substitute_case_callout)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-466)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:5509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5509) · [pcre2_context.c:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-466)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_8b6df1864a6ecf9f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substitute_16`](../../docs/core_catalog/bindings/text.lm2#L4416)

  **Call shape [`pcre2_substitute_16`](../../docs/core_catalog/bindings/text.lm2#L4416):**

  ```lm2
  text\regex\pcre2\pcre2_substitute_16(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7 input_arg8 input_arg9 input_arg10 input_arg11)
  ```

  **C implementation:** [pcre2_substitute.c:743 (pcre2_substitute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substitute.c&lang=en#line-743)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:4390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4390) · [pcre2_substitute.c:743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substitute.c&lang=en#line-743)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_f92d64703d59b1df).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substitute_32`](../../docs/core_catalog/bindings/text.lm2#L4608)

  **Call shape [`pcre2_substitute_32`](../../docs/core_catalog/bindings/text.lm2#L4608):**

  ```lm2
  text\regex\pcre2\pcre2_substitute_32(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7 input_arg8 input_arg9 input_arg10 input_arg11)
  ```

  **C implementation:** [pcre2_substitute.c:743 (pcre2_substitute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substitute.c&lang=en#line-743)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:4582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4582) · [pcre2_substitute.c:743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substitute.c&lang=en#line-743)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_f48d9a1799dfcbba).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substitute_8`](../../docs/core_catalog/bindings/text.lm2#L4734)

  **Call shape [`pcre2_substitute_8`](../../docs/core_catalog/bindings/text.lm2#L4734):**

  ```lm2
  text\regex\pcre2\pcre2_substitute_8(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7 input_arg8 input_arg9 input_arg10 input_arg11)
  ```

  **C implementation:** [pcre2_substitute.c:743 (pcre2_substitute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substitute.c&lang=en#line-743)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:4708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4708) · [pcre2_substitute.c:743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substitute.c&lang=en#line-743)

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

- [`text\regex\pcre2_code_copy_16`](../../docs/core_catalog/bindings/text.lm2#L6705)

  **Call shape [`pcre2_code_copy_16`](../../docs/core_catalog/bindings/text.lm2#L6705):**

  ```lm2
  text\regex\pcre2\pcre2_code_copy_16(input_arg1)
  ```

  **C implementation:** [pcre2_compile.c:1132 (pcre2_code_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=en#line-1132)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:6700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6700) · [pcre2_compile.c:1132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=en#line-1132)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_d5e51d8f79f48ad7).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_code_copy_32`](../../docs/core_catalog/bindings/text.lm2#L6720)

  **Call shape [`pcre2_code_copy_32`](../../docs/core_catalog/bindings/text.lm2#L6720):**

  ```lm2
  text\regex\pcre2\pcre2_code_copy_32(input_arg1)
  ```

  **C implementation:** [pcre2_compile.c:1132 (pcre2_code_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=en#line-1132)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:6715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6715) · [pcre2_compile.c:1132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=en#line-1132)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_b19e64325a37c4d5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_code_copy_8`](../../docs/core_catalog/bindings/text.lm2#L6735)

  **Call shape [`pcre2_code_copy_8`](../../docs/core_catalog/bindings/text.lm2#L6735):**

  ```lm2
  text\regex\pcre2\pcre2_code_copy_8(input_arg1)
  ```

  **C implementation:** [pcre2_compile.c:1132 (pcre2_code_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=en#line-1132)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:6730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6730) · [pcre2_compile.c:1132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=en#line-1132)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_ab5e736f4b9173a3).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_code_copy_with_tables_16`](../../docs/core_catalog/bindings/text.lm2#L6710)

  **Call shape [`pcre2_code_copy_with_tables_16`](../../docs/core_catalog/bindings/text.lm2#L6710):**

  ```lm2
  text\regex\pcre2\pcre2_code_copy_with_tables_16(input_arg1)
  ```

  **C implementation:** [pcre2_compile.c:1166 (pcre2_code_copy_with_tables)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=en#line-1166)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:6700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6700) · [pcre2_compile.c:1166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=en#line-1166)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_60d83b46a3ef0d47).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_code_copy_with_tables_32`](../../docs/core_catalog/bindings/text.lm2#L6725)

  **Call shape [`pcre2_code_copy_with_tables_32`](../../docs/core_catalog/bindings/text.lm2#L6725):**

  ```lm2
  text\regex\pcre2\pcre2_code_copy_with_tables_32(input_arg1)
  ```

  **C implementation:** [pcre2_compile.c:1166 (pcre2_code_copy_with_tables)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=en#line-1166)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:6715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6715) · [pcre2_compile.c:1166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=en#line-1166)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_49be99c31e3dd2fb).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_code_copy_with_tables_8`](../../docs/core_catalog/bindings/text.lm2#L6740)

  **Call shape [`pcre2_code_copy_with_tables_8`](../../docs/core_catalog/bindings/text.lm2#L6740):**

  ```lm2
  text\regex\pcre2\pcre2_code_copy_with_tables_8(input_arg1)
  ```

  **C implementation:** [pcre2_compile.c:1166 (pcre2_code_copy_with_tables)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=en#line-1166)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:6730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6730) · [pcre2_compile.c:1166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=en#line-1166)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_24c9b02afbcaaca9).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_code_free_16`](../../docs/core_catalog/bindings/text.lm2#L6749)

  **Call shape [`pcre2_code_free_16`](../../docs/core_catalog/bindings/text.lm2#L6749):**

  ```lm2
  text\regex\pcre2\pcre2_code_free_16(input_arg1)
  ```

  **C implementation:** [pcre2_compile.c:1201 (pcre2_code_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=en#line-1201)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:6745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6745) · [pcre2_compile.c:1201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=en#line-1201)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_46e8a35be165211a).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_code_free_32`](../../docs/core_catalog/bindings/text.lm2#L6758)

  **Call shape [`pcre2_code_free_32`](../../docs/core_catalog/bindings/text.lm2#L6758):**

  ```lm2
  text\regex\pcre2\pcre2_code_free_32(input_arg1)
  ```

  **C implementation:** [pcre2_compile.c:1201 (pcre2_code_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=en#line-1201)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6754) · [pcre2_compile.c:1201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=en#line-1201)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_40b5e2ab1649f6df).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_code_free_8`](../../docs/core_catalog/bindings/text.lm2#L6767)

  **Call shape [`pcre2_code_free_8`](../../docs/core_catalog/bindings/text.lm2#L6767):**

  ```lm2
  text\regex\pcre2\pcre2_code_free_8(input_arg1)
  ```

  **C implementation:** [pcre2_compile.c:1201 (pcre2_code_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=en#line-1201)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:6763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6763) · [pcre2_compile.c:1201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=en#line-1201)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_3964b79b85194e22).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_serialize_decode_16`](../../docs/core_catalog/bindings/text.lm2#L5991)

  **Call shape [`pcre2_serialize_decode_16`](../../docs/core_catalog/bindings/text.lm2#L5991):**

  ```lm2
  text\regex\pcre2\pcre2_serialize_decode_16(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [pcre2_serialize.c:161 (pcre2_serialize_decode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=en#line-161)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:5980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5980) · [pcre2_serialize.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=en#line-161)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_291c7f85e888e7d4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_serialize_decode_32`](../../docs/core_catalog/bindings/text.lm2#L6007)

  **Call shape [`pcre2_serialize_decode_32`](../../docs/core_catalog/bindings/text.lm2#L6007):**

  ```lm2
  text\regex\pcre2\pcre2_serialize_decode_32(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [pcre2_serialize.c:161 (pcre2_serialize_decode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=en#line-161)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:5996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5996) · [pcre2_serialize.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=en#line-161)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_07a8ced2dcb54985).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_serialize_decode_8`](../../docs/core_catalog/bindings/text.lm2#L6023)

  **Call shape [`pcre2_serialize_decode_8`](../../docs/core_catalog/bindings/text.lm2#L6023):**

  ```lm2
  text\regex\pcre2\pcre2_serialize_decode_8(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [pcre2_serialize.c:161 (pcre2_serialize_decode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=en#line-161)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:6012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6012) · [pcre2_serialize.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=en#line-161)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_a294758c446da8b6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_serialize_encode_16`](../../docs/core_catalog/bindings/text.lm2#L5939)

  **Call shape [`pcre2_serialize_encode_16`](../../docs/core_catalog/bindings/text.lm2#L5939):**

  ```lm2
  text\regex\pcre2\pcre2_serialize_encode_16(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  **C implementation:** [pcre2_serialize.c:70 (pcre2_serialize_encode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=en#line-70)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:5926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5926) · [pcre2_serialize.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=en#line-70)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_b523b38bdc60c7ce).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_serialize_encode_32`](../../docs/core_catalog/bindings/text.lm2#L5957)

  **Call shape [`pcre2_serialize_encode_32`](../../docs/core_catalog/bindings/text.lm2#L5957):**

  ```lm2
  text\regex\pcre2\pcre2_serialize_encode_32(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  **C implementation:** [pcre2_serialize.c:70 (pcre2_serialize_encode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=en#line-70)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:5944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5944) · [pcre2_serialize.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=en#line-70)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_9db43266f8f56392).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_serialize_encode_8`](../../docs/core_catalog/bindings/text.lm2#L5975)

  **Call shape [`pcre2_serialize_encode_8`](../../docs/core_catalog/bindings/text.lm2#L5975):**

  ```lm2
  text\regex\pcre2\pcre2_serialize_encode_8(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  **C implementation:** [pcre2_serialize.c:70 (pcre2_serialize_encode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=en#line-70)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:5962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5962) · [pcre2_serialize.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=en#line-70)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_fa7af196a68e328e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_serialize_free_16`](../../docs/core_catalog/bindings/text.lm2#L7352)

  **Call shape [`pcre2_serialize_free_16`](../../docs/core_catalog/bindings/text.lm2#L7352):**

  ```lm2
  text\regex\pcre2\pcre2_serialize_free_16(input_arg1)
  ```

  **C implementation:** [pcre2_serialize.c:286 (pcre2_serialize_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=en#line-286)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:7348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-7348) · [pcre2_serialize.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=en#line-286)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_54f0993615cc77d7).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_serialize_free_32`](../../docs/core_catalog/bindings/text.lm2#L7357)

  **Call shape [`pcre2_serialize_free_32`](../../docs/core_catalog/bindings/text.lm2#L7357):**

  ```lm2
  text\regex\pcre2\pcre2_serialize_free_32(input_arg1)
  ```

  **C implementation:** [pcre2_serialize.c:286 (pcre2_serialize_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=en#line-286)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:7348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-7348) · [pcre2_serialize.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=en#line-286)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_cd6722dc66e2c4c6).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_serialize_free_8`](../../docs/core_catalog/bindings/text.lm2#L7362)

  **Call shape [`pcre2_serialize_free_8`](../../docs/core_catalog/bindings/text.lm2#L7362):**

  ```lm2
  text\regex\pcre2\pcre2_serialize_free_8(input_arg1)
  ```

  **C implementation:** [pcre2_serialize.c:286 (pcre2_serialize_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=en#line-286)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:7348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-7348) · [pcre2_serialize.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=en#line-286)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_bd08d594f3e2c9dc).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_serialize_get_number_of_codes_16`](../../docs/core_catalog/bindings/text.lm2#L4083)

  **Call shape [`pcre2_serialize_get_number_of_codes_16`](../../docs/core_catalog/bindings/text.lm2#L4083):**

  ```lm2
  text\regex\pcre2\pcre2_serialize_get_number_of_codes_16(input_arg1)
  ```

  **C implementation:** [pcre2_serialize.c:268 (pcre2_serialize_get_number_of_codes)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=en#line-268)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:4078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4078) · [pcre2_serialize.c:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=en#line-268)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_4abaa1f556bf9e84).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_serialize_get_number_of_codes_32`](../../docs/core_catalog/bindings/text.lm2#L4088)

  **Call shape [`pcre2_serialize_get_number_of_codes_32`](../../docs/core_catalog/bindings/text.lm2#L4088):**

  ```lm2
  text\regex\pcre2\pcre2_serialize_get_number_of_codes_32(input_arg1)
  ```

  **C implementation:** [pcre2_serialize.c:268 (pcre2_serialize_get_number_of_codes)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=en#line-268)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:4078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4078) · [pcre2_serialize.c:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=en#line-268)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_55124a7b663ef95b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_serialize_get_number_of_codes_8`](../../docs/core_catalog/bindings/text.lm2#L4093)

  **Call shape [`pcre2_serialize_get_number_of_codes_8`](../../docs/core_catalog/bindings/text.lm2#L4093):**

  ```lm2
  text\regex\pcre2\pcre2_serialize_get_number_of_codes_8(input_arg1)
  ```

  <a id="worked-capi_5be393a8d5a237f2"></a>
  **LMX example · `pcre2_serialize_get_number_of_codes_8`**

  Compare the result of `pcre2_serialize_get_number_of_codes_8` with a threshold of 16, including the boundary.

  ```lm2
  int32_t: measured := text\regex\pcre2\pcre2_serialize_get_number_of_codes_8(inputUint8TPtr1)
  int: atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation:** [pcre2_serialize.c:268 (pcre2_serialize_get_number_of_codes)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=en#line-268)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:4078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4078) · [pcre2_serialize.c:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=en#line-268)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_5be393a8d5a237f2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

### General contexts and limits

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2`, `arg3`, `arg4` | For set_*, arg1 is the relevant compile/match/general context; following positions supply a setting or callback/state. General_context_create takes malloc, free and memory_data (arg1–3). |

- [`text\regex\pcre2_convert_context_copy_16`](../../docs/core_catalog/bindings/text.lm2#L6832)

  **Call shape [`pcre2_convert_context_copy_16`](../../docs/core_catalog/bindings/text.lm2#L6832):**

  ```lm2
  text\regex\pcre2\pcre2_convert_context_copy_16(input_arg1)
  ```

  **C implementation:** [pcre2_context.c:267 (pcre2_convert_context_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-267)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:6826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6826) · [pcre2_context.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-267)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_c8f4a4b0ecb9af2e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_convert_context_copy_32`](../../docs/core_catalog/bindings/text.lm2#L6852)

  **Call shape [`pcre2_convert_context_copy_32`](../../docs/core_catalog/bindings/text.lm2#L6852):**

  ```lm2
  text\regex\pcre2\pcre2_convert_context_copy_32(input_arg1)
  ```

  **C implementation:** [pcre2_context.c:267 (pcre2_convert_context_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-267)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:6846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6846) · [pcre2_context.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-267)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_f301af3c0591d962).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_convert_context_copy_8`](../../docs/core_catalog/bindings/text.lm2#L6872)

  **Call shape [`pcre2_convert_context_copy_8`](../../docs/core_catalog/bindings/text.lm2#L6872):**

  ```lm2
  text\regex\pcre2\pcre2_convert_context_copy_8(input_arg1)
  ```

  **C implementation:** [pcre2_context.c:267 (pcre2_convert_context_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-267)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:6866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6866) · [pcre2_context.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-267)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_c21a470c62548377).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_convert_context_create_16`](../../docs/core_catalog/bindings/text.lm2#L6918)

  **Call shape [`pcre2_convert_context_create_16`](../../docs/core_catalog/bindings/text.lm2#L6918):**

  ```lm2
  text\regex\pcre2\pcre2_convert_context_create_16(input_arg1)
  ```

  **C implementation:** [pcre2_context.c:214 (pcre2_convert_context_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-214)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:6913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6913) · [pcre2_context.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-214)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_4ccce1012d31fcfc).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_convert_context_create_32`](../../docs/core_catalog/bindings/text.lm2#L6977)

  **Call shape [`pcre2_convert_context_create_32`](../../docs/core_catalog/bindings/text.lm2#L6977):**

  ```lm2
  text\regex\pcre2\pcre2_convert_context_create_32(input_arg1)
  ```

  **C implementation:** [pcre2_context.c:214 (pcre2_convert_context_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-214)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:6972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6972) · [pcre2_context.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-214)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_453d425367a13a1a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_convert_context_create_8`](../../docs/core_catalog/bindings/text.lm2#L7036)

  **Call shape [`pcre2_convert_context_create_8`](../../docs/core_catalog/bindings/text.lm2#L7036):**

  ```lm2
  text\regex\pcre2\pcre2_convert_context_create_8(input_arg1)
  ```

  **C implementation:** [pcre2_context.c:214 (pcre2_convert_context_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-214)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:7031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-7031) · [pcre2_context.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-214)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_9a828a3da29ca1d5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_convert_context_free_16`](../../docs/core_catalog/bindings/text.lm2#L6841)

  **Call shape [`pcre2_convert_context_free_16`](../../docs/core_catalog/bindings/text.lm2#L6841):**

  ```lm2
  text\regex\pcre2\pcre2_convert_context_free_16(input_arg1)
  ```

  **C implementation:** [pcre2_context.c:307 (pcre2_convert_context_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-307)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:6836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6836) · [pcre2_context.c:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-307)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_3c5000505480370b).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_convert_context_free_32`](../../docs/core_catalog/bindings/text.lm2#L6861)

  **Call shape [`pcre2_convert_context_free_32`](../../docs/core_catalog/bindings/text.lm2#L6861):**

  ```lm2
  text\regex\pcre2\pcre2_convert_context_free_32(input_arg1)
  ```

  **C implementation:** [pcre2_context.c:307 (pcre2_convert_context_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-307)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:6856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6856) · [pcre2_context.c:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-307)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_c94538699dc702c3).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_convert_context_free_8`](../../docs/core_catalog/bindings/text.lm2#L6881)

  **Call shape [`pcre2_convert_context_free_8`](../../docs/core_catalog/bindings/text.lm2#L6881):**

  ```lm2
  text\regex\pcre2\pcre2_convert_context_free_8(input_arg1)
  ```

  **C implementation:** [pcre2_context.c:307 (pcre2_convert_context_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-307)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:6876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6876) · [pcre2_context.c:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-307)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_112c45e7cb14e47d).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_general_context_copy_16`](../../docs/core_catalog/bindings/text.lm2#L6891)

  **Call shape [`pcre2_general_context_copy_16`](../../docs/core_catalog/bindings/text.lm2#L6891):**

  ```lm2
  text\regex\pcre2\pcre2_general_context_copy_16(input_arg1)
  ```

  **C implementation:** [pcre2_context.c:231 (pcre2_general_context_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-231)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:6886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6886) · [pcre2_context.c:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-231)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_a60d7dfb60bb9ee4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_general_context_copy_32`](../../docs/core_catalog/bindings/text.lm2#L6950)

  **Call shape [`pcre2_general_context_copy_32`](../../docs/core_catalog/bindings/text.lm2#L6950):**

  ```lm2
  text\regex\pcre2\pcre2_general_context_copy_32(input_arg1)
  ```

  **C implementation:** [pcre2_context.c:231 (pcre2_general_context_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-231)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:6945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6945) · [pcre2_context.c:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-231)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_cf13c67d8d8923b3).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_general_context_copy_8`](../../docs/core_catalog/bindings/text.lm2#L7009)

  **Call shape [`pcre2_general_context_copy_8`](../../docs/core_catalog/bindings/text.lm2#L7009):**

  ```lm2
  text\regex\pcre2\pcre2_general_context_copy_8(input_arg1)
  ```

  **C implementation:** [pcre2_context.c:231 (pcre2_general_context_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-231)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:7004](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-7004) · [pcre2_context.c:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-231)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_7341db1fe9601a44).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_general_context_create_16`](../../docs/core_catalog/bindings/text.lm2#L4303)

  **Call shape [`pcre2_general_context_create_16`](../../docs/core_catalog/bindings/text.lm2#L4303):**

  ```lm2
  text\regex\pcre2\pcre2_general_context_create_16(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [pcre2_context.c:111 (pcre2_general_context_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-111)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:4294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4294) · [pcre2_context.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-111)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_48301d6027a1abf6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_general_context_create_32`](../../docs/core_catalog/bindings/text.lm2#L4317)

  **Call shape [`pcre2_general_context_create_32`](../../docs/core_catalog/bindings/text.lm2#L4317):**

  ```lm2
  text\regex\pcre2\pcre2_general_context_create_32(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [pcre2_context.c:111 (pcre2_general_context_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-111)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:4308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4308) · [pcre2_context.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-111)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_a466018561340e4a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_general_context_create_8`](../../docs/core_catalog/bindings/text.lm2#L4331)

  **Call shape [`pcre2_general_context_create_8`](../../docs/core_catalog/bindings/text.lm2#L4331):**

  ```lm2
  text\regex\pcre2\pcre2_general_context_create_8(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [pcre2_context.c:111 (pcre2_general_context_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-111)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:4322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4322) · [pcre2_context.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-111)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_226c8e13d8ae6367).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_general_context_free_16`](../../docs/core_catalog/bindings/text.lm2#L6935)

  **Call shape [`pcre2_general_context_free_16`](../../docs/core_catalog/bindings/text.lm2#L6935):**

  ```lm2
  text\regex\pcre2\pcre2_general_context_free_16(input_arg1)
  ```

  **C implementation:** [pcre2_context.c:283 (pcre2_general_context_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-283)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:6931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6931) · [pcre2_context.c:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-283)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_da5ab2033dccfc94).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_general_context_free_32`](../../docs/core_catalog/bindings/text.lm2#L6994)

  **Call shape [`pcre2_general_context_free_32`](../../docs/core_catalog/bindings/text.lm2#L6994):**

  ```lm2
  text\regex\pcre2\pcre2_general_context_free_32(input_arg1)
  ```

  **C implementation:** [pcre2_context.c:283 (pcre2_general_context_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-283)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:6990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6990) · [pcre2_context.c:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-283)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_9d0e75e6688a9ecf).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_general_context_free_8`](../../docs/core_catalog/bindings/text.lm2#L7053)

  **Call shape [`pcre2_general_context_free_8`](../../docs/core_catalog/bindings/text.lm2#L7053):**

  ```lm2
  text\regex\pcre2\pcre2_general_context_free_8(input_arg1)
  ```

  **C implementation:** [pcre2_context.c:283 (pcre2_general_context_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-283)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:7049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-7049) · [pcre2_context.c:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-283)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_e0b30ebb3a44a305).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_maketables_16`](../../docs/core_catalog/bindings/text.lm2#L6900)

  **Call shape [`pcre2_maketables_16`](../../docs/core_catalog/bindings/text.lm2#L6900):**

  ```lm2
  text\regex\pcre2\pcre2_maketables_16(input_arg1)
  ```

  **C implementation:** [pcre2_maketables.c:81 (pcre2_maketables)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_maketables.c&lang=en#line-81)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:6895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6895) · [pcre2_maketables.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_maketables.c&lang=en#line-81)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_51ddab3aa80e5f63).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_maketables_32`](../../docs/core_catalog/bindings/text.lm2#L6959)

  **Call shape [`pcre2_maketables_32`](../../docs/core_catalog/bindings/text.lm2#L6959):**

  ```lm2
  text\regex\pcre2\pcre2_maketables_32(input_arg1)
  ```

  **C implementation:** [pcre2_maketables.c:81 (pcre2_maketables)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_maketables.c&lang=en#line-81)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:6954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6954) · [pcre2_maketables.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_maketables.c&lang=en#line-81)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_a68a1a344d86b028).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_maketables_8`](../../docs/core_catalog/bindings/text.lm2#L7018)

  **Call shape [`pcre2_maketables_8`](../../docs/core_catalog/bindings/text.lm2#L7018):**

  ```lm2
  text\regex\pcre2\pcre2_maketables_8(input_arg1)
  ```

  **C implementation:** [pcre2_maketables.c:81 (pcre2_maketables)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_maketables.c&lang=en#line-81)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:7013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-7013) · [pcre2_maketables.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_maketables.c&lang=en#line-81)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_dddf8a3369dd0416).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_maketables_free_16`](../../docs/core_catalog/bindings/text.lm2#L5191)

  **Call shape [`pcre2_maketables_free_16`](../../docs/core_catalog/bindings/text.lm2#L5191):**

  ```lm2
  text\regex\pcre2\pcre2_maketables_free_16(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_maketables.c:168 (pcre2_maketables_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_maketables.c&lang=en#line-168)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:5185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5185) · [pcre2_maketables.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_maketables.c&lang=en#line-168)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_db8f7cc299f686dd).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_maketables_free_32`](../../docs/core_catalog/bindings/text.lm2#L5202)

  **Call shape [`pcre2_maketables_free_32`](../../docs/core_catalog/bindings/text.lm2#L5202):**

  ```lm2
  text\regex\pcre2\pcre2_maketables_free_32(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_maketables.c:168 (pcre2_maketables_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_maketables.c&lang=en#line-168)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:5196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5196) · [pcre2_maketables.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_maketables.c&lang=en#line-168)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_1e2b5d517fa6141c).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_maketables_free_8`](../../docs/core_catalog/bindings/text.lm2#L5213)

  **Call shape [`pcre2_maketables_free_8`](../../docs/core_catalog/bindings/text.lm2#L5213):**

  ```lm2
  text\regex\pcre2\pcre2_maketables_free_8(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_maketables.c:168 (pcre2_maketables_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_maketables.c&lang=en#line-168)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:5207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5207) · [pcre2_maketables.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_maketables.c&lang=en#line-168)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_12460a7ecd699145).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_bsr_16`](../../docs/core_catalog/bindings/text.lm2#L4918)

  **Call shape [`pcre2_set_bsr_16`](../../docs/core_catalog/bindings/text.lm2#L4918):**

  ```lm2
  text\regex\pcre2\pcre2_set_bsr_16(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_context.c:334 (pcre2_set_bsr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-334)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:4911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4911) · [pcre2_context.c:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-334)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_2c1f087327bb17f4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_bsr_32`](../../docs/core_catalog/bindings/text.lm2#L5004)

  **Call shape [`pcre2_set_bsr_32`](../../docs/core_catalog/bindings/text.lm2#L5004):**

  ```lm2
  text\regex\pcre2\pcre2_set_bsr_32(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_context.c:334 (pcre2_set_bsr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-334)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:4997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4997) · [pcre2_context.c:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-334)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_1b376dcf3d3c24f7).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_bsr_8`](../../docs/core_catalog/bindings/text.lm2#L5090)

  **Call shape [`pcre2_set_bsr_8`](../../docs/core_catalog/bindings/text.lm2#L5090):**

  ```lm2
  text\regex\pcre2\pcre2_set_bsr_8(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_context.c:334 (pcre2_set_bsr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-334)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:5083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5083) · [pcre2_context.c:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-334)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_51177eb04fdc1adc).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_callout_16`](../../docs/core_catalog/bindings/text.lm2#L5241)

  **Call shape [`pcre2_set_callout_16`](../../docs/core_catalog/bindings/text.lm2#L5241):**

  ```lm2
  text\regex\pcre2\pcre2_set_callout_16(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [pcre2_context.c:447 (pcre2_set_callout)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-447)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:5231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5231) · [pcre2_context.c:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-447)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_02ba9a766bdc55ed).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_callout_32`](../../docs/core_catalog/bindings/text.lm2#L5357)

  **Call shape [`pcre2_set_callout_32`](../../docs/core_catalog/bindings/text.lm2#L5357):**

  ```lm2
  text\regex\pcre2\pcre2_set_callout_32(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [pcre2_context.c:447 (pcre2_set_callout)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-447)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:5347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5347) · [pcre2_context.c:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-447)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_10f623aee4743407).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_callout_8`](../../docs/core_catalog/bindings/text.lm2#L5473)

  **Call shape [`pcre2_set_callout_8`](../../docs/core_catalog/bindings/text.lm2#L5473):**

  ```lm2
  text\regex\pcre2\pcre2_set_callout_8(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [pcre2_context.c:447 (pcre2_set_callout)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-447)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:5463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5463) · [pcre2_context.c:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-447)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_5db9064efa15c4e3).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_character_tables_16`](../../docs/core_catalog/bindings/text.lm2#L4874)

  **Call shape [`pcre2_set_character_tables_16`](../../docs/core_catalog/bindings/text.lm2#L4874):**

  ```lm2
  text\regex\pcre2\pcre2_set_character_tables_16(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_context.c:326 (pcre2_set_character_tables)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-326)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:4867](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4867) · [pcre2_context.c:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-326)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_2ce744dd1339bb18).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_character_tables_32`](../../docs/core_catalog/bindings/text.lm2#L4960)

  **Call shape [`pcre2_set_character_tables_32`](../../docs/core_catalog/bindings/text.lm2#L4960):**

  ```lm2
  text\regex\pcre2\pcre2_set_character_tables_32(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_context.c:326 (pcre2_set_character_tables)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-326)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:4953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4953) · [pcre2_context.c:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-326)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_504a111d5c19073b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_character_tables_8`](../../docs/core_catalog/bindings/text.lm2#L5046)

  **Call shape [`pcre2_set_character_tables_8`](../../docs/core_catalog/bindings/text.lm2#L5046):**

  ```lm2
  text\regex\pcre2\pcre2_set_character_tables_8(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_context.c:326 (pcre2_set_character_tables)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-326)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:5039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5039) · [pcre2_context.c:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-326)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_b410c9463e5d7bb5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_depth_limit_16`](../../docs/core_catalog/bindings/text.lm2#L5311)

  **Call shape [`pcre2_set_depth_limit_16`](../../docs/core_catalog/bindings/text.lm2#L5311):**

  ```lm2
  text\regex\pcre2\pcre2_set_depth_limit_16(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_context.c:491 (pcre2_set_depth_limit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-491)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:5304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5304) · [pcre2_context.c:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-491)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_82f6e1d20a01ac7a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_depth_limit_32`](../../docs/core_catalog/bindings/text.lm2#L5427)

  **Call shape [`pcre2_set_depth_limit_32`](../../docs/core_catalog/bindings/text.lm2#L5427):**

  ```lm2
  text\regex\pcre2\pcre2_set_depth_limit_32(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_context.c:491 (pcre2_set_depth_limit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-491)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:5420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5420) · [pcre2_context.c:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-491)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_c81c8ea31f2d5c30).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_depth_limit_8`](../../docs/core_catalog/bindings/text.lm2#L5543)

  **Call shape [`pcre2_set_depth_limit_8`](../../docs/core_catalog/bindings/text.lm2#L5543):**

  ```lm2
  text\regex\pcre2\pcre2_set_depth_limit_8(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_context.c:491 (pcre2_set_depth_limit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-491)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:5536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5536) · [pcre2_context.c:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-491)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_a36432fba8576e64).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_glob_escape_16`](../../docs/core_catalog/bindings/text.lm2#L5133)

  **Call shape [`pcre2_set_glob_escape_16`](../../docs/core_catalog/bindings/text.lm2#L5133):**

  ```lm2
  text\regex\pcre2\pcre2_set_glob_escape_16(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_context.c:548 (pcre2_set_glob_escape)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-548)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:5125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5125) · [pcre2_context.c:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-548)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_e8bfcb648a150cda).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_glob_escape_32`](../../docs/core_catalog/bindings/text.lm2#L5153)

  **Call shape [`pcre2_set_glob_escape_32`](../../docs/core_catalog/bindings/text.lm2#L5153):**

  ```lm2
  text\regex\pcre2\pcre2_set_glob_escape_32(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_context.c:548 (pcre2_set_glob_escape)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-548)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:5145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5145) · [pcre2_context.c:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-548)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_72d26c6c40b6ee52).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_glob_escape_8`](../../docs/core_catalog/bindings/text.lm2#L5173)

  **Call shape [`pcre2_set_glob_escape_8`](../../docs/core_catalog/bindings/text.lm2#L5173):**

  ```lm2
  text\regex\pcre2\pcre2_set_glob_escape_8(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_context.c:548 (pcre2_set_glob_escape)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-548)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:5165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5165) · [pcre2_context.c:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-548)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_4e9c579ee234a994).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_glob_separator_16`](../../docs/core_catalog/bindings/text.lm2#L5140)

  **Call shape [`pcre2_set_glob_separator_16`](../../docs/core_catalog/bindings/text.lm2#L5140):**

  ```lm2
  text\regex\pcre2\pcre2_set_glob_separator_16(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_context.c:529 (pcre2_set_glob_separator)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-529)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:5125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5125) · [pcre2_context.c:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-529)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_33a6f348bdcac3c0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_glob_separator_32`](../../docs/core_catalog/bindings/text.lm2#L5160)

  **Call shape [`pcre2_set_glob_separator_32`](../../docs/core_catalog/bindings/text.lm2#L5160):**

  ```lm2
  text\regex\pcre2\pcre2_set_glob_separator_32(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_context.c:529 (pcre2_set_glob_separator)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-529)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:5145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5145) · [pcre2_context.c:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-529)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_6be380eb3494045b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_glob_separator_8`](../../docs/core_catalog/bindings/text.lm2#L5180)

  **Call shape [`pcre2_set_glob_separator_8`](../../docs/core_catalog/bindings/text.lm2#L5180):**

  ```lm2
  text\regex\pcre2\pcre2_set_glob_separator_8(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_context.c:529 (pcre2_set_glob_separator)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-529)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:5165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5165) · [pcre2_context.c:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-529)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_1ffeba5c212f82b8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_heap_limit_16`](../../docs/core_catalog/bindings/text.lm2#L5317)

  **Call shape [`pcre2_set_heap_limit_16`](../../docs/core_catalog/bindings/text.lm2#L5317):**

  ```lm2
  text\regex\pcre2\pcre2_set_heap_limit_16(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_context.c:477 (pcre2_set_heap_limit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-477)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:5304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5304) · [pcre2_context.c:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-477)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_45c276d37e79eeb7).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_heap_limit_32`](../../docs/core_catalog/bindings/text.lm2#L5433)

  **Call shape [`pcre2_set_heap_limit_32`](../../docs/core_catalog/bindings/text.lm2#L5433):**

  ```lm2
  text\regex\pcre2\pcre2_set_heap_limit_32(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_context.c:477 (pcre2_set_heap_limit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-477)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:5420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5420) · [pcre2_context.c:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-477)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_1ced021471262bf0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_heap_limit_8`](../../docs/core_catalog/bindings/text.lm2#L5549)

  **Call shape [`pcre2_set_heap_limit_8`](../../docs/core_catalog/bindings/text.lm2#L5549):**

  ```lm2
  text\regex\pcre2\pcre2_set_heap_limit_8(input_arg1 input_arg2)
  ```

  <a id="worked-capi_569b3ecf5fe62978"></a>
  **LMX example · `pcre2_set_heap_limit_8`**

  Compare the result of `pcre2_set_heap_limit_8` with a reference value `expected` of the same type.

  ```lm2
  int: observed := text\regex\pcre2\pcre2_set_heap_limit_8(inputPcre2MatchContext81 inputUint32T2)
  int: matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [pcre2_context.c:477 (pcre2_set_heap_limit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-477)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:5536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5536) · [pcre2_context.c:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-477)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_569b3ecf5fe62978).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_max_varlookbehind_16`](../../docs/core_catalog/bindings/text.lm2#L4930)

  **Call shape [`pcre2_set_max_varlookbehind_16`](../../docs/core_catalog/bindings/text.lm2#L4930):**

  ```lm2
  text\regex\pcre2\pcre2_set_max_varlookbehind_16(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_context.c:382 (pcre2_set_max_varlookbehind)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-382)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:4911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4911) · [pcre2_context.c:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-382)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_b8d24bdae54aa26a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_max_varlookbehind_32`](../../docs/core_catalog/bindings/text.lm2#L5016)

  **Call shape [`pcre2_set_max_varlookbehind_32`](../../docs/core_catalog/bindings/text.lm2#L5016):**

  ```lm2
  text\regex\pcre2\pcre2_set_max_varlookbehind_32(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_context.c:382 (pcre2_set_max_varlookbehind)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-382)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:4997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4997) · [pcre2_context.c:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-382)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_2d33ce8589818c03).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_max_varlookbehind_8`](../../docs/core_catalog/bindings/text.lm2#L5102)

  **Call shape [`pcre2_set_max_varlookbehind_8`](../../docs/core_catalog/bindings/text.lm2#L5102):**

  ```lm2
  text\regex\pcre2\pcre2_set_max_varlookbehind_8(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_context.c:382 (pcre2_set_max_varlookbehind)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-382)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:5083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5083) · [pcre2_context.c:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-382)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_a15eda41dfadbae7).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_offset_limit_16`](../../docs/core_catalog/bindings/text.lm2#L5299)

  **Call shape [`pcre2_set_offset_limit_16`](../../docs/core_catalog/bindings/text.lm2#L5299):**

  ```lm2
  text\regex\pcre2\pcre2_set_offset_limit_16(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_context.c:498 (pcre2_set_offset_limit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-498)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:5292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5292) · [pcre2_context.c:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-498)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_6dfa940c6957720b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_offset_limit_32`](../../docs/core_catalog/bindings/text.lm2#L5415)

  **Call shape [`pcre2_set_offset_limit_32`](../../docs/core_catalog/bindings/text.lm2#L5415):**

  ```lm2
  text\regex\pcre2\pcre2_set_offset_limit_32(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_context.c:498 (pcre2_set_offset_limit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-498)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:5408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5408) · [pcre2_context.c:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-498)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_6072c4c59da81e91).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_offset_limit_8`](../../docs/core_catalog/bindings/text.lm2#L5531)

  **Call shape [`pcre2_set_offset_limit_8`](../../docs/core_catalog/bindings/text.lm2#L5531):**

  ```lm2
  text\regex\pcre2\pcre2_set_offset_limit_8(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_context.c:498 (pcre2_set_offset_limit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-498)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:5524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5524) · [pcre2_context.c:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-498)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_5125e77efdfaabbe).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_optimize_16`](../../docs/core_catalog/bindings/text.lm2#L4942)

  **Call shape [`pcre2_set_optimize_16`](../../docs/core_catalog/bindings/text.lm2#L4942):**

  ```lm2
  text\regex\pcre2\pcre2_set_optimize_16(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_context.c:412 (pcre2_set_optimize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-412)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:4911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4911) · [pcre2_context.c:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-412)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_5c1425a8eee330c2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_optimize_32`](../../docs/core_catalog/bindings/text.lm2#L5028)

  **Call shape [`pcre2_set_optimize_32`](../../docs/core_catalog/bindings/text.lm2#L5028):**

  ```lm2
  text\regex\pcre2\pcre2_set_optimize_32(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_context.c:412 (pcre2_set_optimize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-412)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:4997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4997) · [pcre2_context.c:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-412)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_ee2e2b1a5350d0a9).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_optimize_8`](../../docs/core_catalog/bindings/text.lm2#L5114)

  **Call shape [`pcre2_set_optimize_8`](../../docs/core_catalog/bindings/text.lm2#L5114):**

  ```lm2
  text\regex\pcre2\pcre2_set_optimize_8(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_context.c:412 (pcre2_set_optimize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-412)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:5083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5083) · [pcre2_context.c:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-412)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_b9774b62f24ac7ec).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_parens_nest_limit_16`](../../docs/core_catalog/bindings/text.lm2#L4948)

  **Call shape [`pcre2_set_parens_nest_limit_16`](../../docs/core_catalog/bindings/text.lm2#L4948):**

  ```lm2
  text\regex\pcre2\pcre2_set_parens_nest_limit_16(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_context.c:389 (pcre2_set_parens_nest_limit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-389)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:4911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4911) · [pcre2_context.c:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-389)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_a3170051d96fe7dd).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_parens_nest_limit_32`](../../docs/core_catalog/bindings/text.lm2#L5034)

  **Call shape [`pcre2_set_parens_nest_limit_32`](../../docs/core_catalog/bindings/text.lm2#L5034):**

  ```lm2
  text\regex\pcre2\pcre2_set_parens_nest_limit_32(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_context.c:389 (pcre2_set_parens_nest_limit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-389)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:4997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4997) · [pcre2_context.c:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-389)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_4e5f79af61dc4905).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_parens_nest_limit_8`](../../docs/core_catalog/bindings/text.lm2#L5120)

  **Call shape [`pcre2_set_parens_nest_limit_8`](../../docs/core_catalog/bindings/text.lm2#L5120):**

  ```lm2
  text\regex\pcre2\pcre2_set_parens_nest_limit_8(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_context.c:389 (pcre2_set_parens_nest_limit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-389)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:5083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5083) · [pcre2_context.c:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-389)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_5cebbb5a17e0bdd2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_recursion_limit_16`](../../docs/core_catalog/bindings/text.lm2#L5329)

  **Call shape [`pcre2_set_recursion_limit_16`](../../docs/core_catalog/bindings/text.lm2#L5329):**

  ```lm2
  text\regex\pcre2\pcre2_set_recursion_limit_16(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_context.c:508 (pcre2_set_recursion_limit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-508)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:5304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5304) · [pcre2_context.c:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-508)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_abe4afda64af5b17).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_recursion_limit_32`](../../docs/core_catalog/bindings/text.lm2#L5445)

  **Call shape [`pcre2_set_recursion_limit_32`](../../docs/core_catalog/bindings/text.lm2#L5445):**

  ```lm2
  text\regex\pcre2\pcre2_set_recursion_limit_32(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_context.c:508 (pcre2_set_recursion_limit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-508)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:5420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5420) · [pcre2_context.c:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-508)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_1356946083cc0d04).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_recursion_limit_8`](../../docs/core_catalog/bindings/text.lm2#L5561)

  **Call shape [`pcre2_set_recursion_limit_8`](../../docs/core_catalog/bindings/text.lm2#L5561):**

  ```lm2
  text\regex\pcre2\pcre2_set_recursion_limit_8(input_arg1 input_arg2)
  ```

  **C implementation:** [pcre2_context.c:508 (pcre2_set_recursion_limit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-508)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:5536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5536) · [pcre2_context.c:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-508)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_da82d771a2606a25).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_recursion_memory_management_16`](../../docs/core_catalog/bindings/text.lm2#L5257)

  **Call shape [`pcre2_set_recursion_memory_management_16`](../../docs/core_catalog/bindings/text.lm2#L5257):**

  ```lm2
  text\regex\pcre2\pcre2_set_recursion_memory_management_16(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [pcre2_context.c:514 (pcre2_set_recursion_memory_management)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-514)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:5246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5246) · [pcre2_context.c:514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-514)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_168593367d986178).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_recursion_memory_management_32`](../../docs/core_catalog/bindings/text.lm2#L5373)

  **Call shape [`pcre2_set_recursion_memory_management_32`](../../docs/core_catalog/bindings/text.lm2#L5373):**

  ```lm2
  text\regex\pcre2\pcre2_set_recursion_memory_management_32(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [pcre2_context.c:514 (pcre2_set_recursion_memory_management)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-514)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:5362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5362) · [pcre2_context.c:514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-514)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_a0809e546af8625a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_recursion_memory_management_8`](../../docs/core_catalog/bindings/text.lm2#L5489)

  **Call shape [`pcre2_set_recursion_memory_management_8`](../../docs/core_catalog/bindings/text.lm2#L5489):**

  ```lm2
  text\regex\pcre2\pcre2_set_recursion_memory_management_8(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [pcre2_context.c:514 (pcre2_set_recursion_memory_management)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-514)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:5478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5478) · [pcre2_context.c:514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=en#line-514)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_554cb32a7f1ecb2d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

### JIT and stacks

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2`, `arg3` | Jit_stack_create takes initial/maximum capacity and a general context (arg1–3); jit_stack_assign takes a match context, stack-selection callback and its data. Jit_stack_free takes the stack as arg1. |

- [`text\regex\pcre2_jit_free_unused_memory_16`](../../docs/core_catalog/bindings/text.lm2#L6940)

  **Call shape [`pcre2_jit_free_unused_memory_16`](../../docs/core_catalog/bindings/text.lm2#L6940):**

  ```lm2
  text\regex\pcre2\pcre2_jit_free_unused_memory_16(input_arg1)
  ```

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:6931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6931) · [pcre2_jit_misc_inc.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_misc_inc.h&lang=en#line-107) · [LMX adapter: text.lm2:6931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6931)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_bcd903f217d76365).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_jit_free_unused_memory_32`](../../docs/core_catalog/bindings/text.lm2#L6999)

  **Call shape [`pcre2_jit_free_unused_memory_32`](../../docs/core_catalog/bindings/text.lm2#L6999):**

  ```lm2
  text\regex\pcre2\pcre2_jit_free_unused_memory_32(input_arg1)
  ```

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:6990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6990) · [pcre2_jit_misc_inc.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_misc_inc.h&lang=en#line-107) · [LMX adapter: text.lm2:6990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6990)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_6cbef90ba7e51dae).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_jit_free_unused_memory_8`](../../docs/core_catalog/bindings/text.lm2#L7058)

  **Call shape [`pcre2_jit_free_unused_memory_8`](../../docs/core_catalog/bindings/text.lm2#L7058):**

  ```lm2
  text\regex\pcre2\pcre2_jit_free_unused_memory_8(input_arg1)
  ```

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:7049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-7049) · [pcre2_jit_misc_inc.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_misc_inc.h&lang=en#line-107) · [LMX adapter: text.lm2:7049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-7049)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_791a72767aac6626).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_jit_stack_assign_16`](../../docs/core_catalog/bindings/text.lm2#L5226)

  **Call shape [`pcre2_jit_stack_assign_16`](../../docs/core_catalog/bindings/text.lm2#L5226):**

  ```lm2
  text\regex\pcre2\pcre2_jit_stack_assign_16(input_arg1 input_arg2 input_arg3)
  ```

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:5218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5218) · [pcre2_jit_misc_inc.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_misc_inc.h&lang=en#line-166) · [LMX adapter: text.lm2:5218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5218)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_88e5b928605ab3c2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_jit_stack_assign_32`](../../docs/core_catalog/bindings/text.lm2#L5342)

  **Call shape [`pcre2_jit_stack_assign_32`](../../docs/core_catalog/bindings/text.lm2#L5342):**

  ```lm2
  text\regex\pcre2\pcre2_jit_stack_assign_32(input_arg1 input_arg2 input_arg3)
  ```

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:5334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5334) · [pcre2_jit_misc_inc.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_misc_inc.h&lang=en#line-166) · [LMX adapter: text.lm2:5334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5334)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_e4a157ebf31d94d8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_jit_stack_assign_8`](../../docs/core_catalog/bindings/text.lm2#L5458)

  **Call shape [`pcre2_jit_stack_assign_8`](../../docs/core_catalog/bindings/text.lm2#L5458):**

  ```lm2
  text\regex\pcre2\pcre2_jit_stack_assign_8(input_arg1 input_arg2 input_arg3)
  ```

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:5450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5450) · [pcre2_jit_misc_inc.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_misc_inc.h&lang=en#line-166) · [LMX adapter: text.lm2:5450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5450)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_042ea732ffa45a44).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_jit_stack_create_16`](../../docs/core_catalog/bindings/text.lm2#L6055)

  **Call shape [`pcre2_jit_stack_create_16`](../../docs/core_catalog/bindings/text.lm2#L6055):**

  ```lm2
  text\regex\pcre2\pcre2_jit_stack_create_16(input_arg1 input_arg2 input_arg3)
  ```

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:6046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6046) · [pcre2_jit_misc_inc.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_misc_inc.h&lang=en#line-126) · [LMX adapter: text.lm2:6046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6046)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_3eed2abb33e53315).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_jit_stack_create_32`](../../docs/core_catalog/bindings/text.lm2#L6069)

  **Call shape [`pcre2_jit_stack_create_32`](../../docs/core_catalog/bindings/text.lm2#L6069):**

  ```lm2
  text\regex\pcre2\pcre2_jit_stack_create_32(input_arg1 input_arg2 input_arg3)
  ```

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:6060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6060) · [pcre2_jit_misc_inc.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_misc_inc.h&lang=en#line-126) · [LMX adapter: text.lm2:6060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6060)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_64745ce6073b2f0e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_jit_stack_create_8`](../../docs/core_catalog/bindings/text.lm2#L6083)

  **Call shape [`pcre2_jit_stack_create_8`](../../docs/core_catalog/bindings/text.lm2#L6083):**

  ```lm2
  text\regex\pcre2\pcre2_jit_stack_create_8(input_arg1 input_arg2 input_arg3)
  ```

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:6074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6074) · [pcre2_jit_misc_inc.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_misc_inc.h&lang=en#line-126) · [LMX adapter: text.lm2:6074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6074)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_29b095b03953d6d6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_jit_stack_free_16`](../../docs/core_catalog/bindings/text.lm2#L7067)

  **Call shape [`pcre2_jit_stack_free_16`](../../docs/core_catalog/bindings/text.lm2#L7067):**

  ```lm2
  text\regex\pcre2\pcre2_jit_stack_free_16(input_arg1)
  ```

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:7063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-7063) · [pcre2_jit_misc_inc.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_misc_inc.h&lang=en#line-188) · [LMX adapter: text.lm2:7063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-7063)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_e96f89a816fa88ec).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_jit_stack_free_32`](../../docs/core_catalog/bindings/text.lm2#L7076)

  **Call shape [`pcre2_jit_stack_free_32`](../../docs/core_catalog/bindings/text.lm2#L7076):**

  ```lm2
  text\regex\pcre2\pcre2_jit_stack_free_32(input_arg1)
  ```

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:7072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-7072) · [pcre2_jit_misc_inc.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_misc_inc.h&lang=en#line-188) · [LMX adapter: text.lm2:7072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-7072)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_add64d96e0c115d4).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_jit_stack_free_8`](../../docs/core_catalog/bindings/text.lm2#L7085)

  **Call shape [`pcre2_jit_stack_free_8`](../../docs/core_catalog/bindings/text.lm2#L7085):**

  ```lm2
  text\regex\pcre2\pcre2_jit_stack_free_8(input_arg1)
  ```

  <a id="worked-capi_870bfbc9073975bf"></a>
  **LMX example · `pcre2_jit_stack_free_8`**

  Finish using the resource once, even when control reaches this code repeatedly.

  ```lm2
  if: releasePending
      text\regex\pcre2\pcre2_jit_stack_free_8(inputPcre2JitStack81)
      releasePending := 0
  ```

  The owner sets `releasePending` after acquiring the resource. A second pass with the flag cleared skips `pcre2_jit_stack_free_8`.

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:7081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-7081) · [pcre2_jit_misc_inc.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_misc_inc.h&lang=en#line-188) · [LMX adapter: text.lm2:7081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-7081)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_870bfbc9073975bf).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

### Callouts, substrings and diagnostics

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2`, `arg3`, `arg4` | Substring_bynumber takes match data and group number, followed by result buffer/length. Callout_enumerate takes code, callback and data; get_error_message takes error code, buffer and capacity. |

- [`text\regex\pcre2_callout_enumerate_16`](../../docs/core_catalog/bindings/text.lm2#L4464)

  **Call shape [`pcre2_callout_enumerate_16`](../../docs/core_catalog/bindings/text.lm2#L4464):**

  ```lm2
  text\regex\pcre2\pcre2_callout_enumerate_16(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [pcre2_pattern_info.c:266 (pcre2_callout_enumerate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_pattern_info.c&lang=en#line-266)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:4454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4454) · [pcre2_pattern_info.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_pattern_info.c&lang=en#line-266)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_23c1eb7aa47a22f9).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_callout_enumerate_32`](../../docs/core_catalog/bindings/text.lm2#L4623)

  **Call shape [`pcre2_callout_enumerate_32`](../../docs/core_catalog/bindings/text.lm2#L4623):**

  ```lm2
  text\regex\pcre2\pcre2_callout_enumerate_32(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [pcre2_pattern_info.c:266 (pcre2_callout_enumerate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_pattern_info.c&lang=en#line-266)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:4613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4613) · [pcre2_pattern_info.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_pattern_info.c&lang=en#line-266)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_47ed3fdbd3bbfa02).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_callout_enumerate_8`](../../docs/core_catalog/bindings/text.lm2#L4782)

  **Call shape [`pcre2_callout_enumerate_8`](../../docs/core_catalog/bindings/text.lm2#L4782):**

  ```lm2
  text\regex\pcre2\pcre2_callout_enumerate_8(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [pcre2_pattern_info.c:266 (pcre2_callout_enumerate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_pattern_info.c&lang=en#line-266)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:4772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4772) · [pcre2_pattern_info.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_pattern_info.c&lang=en#line-266)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_6a832d44ea04d905).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_get_error_message_16`](../../docs/core_catalog/bindings/text.lm2#L4243)

  **Call shape [`pcre2_get_error_message_16`](../../docs/core_catalog/bindings/text.lm2#L4243):**

  ```lm2
  text\regex\pcre2\pcre2_get_error_message_16(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [pcre2_error.c:333 (pcre2_get_error_message)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_error.c&lang=en#line-333)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:4234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4234) · [pcre2_error.c:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_error.c&lang=en#line-333)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_dba1330896f79227).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_get_error_message_32`](../../docs/core_catalog/bindings/text.lm2#L4257)

  **Call shape [`pcre2_get_error_message_32`](../../docs/core_catalog/bindings/text.lm2#L4257):**

  ```lm2
  text\regex\pcre2\pcre2_get_error_message_32(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [pcre2_error.c:333 (pcre2_get_error_message)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_error.c&lang=en#line-333)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:4248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4248) · [pcre2_error.c:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_error.c&lang=en#line-333)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_acae1add0e6be54e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_get_error_message_8`](../../docs/core_catalog/bindings/text.lm2#L4271)

  **Call shape [`pcre2_get_error_message_8`](../../docs/core_catalog/bindings/text.lm2#L4271):**

  ```lm2
  text\regex\pcre2\pcre2_get_error_message_8(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [pcre2_error.c:333 (pcre2_get_error_message)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_error.c&lang=en#line-333)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:4262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4262) · [pcre2_error.c:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_error.c&lang=en#line-333)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_7dcd9c4c451e897f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_get_mark_16`](../../docs/core_catalog/bindings/text.lm2#L7149)

  **Call shape [`pcre2_get_mark_16`](../../docs/core_catalog/bindings/text.lm2#L7149):**

  ```lm2
  text\regex\pcre2\pcre2_get_mark_16(input_arg1)
  ```

  **C implementation:** [pcre2_match_data.c:118 (pcre2_get_mark)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-118)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:7144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-7144) · [pcre2_match_data.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-118)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_d72c2899c9cd7dd4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_get_mark_32`](../../docs/core_catalog/bindings/text.lm2#L7204)

  **Call shape [`pcre2_get_mark_32`](../../docs/core_catalog/bindings/text.lm2#L7204):**

  ```lm2
  text\regex\pcre2\pcre2_get_mark_32(input_arg1)
  ```

  **C implementation:** [pcre2_match_data.c:118 (pcre2_get_mark)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-118)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:7199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-7199) · [pcre2_match_data.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-118)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_ca853e51a115403c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_get_mark_8`](../../docs/core_catalog/bindings/text.lm2#L7259)

  **Call shape [`pcre2_get_mark_8`](../../docs/core_catalog/bindings/text.lm2#L7259):**

  ```lm2
  text\regex\pcre2\pcre2_get_mark_8(input_arg1)
  ```

  **C implementation:** [pcre2_match_data.c:118 (pcre2_get_mark)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-118)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:7254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-7254) · [pcre2_match_data.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-118)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_ba8fef296d69bc66).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_get_ovector_count_16`](../../docs/core_catalog/bindings/text.lm2#L7186)

  **Call shape [`pcre2_get_ovector_count_16`](../../docs/core_catalog/bindings/text.lm2#L7186):**

  ```lm2
  text\regex\pcre2\pcre2_get_ovector_count_16(input_arg1)
  ```

  <a id="worked-capi_1f2a32b07aed4bd4"></a>
  **LMX example · `pcre2_get_ovector_count_16`**

  Compare the result of `pcre2_get_ovector_count_16` with a threshold of 16, including the boundary.

  ```lm2
  uint32_t: measured := text\regex\pcre2\pcre2_get_ovector_count_16(inputPcre2MatchData161)
  int: atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation:** [pcre2_match_data.c:142 (pcre2_get_ovector_count)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-142)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:7181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-7181) · [pcre2_match_data.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-142)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_1f2a32b07aed4bd4).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_get_ovector_count_32`](../../docs/core_catalog/bindings/text.lm2#L7241)

  **Call shape [`pcre2_get_ovector_count_32`](../../docs/core_catalog/bindings/text.lm2#L7241):**

  ```lm2
  text\regex\pcre2\pcre2_get_ovector_count_32(input_arg1)
  ```

  **C implementation:** [pcre2_match_data.c:142 (pcre2_get_ovector_count)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-142)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:7236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-7236) · [pcre2_match_data.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-142)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_8c9b533b9c663673).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_get_ovector_count_8`](../../docs/core_catalog/bindings/text.lm2#L7296)

  **Call shape [`pcre2_get_ovector_count_8`](../../docs/core_catalog/bindings/text.lm2#L7296):**

  ```lm2
  text\regex\pcre2\pcre2_get_ovector_count_8(input_arg1)
  ```

  **C implementation:** [pcre2_match_data.c:142 (pcre2_get_ovector_count)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-142)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:7291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-7291) · [pcre2_match_data.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-142)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_0000e6895c02782f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_get_ovector_pointer_16`](../../docs/core_catalog/bindings/text.lm2#L7158)

  **Call shape [`pcre2_get_ovector_pointer_16`](../../docs/core_catalog/bindings/text.lm2#L7158):**

  ```lm2
  text\regex\pcre2\pcre2_get_ovector_pointer_16(input_arg1)
  ```

  **C implementation:** [pcre2_match_data.c:130 (pcre2_get_ovector_pointer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-130)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:7153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-7153) · [pcre2_match_data.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-130)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_629fdc1aff74df2e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_get_ovector_pointer_32`](../../docs/core_catalog/bindings/text.lm2#L7213)

  **Call shape [`pcre2_get_ovector_pointer_32`](../../docs/core_catalog/bindings/text.lm2#L7213):**

  ```lm2
  text\regex\pcre2\pcre2_get_ovector_pointer_32(input_arg1)
  ```

  **C implementation:** [pcre2_match_data.c:130 (pcre2_get_ovector_pointer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-130)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:7208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-7208) · [pcre2_match_data.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-130)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_cfebdaf566211030).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_get_ovector_pointer_8`](../../docs/core_catalog/bindings/text.lm2#L7268)

  **Call shape [`pcre2_get_ovector_pointer_8`](../../docs/core_catalog/bindings/text.lm2#L7268):**

  ```lm2
  text\regex\pcre2\pcre2_get_ovector_pointer_8(input_arg1)
  ```

  **C implementation:** [pcre2_match_data.c:130 (pcre2_get_ovector_pointer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-130)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:7263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-7263) · [pcre2_match_data.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-130)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_b0c456b8b2afbc34).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_get_startchar_16`](../../docs/core_catalog/bindings/text.lm2#L7177)

  **Call shape [`pcre2_get_startchar_16`](../../docs/core_catalog/bindings/text.lm2#L7177):**

  ```lm2
  text\regex\pcre2\pcre2_get_startchar_16(input_arg1)
  ```

  **C implementation:** [pcre2_match_data.c:154 (pcre2_get_startchar)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-154)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:7162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-7162) · [pcre2_match_data.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-154)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_44e00cc0c5ed136d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_get_startchar_32`](../../docs/core_catalog/bindings/text.lm2#L7232)

  **Call shape [`pcre2_get_startchar_32`](../../docs/core_catalog/bindings/text.lm2#L7232):**

  ```lm2
  text\regex\pcre2\pcre2_get_startchar_32(input_arg1)
  ```

  **C implementation:** [pcre2_match_data.c:154 (pcre2_get_startchar)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-154)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:7217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-7217) · [pcre2_match_data.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-154)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_e1b8832355f65b0d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_get_startchar_8`](../../docs/core_catalog/bindings/text.lm2#L7287)

  **Call shape [`pcre2_get_startchar_8`](../../docs/core_catalog/bindings/text.lm2#L7287):**

  ```lm2
  text\regex\pcre2\pcre2_get_startchar_8(input_arg1)
  ```

  **C implementation:** [pcre2_match_data.c:154 (pcre2_get_startchar)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-154)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:7272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-7272) · [pcre2_match_data.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=en#line-154)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_f8d1ff0e5b4d0807).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_regcomp`](../../docs/core_catalog/bindings/text.lm2#L6041)

  The functions. The actual code is in functions with pcre2_xxx names for uniqueness. POSIX names are provided as macros for API compatibility with POSIX regex functions. It's done this way to ensure to they are always linked from the PCRE2 library and not by accident from elsewhere (regex_t differs in size elsewhere).

  **Result:** 0 on success
  various non-zero codes on failure

  **Call shape [`pcre2_regcomp`](../../docs/core_catalog/bindings/text.lm2#L6041):**

  ```lm2
  text\regex\pcre2\pcre2_regcomp(input_arg1 input_arg2 input_arg3)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Arguments:
  preg        points to a structure for recording the compiled expression
  pattern     the pattern to compile
  cflags      compilation flags

  </details>

  **C implementation:** [pcre2posix.c:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.c&lang=en#line-278)

  Source: [pcre2posix.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.c&lang=en#line-267) · [pcre2posix.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.h&lang=en#line-153) · [LMX adapter: text.lm2:6028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6028)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_de314a25f8f512ed).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_regerror`](../../docs/core_catalog/bindings/text.lm2#L4289)

  ********************************************** Translate error code to string * ***********************************************

  **Call shape [`pcre2_regerror`](../../docs/core_catalog/bindings/text.lm2#L4289):**

  ```lm2
  text\regex\pcre2\pcre2_regerror(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [pcre2posix.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.c&lang=en#line-199)

  Source: [pcre2posix.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.c&lang=en#line-194) · [pcre2posix.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.h&lang=en#line-162) · [LMX adapter: text.lm2:4276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-4276)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_a9a9caa5d244430e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_regfree`](../../docs/core_catalog/bindings/text.lm2#L7343)

  ********************************************** Free store held by a regex * ***********************************************

  **Call shape [`pcre2_regfree`](../../docs/core_catalog/bindings/text.lm2#L7343):**

  ```lm2
  text\regex\pcre2\pcre2_regfree(input_arg1)
  ```

  **C implementation:** [pcre2posix.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.c&lang=en#line-255)

  Source: [pcre2posix.c:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.c&lang=en#line-250) · [pcre2posix.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.h&lang=en#line-163) · [LMX adapter: text.lm2:7336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-7336)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_3243759cbdf7a8ec).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substring_copy_bynumber_16`](../../docs/core_catalog/bindings/text.lm2#L5651)

  **Call shape [`pcre2_substring_copy_bynumber_16`](../../docs/core_catalog/bindings/text.lm2#L5651):**

  ```lm2
  text\regex\pcre2\pcre2_substring_copy_bynumber_16(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [pcre2_substring.c:117 (pcre2_substring_copy_bynumber)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-117)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:5640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5640) · [pcre2_substring.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-117)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_e1566c08f86181d6).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substring_copy_bynumber_32`](../../docs/core_catalog/bindings/text.lm2#L5771)

  **Call shape [`pcre2_substring_copy_bynumber_32`](../../docs/core_catalog/bindings/text.lm2#L5771):**

  ```lm2
  text\regex\pcre2\pcre2_substring_copy_bynumber_32(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [pcre2_substring.c:117 (pcre2_substring_copy_bynumber)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-117)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:5760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5760) · [pcre2_substring.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-117)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_3608bcaf42ce5134).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substring_copy_bynumber_8`](../../docs/core_catalog/bindings/text.lm2#L5891)

  **Call shape [`pcre2_substring_copy_bynumber_8`](../../docs/core_catalog/bindings/text.lm2#L5891):**

  ```lm2
  text\regex\pcre2\pcre2_substring_copy_bynumber_8(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [pcre2_substring.c:117 (pcre2_substring_copy_bynumber)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-117)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:5880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5880) · [pcre2_substring.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-117)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_a3f471d54fc24def).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substring_free_16`](../../docs/core_catalog/bindings/text.lm2#L6667)

  **Call shape [`pcre2_substring_free_16`](../../docs/core_catalog/bindings/text.lm2#L6667):**

  ```lm2
  text\regex\pcre2\pcre2_substring_free_16(input_arg1)
  ```

  **C implementation:** [pcre2_substring.c:238 (pcre2_substring_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-238)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:6658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6658) · [pcre2_substring.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-238)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_5bc49f0e72b37529).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substring_free_32`](../../docs/core_catalog/bindings/text.lm2#L6681)

  **Call shape [`pcre2_substring_free_32`](../../docs/core_catalog/bindings/text.lm2#L6681):**

  ```lm2
  text\regex\pcre2\pcre2_substring_free_32(input_arg1)
  ```

  **C implementation:** [pcre2_substring.c:238 (pcre2_substring_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-238)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:6672](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6672) · [pcre2_substring.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-238)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_31c4dc301f4cbaaa).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substring_free_8`](../../docs/core_catalog/bindings/text.lm2#L6695)

  **Call shape [`pcre2_substring_free_8`](../../docs/core_catalog/bindings/text.lm2#L6695):**

  ```lm2
  text\regex\pcre2\pcre2_substring_free_8(input_arg1)
  ```

  **C implementation:** [pcre2_substring.c:238 (pcre2_substring_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-238)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:6686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-6686) · [pcre2_substring.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-238)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_cb5479e8508abe69).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substring_get_bynumber_16`](../../docs/core_catalog/bindings/text.lm2#L5667)

  **Call shape [`pcre2_substring_get_bynumber_16`](../../docs/core_catalog/bindings/text.lm2#L5667):**

  ```lm2
  text\regex\pcre2\pcre2_substring_get_bynumber_16(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [pcre2_substring.c:205 (pcre2_substring_get_bynumber)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-205)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:5656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5656) · [pcre2_substring.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-205)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_841a4c19245ba892).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substring_get_bynumber_32`](../../docs/core_catalog/bindings/text.lm2#L5787)

  **Call shape [`pcre2_substring_get_bynumber_32`](../../docs/core_catalog/bindings/text.lm2#L5787):**

  ```lm2
  text\regex\pcre2\pcre2_substring_get_bynumber_32(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [pcre2_substring.c:205 (pcre2_substring_get_bynumber)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-205)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:5776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5776) · [pcre2_substring.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-205)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_5ec9b376899c8225).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substring_get_bynumber_8`](../../docs/core_catalog/bindings/text.lm2#L5907)

  **Call shape [`pcre2_substring_get_bynumber_8`](../../docs/core_catalog/bindings/text.lm2#L5907):**

  ```lm2
  text\regex\pcre2\pcre2_substring_get_bynumber_8(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [pcre2_substring.c:205 (pcre2_substring_get_bynumber)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-205)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:5896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5896) · [pcre2_substring.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-205)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_7a4b30dc312aed89).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substring_length_bynumber_16`](../../docs/core_catalog/bindings/text.lm2#L5681)

  **Call shape [`pcre2_substring_length_bynumber_16`](../../docs/core_catalog/bindings/text.lm2#L5681):**

  ```lm2
  text\regex\pcre2\pcre2_substring_length_bynumber_16(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [pcre2_substring.c:313 (pcre2_substring_length_bynumber)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-313)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:5672](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5672) · [pcre2_substring.c:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-313)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_d99f5ed7a5a81aa9).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substring_length_bynumber_32`](../../docs/core_catalog/bindings/text.lm2#L5801)

  **Call shape [`pcre2_substring_length_bynumber_32`](../../docs/core_catalog/bindings/text.lm2#L5801):**

  ```lm2
  text\regex\pcre2\pcre2_substring_length_bynumber_32(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [pcre2_substring.c:313 (pcre2_substring_length_bynumber)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-313)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:5792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5792) · [pcre2_substring.c:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-313)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_f267963bd4c30e57).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substring_length_bynumber_8`](../../docs/core_catalog/bindings/text.lm2#L5921)

  **Call shape [`pcre2_substring_length_bynumber_8`](../../docs/core_catalog/bindings/text.lm2#L5921):**

  ```lm2
  text\regex\pcre2\pcre2_substring_length_bynumber_8(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [pcre2_substring.c:313 (pcre2_substring_length_bynumber)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-313)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:5912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5912) · [pcre2_substring.c:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-313)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_8a46bb01cf6154b9).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substring_list_free_16`](../../docs/core_catalog/bindings/text.lm2#L7313)

  **Call shape [`pcre2_substring_list_free_16`](../../docs/core_catalog/bindings/text.lm2#L7313):**

  ```lm2
  text\regex\pcre2\pcre2_substring_list_free_16(input_arg1)
  ```

  **C implementation:** [pcre2_substring.c:452 (pcre2_substring_list_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-452)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:7309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-7309) · [pcre2_substring.c:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-452)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_a19591ba2f237819).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substring_list_free_32`](../../docs/core_catalog/bindings/text.lm2#L7322)

  **Call shape [`pcre2_substring_list_free_32`](../../docs/core_catalog/bindings/text.lm2#L7322):**

  ```lm2
  text\regex\pcre2\pcre2_substring_list_free_32(input_arg1)
  ```

  **C implementation:** [pcre2_substring.c:452 (pcre2_substring_list_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-452)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:7318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-7318) · [pcre2_substring.c:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-452)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_0626167113d2d90c).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substring_list_free_8`](../../docs/core_catalog/bindings/text.lm2#L7331)

  **Call shape [`pcre2_substring_list_free_8`](../../docs/core_catalog/bindings/text.lm2#L7331):**

  ```lm2
  text\regex\pcre2\pcre2_substring_list_free_8(input_arg1)
  ```

  **C implementation:** [pcre2_substring.c:452 (pcre2_substring_list_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-452)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:7327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-7327) · [pcre2_substring.c:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-452)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_a149898277a4b1a4).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substring_list_get_16`](../../docs/core_catalog/bindings/text.lm2#L5621)

  **Call shape [`pcre2_substring_list_get_16`](../../docs/core_catalog/bindings/text.lm2#L5621):**

  ```lm2
  text\regex\pcre2\pcre2_substring_list_get_16(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [pcre2_substring.c:379 (pcre2_substring_list_get)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-379)

  Source: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1026) · [LMX adapter: text.lm2:5612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5612) · [pcre2_substring.c:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-379)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_3d8c599a769a8771).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substring_list_get_32`](../../docs/core_catalog/bindings/text.lm2#L5741)

  **Call shape [`pcre2_substring_list_get_32`](../../docs/core_catalog/bindings/text.lm2#L5741):**

  ```lm2
  text\regex\pcre2\pcre2_substring_list_get_32(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [pcre2_substring.c:379 (pcre2_substring_list_get)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-379)

  Source: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1030) · [LMX adapter: text.lm2:5732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5732) · [pcre2_substring.c:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-379)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_b85e59a90130615c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substring_list_get_8`](../../docs/core_catalog/bindings/text.lm2#L5861)

  **Call shape [`pcre2_substring_list_get_8`](../../docs/core_catalog/bindings/text.lm2#L5861):**

  ```lm2
  text\regex\pcre2\pcre2_substring_list_get_8(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [pcre2_substring.c:379 (pcre2_substring_list_get)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-379)

  Source: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=en#line-1022) · [LMX adapter: text.lm2:5852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-5852) · [pcre2_substring.c:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=en#line-379)

  [Full method reference](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_b855e573d6688b59).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Perl Compatible Regular Expressions](https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions) · [Repository: pcre2](https://github.com/PCRE2Project/pcre2)

<a id="example-capi_0000e6895c02782f"></a>
#### LMX example · `pcre2_get_ovector_count_8`

Allocate three pairs of match offsets with `pcre2_match_data_create_8`. One pair records the entire match.

```lm2
CaptureCapacity:
    @text\regex\pcre2\pcre2_match_data_8: matchData
    return: uint32_t
    run:
        uint32_t: pairs := text\regex\pcre2\pcre2_get_ovector_count_8(matchData)
        return: pairs - 1
```

Two pairs remain for capture groups. Release the data with `pcre2_match_data_free_8` when finished.

[`pcre2_get_ovector_count_8`](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#method-capi_0000e6895c02782f) · [Reference inputs](../../docs/core_catalog/bindings/knowledge_extra_pcre2.help.lm2#L47) · [Call check](../../docs/core_catalog/bindings/knowledge_extra_pcre2.help.lm2#L60)

**Practical examples**

- [Extract regular-expression capture groups](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.md#scenario-more_data_pcre2_capture)
