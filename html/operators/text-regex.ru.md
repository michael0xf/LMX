# Регулярные выражения

Регулярные выражения — библиотека PCRE2.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `text\regex`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| PCRE2 | [Справка](../../docs/core_catalog/bindings/knowledge_extra_pcre2.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/text.lm2#L4846) | Компиляция и сопоставление регулярных выражений с явными контекстами, хранилищем результатов и шириной кодовой единицы. |

## Содержание

- [Подготовка шаблона](#purpose-patterns)
- [Поиск и сопоставление](#purpose-matching)
- [Замена и разбиение](#purpose-replacement)
- [Контексты, память и диагностика](#purpose-resources)

<a id="purpose-patterns"></a>
## Подготовка шаблона

PCRE2 сначала компилирует шаблон с выбранными параметрами. Суффиксы _8, _16 и _32 задают ширину кодовой единицы; контекст компиляции настраивает синтаксис, таблицы символов и ограничения.

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2`, `arg3` | В pcre2_compile: arg1 — шаблон, arg2 — его длина в кодовых единицах, arg3 — флаги компиляции. Суффикс _8/_16/_32 задаёт ширину кодовой единицы. |
| `arg4`, `arg5`, `arg6` | В pcre2_compile: arg4 получает код ошибки, arg5 — позицию ошибки, arg6 задаёт compile context. Create/copy/free контекста принимает соответствующий general/compile context в arg1. |
| `arg1`, `arg2`, `arg3` | Pattern_info получает code, код свойства и место результата (arg1–3); config — код свойства и место результата (arg1/arg2). Jit_compile получает code и флаги, а match_data_create_from_pattern — code и general context. |
| `arg1`, `arg2`, `arg3`, `arg4`, `arg5`, `arg6` | Pattern_convert получает исходный шаблон, длину и флаги (arg1–3), возвращает преобразованный шаблон и длину через arg4/arg5; arg6 — convert context. Set_* получает compile context и значение настройки либо callback. |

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
## Поиск и сопоставление

Сопоставление получает готовый шаблон, исходную строку и начальную позицию. Match data хранит пары смещений совпадения и захваченных групп; обычный и DFA-алгоритмы имеют разные наборы возможностей.

### Контекст и пределы поиска

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2` | У match_context_create arg1 — general context, у copy/free — match context. Set_match_limit получает match context в arg1 и предел шагов поиска в arg2. |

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

### Хранилище результатов поиска

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2` | У match_data_create arg1 — число пар смещений, arg2 — general context. Free и запросы размера принимают match data в arg1. |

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

### Поиск совпадений

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2`, `arg3`, `arg4`, `arg5` | В pcre2_match/dfa_match/jit_match: скомпилированный code, входная строка, её длина, начальная позиция и флаги поиска. Длина/позиция измеряются в кодовых единицах. |
| `arg6`, `arg7`, `arg8`, `arg9` | Arg6 — match data для результата, arg7 — match context. У dfa_match arg8/arg9 дополнительно задают целочисленный рабочий массив и его число элементов. |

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

### Именованные группы

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2`, `arg3`, `arg4` | У substring_*_byname arg1 — match data, arg2 — имя группы; copy/get возвращают текст через arg3 и длину через arg4. Nametable_scan использует code и имя, затем возвращает границы записей таблицы. |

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
## Замена и разбиение

Substitute применяет шаблон и формирует строку замены в выходном буфере. Обработчики substitution позволяют проверять или изменять процесс; длину результата сверяют с ёмкостью назначения.

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2`, `arg3`, `arg4`, `arg5`, `arg6`, `arg7` | В pcre2_substitute первые семь позиций совпадают с pcre2_match: code, вход, длина, начальная позиция, flags, match data и match context. |
| `arg8`, `arg9`, `arg10`, `arg11` | В pcre2_substitute arg8/arg9 — строка замены и её длина, arg10 — выходной буфер, arg11 — его ёмкость на входе и длина результата на выходе, в кодовых единицах. |
| `arg1`, `arg2`, `arg3` | В set_substitute_* arg1 — match context, arg2 — обработчик замены или регистра, arg3 — передаваемое ему пользовательское состояние. |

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
## Контексты, память и диагностика

Скомпилированный код, match data, контексты и JIT stack имеют отдельные операции создания и освобождения. Имена с одинаковой основой и разными суффиксами ширины выполняют одну задачу над разными кодовыми единицами.

### Скомпилированные шаблоны и сведения

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2`, `arg3`, `arg4`, `arg5` | Serialize_encode получает массив code, их число, места для байтов/размера и general context (arg1–5); decode — массив назначения, число, байты и context (arg1–4). |
| `arg1` | У code_copy/free arg1 — скомпилированный шаблон; у serialize_free/get_number_of_codes — сериализованные байты. |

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

### Общие контексты и ограничения

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2`, `arg3`, `arg4` | В set_* arg1 — соответствующий compile/match/general context, следующие позиции задают параметр или callback с его данными. General_context_create получает malloc, free и memory_data (arg1–3). |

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

### JIT и стеки

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2`, `arg3` | Jit_stack_create получает начальную/максимальную ёмкость и general context (arg1–3); jit_stack_assign — match context, callback выбора стека и его данные. Jit_stack_free принимает стек в arg1. |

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

### Обработчики, подстроки и диагностика

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2`, `arg3`, `arg4` | Substring_bynumber получает match data и номер группы, затем буфер/длину результата. Callout_enumerate получает code, callback и данные; get_error_message — код ошибки, буфер и ёмкость. |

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
#### Пример: `text\regex\pcre2_get_ovector_count_8`

Проверка хранилища результата, рассчитанного на три пары смещений захватов.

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

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg1` | Ненулевой `pcre2_match_data_8`, успешно созданный через `pcre2_match_data_create_8(3,NULL)`. |

Условия примера:

- Последовательно используйте 8-битный профиль PCRE2. После использования освободите данные совпадения через `pcre2_match_data_free_8`.

В проверке примера ожидается: `3`.

[Пример на LMX](../../docs/core_catalog/bindings/knowledge_extra_pcre2.help.lmx#L46) · [Тест на LMX](../../docs/core_catalog/bindings/knowledge_extra_pcre2.help.lmx#L62)

[Все группы операторов](../operators.ru.md)
