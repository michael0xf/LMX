# Регулярные выражения

Регулярные выражения — библиотека PCRE2.

[Все группы операторов](../operators.ru.md)

Группа: `text\regex`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| PCRE2 | [Справка](../../docs/core_catalog/bindings/knowledge_extra_pcre2.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3) | Компиляция и сопоставление регулярных выражений с явными контекстами, хранилищем результатов и шириной кодовой единицы. |

## Содержание

- [Подготовка шаблона](#purpose-patterns)
- [Поиск и сопоставление](#purpose-matching)
- [Замена и разбиение](#purpose-replacement)
- [Контексты, память и диагностика](#purpose-resources)

<a id="purpose-patterns"></a>
## Подготовка шаблона

PCRE2 сначала компилирует шаблон с выбранными параметрами. Суффиксы _8, _16 и _32 задают ширину кодовой единицы; контекст компиляции настраивает синтаксис, таблицы символов и ограничения.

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
## Поиск и сопоставление

Сопоставление получает готовый шаблон, исходную строку и начальную позицию. Match data хранит пары смещений совпадения и захваченных групп; обычный и DFA-алгоритмы имеют разные наборы возможностей.

### Контекст и пределы поиска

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

### Хранилище результатов поиска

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

### Поиск совпадений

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

### Именованные группы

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
## Замена и разбиение

Substitute применяет шаблон и формирует строку замены в выходном буфере. Обработчики substitution позволяют проверять или изменять процесс; длину результата сверяют с ёмкостью назначения.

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
## Контексты, память и диагностика

Скомпилированный код, match data, контексты и JIT stack имеют отдельные операции создания и освобождения. Имена с одинаковой основой и разными суффиксами ширины выполняют одну задачу над разными кодовыми единицами.

### Скомпилированные шаблоны и сведения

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

### Общие контексты и ограничения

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

### JIT и стеки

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

### Обработчики, подстроки и диагностика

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
#### Пример: `text\regex\pcre2_get_ovector_count_8`

Проверка хранилища результата, рассчитанного на три пары смещений захватов.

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

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg1` | Ненулевой `pcre2_match_data_8`, успешно созданный через `pcre2_match_data_create_8(3,NULL)`. |

Условия примера:

- Последовательно используйте 8-битный профиль PCRE2. После использования освободите данные совпадения через `pcre2_match_data_free_8`.

В проверке примера ожидается: `3`.

[Пример на LMX](../../docs/core_catalog/bindings/knowledge_extra_pcre2.help.lmx#L44) · [Тест на LMX](../../docs/core_catalog/bindings/knowledge_extra_pcre2.help.lmx#L61)

[Все группы операторов](../operators.ru.md)
