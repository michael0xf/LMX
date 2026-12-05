# Regular expressions

Regular expressions — the PCRE2 library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `text\regex`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| PCRE2 | [Help](../../docs/core_catalog/bindings/knowledge_extra_pcre2.help.lmx) | [Adapters](../../docs/core_catalog/bindings/text.lm2#L4846) | Compile and match regular expressions with explicit match contexts, match-data storage and code-unit width. |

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

- [`text\regex\pcre2_compile_16`](../../docs/core_catalog/bindings/text.lm2#L8724)
- [`text\regex\pcre2_compile_32`](../../docs/core_catalog/bindings/text.lm2#L8725)
- [`text\regex\pcre2_compile_8`](../../docs/core_catalog/bindings/text.lm2#L8726)
- [`text\regex\pcre2_compile_context_copy_16`](../../docs/core_catalog/bindings/text.lm2#L8727)
- [`text\regex\pcre2_compile_context_copy_32`](../../docs/core_catalog/bindings/text.lm2#L8728)
- [`text\regex\pcre2_compile_context_copy_8`](../../docs/core_catalog/bindings/text.lm2#L8729)
- [`text\regex\pcre2_compile_context_create_16`](../../docs/core_catalog/bindings/text.lm2#L8730)
- [`text\regex\pcre2_compile_context_create_32`](../../docs/core_catalog/bindings/text.lm2#L8731)
- [`text\regex\pcre2_compile_context_create_8`](../../docs/core_catalog/bindings/text.lm2#L8732)
- [`text\regex\pcre2_compile_context_free_16`](../../docs/core_catalog/bindings/text.lm2#L8733)
- [`text\regex\pcre2_compile_context_free_32`](../../docs/core_catalog/bindings/text.lm2#L8734)
- [`text\regex\pcre2_compile_context_free_8`](../../docs/core_catalog/bindings/text.lm2#L8735)
- [`text\regex\pcre2_config_16`](../../docs/core_catalog/bindings/text.lm2#L8736)
- [`text\regex\pcre2_config_32`](../../docs/core_catalog/bindings/text.lm2#L8737)
- [`text\regex\pcre2_config_8`](../../docs/core_catalog/bindings/text.lm2#L8738)
- [`text\regex\pcre2_converted_pattern_free_16`](../../docs/core_catalog/bindings/text.lm2#L8748)
- [`text\regex\pcre2_converted_pattern_free_32`](../../docs/core_catalog/bindings/text.lm2#L8749)
- [`text\regex\pcre2_converted_pattern_free_8`](../../docs/core_catalog/bindings/text.lm2#L8750)
- [`text\regex\pcre2_jit_compile_16`](../../docs/core_catalog/bindings/text.lm2#L8784)
- [`text\regex\pcre2_jit_compile_32`](../../docs/core_catalog/bindings/text.lm2#L8785)
- [`text\regex\pcre2_jit_compile_8`](../../docs/core_catalog/bindings/text.lm2#L8786)
- [`text\regex\pcre2_match_data_create_from_pattern_16`](../../docs/core_catalog/bindings/text.lm2#L8823)
- [`text\regex\pcre2_match_data_create_from_pattern_32`](../../docs/core_catalog/bindings/text.lm2#L8824)
- [`text\regex\pcre2_match_data_create_from_pattern_8`](../../docs/core_catalog/bindings/text.lm2#L8825)
- [`text\regex\pcre2_pattern_convert_16`](../../docs/core_catalog/bindings/text.lm2#L8832)
- [`text\regex\pcre2_pattern_convert_32`](../../docs/core_catalog/bindings/text.lm2#L8833)
- [`text\regex\pcre2_pattern_convert_8`](../../docs/core_catalog/bindings/text.lm2#L8834)
- [`text\regex\pcre2_pattern_info_16`](../../docs/core_catalog/bindings/text.lm2#L8835)
- [`text\regex\pcre2_pattern_info_32`](../../docs/core_catalog/bindings/text.lm2#L8836)
- [`text\regex\pcre2_pattern_info_8`](../../docs/core_catalog/bindings/text.lm2#L8837)
- [`text\regex\pcre2_set_compile_extra_options_16`](../../docs/core_catalog/bindings/text.lm2#L8863)
- [`text\regex\pcre2_set_compile_extra_options_32`](../../docs/core_catalog/bindings/text.lm2#L8864)
- [`text\regex\pcre2_set_compile_extra_options_8`](../../docs/core_catalog/bindings/text.lm2#L8865)
- [`text\regex\pcre2_set_compile_recursion_guard_16`](../../docs/core_catalog/bindings/text.lm2#L8866)
- [`text\regex\pcre2_set_compile_recursion_guard_32`](../../docs/core_catalog/bindings/text.lm2#L8867)
- [`text\regex\pcre2_set_compile_recursion_guard_8`](../../docs/core_catalog/bindings/text.lm2#L8868)
- [`text\regex\pcre2_set_max_pattern_compiled_length_16`](../../docs/core_catalog/bindings/text.lm2#L8884)
- [`text\regex\pcre2_set_max_pattern_compiled_length_32`](../../docs/core_catalog/bindings/text.lm2#L8885)
- [`text\regex\pcre2_set_max_pattern_compiled_length_8`](../../docs/core_catalog/bindings/text.lm2#L8886)
- [`text\regex\pcre2_set_max_pattern_length_16`](../../docs/core_catalog/bindings/text.lm2#L8887)
- [`text\regex\pcre2_set_max_pattern_length_32`](../../docs/core_catalog/bindings/text.lm2#L8888)
- [`text\regex\pcre2_set_max_pattern_length_8`](../../docs/core_catalog/bindings/text.lm2#L8889)
- [`text\regex\pcre2_set_newline_16`](../../docs/core_catalog/bindings/text.lm2#L8893)
- [`text\regex\pcre2_set_newline_32`](../../docs/core_catalog/bindings/text.lm2#L8894)
- [`text\regex\pcre2_set_newline_8`](../../docs/core_catalog/bindings/text.lm2#L8895)

<a id="purpose-matching"></a>
## Searching and matching

Matching takes a compiled pattern, subject text and starting position. Match data stores offset pairs for the match and captures; regular and DFA algorithms have different capabilities.

### Matching contexts and limits

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2` | For match_context_create, arg1 is the general context; for copy/free it is the match context. Set_match_limit takes the match context as arg1 and the match-step limit as arg2. |

- [`text\regex\pcre2_match_context_copy_16`](../../docs/core_catalog/bindings/text.lm2#L8811)
- [`text\regex\pcre2_match_context_copy_32`](../../docs/core_catalog/bindings/text.lm2#L8812)
- [`text\regex\pcre2_match_context_copy_8`](../../docs/core_catalog/bindings/text.lm2#L8813)
- [`text\regex\pcre2_match_context_create_16`](../../docs/core_catalog/bindings/text.lm2#L8814)
- [`text\regex\pcre2_match_context_create_32`](../../docs/core_catalog/bindings/text.lm2#L8815)
- [`text\regex\pcre2_match_context_create_8`](../../docs/core_catalog/bindings/text.lm2#L8816)
- [`text\regex\pcre2_match_context_free_16`](../../docs/core_catalog/bindings/text.lm2#L8817)
- [`text\regex\pcre2_match_context_free_32`](../../docs/core_catalog/bindings/text.lm2#L8818)
- [`text\regex\pcre2_match_context_free_8`](../../docs/core_catalog/bindings/text.lm2#L8819)
- [`text\regex\pcre2_set_match_limit_16`](../../docs/core_catalog/bindings/text.lm2#L8881)
- [`text\regex\pcre2_set_match_limit_32`](../../docs/core_catalog/bindings/text.lm2#L8882)
- [`text\regex\pcre2_set_match_limit_8`](../../docs/core_catalog/bindings/text.lm2#L8883)

### Match-result storage

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2` | For match_data_create, arg1 is the offset-pair count and arg2 the general context. Free and size queries take match data as arg1. |

- [`text\regex\pcre2_get_match_data_heapframes_size_16`](../../docs/core_catalog/bindings/text.lm2#L8769)
- [`text\regex\pcre2_get_match_data_heapframes_size_32`](../../docs/core_catalog/bindings/text.lm2#L8770)
- [`text\regex\pcre2_get_match_data_heapframes_size_8`](../../docs/core_catalog/bindings/text.lm2#L8771)
- [`text\regex\pcre2_get_match_data_size_16`](../../docs/core_catalog/bindings/text.lm2#L8772)
- [`text\regex\pcre2_get_match_data_size_32`](../../docs/core_catalog/bindings/text.lm2#L8773)
- [`text\regex\pcre2_get_match_data_size_8`](../../docs/core_catalog/bindings/text.lm2#L8774)
- [`text\regex\pcre2_match_data_create_16`](../../docs/core_catalog/bindings/text.lm2#L8820)
- [`text\regex\pcre2_match_data_create_32`](../../docs/core_catalog/bindings/text.lm2#L8821)
- [`text\regex\pcre2_match_data_create_8`](../../docs/core_catalog/bindings/text.lm2#L8822)
- [`text\regex\pcre2_match_data_free_16`](../../docs/core_catalog/bindings/text.lm2#L8826)
- [`text\regex\pcre2_match_data_free_32`](../../docs/core_catalog/bindings/text.lm2#L8827)
- [`text\regex\pcre2_match_data_free_8`](../../docs/core_catalog/bindings/text.lm2#L8828)

### Finding matches

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2`, `arg3`, `arg4`, `arg5` | For pcre2_match/dfa_match/jit_match: compiled code, subject, length, start offset and matching flags. Length/offset is measured in code units. |
| `arg6`, `arg7`, `arg8`, `arg9` | Arg6 is match data for results; arg7 is the match context. For dfa_match, arg8/arg9 additionally supplies an integer workspace and its element count. |

- [`text\regex\pcre2_dfa_match_16`](../../docs/core_catalog/bindings/text.lm2#L8751)
- [`text\regex\pcre2_dfa_match_32`](../../docs/core_catalog/bindings/text.lm2#L8752)
- [`text\regex\pcre2_dfa_match_8`](../../docs/core_catalog/bindings/text.lm2#L8753)
- [`text\regex\pcre2_jit_match_16`](../../docs/core_catalog/bindings/text.lm2#L8790)
- [`text\regex\pcre2_jit_match_32`](../../docs/core_catalog/bindings/text.lm2#L8791)
- [`text\regex\pcre2_jit_match_8`](../../docs/core_catalog/bindings/text.lm2#L8792)
- [`text\regex\pcre2_match_16`](../../docs/core_catalog/bindings/text.lm2#L8808)
- [`text\regex\pcre2_match_32`](../../docs/core_catalog/bindings/text.lm2#L8809)
- [`text\regex\pcre2_match_8`](../../docs/core_catalog/bindings/text.lm2#L8810)
- [`text\regex\pcre2_next_match_16`](../../docs/core_catalog/bindings/text.lm2#L8829)
- [`text\regex\pcre2_next_match_32`](../../docs/core_catalog/bindings/text.lm2#L8830)
- [`text\regex\pcre2_next_match_8`](../../docs/core_catalog/bindings/text.lm2#L8831)
- [`text\regex\pcre2_regexec`](../../docs/core_catalog/bindings/text.lm2#L8840)

### Named groups

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2`, `arg3`, `arg4` | For substring_*_byname, arg1 is match data and arg2 the group name; copy/get returns text through arg3 and length through arg4. Nametable_scan takes code/name and returns table-entry boundaries. |

- [`text\regex\pcre2_substring_copy_byname_16`](../../docs/core_catalog/bindings/text.lm2#L8920)
- [`text\regex\pcre2_substring_copy_byname_32`](../../docs/core_catalog/bindings/text.lm2#L8921)
- [`text\regex\pcre2_substring_copy_byname_8`](../../docs/core_catalog/bindings/text.lm2#L8922)
- [`text\regex\pcre2_substring_get_byname_16`](../../docs/core_catalog/bindings/text.lm2#L8929)
- [`text\regex\pcre2_substring_get_byname_32`](../../docs/core_catalog/bindings/text.lm2#L8930)
- [`text\regex\pcre2_substring_get_byname_8`](../../docs/core_catalog/bindings/text.lm2#L8931)
- [`text\regex\pcre2_substring_length_byname_16`](../../docs/core_catalog/bindings/text.lm2#L8935)
- [`text\regex\pcre2_substring_length_byname_32`](../../docs/core_catalog/bindings/text.lm2#L8936)
- [`text\regex\pcre2_substring_length_byname_8`](../../docs/core_catalog/bindings/text.lm2#L8937)
- [`text\regex\pcre2_substring_nametable_scan_16`](../../docs/core_catalog/bindings/text.lm2#L8947)
- [`text\regex\pcre2_substring_nametable_scan_32`](../../docs/core_catalog/bindings/text.lm2#L8948)
- [`text\regex\pcre2_substring_nametable_scan_8`](../../docs/core_catalog/bindings/text.lm2#L8949)
- [`text\regex\pcre2_substring_number_from_name_16`](../../docs/core_catalog/bindings/text.lm2#L8950)
- [`text\regex\pcre2_substring_number_from_name_32`](../../docs/core_catalog/bindings/text.lm2#L8951)
- [`text\regex\pcre2_substring_number_from_name_8`](../../docs/core_catalog/bindings/text.lm2#L8952)

<a id="purpose-replacement"></a>
## Replacement and splitting

Substitute applies a pattern and produces replacement text in an output buffer. Substitution callbacks can inspect or modify processing; compare result length with destination capacity.

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2`, `arg3`, `arg4`, `arg5`, `arg6`, `arg7` | In pcre2_substitute, the first seven positions match pcre2_match: code, subject, length, start offset, flags, match data and match context. |
| `arg8`, `arg9`, `arg10`, `arg11` | For pcre2_substitute, arg8/arg9 is the replacement string/length, arg10 the output buffer, and arg11 its input capacity/output length, in code units. |
| `arg1`, `arg2`, `arg3` | For set_substitute_*, arg1 is the match context, arg2 a substitution or case-conversion callback, and arg3 the user state passed to it. |

- [`text\regex\pcre2_set_substitute_callout_16`](../../docs/core_catalog/bindings/text.lm2#L8911)
- [`text\regex\pcre2_set_substitute_callout_32`](../../docs/core_catalog/bindings/text.lm2#L8912)
- [`text\regex\pcre2_set_substitute_callout_8`](../../docs/core_catalog/bindings/text.lm2#L8913)
- [`text\regex\pcre2_set_substitute_case_callout_16`](../../docs/core_catalog/bindings/text.lm2#L8914)
- [`text\regex\pcre2_set_substitute_case_callout_32`](../../docs/core_catalog/bindings/text.lm2#L8915)
- [`text\regex\pcre2_set_substitute_case_callout_8`](../../docs/core_catalog/bindings/text.lm2#L8916)
- [`text\regex\pcre2_substitute_16`](../../docs/core_catalog/bindings/text.lm2#L8917)
- [`text\regex\pcre2_substitute_32`](../../docs/core_catalog/bindings/text.lm2#L8918)
- [`text\regex\pcre2_substitute_8`](../../docs/core_catalog/bindings/text.lm2#L8919)

<a id="purpose-resources"></a>
## Contexts, memory and diagnostics

Compiled code, match data, contexts and JIT stacks have separate creation and release operations. Names sharing a base but differing in width suffix perform the same task on different code units.

### Compiled patterns and information

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2`, `arg3`, `arg4`, `arg5` | Serialize_encode takes a code array, count, byte/size outputs and general context (arg1–5); decode takes a destination array, count, bytes and context (arg1–4). |
| `arg1` | For code_copy/free, arg1 is a compiled pattern; for serialize_free/get_number_of_codes, it is the serialized bytes. |

- [`text\regex\pcre2_code_copy_16`](../../docs/core_catalog/bindings/text.lm2#L8715)
- [`text\regex\pcre2_code_copy_32`](../../docs/core_catalog/bindings/text.lm2#L8716)
- [`text\regex\pcre2_code_copy_8`](../../docs/core_catalog/bindings/text.lm2#L8717)
- [`text\regex\pcre2_code_copy_with_tables_16`](../../docs/core_catalog/bindings/text.lm2#L8718)
- [`text\regex\pcre2_code_copy_with_tables_32`](../../docs/core_catalog/bindings/text.lm2#L8719)
- [`text\regex\pcre2_code_copy_with_tables_8`](../../docs/core_catalog/bindings/text.lm2#L8720)
- [`text\regex\pcre2_code_free_16`](../../docs/core_catalog/bindings/text.lm2#L8721)
- [`text\regex\pcre2_code_free_32`](../../docs/core_catalog/bindings/text.lm2#L8722)
- [`text\regex\pcre2_code_free_8`](../../docs/core_catalog/bindings/text.lm2#L8723)
- [`text\regex\pcre2_serialize_decode_16`](../../docs/core_catalog/bindings/text.lm2#L8842)
- [`text\regex\pcre2_serialize_decode_32`](../../docs/core_catalog/bindings/text.lm2#L8843)
- [`text\regex\pcre2_serialize_decode_8`](../../docs/core_catalog/bindings/text.lm2#L8844)
- [`text\regex\pcre2_serialize_encode_16`](../../docs/core_catalog/bindings/text.lm2#L8845)
- [`text\regex\pcre2_serialize_encode_32`](../../docs/core_catalog/bindings/text.lm2#L8846)
- [`text\regex\pcre2_serialize_encode_8`](../../docs/core_catalog/bindings/text.lm2#L8847)
- [`text\regex\pcre2_serialize_free_16`](../../docs/core_catalog/bindings/text.lm2#L8848)
- [`text\regex\pcre2_serialize_free_32`](../../docs/core_catalog/bindings/text.lm2#L8849)
- [`text\regex\pcre2_serialize_free_8`](../../docs/core_catalog/bindings/text.lm2#L8850)
- [`text\regex\pcre2_serialize_get_number_of_codes_16`](../../docs/core_catalog/bindings/text.lm2#L8851)
- [`text\regex\pcre2_serialize_get_number_of_codes_32`](../../docs/core_catalog/bindings/text.lm2#L8852)
- [`text\regex\pcre2_serialize_get_number_of_codes_8`](../../docs/core_catalog/bindings/text.lm2#L8853)

### General contexts and limits

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2`, `arg3`, `arg4` | For set_*, arg1 is the relevant compile/match/general context; following positions supply a setting or callback/state. General_context_create takes malloc, free and memory_data (arg1–3). |

- [`text\regex\pcre2_convert_context_copy_16`](../../docs/core_catalog/bindings/text.lm2#L8739)
- [`text\regex\pcre2_convert_context_copy_32`](../../docs/core_catalog/bindings/text.lm2#L8740)
- [`text\regex\pcre2_convert_context_copy_8`](../../docs/core_catalog/bindings/text.lm2#L8741)
- [`text\regex\pcre2_convert_context_create_16`](../../docs/core_catalog/bindings/text.lm2#L8742)
- [`text\regex\pcre2_convert_context_create_32`](../../docs/core_catalog/bindings/text.lm2#L8743)
- [`text\regex\pcre2_convert_context_create_8`](../../docs/core_catalog/bindings/text.lm2#L8744)
- [`text\regex\pcre2_convert_context_free_16`](../../docs/core_catalog/bindings/text.lm2#L8745)
- [`text\regex\pcre2_convert_context_free_32`](../../docs/core_catalog/bindings/text.lm2#L8746)
- [`text\regex\pcre2_convert_context_free_8`](../../docs/core_catalog/bindings/text.lm2#L8747)
- [`text\regex\pcre2_general_context_copy_16`](../../docs/core_catalog/bindings/text.lm2#L8754)
- [`text\regex\pcre2_general_context_copy_32`](../../docs/core_catalog/bindings/text.lm2#L8755)
- [`text\regex\pcre2_general_context_copy_8`](../../docs/core_catalog/bindings/text.lm2#L8756)
- [`text\regex\pcre2_general_context_create_16`](../../docs/core_catalog/bindings/text.lm2#L8757)
- [`text\regex\pcre2_general_context_create_32`](../../docs/core_catalog/bindings/text.lm2#L8758)
- [`text\regex\pcre2_general_context_create_8`](../../docs/core_catalog/bindings/text.lm2#L8759)
- [`text\regex\pcre2_general_context_free_16`](../../docs/core_catalog/bindings/text.lm2#L8760)
- [`text\regex\pcre2_general_context_free_32`](../../docs/core_catalog/bindings/text.lm2#L8761)
- [`text\regex\pcre2_general_context_free_8`](../../docs/core_catalog/bindings/text.lm2#L8762)
- [`text\regex\pcre2_maketables_16`](../../docs/core_catalog/bindings/text.lm2#L8802)
- [`text\regex\pcre2_maketables_32`](../../docs/core_catalog/bindings/text.lm2#L8803)
- [`text\regex\pcre2_maketables_8`](../../docs/core_catalog/bindings/text.lm2#L8804)
- [`text\regex\pcre2_maketables_free_16`](../../docs/core_catalog/bindings/text.lm2#L8805)
- [`text\regex\pcre2_maketables_free_32`](../../docs/core_catalog/bindings/text.lm2#L8806)
- [`text\regex\pcre2_maketables_free_8`](../../docs/core_catalog/bindings/text.lm2#L8807)
- [`text\regex\pcre2_set_bsr_16`](../../docs/core_catalog/bindings/text.lm2#L8854)
- [`text\regex\pcre2_set_bsr_32`](../../docs/core_catalog/bindings/text.lm2#L8855)
- [`text\regex\pcre2_set_bsr_8`](../../docs/core_catalog/bindings/text.lm2#L8856)
- [`text\regex\pcre2_set_callout_16`](../../docs/core_catalog/bindings/text.lm2#L8857)
- [`text\regex\pcre2_set_callout_32`](../../docs/core_catalog/bindings/text.lm2#L8858)
- [`text\regex\pcre2_set_callout_8`](../../docs/core_catalog/bindings/text.lm2#L8859)
- [`text\regex\pcre2_set_character_tables_16`](../../docs/core_catalog/bindings/text.lm2#L8860)
- [`text\regex\pcre2_set_character_tables_32`](../../docs/core_catalog/bindings/text.lm2#L8861)
- [`text\regex\pcre2_set_character_tables_8`](../../docs/core_catalog/bindings/text.lm2#L8862)
- [`text\regex\pcre2_set_depth_limit_16`](../../docs/core_catalog/bindings/text.lm2#L8869)
- [`text\regex\pcre2_set_depth_limit_32`](../../docs/core_catalog/bindings/text.lm2#L8870)
- [`text\regex\pcre2_set_depth_limit_8`](../../docs/core_catalog/bindings/text.lm2#L8871)
- [`text\regex\pcre2_set_glob_escape_16`](../../docs/core_catalog/bindings/text.lm2#L8872)
- [`text\regex\pcre2_set_glob_escape_32`](../../docs/core_catalog/bindings/text.lm2#L8873)
- [`text\regex\pcre2_set_glob_escape_8`](../../docs/core_catalog/bindings/text.lm2#L8874)
- [`text\regex\pcre2_set_glob_separator_16`](../../docs/core_catalog/bindings/text.lm2#L8875)
- [`text\regex\pcre2_set_glob_separator_32`](../../docs/core_catalog/bindings/text.lm2#L8876)
- [`text\regex\pcre2_set_glob_separator_8`](../../docs/core_catalog/bindings/text.lm2#L8877)
- [`text\regex\pcre2_set_heap_limit_16`](../../docs/core_catalog/bindings/text.lm2#L8878)
- [`text\regex\pcre2_set_heap_limit_32`](../../docs/core_catalog/bindings/text.lm2#L8879)
- [`text\regex\pcre2_set_heap_limit_8`](../../docs/core_catalog/bindings/text.lm2#L8880)
- [`text\regex\pcre2_set_max_varlookbehind_16`](../../docs/core_catalog/bindings/text.lm2#L8890)
- [`text\regex\pcre2_set_max_varlookbehind_32`](../../docs/core_catalog/bindings/text.lm2#L8891)
- [`text\regex\pcre2_set_max_varlookbehind_8`](../../docs/core_catalog/bindings/text.lm2#L8892)
- [`text\regex\pcre2_set_offset_limit_16`](../../docs/core_catalog/bindings/text.lm2#L8896)
- [`text\regex\pcre2_set_offset_limit_32`](../../docs/core_catalog/bindings/text.lm2#L8897)
- [`text\regex\pcre2_set_offset_limit_8`](../../docs/core_catalog/bindings/text.lm2#L8898)
- [`text\regex\pcre2_set_optimize_16`](../../docs/core_catalog/bindings/text.lm2#L8899)
- [`text\regex\pcre2_set_optimize_32`](../../docs/core_catalog/bindings/text.lm2#L8900)
- [`text\regex\pcre2_set_optimize_8`](../../docs/core_catalog/bindings/text.lm2#L8901)
- [`text\regex\pcre2_set_parens_nest_limit_16`](../../docs/core_catalog/bindings/text.lm2#L8902)
- [`text\regex\pcre2_set_parens_nest_limit_32`](../../docs/core_catalog/bindings/text.lm2#L8903)
- [`text\regex\pcre2_set_parens_nest_limit_8`](../../docs/core_catalog/bindings/text.lm2#L8904)
- [`text\regex\pcre2_set_recursion_limit_16`](../../docs/core_catalog/bindings/text.lm2#L8905)
- [`text\regex\pcre2_set_recursion_limit_32`](../../docs/core_catalog/bindings/text.lm2#L8906)
- [`text\regex\pcre2_set_recursion_limit_8`](../../docs/core_catalog/bindings/text.lm2#L8907)
- [`text\regex\pcre2_set_recursion_memory_management_16`](../../docs/core_catalog/bindings/text.lm2#L8908)
- [`text\regex\pcre2_set_recursion_memory_management_32`](../../docs/core_catalog/bindings/text.lm2#L8909)
- [`text\regex\pcre2_set_recursion_memory_management_8`](../../docs/core_catalog/bindings/text.lm2#L8910)

### JIT and stacks

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2`, `arg3` | Jit_stack_create takes initial/maximum capacity and a general context (arg1–3); jit_stack_assign takes a match context, stack-selection callback and its data. Jit_stack_free takes the stack as arg1. |

- [`text\regex\pcre2_jit_free_unused_memory_16`](../../docs/core_catalog/bindings/text.lm2#L8787)
- [`text\regex\pcre2_jit_free_unused_memory_32`](../../docs/core_catalog/bindings/text.lm2#L8788)
- [`text\regex\pcre2_jit_free_unused_memory_8`](../../docs/core_catalog/bindings/text.lm2#L8789)
- [`text\regex\pcre2_jit_stack_assign_16`](../../docs/core_catalog/bindings/text.lm2#L8793)
- [`text\regex\pcre2_jit_stack_assign_32`](../../docs/core_catalog/bindings/text.lm2#L8794)
- [`text\regex\pcre2_jit_stack_assign_8`](../../docs/core_catalog/bindings/text.lm2#L8795)
- [`text\regex\pcre2_jit_stack_create_16`](../../docs/core_catalog/bindings/text.lm2#L8796)
- [`text\regex\pcre2_jit_stack_create_32`](../../docs/core_catalog/bindings/text.lm2#L8797)
- [`text\regex\pcre2_jit_stack_create_8`](../../docs/core_catalog/bindings/text.lm2#L8798)
- [`text\regex\pcre2_jit_stack_free_16`](../../docs/core_catalog/bindings/text.lm2#L8799)
- [`text\regex\pcre2_jit_stack_free_32`](../../docs/core_catalog/bindings/text.lm2#L8800)
- [`text\regex\pcre2_jit_stack_free_8`](../../docs/core_catalog/bindings/text.lm2#L8801)

### Callouts, substrings and diagnostics

| Arguments | Meaning and use |
| --- | --- |
| `arg1`, `arg2`, `arg3`, `arg4` | Substring_bynumber takes match data and group number, followed by result buffer/length. Callout_enumerate takes code, callback and data; get_error_message takes error code, buffer and capacity. |

- [`text\regex\pcre2_callout_enumerate_16`](../../docs/core_catalog/bindings/text.lm2#L8712)
- [`text\regex\pcre2_callout_enumerate_32`](../../docs/core_catalog/bindings/text.lm2#L8713)
- [`text\regex\pcre2_callout_enumerate_8`](../../docs/core_catalog/bindings/text.lm2#L8714)
- [`text\regex\pcre2_get_error_message_16`](../../docs/core_catalog/bindings/text.lm2#L8763)
- [`text\regex\pcre2_get_error_message_32`](../../docs/core_catalog/bindings/text.lm2#L8764)
- [`text\regex\pcre2_get_error_message_8`](../../docs/core_catalog/bindings/text.lm2#L8765)
- [`text\regex\pcre2_get_mark_16`](../../docs/core_catalog/bindings/text.lm2#L8766)
- [`text\regex\pcre2_get_mark_32`](../../docs/core_catalog/bindings/text.lm2#L8767)
- [`text\regex\pcre2_get_mark_8`](../../docs/core_catalog/bindings/text.lm2#L8768)
- [`text\regex\pcre2_get_ovector_count_16`](../../docs/core_catalog/bindings/text.lm2#L8775)
- [`text\regex\pcre2_get_ovector_count_32`](../../docs/core_catalog/bindings/text.lm2#L8776)
- [`text\regex\pcre2_get_ovector_count_8`](../../docs/core_catalog/bindings/text.lm2#L8777)
- [`text\regex\pcre2_get_ovector_pointer_16`](../../docs/core_catalog/bindings/text.lm2#L8778)
- [`text\regex\pcre2_get_ovector_pointer_32`](../../docs/core_catalog/bindings/text.lm2#L8779)
- [`text\regex\pcre2_get_ovector_pointer_8`](../../docs/core_catalog/bindings/text.lm2#L8780)
- [`text\regex\pcre2_get_startchar_16`](../../docs/core_catalog/bindings/text.lm2#L8781)
- [`text\regex\pcre2_get_startchar_32`](../../docs/core_catalog/bindings/text.lm2#L8782)
- [`text\regex\pcre2_get_startchar_8`](../../docs/core_catalog/bindings/text.lm2#L8783)
- [`text\regex\pcre2_regcomp`](../../docs/core_catalog/bindings/text.lm2#L8838)
- [`text\regex\pcre2_regerror`](../../docs/core_catalog/bindings/text.lm2#L8839)
- [`text\regex\pcre2_regfree`](../../docs/core_catalog/bindings/text.lm2#L8841)
- [`text\regex\pcre2_substring_copy_bynumber_16`](../../docs/core_catalog/bindings/text.lm2#L8923)
- [`text\regex\pcre2_substring_copy_bynumber_32`](../../docs/core_catalog/bindings/text.lm2#L8924)
- [`text\regex\pcre2_substring_copy_bynumber_8`](../../docs/core_catalog/bindings/text.lm2#L8925)
- [`text\regex\pcre2_substring_free_16`](../../docs/core_catalog/bindings/text.lm2#L8926)
- [`text\regex\pcre2_substring_free_32`](../../docs/core_catalog/bindings/text.lm2#L8927)
- [`text\regex\pcre2_substring_free_8`](../../docs/core_catalog/bindings/text.lm2#L8928)
- [`text\regex\pcre2_substring_get_bynumber_16`](../../docs/core_catalog/bindings/text.lm2#L8932)
- [`text\regex\pcre2_substring_get_bynumber_32`](../../docs/core_catalog/bindings/text.lm2#L8933)
- [`text\regex\pcre2_substring_get_bynumber_8`](../../docs/core_catalog/bindings/text.lm2#L8934)
- [`text\regex\pcre2_substring_length_bynumber_16`](../../docs/core_catalog/bindings/text.lm2#L8938)
- [`text\regex\pcre2_substring_length_bynumber_32`](../../docs/core_catalog/bindings/text.lm2#L8939)
- [`text\regex\pcre2_substring_length_bynumber_8`](../../docs/core_catalog/bindings/text.lm2#L8940)
- [`text\regex\pcre2_substring_list_free_16`](../../docs/core_catalog/bindings/text.lm2#L8941)
- [`text\regex\pcre2_substring_list_free_32`](../../docs/core_catalog/bindings/text.lm2#L8942)
- [`text\regex\pcre2_substring_list_free_8`](../../docs/core_catalog/bindings/text.lm2#L8943)
- [`text\regex\pcre2_substring_list_get_16`](../../docs/core_catalog/bindings/text.lm2#L8944)
- [`text\regex\pcre2_substring_list_get_32`](../../docs/core_catalog/bindings/text.lm2#L8945)
- [`text\regex\pcre2_substring_list_get_8`](../../docs/core_catalog/bindings/text.lm2#L8946)

<a id="example-capi_0000e6895c02782f"></a>
#### Example: `text\regex\pcre2_get_ovector_count_8`

Inspect match data with room for three capture-offset pairs.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: text\regex\pcre2\prepared\pcre2_get_ovector_count_8(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `arg1` | Non-null pcre2_match_data_8 created successfully by pcre2_match_data_create_8(3,NULL). |

Conditions of this example:

- Use the 8-bit PCRE2 profile consistently; free the match data with pcre2_match_data_free_8 after use.

The example check expects: `3`.

[LMX example](../../docs/core_catalog/bindings/knowledge_extra_pcre2.help.lmx#L46) · [LMX test](../../docs/core_catalog/bindings/knowledge_extra_pcre2.help.lmx#L62)

[All operator groups](../operators.en.md)
