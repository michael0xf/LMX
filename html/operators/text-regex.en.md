# Regular expressions

Regular expressions — the PCRE2 library.

[All operator groups](../operators.en.md)

Group: `text\regex`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| PCRE2 | [Help](../../docs/core_catalog/bindings/knowledge_extra_pcre2.help.lmx) | [Adapters](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3) | Compile and match regular expressions with explicit match contexts, match-data storage and code-unit width. |

## Contents

- [Pattern preparation](#purpose-patterns)
- [Searching and matching](#purpose-matching)
- [Replacement and splitting](#purpose-replacement)
- [Contexts, memory and diagnostics](#purpose-resources)

<a id="purpose-patterns"></a>
## Pattern preparation

PCRE2 compiles a pattern with selected options. Suffixes _8, _16 and _32 specify code-unit width; a compile context configures syntax, character tables and limits.

- `text\regex\pcre2_compile_16`
- `text\regex\pcre2_compile_32`
- `text\regex\pcre2_compile_8`
- `text\regex\pcre2_compile_context_copy_16`
- `text\regex\pcre2_compile_context_copy_32`
- `text\regex\pcre2_compile_context_copy_8`
- `text\regex\pcre2_compile_context_create_16`
- `text\regex\pcre2_compile_context_create_32`
- `text\regex\pcre2_compile_context_create_8`
- `text\regex\pcre2_compile_context_free_16`
- `text\regex\pcre2_compile_context_free_32`
- `text\regex\pcre2_compile_context_free_8`
- `text\regex\pcre2_config_16`
- `text\regex\pcre2_config_32`
- `text\regex\pcre2_config_8`
- `text\regex\pcre2_converted_pattern_free_16`
- `text\regex\pcre2_converted_pattern_free_32`
- `text\regex\pcre2_converted_pattern_free_8`
- `text\regex\pcre2_jit_compile_16`
- `text\regex\pcre2_jit_compile_32`
- `text\regex\pcre2_jit_compile_8`
- `text\regex\pcre2_match_data_create_from_pattern_16`
- `text\regex\pcre2_match_data_create_from_pattern_32`
- `text\regex\pcre2_match_data_create_from_pattern_8`
- `text\regex\pcre2_pattern_convert_16`
- `text\regex\pcre2_pattern_convert_32`
- `text\regex\pcre2_pattern_convert_8`
- `text\regex\pcre2_pattern_info_16`
- `text\regex\pcre2_pattern_info_32`
- `text\regex\pcre2_pattern_info_8`
- `text\regex\pcre2_set_compile_extra_options_16`
- `text\regex\pcre2_set_compile_extra_options_32`
- `text\regex\pcre2_set_compile_extra_options_8`
- `text\regex\pcre2_set_compile_recursion_guard_16`
- `text\regex\pcre2_set_compile_recursion_guard_32`
- `text\regex\pcre2_set_compile_recursion_guard_8`
- `text\regex\pcre2_set_max_pattern_compiled_length_16`
- `text\regex\pcre2_set_max_pattern_compiled_length_32`
- `text\regex\pcre2_set_max_pattern_compiled_length_8`
- `text\regex\pcre2_set_max_pattern_length_16`
- `text\regex\pcre2_set_max_pattern_length_32`
- `text\regex\pcre2_set_max_pattern_length_8`
- `text\regex\pcre2_set_newline_16`
- `text\regex\pcre2_set_newline_32`
- `text\regex\pcre2_set_newline_8`

<a id="purpose-matching"></a>
## Searching and matching

Matching takes a compiled pattern, subject text and starting position. Match data stores offset pairs for the match and captures; regular and DFA algorithms have different capabilities.

### Matching contexts and limits

- `text\regex\pcre2_match_context_copy_16`
- `text\regex\pcre2_match_context_copy_32`
- `text\regex\pcre2_match_context_copy_8`
- `text\regex\pcre2_match_context_create_16`
- `text\regex\pcre2_match_context_create_32`
- `text\regex\pcre2_match_context_create_8`
- `text\regex\pcre2_match_context_free_16`
- `text\regex\pcre2_match_context_free_32`
- `text\regex\pcre2_match_context_free_8`
- `text\regex\pcre2_set_match_limit_16`
- `text\regex\pcre2_set_match_limit_32`
- `text\regex\pcre2_set_match_limit_8`

### Match-result storage

- `text\regex\pcre2_get_match_data_heapframes_size_16`
- `text\regex\pcre2_get_match_data_heapframes_size_32`
- `text\regex\pcre2_get_match_data_heapframes_size_8`
- `text\regex\pcre2_get_match_data_size_16`
- `text\regex\pcre2_get_match_data_size_32`
- `text\regex\pcre2_get_match_data_size_8`
- `text\regex\pcre2_match_data_create_16`
- `text\regex\pcre2_match_data_create_32`
- `text\regex\pcre2_match_data_create_8`
- `text\regex\pcre2_match_data_free_16`
- `text\regex\pcre2_match_data_free_32`
- `text\regex\pcre2_match_data_free_8`

### Finding matches

- `text\regex\pcre2_dfa_match_16`
- `text\regex\pcre2_dfa_match_32`
- `text\regex\pcre2_dfa_match_8`
- `text\regex\pcre2_jit_match_16`
- `text\regex\pcre2_jit_match_32`
- `text\regex\pcre2_jit_match_8`
- `text\regex\pcre2_match_16`
- `text\regex\pcre2_match_32`
- `text\regex\pcre2_match_8`
- `text\regex\pcre2_next_match_16`
- `text\regex\pcre2_next_match_32`
- `text\regex\pcre2_next_match_8`
- `text\regex\pcre2_regexec`

### Named groups

- `text\regex\pcre2_substring_copy_byname_16`
- `text\regex\pcre2_substring_copy_byname_32`
- `text\regex\pcre2_substring_copy_byname_8`
- `text\regex\pcre2_substring_get_byname_16`
- `text\regex\pcre2_substring_get_byname_32`
- `text\regex\pcre2_substring_get_byname_8`
- `text\regex\pcre2_substring_length_byname_16`
- `text\regex\pcre2_substring_length_byname_32`
- `text\regex\pcre2_substring_length_byname_8`
- `text\regex\pcre2_substring_nametable_scan_16`
- `text\regex\pcre2_substring_nametable_scan_32`
- `text\regex\pcre2_substring_nametable_scan_8`
- `text\regex\pcre2_substring_number_from_name_16`
- `text\regex\pcre2_substring_number_from_name_32`
- `text\regex\pcre2_substring_number_from_name_8`

<a id="purpose-replacement"></a>
## Replacement and splitting

Substitute applies a pattern and produces replacement text in an output buffer. Substitution callbacks can inspect or modify processing; compare result length with destination capacity.

- `text\regex\pcre2_set_substitute_callout_16`
- `text\regex\pcre2_set_substitute_callout_32`
- `text\regex\pcre2_set_substitute_callout_8`
- `text\regex\pcre2_set_substitute_case_callout_16`
- `text\regex\pcre2_set_substitute_case_callout_32`
- `text\regex\pcre2_set_substitute_case_callout_8`
- `text\regex\pcre2_substitute_16`
- `text\regex\pcre2_substitute_32`
- `text\regex\pcre2_substitute_8`

<a id="purpose-resources"></a>
## Contexts, memory and diagnostics

Compiled code, match data, contexts and JIT stacks have separate creation and release operations. Names sharing a base but differing in width suffix perform the same task on different code units.

### Compiled patterns and information

- `text\regex\pcre2_code_copy_16`
- `text\regex\pcre2_code_copy_32`
- `text\regex\pcre2_code_copy_8`
- `text\regex\pcre2_code_copy_with_tables_16`
- `text\regex\pcre2_code_copy_with_tables_32`
- `text\regex\pcre2_code_copy_with_tables_8`
- `text\regex\pcre2_code_free_16`
- `text\regex\pcre2_code_free_32`
- `text\regex\pcre2_code_free_8`
- `text\regex\pcre2_serialize_decode_16`
- `text\regex\pcre2_serialize_decode_32`
- `text\regex\pcre2_serialize_decode_8`
- `text\regex\pcre2_serialize_encode_16`
- `text\regex\pcre2_serialize_encode_32`
- `text\regex\pcre2_serialize_encode_8`
- `text\regex\pcre2_serialize_free_16`
- `text\regex\pcre2_serialize_free_32`
- `text\regex\pcre2_serialize_free_8`
- `text\regex\pcre2_serialize_get_number_of_codes_16`
- `text\regex\pcre2_serialize_get_number_of_codes_32`
- `text\regex\pcre2_serialize_get_number_of_codes_8`

### General contexts and limits

- `text\regex\pcre2_convert_context_copy_16`
- `text\regex\pcre2_convert_context_copy_32`
- `text\regex\pcre2_convert_context_copy_8`
- `text\regex\pcre2_convert_context_create_16`
- `text\regex\pcre2_convert_context_create_32`
- `text\regex\pcre2_convert_context_create_8`
- `text\regex\pcre2_convert_context_free_16`
- `text\regex\pcre2_convert_context_free_32`
- `text\regex\pcre2_convert_context_free_8`
- `text\regex\pcre2_general_context_copy_16`
- `text\regex\pcre2_general_context_copy_32`
- `text\regex\pcre2_general_context_copy_8`
- `text\regex\pcre2_general_context_create_16`
- `text\regex\pcre2_general_context_create_32`
- `text\regex\pcre2_general_context_create_8`
- `text\regex\pcre2_general_context_free_16`
- `text\regex\pcre2_general_context_free_32`
- `text\regex\pcre2_general_context_free_8`
- `text\regex\pcre2_maketables_16`
- `text\regex\pcre2_maketables_32`
- `text\regex\pcre2_maketables_8`
- `text\regex\pcre2_maketables_free_16`
- `text\regex\pcre2_maketables_free_32`
- `text\regex\pcre2_maketables_free_8`
- `text\regex\pcre2_set_bsr_16`
- `text\regex\pcre2_set_bsr_32`
- `text\regex\pcre2_set_bsr_8`
- `text\regex\pcre2_set_callout_16`
- `text\regex\pcre2_set_callout_32`
- `text\regex\pcre2_set_callout_8`
- `text\regex\pcre2_set_character_tables_16`
- `text\regex\pcre2_set_character_tables_32`
- `text\regex\pcre2_set_character_tables_8`
- `text\regex\pcre2_set_depth_limit_16`
- `text\regex\pcre2_set_depth_limit_32`
- `text\regex\pcre2_set_depth_limit_8`
- `text\regex\pcre2_set_glob_escape_16`
- `text\regex\pcre2_set_glob_escape_32`
- `text\regex\pcre2_set_glob_escape_8`
- `text\regex\pcre2_set_glob_separator_16`
- `text\regex\pcre2_set_glob_separator_32`
- `text\regex\pcre2_set_glob_separator_8`
- `text\regex\pcre2_set_heap_limit_16`
- `text\regex\pcre2_set_heap_limit_32`
- `text\regex\pcre2_set_heap_limit_8`
- `text\regex\pcre2_set_max_varlookbehind_16`
- `text\regex\pcre2_set_max_varlookbehind_32`
- `text\regex\pcre2_set_max_varlookbehind_8`
- `text\regex\pcre2_set_offset_limit_16`
- `text\regex\pcre2_set_offset_limit_32`
- `text\regex\pcre2_set_offset_limit_8`
- `text\regex\pcre2_set_optimize_16`
- `text\regex\pcre2_set_optimize_32`
- `text\regex\pcre2_set_optimize_8`
- `text\regex\pcre2_set_parens_nest_limit_16`
- `text\regex\pcre2_set_parens_nest_limit_32`
- `text\regex\pcre2_set_parens_nest_limit_8`
- `text\regex\pcre2_set_recursion_limit_16`
- `text\regex\pcre2_set_recursion_limit_32`
- `text\regex\pcre2_set_recursion_limit_8`
- `text\regex\pcre2_set_recursion_memory_management_16`
- `text\regex\pcre2_set_recursion_memory_management_32`
- `text\regex\pcre2_set_recursion_memory_management_8`

### JIT and stacks

- `text\regex\pcre2_jit_free_unused_memory_16`
- `text\regex\pcre2_jit_free_unused_memory_32`
- `text\regex\pcre2_jit_free_unused_memory_8`
- `text\regex\pcre2_jit_stack_assign_16`
- `text\regex\pcre2_jit_stack_assign_32`
- `text\regex\pcre2_jit_stack_assign_8`
- `text\regex\pcre2_jit_stack_create_16`
- `text\regex\pcre2_jit_stack_create_32`
- `text\regex\pcre2_jit_stack_create_8`
- `text\regex\pcre2_jit_stack_free_16`
- `text\regex\pcre2_jit_stack_free_32`
- `text\regex\pcre2_jit_stack_free_8`

### Callouts, substrings and diagnostics

- `text\regex\pcre2_callout_enumerate_16`
- `text\regex\pcre2_callout_enumerate_32`
- `text\regex\pcre2_callout_enumerate_8`
- `text\regex\pcre2_get_error_message_16`
- `text\regex\pcre2_get_error_message_32`
- `text\regex\pcre2_get_error_message_8`
- `text\regex\pcre2_get_mark_16`
- `text\regex\pcre2_get_mark_32`
- `text\regex\pcre2_get_mark_8`
- `text\regex\pcre2_get_ovector_count_16`
- `text\regex\pcre2_get_ovector_count_32`
- `text\regex\pcre2_get_ovector_count_8`
- `text\regex\pcre2_get_ovector_pointer_16`
- `text\regex\pcre2_get_ovector_pointer_32`
- `text\regex\pcre2_get_ovector_pointer_8`
- `text\regex\pcre2_get_startchar_16`
- `text\regex\pcre2_get_startchar_32`
- `text\regex\pcre2_get_startchar_8`
- `text\regex\pcre2_regcomp`
- `text\regex\pcre2_regerror`
- `text\regex\pcre2_regfree`
- `text\regex\pcre2_substring_copy_bynumber_16`
- `text\regex\pcre2_substring_copy_bynumber_32`
- `text\regex\pcre2_substring_copy_bynumber_8`
- `text\regex\pcre2_substring_free_16`
- `text\regex\pcre2_substring_free_32`
- `text\regex\pcre2_substring_free_8`
- `text\regex\pcre2_substring_get_bynumber_16`
- `text\regex\pcre2_substring_get_bynumber_32`
- `text\regex\pcre2_substring_get_bynumber_8`
- `text\regex\pcre2_substring_length_bynumber_16`
- `text\regex\pcre2_substring_length_bynumber_32`
- `text\regex\pcre2_substring_length_bynumber_8`
- `text\regex\pcre2_substring_list_free_16`
- `text\regex\pcre2_substring_list_free_32`
- `text\regex\pcre2_substring_list_free_8`
- `text\regex\pcre2_substring_list_get_16`
- `text\regex\pcre2_substring_list_get_32`
- `text\regex\pcre2_substring_list_get_8`

<a id="example-capi_0000e6895c02782f"></a>
#### Example: `text\regex\pcre2_get_ovector_count_8`

Inspect match data with room for three capture-offset pairs.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_knowledge_extra_pcre2\capi_0000e6895c02782f(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `arg1` | Non-null pcre2_match_data_8 created successfully by pcre2_match_data_create_8(3,NULL). |

Conditions of this example:

- Use the 8-bit PCRE2 profile consistently; free the match data with pcre2_match_data_free_8 after use.

The example check expects: `3`.

[LMX example](../../docs/core_catalog/bindings/knowledge_extra_pcre2.help.lmx#L44) · [LMX test](../../docs/core_catalog/bindings/knowledge_extra_pcre2.help.lmx#L61)

[All operator groups](../operators.en.md)
