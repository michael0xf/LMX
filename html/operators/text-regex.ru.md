# Регулярные выражения

Регулярные выражения — библиотека PCRE2.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `text\regex`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| PCRE2 | [Справка](../../docs/core_catalog/bindings/knowledge_extra_pcre2.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/text.lm2#L4411) | Компиляция и сопоставление регулярных выражений с явными контекстами, хранилищем результатов и шириной кодовой единицы. |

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

- [`text\regex\pcre2_compile_16`](../../docs/core_catalog/bindings/text.lm2#L4482)
- [`text\regex\pcre2_compile_32`](../../docs/core_catalog/bindings/text.lm2#L4487)
- [`text\regex\pcre2_compile_8`](../../docs/core_catalog/bindings/text.lm2#L4492)
- [`text\regex\pcre2_compile_context_copy_16`](../../docs/core_catalog/bindings/text.lm2#L5354)
- [`text\regex\pcre2_compile_context_copy_32`](../../docs/core_catalog/bindings/text.lm2#L5359)
- [`text\regex\pcre2_compile_context_copy_8`](../../docs/core_catalog/bindings/text.lm2#L5364)
- [`text\regex\pcre2_compile_context_create_16`](../../docs/core_catalog/bindings/text.lm2#L5369)
- [`text\regex\pcre2_compile_context_create_32`](../../docs/core_catalog/bindings/text.lm2#L5374)
- [`text\regex\pcre2_compile_context_create_8`](../../docs/core_catalog/bindings/text.lm2#L5379)
- [`text\regex\pcre2_compile_context_free_16`](../../docs/core_catalog/bindings/text.lm2#L5384)
- [`text\regex\pcre2_compile_context_free_32`](../../docs/core_catalog/bindings/text.lm2#L5389)
- [`text\regex\pcre2_compile_context_free_8`](../../docs/core_catalog/bindings/text.lm2#L5394)
- [`text\regex\pcre2_config_16`](../../docs/core_catalog/bindings/text.lm2#L5273)
- [`text\regex\pcre2_config_32`](../../docs/core_catalog/bindings/text.lm2#L5278)
- [`text\regex\pcre2_config_8`](../../docs/core_catalog/bindings/text.lm2#L5283)
- [`text\regex\pcre2_converted_pattern_free_16`](../../docs/core_catalog/bindings/text.lm2#L5444)
- [`text\regex\pcre2_converted_pattern_free_32`](../../docs/core_catalog/bindings/text.lm2#L5449)
- [`text\regex\pcre2_converted_pattern_free_8`](../../docs/core_catalog/bindings/text.lm2#L5454)
- [`text\regex\pcre2_jit_compile_16`](../../docs/core_catalog/bindings/text.lm2#L4971)
- [`text\regex\pcre2_jit_compile_32`](../../docs/core_catalog/bindings/text.lm2#L4976)
- [`text\regex\pcre2_jit_compile_8`](../../docs/core_catalog/bindings/text.lm2#L4981)
- [`text\regex\pcre2_match_data_create_from_pattern_16`](../../docs/core_catalog/bindings/text.lm2#L5770)
- [`text\regex\pcre2_match_data_create_from_pattern_32`](../../docs/core_catalog/bindings/text.lm2#L5775)
- [`text\regex\pcre2_match_data_create_from_pattern_8`](../../docs/core_catalog/bindings/text.lm2#L5780)
- [`text\regex\pcre2_pattern_convert_16`](../../docs/core_catalog/bindings/text.lm2#L4497)
- [`text\regex\pcre2_pattern_convert_32`](../../docs/core_catalog/bindings/text.lm2#L4502)
- [`text\regex\pcre2_pattern_convert_8`](../../docs/core_catalog/bindings/text.lm2#L4507)
- [`text\regex\pcre2_pattern_info_16`](../../docs/core_catalog/bindings/text.lm2#L5174)
- [`text\regex\pcre2_pattern_info_32`](../../docs/core_catalog/bindings/text.lm2#L5179)
- [`text\regex\pcre2_pattern_info_8`](../../docs/core_catalog/bindings/text.lm2#L5184)
- [`text\regex\pcre2_set_compile_extra_options_16`](../../docs/core_catalog/bindings/text.lm2#L5001)
- [`text\regex\pcre2_set_compile_extra_options_32`](../../docs/core_catalog/bindings/text.lm2#L5006)
- [`text\regex\pcre2_set_compile_extra_options_8`](../../docs/core_catalog/bindings/text.lm2#L5011)
- [`text\regex\pcre2_set_compile_recursion_guard_16`](../../docs/core_catalog/bindings/text.lm2#L4638)
- [`text\regex\pcre2_set_compile_recursion_guard_32`](../../docs/core_catalog/bindings/text.lm2#L4643)
- [`text\regex\pcre2_set_compile_recursion_guard_8`](../../docs/core_catalog/bindings/text.lm2#L4648)
- [`text\regex\pcre2_set_max_pattern_compiled_length_16`](../../docs/core_catalog/bindings/text.lm2#L4919)
- [`text\regex\pcre2_set_max_pattern_compiled_length_32`](../../docs/core_catalog/bindings/text.lm2#L4924)
- [`text\regex\pcre2_set_max_pattern_compiled_length_8`](../../docs/core_catalog/bindings/text.lm2#L4929)
- [`text\regex\pcre2_set_max_pattern_length_16`](../../docs/core_catalog/bindings/text.lm2#L4934)
- [`text\regex\pcre2_set_max_pattern_length_32`](../../docs/core_catalog/bindings/text.lm2#L4939)
- [`text\regex\pcre2_set_max_pattern_length_8`](../../docs/core_catalog/bindings/text.lm2#L4944)
- [`text\regex\pcre2_set_newline_16`](../../docs/core_catalog/bindings/text.lm2#L5106)
- [`text\regex\pcre2_set_newline_32`](../../docs/core_catalog/bindings/text.lm2#L5111)
- [`text\regex\pcre2_set_newline_8`](../../docs/core_catalog/bindings/text.lm2#L5116)

<a id="purpose-matching"></a>
## Поиск и сопоставление

Сопоставление получает готовый шаблон, исходную строку и начальную позицию. Match data хранит пары смещений совпадения и захваченных групп; обычный и DFA-алгоритмы имеют разные наборы возможностей.

### Контекст и пределы поиска

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2` | У match_context_create arg1 — general context, у copy/free — match context. Set_match_limit получает match context в arg1 и предел шагов поиска в arg2. |

- [`text\regex\pcre2_match_context_copy_16`](../../docs/core_catalog/bindings/text.lm2#L5624)
- [`text\regex\pcre2_match_context_copy_32`](../../docs/core_catalog/bindings/text.lm2#L5629)
- [`text\regex\pcre2_match_context_copy_8`](../../docs/core_catalog/bindings/text.lm2#L5634)
- [`text\regex\pcre2_match_context_create_16`](../../docs/core_catalog/bindings/text.lm2#L5639)
- [`text\regex\pcre2_match_context_create_32`](../../docs/core_catalog/bindings/text.lm2#L5644)
- [`text\regex\pcre2_match_context_create_8`](../../docs/core_catalog/bindings/text.lm2#L5649)
- [`text\regex\pcre2_match_context_free_16`](../../docs/core_catalog/bindings/text.lm2#L5654)
- [`text\regex\pcre2_match_context_free_32`](../../docs/core_catalog/bindings/text.lm2#L5659)
- [`text\regex\pcre2_match_context_free_8`](../../docs/core_catalog/bindings/text.lm2#L5664)
- [`text\regex\pcre2_set_match_limit_16`](../../docs/core_catalog/bindings/text.lm2#L5076)
- [`text\regex\pcre2_set_match_limit_32`](../../docs/core_catalog/bindings/text.lm2#L5081)
- [`text\regex\pcre2_set_match_limit_8`](../../docs/core_catalog/bindings/text.lm2#L5086)

### Хранилище результатов поиска

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2` | У match_data_create arg1 — число пар смещений, arg2 — general context. Free и запросы размера принимают match data в arg1. |

- [`text\regex\pcre2_get_match_data_heapframes_size_16`](../../docs/core_catalog/bindings/text.lm2#L5504)
- [`text\regex\pcre2_get_match_data_heapframes_size_32`](../../docs/core_catalog/bindings/text.lm2#L5509)
- [`text\regex\pcre2_get_match_data_heapframes_size_8`](../../docs/core_catalog/bindings/text.lm2#L5514)
- [`text\regex\pcre2_get_match_data_size_16`](../../docs/core_catalog/bindings/text.lm2#L5519)
- [`text\regex\pcre2_get_match_data_size_32`](../../docs/core_catalog/bindings/text.lm2#L5524)
- [`text\regex\pcre2_get_match_data_size_8`](../../docs/core_catalog/bindings/text.lm2#L5529)
- [`text\regex\pcre2_match_data_create_16`](../../docs/core_catalog/bindings/text.lm2#L5288)
- [`text\regex\pcre2_match_data_create_32`](../../docs/core_catalog/bindings/text.lm2#L5293)
- [`text\regex\pcre2_match_data_create_8`](../../docs/core_catalog/bindings/text.lm2#L5298)
- [`text\regex\pcre2_match_data_free_16`](../../docs/core_catalog/bindings/text.lm2#L5669)
- [`text\regex\pcre2_match_data_free_32`](../../docs/core_catalog/bindings/text.lm2#L5674)
- [`text\regex\pcre2_match_data_free_8`](../../docs/core_catalog/bindings/text.lm2#L5679)

### Поиск совпадений

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2`, `arg3`, `arg4`, `arg5` | В pcre2_match/dfa_match/jit_match: скомпилированный code, входная строка, её длина, начальная позиция и флаги поиска. Длина/позиция измеряются в кодовых единицах. |
| `arg6`, `arg7`, `arg8`, `arg9` | Arg6 — match data для результата, arg7 — match context. У dfa_match arg8/arg9 дополнительно задают целочисленный рабочий массив и его число элементов. |

- [`text\regex\pcre2_dfa_match_16`](../../docs/core_catalog/bindings/text.lm2#L4869)
- [`text\regex\pcre2_dfa_match_32`](../../docs/core_catalog/bindings/text.lm2#L4874)
- [`text\regex\pcre2_dfa_match_8`](../../docs/core_catalog/bindings/text.lm2#L4879)
- [`text\regex\pcre2_jit_match_16`](../../docs/core_catalog/bindings/text.lm2#L4794)
- [`text\regex\pcre2_jit_match_32`](../../docs/core_catalog/bindings/text.lm2#L4799)
- [`text\regex\pcre2_jit_match_8`](../../docs/core_catalog/bindings/text.lm2#L4804)
- [`text\regex\pcre2_match_16`](../../docs/core_catalog/bindings/text.lm2#L4809)
- [`text\regex\pcre2_match_32`](../../docs/core_catalog/bindings/text.lm2#L4814)
- [`text\regex\pcre2_match_8`](../../docs/core_catalog/bindings/text.lm2#L4819)
- [`text\regex\pcre2_next_match_16`](../../docs/core_catalog/bindings/text.lm2#L5807)
- [`text\regex\pcre2_next_match_32`](../../docs/core_catalog/bindings/text.lm2#L5812)
- [`text\regex\pcre2_next_match_8`](../../docs/core_catalog/bindings/text.lm2#L5817)
- [`text\regex\pcre2_regexec`](../../docs/core_catalog/bindings/text.lm2#L4907)

### Именованные группы

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2`, `arg3`, `arg4` | У substring_*_byname arg1 — match data, arg2 — имя группы; copy/get возвращают текст через arg3 и длину через arg4. Nametable_scan использует code и имя, затем возвращает границы записей таблицы. |

- [`text\regex\pcre2_substring_copy_byname_16`](../../docs/core_catalog/bindings/text.lm2#L4714)
- [`text\regex\pcre2_substring_copy_byname_32`](../../docs/core_catalog/bindings/text.lm2#L4719)
- [`text\regex\pcre2_substring_copy_byname_8`](../../docs/core_catalog/bindings/text.lm2#L4724)
- [`text\regex\pcre2_substring_get_byname_16`](../../docs/core_catalog/bindings/text.lm2#L4729)
- [`text\regex\pcre2_substring_get_byname_32`](../../docs/core_catalog/bindings/text.lm2#L4734)
- [`text\regex\pcre2_substring_get_byname_8`](../../docs/core_catalog/bindings/text.lm2#L4739)
- [`text\regex\pcre2_substring_length_byname_16`](../../docs/core_catalog/bindings/text.lm2#L4767)
- [`text\regex\pcre2_substring_length_byname_32`](../../docs/core_catalog/bindings/text.lm2#L4772)
- [`text\regex\pcre2_substring_length_byname_8`](../../docs/core_catalog/bindings/text.lm2#L4777)
- [`text\regex\pcre2_substring_nametable_scan_16`](../../docs/core_catalog/bindings/text.lm2#L4744)
- [`text\regex\pcre2_substring_nametable_scan_32`](../../docs/core_catalog/bindings/text.lm2#L4749)
- [`text\regex\pcre2_substring_nametable_scan_8`](../../docs/core_catalog/bindings/text.lm2#L4754)
- [`text\regex\pcre2_substring_number_from_name_16`](../../docs/core_catalog/bindings/text.lm2#L4690)
- [`text\regex\pcre2_substring_number_from_name_32`](../../docs/core_catalog/bindings/text.lm2#L4695)
- [`text\regex\pcre2_substring_number_from_name_8`](../../docs/core_catalog/bindings/text.lm2#L4700)

<a id="purpose-replacement"></a>
## Замена и разбиение

Substitute применяет шаблон и формирует строку замены в выходном буфере. Обработчики substitution позволяют проверять или изменять процесс; длину результата сверяют с ёмкостью назначения.

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2`, `arg3`, `arg4`, `arg5`, `arg6`, `arg7` | В pcre2_substitute первые семь позиций совпадают с pcre2_match: code, вход, длина, начальная позиция, flags, match data и match context. |
| `arg8`, `arg9`, `arg10`, `arg11` | В pcre2_substitute arg8/arg9 — строка замены и её длина, arg10 — выходной буфер, arg11 — его ёмкость на входе и длина результата на выходе, в кодовых единицах. |
| `arg1`, `arg2`, `arg3` | В set_substitute_* arg1 — match context, arg2 — обработчик замены или регистра, arg3 — передаваемое ему пользовательское состояние. |

- [`text\regex\pcre2_set_substitute_callout_16`](../../docs/core_catalog/bindings/text.lm2#L4653)
- [`text\regex\pcre2_set_substitute_callout_32`](../../docs/core_catalog/bindings/text.lm2#L4658)
- [`text\regex\pcre2_set_substitute_callout_8`](../../docs/core_catalog/bindings/text.lm2#L4663)
- [`text\regex\pcre2_set_substitute_case_callout_16`](../../docs/core_catalog/bindings/text.lm2#L4668)
- [`text\regex\pcre2_set_substitute_case_callout_32`](../../docs/core_catalog/bindings/text.lm2#L4673)
- [`text\regex\pcre2_set_substitute_case_callout_8`](../../docs/core_catalog/bindings/text.lm2#L4678)
- [`text\regex\pcre2_substitute_16`](../../docs/core_catalog/bindings/text.lm2#L4840)
- [`text\regex\pcre2_substitute_32`](../../docs/core_catalog/bindings/text.lm2#L4845)
- [`text\regex\pcre2_substitute_8`](../../docs/core_catalog/bindings/text.lm2#L4850)

<a id="purpose-resources"></a>
## Контексты, память и диагностика

Скомпилированный код, match data, контексты и JIT stack имеют отдельные операции создания и освобождения. Имена с одинаковой основой и разными суффиксами ширины выполняют одну задачу над разными кодовыми единицами.

### Скомпилированные шаблоны и сведения

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2`, `arg3`, `arg4`, `arg5` | Serialize_encode получает массив code, их число, места для байтов/размера и general context (arg1–5); decode — массив назначения, число, байты и context (arg1–4). |
| `arg1` | У code_copy/free arg1 — скомпилированный шаблон; у serialize_free/get_number_of_codes — сериализованные байты. |

- [`text\regex\pcre2_code_copy_16`](../../docs/core_catalog/bindings/text.lm2#L5309)
- [`text\regex\pcre2_code_copy_32`](../../docs/core_catalog/bindings/text.lm2#L5314)
- [`text\regex\pcre2_code_copy_8`](../../docs/core_catalog/bindings/text.lm2#L5319)
- [`text\regex\pcre2_code_copy_with_tables_16`](../../docs/core_catalog/bindings/text.lm2#L5324)
- [`text\regex\pcre2_code_copy_with_tables_32`](../../docs/core_catalog/bindings/text.lm2#L5329)
- [`text\regex\pcre2_code_copy_with_tables_8`](../../docs/core_catalog/bindings/text.lm2#L5334)
- [`text\regex\pcre2_code_free_16`](../../docs/core_catalog/bindings/text.lm2#L5339)
- [`text\regex\pcre2_code_free_32`](../../docs/core_catalog/bindings/text.lm2#L5344)
- [`text\regex\pcre2_code_free_8`](../../docs/core_catalog/bindings/text.lm2#L5349)
- [`text\regex\pcre2_serialize_decode_16`](../../docs/core_catalog/bindings/text.lm2#L4546)
- [`text\regex\pcre2_serialize_decode_32`](../../docs/core_catalog/bindings/text.lm2#L4551)
- [`text\regex\pcre2_serialize_decode_8`](../../docs/core_catalog/bindings/text.lm2#L4556)
- [`text\regex\pcre2_serialize_encode_16`](../../docs/core_catalog/bindings/text.lm2#L4522)
- [`text\regex\pcre2_serialize_encode_32`](../../docs/core_catalog/bindings/text.lm2#L4527)
- [`text\regex\pcre2_serialize_encode_8`](../../docs/core_catalog/bindings/text.lm2#L4532)
- [`text\regex\pcre2_serialize_free_16`](../../docs/core_catalog/bindings/text.lm2#L5689)
- [`text\regex\pcre2_serialize_free_32`](../../docs/core_catalog/bindings/text.lm2#L5694)
- [`text\regex\pcre2_serialize_free_8`](../../docs/core_catalog/bindings/text.lm2#L5699)
- [`text\regex\pcre2_serialize_get_number_of_codes_16`](../../docs/core_catalog/bindings/text.lm2#L5704)
- [`text\regex\pcre2_serialize_get_number_of_codes_32`](../../docs/core_catalog/bindings/text.lm2#L5709)
- [`text\regex\pcre2_serialize_get_number_of_codes_8`](../../docs/core_catalog/bindings/text.lm2#L5714)

### Общие контексты и ограничения

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2`, `arg3`, `arg4` | В set_* arg1 — соответствующий compile/match/general context, следующие позиции задают параметр или callback с его данными. General_context_create получает malloc, free и memory_data (arg1–3). |

- [`text\regex\pcre2_convert_context_copy_16`](../../docs/core_catalog/bindings/text.lm2#L5399)
- [`text\regex\pcre2_convert_context_copy_32`](../../docs/core_catalog/bindings/text.lm2#L5404)
- [`text\regex\pcre2_convert_context_copy_8`](../../docs/core_catalog/bindings/text.lm2#L5409)
- [`text\regex\pcre2_convert_context_create_16`](../../docs/core_catalog/bindings/text.lm2#L5414)
- [`text\regex\pcre2_convert_context_create_32`](../../docs/core_catalog/bindings/text.lm2#L5419)
- [`text\regex\pcre2_convert_context_create_8`](../../docs/core_catalog/bindings/text.lm2#L5424)
- [`text\regex\pcre2_convert_context_free_16`](../../docs/core_catalog/bindings/text.lm2#L5429)
- [`text\regex\pcre2_convert_context_free_32`](../../docs/core_catalog/bindings/text.lm2#L5434)
- [`text\regex\pcre2_convert_context_free_8`](../../docs/core_catalog/bindings/text.lm2#L5439)
- [`text\regex\pcre2_general_context_copy_16`](../../docs/core_catalog/bindings/text.lm2#L5459)
- [`text\regex\pcre2_general_context_copy_32`](../../docs/core_catalog/bindings/text.lm2#L5464)
- [`text\regex\pcre2_general_context_copy_8`](../../docs/core_catalog/bindings/text.lm2#L5469)
- [`text\regex\pcre2_general_context_create_16`](../../docs/core_catalog/bindings/text.lm2#L4456)
- [`text\regex\pcre2_general_context_create_32`](../../docs/core_catalog/bindings/text.lm2#L4461)
- [`text\regex\pcre2_general_context_create_8`](../../docs/core_catalog/bindings/text.lm2#L4466)
- [`text\regex\pcre2_general_context_free_16`](../../docs/core_catalog/bindings/text.lm2#L5474)
- [`text\regex\pcre2_general_context_free_32`](../../docs/core_catalog/bindings/text.lm2#L5479)
- [`text\regex\pcre2_general_context_free_8`](../../docs/core_catalog/bindings/text.lm2#L5484)
- [`text\regex\pcre2_maketables_16`](../../docs/core_catalog/bindings/text.lm2#L5609)
- [`text\regex\pcre2_maketables_32`](../../docs/core_catalog/bindings/text.lm2#L5614)
- [`text\regex\pcre2_maketables_8`](../../docs/core_catalog/bindings/text.lm2#L5619)
- [`text\regex\pcre2_maketables_free_16`](../../docs/core_catalog/bindings/text.lm2#L5755)
- [`text\regex\pcre2_maketables_free_32`](../../docs/core_catalog/bindings/text.lm2#L5760)
- [`text\regex\pcre2_maketables_free_8`](../../docs/core_catalog/bindings/text.lm2#L5765)
- [`text\regex\pcre2_set_bsr_16`](../../docs/core_catalog/bindings/text.lm2#L4986)
- [`text\regex\pcre2_set_bsr_32`](../../docs/core_catalog/bindings/text.lm2#L4991)
- [`text\regex\pcre2_set_bsr_8`](../../docs/core_catalog/bindings/text.lm2#L4996)
- [`text\regex\pcre2_set_callout_16`](../../docs/core_catalog/bindings/text.lm2#L4623)
- [`text\regex\pcre2_set_callout_32`](../../docs/core_catalog/bindings/text.lm2#L4628)
- [`text\regex\pcre2_set_callout_8`](../../docs/core_catalog/bindings/text.lm2#L4633)
- [`text\regex\pcre2_set_character_tables_16`](../../docs/core_catalog/bindings/text.lm2#L5785)
- [`text\regex\pcre2_set_character_tables_32`](../../docs/core_catalog/bindings/text.lm2#L5790)
- [`text\regex\pcre2_set_character_tables_8`](../../docs/core_catalog/bindings/text.lm2#L5795)
- [`text\regex\pcre2_set_depth_limit_16`](../../docs/core_catalog/bindings/text.lm2#L5016)
- [`text\regex\pcre2_set_depth_limit_32`](../../docs/core_catalog/bindings/text.lm2#L5021)
- [`text\regex\pcre2_set_depth_limit_8`](../../docs/core_catalog/bindings/text.lm2#L5026)
- [`text\regex\pcre2_set_glob_escape_16`](../../docs/core_catalog/bindings/text.lm2#L5031)
- [`text\regex\pcre2_set_glob_escape_32`](../../docs/core_catalog/bindings/text.lm2#L5036)
- [`text\regex\pcre2_set_glob_escape_8`](../../docs/core_catalog/bindings/text.lm2#L5041)
- [`text\regex\pcre2_set_glob_separator_16`](../../docs/core_catalog/bindings/text.lm2#L5046)
- [`text\regex\pcre2_set_glob_separator_32`](../../docs/core_catalog/bindings/text.lm2#L5051)
- [`text\regex\pcre2_set_glob_separator_8`](../../docs/core_catalog/bindings/text.lm2#L5056)
- [`text\regex\pcre2_set_heap_limit_16`](../../docs/core_catalog/bindings/text.lm2#L5061)
- [`text\regex\pcre2_set_heap_limit_32`](../../docs/core_catalog/bindings/text.lm2#L5066)
- [`text\regex\pcre2_set_heap_limit_8`](../../docs/core_catalog/bindings/text.lm2#L5071)
- [`text\regex\pcre2_set_max_varlookbehind_16`](../../docs/core_catalog/bindings/text.lm2#L5091)
- [`text\regex\pcre2_set_max_varlookbehind_32`](../../docs/core_catalog/bindings/text.lm2#L5096)
- [`text\regex\pcre2_set_max_varlookbehind_8`](../../docs/core_catalog/bindings/text.lm2#L5101)
- [`text\regex\pcre2_set_offset_limit_16`](../../docs/core_catalog/bindings/text.lm2#L4949)
- [`text\regex\pcre2_set_offset_limit_32`](../../docs/core_catalog/bindings/text.lm2#L4954)
- [`text\regex\pcre2_set_offset_limit_8`](../../docs/core_catalog/bindings/text.lm2#L4959)
- [`text\regex\pcre2_set_optimize_16`](../../docs/core_catalog/bindings/text.lm2#L5121)
- [`text\regex\pcre2_set_optimize_32`](../../docs/core_catalog/bindings/text.lm2#L5126)
- [`text\regex\pcre2_set_optimize_8`](../../docs/core_catalog/bindings/text.lm2#L5131)
- [`text\regex\pcre2_set_parens_nest_limit_16`](../../docs/core_catalog/bindings/text.lm2#L5136)
- [`text\regex\pcre2_set_parens_nest_limit_32`](../../docs/core_catalog/bindings/text.lm2#L5141)
- [`text\regex\pcre2_set_parens_nest_limit_8`](../../docs/core_catalog/bindings/text.lm2#L5146)
- [`text\regex\pcre2_set_recursion_limit_16`](../../docs/core_catalog/bindings/text.lm2#L5151)
- [`text\regex\pcre2_set_recursion_limit_32`](../../docs/core_catalog/bindings/text.lm2#L5156)
- [`text\regex\pcre2_set_recursion_limit_8`](../../docs/core_catalog/bindings/text.lm2#L5161)
- [`text\regex\pcre2_set_recursion_memory_management_16`](../../docs/core_catalog/bindings/text.lm2#L4570)
- [`text\regex\pcre2_set_recursion_memory_management_32`](../../docs/core_catalog/bindings/text.lm2#L4575)
- [`text\regex\pcre2_set_recursion_memory_management_8`](../../docs/core_catalog/bindings/text.lm2#L4580)

### JIT и стеки

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2`, `arg3` | Jit_stack_create получает начальную/максимальную ёмкость и general context (arg1–3); jit_stack_assign — match context, callback выбора стека и его данные. Jit_stack_free принимает стек в arg1. |

- [`text\regex\pcre2_jit_free_unused_memory_16`](../../docs/core_catalog/bindings/text.lm2#L5579)
- [`text\regex\pcre2_jit_free_unused_memory_32`](../../docs/core_catalog/bindings/text.lm2#L5584)
- [`text\regex\pcre2_jit_free_unused_memory_8`](../../docs/core_catalog/bindings/text.lm2#L5589)
- [`text\regex\pcre2_jit_stack_assign_16`](../../docs/core_catalog/bindings/text.lm2#L4608)
- [`text\regex\pcre2_jit_stack_assign_32`](../../docs/core_catalog/bindings/text.lm2#L4613)
- [`text\regex\pcre2_jit_stack_assign_8`](../../docs/core_catalog/bindings/text.lm2#L4618)
- [`text\regex\pcre2_jit_stack_create_16`](../../docs/core_catalog/bindings/text.lm2#L5251)
- [`text\regex\pcre2_jit_stack_create_32`](../../docs/core_catalog/bindings/text.lm2#L5256)
- [`text\regex\pcre2_jit_stack_create_8`](../../docs/core_catalog/bindings/text.lm2#L5261)
- [`text\regex\pcre2_jit_stack_free_16`](../../docs/core_catalog/bindings/text.lm2#L5594)
- [`text\regex\pcre2_jit_stack_free_32`](../../docs/core_catalog/bindings/text.lm2#L5599)
- [`text\regex\pcre2_jit_stack_free_8`](../../docs/core_catalog/bindings/text.lm2#L5604)

### Обработчики, подстроки и диагностика

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2`, `arg3`, `arg4` | Substring_bynumber получает match data и номер группы, затем буфер/длину результата. Callout_enumerate получает code, callback и данные; get_error_message — код ошибки, буфер и ёмкость. |

- [`text\regex\pcre2_callout_enumerate_16`](../../docs/core_catalog/bindings/text.lm2#L4593)
- [`text\regex\pcre2_callout_enumerate_32`](../../docs/core_catalog/bindings/text.lm2#L4598)
- [`text\regex\pcre2_callout_enumerate_8`](../../docs/core_catalog/bindings/text.lm2#L4603)
- [`text\regex\pcre2_get_error_message_16`](../../docs/core_catalog/bindings/text.lm2#L4433)
- [`text\regex\pcre2_get_error_message_32`](../../docs/core_catalog/bindings/text.lm2#L4438)
- [`text\regex\pcre2_get_error_message_8`](../../docs/core_catalog/bindings/text.lm2#L4443)
- [`text\regex\pcre2_get_mark_16`](../../docs/core_catalog/bindings/text.lm2#L5489)
- [`text\regex\pcre2_get_mark_32`](../../docs/core_catalog/bindings/text.lm2#L5494)
- [`text\regex\pcre2_get_mark_8`](../../docs/core_catalog/bindings/text.lm2#L5499)
- [`text\regex\pcre2_get_ovector_count_16`](../../docs/core_catalog/bindings/text.lm2#L5534)
- [`text\regex\pcre2_get_ovector_count_32`](../../docs/core_catalog/bindings/text.lm2#L5539)
- [`text\regex\pcre2_get_ovector_count_8`](../../docs/core_catalog/bindings/text.lm2#L5544)
- [`text\regex\pcre2_get_ovector_pointer_16`](../../docs/core_catalog/bindings/text.lm2#L5549)
- [`text\regex\pcre2_get_ovector_pointer_32`](../../docs/core_catalog/bindings/text.lm2#L5554)
- [`text\regex\pcre2_get_ovector_pointer_8`](../../docs/core_catalog/bindings/text.lm2#L5559)
- [`text\regex\pcre2_get_startchar_16`](../../docs/core_catalog/bindings/text.lm2#L5564)
- [`text\regex\pcre2_get_startchar_32`](../../docs/core_catalog/bindings/text.lm2#L5569)
- [`text\regex\pcre2_get_startchar_8`](../../docs/core_catalog/bindings/text.lm2#L5574)
- [`text\regex\pcre2_regcomp`](../../docs/core_catalog/bindings/text.lm2#L4892)
- [`text\regex\pcre2_regerror`](../../docs/core_catalog/bindings/text.lm2#L4420)
- [`text\regex\pcre2_regfree`](../../docs/core_catalog/bindings/text.lm2#L5684)
- [`text\regex\pcre2_substring_copy_bynumber_16`](../../docs/core_catalog/bindings/text.lm2#L5213)
- [`text\regex\pcre2_substring_copy_bynumber_32`](../../docs/core_catalog/bindings/text.lm2#L5218)
- [`text\regex\pcre2_substring_copy_bynumber_8`](../../docs/core_catalog/bindings/text.lm2#L5223)
- [`text\regex\pcre2_substring_free_16`](../../docs/core_catalog/bindings/text.lm2#L5719)
- [`text\regex\pcre2_substring_free_32`](../../docs/core_catalog/bindings/text.lm2#L5724)
- [`text\regex\pcre2_substring_free_8`](../../docs/core_catalog/bindings/text.lm2#L5729)
- [`text\regex\pcre2_substring_get_bynumber_16`](../../docs/core_catalog/bindings/text.lm2#L5228)
- [`text\regex\pcre2_substring_get_bynumber_32`](../../docs/core_catalog/bindings/text.lm2#L5233)
- [`text\regex\pcre2_substring_get_bynumber_8`](../../docs/core_catalog/bindings/text.lm2#L5238)
- [`text\regex\pcre2_substring_length_bynumber_16`](../../docs/core_catalog/bindings/text.lm2#L5189)
- [`text\regex\pcre2_substring_length_bynumber_32`](../../docs/core_catalog/bindings/text.lm2#L5194)
- [`text\regex\pcre2_substring_length_bynumber_8`](../../docs/core_catalog/bindings/text.lm2#L5199)
- [`text\regex\pcre2_substring_list_free_16`](../../docs/core_catalog/bindings/text.lm2#L5734)
- [`text\regex\pcre2_substring_list_free_32`](../../docs/core_catalog/bindings/text.lm2#L5739)
- [`text\regex\pcre2_substring_list_free_8`](../../docs/core_catalog/bindings/text.lm2#L5744)
- [`text\regex\pcre2_substring_list_get_16`](../../docs/core_catalog/bindings/text.lm2#L5822)
- [`text\regex\pcre2_substring_list_get_32`](../../docs/core_catalog/bindings/text.lm2#L5827)
- [`text\regex\pcre2_substring_list_get_8`](../../docs/core_catalog/bindings/text.lm2#L5832)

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
