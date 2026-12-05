# Регулярные выражения

Регулярные выражения — библиотека PCRE2.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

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

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2`, `arg3` | В pcre2_compile: arg1 — шаблон, arg2 — его длина в кодовых единицах, arg3 — флаги компиляции. Суффикс _8/_16/_32 задаёт ширину кодовой единицы. |
| `arg4`, `arg5`, `arg6` | В pcre2_compile: arg4 получает код ошибки, arg5 — позицию ошибки, arg6 задаёт compile context. Create/copy/free контекста принимает соответствующий general/compile context в arg1. |
| `arg1`, `arg2`, `arg3` | Pattern_info получает code, код свойства и место результата (arg1–3); config — код свойства и место результата (arg1/arg2). Jit_compile получает code и флаги, а match_data_create_from_pattern — code и general context. |
| `arg1`, `arg2`, `arg3`, `arg4`, `arg5`, `arg6` | Pattern_convert получает исходный шаблон, длину и флаги (arg1–3), возвращает преобразованный шаблон и длину через arg4/arg5; arg6 — convert context. Set_* получает compile context и значение настройки либо callback. |

- [`text\regex\pcre2_compile_16`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L2328)
- [`text\regex\pcre2_compile_32`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L2345)
- [`text\regex\pcre2_compile_8`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L2362)
- [`text\regex\pcre2_compile_context_copy_16`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L2379)
- [`text\regex\pcre2_compile_context_copy_32`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L2391)
- [`text\regex\pcre2_compile_context_copy_8`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L2403)
- [`text\regex\pcre2_compile_context_create_16`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L2415)
- [`text\regex\pcre2_compile_context_create_32`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L2427)
- [`text\regex\pcre2_compile_context_create_8`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L2439)
- [`text\regex\pcre2_compile_context_free_16`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L2451)
- [`text\regex\pcre2_compile_context_free_32`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L2463)
- [`text\regex\pcre2_compile_context_free_8`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L2475)
- [`text\regex\pcre2_config_16`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L2487)
- [`text\regex\pcre2_config_32`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L2500)
- [`text\regex\pcre2_config_8`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L2513)
- [`text\regex\pcre2_converted_pattern_free_16`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L2634)
- [`text\regex\pcre2_converted_pattern_free_32`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L2646)
- [`text\regex\pcre2_converted_pattern_free_8`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L2658)
- [`text\regex\pcre2_jit_compile_16`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L3102)
- [`text\regex\pcre2_jit_compile_32`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L3115)
- [`text\regex\pcre2_jit_compile_8`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L3128)
- [`text\regex\pcre2_match_data_create_from_pattern_16`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L3627)
- [`text\regex\pcre2_match_data_create_from_pattern_32`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L3640)
- [`text\regex\pcre2_match_data_create_from_pattern_8`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L3653)
- [`text\regex\pcre2_pattern_convert_16`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L3744)
- [`text\regex\pcre2_pattern_convert_32`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L3761)
- [`text\regex\pcre2_pattern_convert_8`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L3778)
- [`text\regex\pcre2_pattern_info_16`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L3795)
- [`text\regex\pcre2_pattern_info_32`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L3809)
- [`text\regex\pcre2_pattern_info_8`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L3823)
- [`text\regex\pcre2_set_compile_extra_options_16`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L4179)
- [`text\regex\pcre2_set_compile_extra_options_32`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L4192)
- [`text\regex\pcre2_set_compile_extra_options_8`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L4205)
- [`text\regex\pcre2_set_compile_recursion_guard_16`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L4218)
- [`text\regex\pcre2_set_compile_recursion_guard_32`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L4232)
- [`text\regex\pcre2_set_compile_recursion_guard_8`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L4246)
- [`text\regex\pcre2_set_max_pattern_compiled_length_16`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L4455)
- [`text\regex\pcre2_set_max_pattern_compiled_length_32`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L4468)
- [`text\regex\pcre2_set_max_pattern_compiled_length_8`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L4481)
- [`text\regex\pcre2_set_max_pattern_length_16`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L4494)
- [`text\regex\pcre2_set_max_pattern_length_32`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L4507)
- [`text\regex\pcre2_set_max_pattern_length_8`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L4520)
- [`text\regex\pcre2_set_newline_16`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L4572)
- [`text\regex\pcre2_set_newline_32`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L4585)
- [`text\regex\pcre2_set_newline_8`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L4598)

<a id="purpose-matching"></a>
## Поиск и сопоставление

Сопоставление получает готовый шаблон, исходную строку и начальную позицию. Match data хранит пары смещений совпадения и захваченных групп; обычный и DFA-алгоритмы имеют разные наборы возможностей.

### Контекст и пределы поиска

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2` | У match_context_create arg1 — general context, у copy/free — match context. Set_match_limit получает match context в arg1 и предел шагов поиска в arg2. |

- [`text\regex\pcre2_match_context_copy_16`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L3480)
- [`text\regex\pcre2_match_context_copy_32`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L3492)
- [`text\regex\pcre2_match_context_copy_8`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L3504)
- [`text\regex\pcre2_match_context_create_16`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L3516)
- [`text\regex\pcre2_match_context_create_32`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L3528)
- [`text\regex\pcre2_match_context_create_8`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L3540)
- [`text\regex\pcre2_match_context_free_16`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L3552)
- [`text\regex\pcre2_match_context_free_32`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L3564)
- [`text\regex\pcre2_match_context_free_8`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L3576)
- [`text\regex\pcre2_set_match_limit_16`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L4416)
- [`text\regex\pcre2_set_match_limit_32`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L4429)
- [`text\regex\pcre2_set_match_limit_8`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L4442)

### Хранилище результатов поиска

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2` | У match_data_create arg1 — число пар смещений, arg2 — general context. Free и запросы размера принимают match data в arg1. |

- [`text\regex\pcre2_get_match_data_heapframes_size_16`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L2922)
- [`text\regex\pcre2_get_match_data_heapframes_size_32`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L2934)
- [`text\regex\pcre2_get_match_data_heapframes_size_8`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L2946)
- [`text\regex\pcre2_get_match_data_size_16`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L2958)
- [`text\regex\pcre2_get_match_data_size_32`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L2970)
- [`text\regex\pcre2_get_match_data_size_8`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L2982)
- [`text\regex\pcre2_match_data_create_16`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L3588)
- [`text\regex\pcre2_match_data_create_32`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L3601)
- [`text\regex\pcre2_match_data_create_8`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L3614)
- [`text\regex\pcre2_match_data_free_16`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L3666)
- [`text\regex\pcre2_match_data_free_32`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L3678)
- [`text\regex\pcre2_match_data_free_8`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L3690)

### Поиск совпадений

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2`, `arg3`, `arg4`, `arg5` | В pcre2_match/dfa_match/jit_match: скомпилированный code, входная строка, её длина, начальная позиция и флаги поиска. Длина/позиция измеряются в кодовых единицах. |
| `arg6`, `arg7`, `arg8`, `arg9` | Arg6 — match data для результата, arg7 — match context. У dfa_match arg8/arg9 дополнительно задают целочисленный рабочий массив и его число элементов. |

- [`text\regex\pcre2_dfa_match_16`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L2670)
- [`text\regex\pcre2_dfa_match_32`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L2690)
- [`text\regex\pcre2_dfa_match_8`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L2710)
- [`text\regex\pcre2_jit_match_16`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L3177)
- [`text\regex\pcre2_jit_match_32`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L3195)
- [`text\regex\pcre2_jit_match_8`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L3213)
- [`text\regex\pcre2_match_16`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L3426)
- [`text\regex\pcre2_match_32`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L3444)
- [`text\regex\pcre2_match_8`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L3462)
- [`text\regex\pcre2_next_match_16`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L3702)
- [`text\regex\pcre2_next_match_32`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L3716)
- [`text\regex\pcre2_next_match_8`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L3730)
- [`text\regex\pcre2_regexec`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L3866)

### Именованные группы

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2`, `arg3`, `arg4` | У substring_*_byname arg1 — match data, arg2 — имя группы; copy/get возвращают текст через arg3 и длину через arg4. Nametable_scan использует code и имя, затем возвращает границы записей таблицы. |

- [`text\regex\pcre2_substring_copy_byname_16`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L4962)
- [`text\regex\pcre2_substring_copy_byname_32`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L4977)
- [`text\regex\pcre2_substring_copy_byname_8`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L4992)
- [`text\regex\pcre2_substring_get_byname_16`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L5088)
- [`text\regex\pcre2_substring_get_byname_32`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L5103)
- [`text\regex\pcre2_substring_get_byname_8`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L5118)
- [`text\regex\pcre2_substring_length_byname_16`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L5178)
- [`text\regex\pcre2_substring_length_byname_32`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L5192)
- [`text\regex\pcre2_substring_length_byname_8`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L5206)
- [`text\regex\pcre2_substring_nametable_scan_16`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L5340)
- [`text\regex\pcre2_substring_nametable_scan_32`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L5355)
- [`text\regex\pcre2_substring_nametable_scan_8`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L5370)
- [`text\regex\pcre2_substring_number_from_name_16`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L5385)
- [`text\regex\pcre2_substring_number_from_name_32`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L5398)
- [`text\regex\pcre2_substring_number_from_name_8`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L5411)

<a id="purpose-replacement"></a>
## Замена и разбиение

Substitute применяет шаблон и формирует строку замены в выходном буфере. Обработчики substitution позволяют проверять или изменять процесс; длину результата сверяют с ёмкостью назначения.

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2`, `arg3`, `arg4`, `arg5`, `arg6`, `arg7` | В pcre2_substitute первые семь позиций совпадают с pcre2_match: code, вход, длина, начальная позиция, flags, match data и match context. |
| `arg8`, `arg9`, `arg10`, `arg11` | В pcre2_substitute arg8/arg9 — строка замены и её длина, arg10 — выходной буфер, arg11 — его ёмкость на входе и длина результата на выходе, в кодовых единицах. |
| `arg1`, `arg2`, `arg3` | В set_substitute_* arg1 — match context, arg2 — обработчик замены или регистра, arg3 — передаваемое ему пользовательское состояние. |

- [`text\regex\pcre2_set_substitute_callout_16`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L4812)
- [`text\regex\pcre2_set_substitute_callout_32`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L4826)
- [`text\regex\pcre2_set_substitute_callout_8`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L4840)
- [`text\regex\pcre2_set_substitute_case_callout_16`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L4854)
- [`text\regex\pcre2_set_substitute_case_callout_32`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L4868)
- [`text\regex\pcre2_set_substitute_case_callout_8`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L4882)
- [`text\regex\pcre2_substitute_16`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L4896)
- [`text\regex\pcre2_substitute_32`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L4918)
- [`text\regex\pcre2_substitute_8`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L4940)

<a id="purpose-resources"></a>
## Контексты, память и диагностика

Скомпилированный код, match data, контексты и JIT stack имеют отдельные операции создания и освобождения. Имена с одинаковой основой и разными суффиксами ширины выполняют одну задачу над разными кодовыми единицами.

### Скомпилированные шаблоны и сведения

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2`, `arg3`, `arg4`, `arg5` | Serialize_encode получает массив code, их число, места для байтов/размера и general context (arg1–5); decode — массив назначения, число, байты и context (arg1–4). |
| `arg1` | У code_copy/free arg1 — скомпилированный шаблон; у serialize_free/get_number_of_codes — сериализованные байты. |

- [`text\regex\pcre2_code_copy_16`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L2220)
- [`text\regex\pcre2_code_copy_32`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L2232)
- [`text\regex\pcre2_code_copy_8`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L2244)
- [`text\regex\pcre2_code_copy_with_tables_16`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L2256)
- [`text\regex\pcre2_code_copy_with_tables_32`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L2268)
- [`text\regex\pcre2_code_copy_with_tables_8`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L2280)
- [`text\regex\pcre2_code_free_16`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L2292)
- [`text\regex\pcre2_code_free_32`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L2304)
- [`text\regex\pcre2_code_free_8`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L2316)
- [`text\regex\pcre2_serialize_decode_16`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L3894)
- [`text\regex\pcre2_serialize_decode_32`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L3909)
- [`text\regex\pcre2_serialize_decode_8`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L3924)
- [`text\regex\pcre2_serialize_encode_16`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L3939)
- [`text\regex\pcre2_serialize_encode_32`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L3955)
- [`text\regex\pcre2_serialize_encode_8`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L3971)
- [`text\regex\pcre2_serialize_free_16`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L3987)
- [`text\regex\pcre2_serialize_free_32`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L3999)
- [`text\regex\pcre2_serialize_free_8`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L4011)
- [`text\regex\pcre2_serialize_get_number_of_codes_16`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L4023)
- [`text\regex\pcre2_serialize_get_number_of_codes_32`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L4035)
- [`text\regex\pcre2_serialize_get_number_of_codes_8`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L4047)

### Общие контексты и ограничения

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2`, `arg3`, `arg4` | В set_* arg1 — соответствующий compile/match/general context, следующие позиции задают параметр или callback с его данными. General_context_create получает malloc, free и memory_data (arg1–3). |

- [`text\regex\pcre2_convert_context_copy_16`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L2526)
- [`text\regex\pcre2_convert_context_copy_32`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L2538)
- [`text\regex\pcre2_convert_context_copy_8`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L2550)
- [`text\regex\pcre2_convert_context_create_16`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L2562)
- [`text\regex\pcre2_convert_context_create_32`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L2574)
- [`text\regex\pcre2_convert_context_create_8`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L2586)
- [`text\regex\pcre2_convert_context_free_16`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L2598)
- [`text\regex\pcre2_convert_context_free_32`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L2610)
- [`text\regex\pcre2_convert_context_free_8`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L2622)
- [`text\regex\pcre2_general_context_copy_16`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L2730)
- [`text\regex\pcre2_general_context_copy_32`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L2742)
- [`text\regex\pcre2_general_context_copy_8`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L2754)
- [`text\regex\pcre2_general_context_create_16`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L2766)
- [`text\regex\pcre2_general_context_create_32`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L2780)
- [`text\regex\pcre2_general_context_create_8`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L2794)
- [`text\regex\pcre2_general_context_free_16`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L2808)
- [`text\regex\pcre2_general_context_free_32`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L2820)
- [`text\regex\pcre2_general_context_free_8`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L2832)
- [`text\regex\pcre2_maketables_16`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L3351)
- [`text\regex\pcre2_maketables_32`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L3363)
- [`text\regex\pcre2_maketables_8`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L3375)
- [`text\regex\pcre2_maketables_free_16`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L3387)
- [`text\regex\pcre2_maketables_free_32`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L3400)
- [`text\regex\pcre2_maketables_free_8`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L3413)
- [`text\regex\pcre2_set_bsr_16`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L4059)
- [`text\regex\pcre2_set_bsr_32`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L4072)
- [`text\regex\pcre2_set_bsr_8`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L4085)
- [`text\regex\pcre2_set_callout_16`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L4098)
- [`text\regex\pcre2_set_callout_32`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L4112)
- [`text\regex\pcre2_set_callout_8`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L4126)
- [`text\regex\pcre2_set_character_tables_16`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L4140)
- [`text\regex\pcre2_set_character_tables_32`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L4153)
- [`text\regex\pcre2_set_character_tables_8`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L4166)
- [`text\regex\pcre2_set_depth_limit_16`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L4260)
- [`text\regex\pcre2_set_depth_limit_32`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L4273)
- [`text\regex\pcre2_set_depth_limit_8`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L4286)
- [`text\regex\pcre2_set_glob_escape_16`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L4299)
- [`text\regex\pcre2_set_glob_escape_32`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L4312)
- [`text\regex\pcre2_set_glob_escape_8`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L4325)
- [`text\regex\pcre2_set_glob_separator_16`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L4338)
- [`text\regex\pcre2_set_glob_separator_32`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L4351)
- [`text\regex\pcre2_set_glob_separator_8`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L4364)
- [`text\regex\pcre2_set_heap_limit_16`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L4377)
- [`text\regex\pcre2_set_heap_limit_32`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L4390)
- [`text\regex\pcre2_set_heap_limit_8`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L4403)
- [`text\regex\pcre2_set_max_varlookbehind_16`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L4533)
- [`text\regex\pcre2_set_max_varlookbehind_32`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L4546)
- [`text\regex\pcre2_set_max_varlookbehind_8`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L4559)
- [`text\regex\pcre2_set_offset_limit_16`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L4611)
- [`text\regex\pcre2_set_offset_limit_32`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L4624)
- [`text\regex\pcre2_set_offset_limit_8`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L4637)
- [`text\regex\pcre2_set_optimize_16`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L4650)
- [`text\regex\pcre2_set_optimize_32`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L4663)
- [`text\regex\pcre2_set_optimize_8`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L4676)
- [`text\regex\pcre2_set_parens_nest_limit_16`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L4689)
- [`text\regex\pcre2_set_parens_nest_limit_32`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L4702)
- [`text\regex\pcre2_set_parens_nest_limit_8`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L4715)
- [`text\regex\pcre2_set_recursion_limit_16`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L4728)
- [`text\regex\pcre2_set_recursion_limit_32`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L4741)
- [`text\regex\pcre2_set_recursion_limit_8`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L4754)
- [`text\regex\pcre2_set_recursion_memory_management_16`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L4767)
- [`text\regex\pcre2_set_recursion_memory_management_32`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L4782)
- [`text\regex\pcre2_set_recursion_memory_management_8`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L4797)

### JIT и стеки

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2`, `arg3` | Jit_stack_create получает начальную/максимальную ёмкость и general context (arg1–3); jit_stack_assign — match context, callback выбора стека и его данные. Jit_stack_free принимает стек в arg1. |

- [`text\regex\pcre2_jit_free_unused_memory_16`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L3141)
- [`text\regex\pcre2_jit_free_unused_memory_32`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L3153)
- [`text\regex\pcre2_jit_free_unused_memory_8`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L3165)
- [`text\regex\pcre2_jit_stack_assign_16`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L3231)
- [`text\regex\pcre2_jit_stack_assign_32`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L3245)
- [`text\regex\pcre2_jit_stack_assign_8`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L3259)
- [`text\regex\pcre2_jit_stack_create_16`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L3273)
- [`text\regex\pcre2_jit_stack_create_32`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L3287)
- [`text\regex\pcre2_jit_stack_create_8`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L3301)
- [`text\regex\pcre2_jit_stack_free_16`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L3315)
- [`text\regex\pcre2_jit_stack_free_32`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L3327)
- [`text\regex\pcre2_jit_stack_free_8`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L3339)

### Обработчики, подстроки и диагностика

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2`, `arg3`, `arg4` | Substring_bynumber получает match data и номер группы, затем буфер/длину результата. Callout_enumerate получает code, callback и данные; get_error_message — код ошибки, буфер и ёмкость. |

- [`text\regex\pcre2_callout_enumerate_16`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L2178)
- [`text\regex\pcre2_callout_enumerate_32`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L2192)
- [`text\regex\pcre2_callout_enumerate_8`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L2206)
- [`text\regex\pcre2_get_error_message_16`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L2844)
- [`text\regex\pcre2_get_error_message_32`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L2858)
- [`text\regex\pcre2_get_error_message_8`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L2872)
- [`text\regex\pcre2_get_mark_16`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L2886)
- [`text\regex\pcre2_get_mark_32`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L2898)
- [`text\regex\pcre2_get_mark_8`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L2910)
- [`text\regex\pcre2_get_ovector_count_16`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L2994)
- [`text\regex\pcre2_get_ovector_count_32`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L3006)
- [`text\regex\pcre2_get_ovector_count_8`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L3018)
- [`text\regex\pcre2_get_ovector_pointer_16`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L3030)
- [`text\regex\pcre2_get_ovector_pointer_32`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L3042)
- [`text\regex\pcre2_get_ovector_pointer_8`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L3054)
- [`text\regex\pcre2_get_startchar_16`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L3066)
- [`text\regex\pcre2_get_startchar_32`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L3078)
- [`text\regex\pcre2_get_startchar_8`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L3090)
- [`text\regex\pcre2_regcomp`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L3837)
- [`text\regex\pcre2_regerror`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L3851)
- [`text\regex\pcre2_regfree`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L3882)
- [`text\regex\pcre2_substring_copy_bynumber_16`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L5007)
- [`text\regex\pcre2_substring_copy_bynumber_32`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L5022)
- [`text\regex\pcre2_substring_copy_bynumber_8`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L5037)
- [`text\regex\pcre2_substring_free_16`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L5052)
- [`text\regex\pcre2_substring_free_32`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L5064)
- [`text\regex\pcre2_substring_free_8`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L5076)
- [`text\regex\pcre2_substring_get_bynumber_16`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L5133)
- [`text\regex\pcre2_substring_get_bynumber_32`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L5148)
- [`text\regex\pcre2_substring_get_bynumber_8`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L5163)
- [`text\regex\pcre2_substring_length_bynumber_16`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L5220)
- [`text\regex\pcre2_substring_length_bynumber_32`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L5234)
- [`text\regex\pcre2_substring_length_bynumber_8`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L5248)
- [`text\regex\pcre2_substring_list_free_16`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L5262)
- [`text\regex\pcre2_substring_list_free_32`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L5274)
- [`text\regex\pcre2_substring_list_free_8`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L5286)
- [`text\regex\pcre2_substring_list_get_16`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L5298)
- [`text\regex\pcre2_substring_list_get_32`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L5312)
- [`text\regex\pcre2_substring_list_get_8`](../../docs/core_catalog/bindings/knowledge_extra_pcre2.lm3#L5326)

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
