# Регулярные выражения

Регулярные выражения — библиотека PCRE2.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `text\regex`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| PCRE2 | [Справка](../../docs/core_catalog/bindings/knowledge_extra_pcre2.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/text.lm2#L4015) | Компиляция и сопоставление регулярных выражений с явными контекстами, хранилищем результатов и шириной кодовой единицы. |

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

- [`text\regex\pcre2_compile_16`](../../docs/core_catalog/bindings/text.lm2#L4123)

  **Форма вызова [`pcre2_compile_16`](../../docs/core_catalog/bindings/text.lm2#L4123):**

  ```lm2
  text\regex\pcre2\pcre2_compile_16(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6)
  ```

  **Реализация C:** [pcre2_compile.c:10308 (pcre2_compile)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=ru#line-10308)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:4108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4108) · [pcre2_compile.c:10308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=ru#line-10308)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_fc5693ebe692ac93).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_compile_32`](../../docs/core_catalog/bindings/text.lm2#L4165)

  **Форма вызова [`pcre2_compile_32`](../../docs/core_catalog/bindings/text.lm2#L4165):**

  ```lm2
  text\regex\pcre2\pcre2_compile_32(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6)
  ```

  **Реализация C:** [pcre2_compile.c:10308 (pcre2_compile)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=ru#line-10308)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:4150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4150) · [pcre2_compile.c:10308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=ru#line-10308)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_ce1271ec749975fd).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_compile_8`](../../docs/core_catalog/bindings/text.lm2#L4207)

  **Форма вызова [`pcre2_compile_8`](../../docs/core_catalog/bindings/text.lm2#L4207):**

  ```lm2
  text\regex\pcre2\pcre2_compile_8(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6)
  ```

  **Реализация C:** [pcre2_compile.c:10308 (pcre2_compile)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=ru#line-10308)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:4192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4192) · [pcre2_compile.c:10308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=ru#line-10308)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_3b42b079f6eddae4).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

  <a id="scenario-more_data_pcre2_capture"></a>
  **Выделить группы регулярного выражения**

  Скомпилируем выражение для записи имя=число и сопоставим его со строкой item=42. Скобки создают группы, а вектор смещений указывает их границы в исходной строке.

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

  Получаем полное совпадение и две группы: item и 42. Проверим смещения и отказ для item=x, затем освободим данные поиска и скомпилированное выражение.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_pcre2_capture.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_pcre2_capture.lm3&lang=ru&ref=main#line-1)

- [`text\regex\pcre2_compile_context_copy_16`](../../docs/core_catalog/bindings/text.lm2#L6777)

  **Форма вызова [`pcre2_compile_context_copy_16`](../../docs/core_catalog/bindings/text.lm2#L6777):**

  ```lm2
  text\regex\pcre2\pcre2_compile_context_copy_16(input_arg1)
  ```

  **Реализация C:** [pcre2_context.c:243 (pcre2_compile_context_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-243)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:6772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6772) · [pcre2_context.c:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-243)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_6ede87d66fae9b64).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_compile_context_copy_32`](../../docs/core_catalog/bindings/text.lm2#L6795)

  **Форма вызова [`pcre2_compile_context_copy_32`](../../docs/core_catalog/bindings/text.lm2#L6795):**

  ```lm2
  text\regex\pcre2\pcre2_compile_context_copy_32(input_arg1)
  ```

  **Реализация C:** [pcre2_context.c:243 (pcre2_compile_context_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-243)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:6790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6790) · [pcre2_context.c:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-243)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_68066e09cc1fb0a9).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_compile_context_copy_8`](../../docs/core_catalog/bindings/text.lm2#L6813)

  **Форма вызова [`pcre2_compile_context_copy_8`](../../docs/core_catalog/bindings/text.lm2#L6813):**

  ```lm2
  text\regex\pcre2\pcre2_compile_context_copy_8(input_arg1)
  ```

  **Реализация C:** [pcre2_context.c:243 (pcre2_compile_context_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-243)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:6808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6808) · [pcre2_context.c:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-243)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_f6da28bd15752f43).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_compile_context_create_16`](../../docs/core_catalog/bindings/text.lm2#L6909)

  **Форма вызова [`pcre2_compile_context_create_16`](../../docs/core_catalog/bindings/text.lm2#L6909):**

  ```lm2
  text\regex\pcre2\pcre2_compile_context_create_16(input_arg1)
  ```

  **Реализация C:** [pcre2_context.c:148 (pcre2_compile_context_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-148)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:6904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6904) · [pcre2_context.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-148)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_1c183883f0c6e9ab).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_compile_context_create_32`](../../docs/core_catalog/bindings/text.lm2#L6968)

  **Форма вызова [`pcre2_compile_context_create_32`](../../docs/core_catalog/bindings/text.lm2#L6968):**

  ```lm2
  text\regex\pcre2\pcre2_compile_context_create_32(input_arg1)
  ```

  **Реализация C:** [pcre2_context.c:148 (pcre2_compile_context_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-148)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:6963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6963) · [pcre2_context.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-148)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_4a7b424a6c29ddcf).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_compile_context_create_8`](../../docs/core_catalog/bindings/text.lm2#L7027)

  **Форма вызова [`pcre2_compile_context_create_8`](../../docs/core_catalog/bindings/text.lm2#L7027):**

  ```lm2
  text\regex\pcre2\pcre2_compile_context_create_8(input_arg1)
  ```

  **Реализация C:** [pcre2_context.c:148 (pcre2_compile_context_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-148)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:7022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-7022) · [pcre2_context.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-148)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_cd811deca7129799).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_compile_context_free_16`](../../docs/core_catalog/bindings/text.lm2#L6785)

  **Форма вызова [`pcre2_compile_context_free_16`](../../docs/core_catalog/bindings/text.lm2#L6785):**

  ```lm2
  text\regex\pcre2\pcre2_compile_context_free_16(input_arg1)
  ```

  **Реализация C:** [pcre2_context.c:291 (pcre2_compile_context_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-291)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:6781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6781) · [pcre2_context.c:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-291)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_f424479c390a09fd).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_compile_context_free_32`](../../docs/core_catalog/bindings/text.lm2#L6803)

  **Форма вызова [`pcre2_compile_context_free_32`](../../docs/core_catalog/bindings/text.lm2#L6803):**

  ```lm2
  text\regex\pcre2\pcre2_compile_context_free_32(input_arg1)
  ```

  **Реализация C:** [pcre2_context.c:291 (pcre2_compile_context_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-291)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:6799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6799) · [pcre2_context.c:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-291)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_171c2d389011cb72).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_compile_context_free_8`](../../docs/core_catalog/bindings/text.lm2#L6821)

  **Форма вызова [`pcre2_compile_context_free_8`](../../docs/core_catalog/bindings/text.lm2#L6821):**

  ```lm2
  text\regex\pcre2\pcre2_compile_context_free_8(input_arg1)
  ```

  **Реализация C:** [pcre2_context.c:291 (pcre2_compile_context_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-291)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:6817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6817) · [pcre2_context.c:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-291)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_4b712599bfae9ec0).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_config_16`](../../docs/core_catalog/bindings/text.lm2#L6095)

  **Форма вызова [`pcre2_config_16`](../../docs/core_catalog/bindings/text.lm2#L6095):**

  ```lm2
  text\regex\pcre2\pcre2_config_16(input_arg1 input_arg2)
  ```

  **Реализация C — варианты исходников:** [pcre2_config.c:71 (pcre2_config)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_config.c&lang=ru#line-71) · [pcre2test.c:2952 (pcre2_config)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2test.c&lang=ru#line-2952)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:6088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6088) · [pcre2_config.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_config.c&lang=ru#line-71)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_cf97f661c9b673d3).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_config_32`](../../docs/core_catalog/bindings/text.lm2#L6101)

  **Форма вызова [`pcre2_config_32`](../../docs/core_catalog/bindings/text.lm2#L6101):**

  ```lm2
  text\regex\pcre2\pcre2_config_32(input_arg1 input_arg2)
  ```

  **Реализация C — варианты исходников:** [pcre2_config.c:71 (pcre2_config)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_config.c&lang=ru#line-71) · [pcre2test.c:2952 (pcre2_config)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2test.c&lang=ru#line-2952)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:6088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6088) · [pcre2_config.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_config.c&lang=ru#line-71)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_c4df4574e8800ee9).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_config_8`](../../docs/core_catalog/bindings/text.lm2#L6107)

  **Форма вызова [`pcre2_config_8`](../../docs/core_catalog/bindings/text.lm2#L6107):**

  ```lm2
  text\regex\pcre2\pcre2_config_8(input_arg1 input_arg2)
  ```

  **Реализация C — варианты исходников:** [pcre2_config.c:71 (pcre2_config)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_config.c&lang=ru#line-71) · [pcre2test.c:2952 (pcre2_config)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2test.c&lang=ru#line-2952)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:6088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6088) · [pcre2_config.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_config.c&lang=ru#line-71)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_ab92873387d05efc).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_converted_pattern_free_16`](../../docs/core_catalog/bindings/text.lm2#L6662)

  **Форма вызова [`pcre2_converted_pattern_free_16`](../../docs/core_catalog/bindings/text.lm2#L6662):**

  ```lm2
  text\regex\pcre2\pcre2_converted_pattern_free_16(input_arg1)
  ```

  **Реализация C:** [pcre2_convert.c:1253 (pcre2_converted_pattern_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_convert.c&lang=ru#line-1253)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:6658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6658) · [pcre2_convert.c:1253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_convert.c&lang=ru#line-1253)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_a43970af5c7b0ff4).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_converted_pattern_free_32`](../../docs/core_catalog/bindings/text.lm2#L6676)

  **Форма вызова [`pcre2_converted_pattern_free_32`](../../docs/core_catalog/bindings/text.lm2#L6676):**

  ```lm2
  text\regex\pcre2\pcre2_converted_pattern_free_32(input_arg1)
  ```

  **Реализация C:** [pcre2_convert.c:1253 (pcre2_converted_pattern_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_convert.c&lang=ru#line-1253)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:6672](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6672) · [pcre2_convert.c:1253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_convert.c&lang=ru#line-1253)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_e6da2839c8eddf66).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_converted_pattern_free_8`](../../docs/core_catalog/bindings/text.lm2#L6690)

  **Форма вызова [`pcre2_converted_pattern_free_8`](../../docs/core_catalog/bindings/text.lm2#L6690):**

  ```lm2
  text\regex\pcre2\pcre2_converted_pattern_free_8(input_arg1)
  ```

  **Реализация C:** [pcre2_convert.c:1253 (pcre2_converted_pattern_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_convert.c&lang=ru#line-1253)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:6686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6686) · [pcre2_convert.c:1253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_convert.c&lang=ru#line-1253)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_1a6f2081b677227b).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_jit_compile_16`](../../docs/core_catalog/bindings/text.lm2#L4838)

  **Форма вызова [`pcre2_jit_compile_16`](../../docs/core_catalog/bindings/text.lm2#L4838):**

  ```lm2
  text\regex\pcre2\pcre2_jit_compile_16(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_jit_compile.c:14304 (pcre2_jit_compile)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_compile.c&lang=ru#line-14304)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:4831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4831) · [pcre2_jit_compile.c:14304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_compile.c&lang=ru#line-14304)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_d81d981a45a38bb0).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_jit_compile_32`](../../docs/core_catalog/bindings/text.lm2#L4850)

  **Форма вызова [`pcre2_jit_compile_32`](../../docs/core_catalog/bindings/text.lm2#L4850):**

  ```lm2
  text\regex\pcre2\pcre2_jit_compile_32(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_jit_compile.c:14304 (pcre2_jit_compile)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_compile.c&lang=ru#line-14304)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:4843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4843) · [pcre2_jit_compile.c:14304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_compile.c&lang=ru#line-14304)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_f0d7c374e7d1e521).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_jit_compile_8`](../../docs/core_catalog/bindings/text.lm2#L4862)

  **Форма вызова [`pcre2_jit_compile_8`](../../docs/core_catalog/bindings/text.lm2#L4862):**

  ```lm2
  text\regex\pcre2\pcre2_jit_compile_8(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_jit_compile.c:14304 (pcre2_jit_compile)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_compile.c&lang=ru#line-14304)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:4855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4855) · [pcre2_jit_compile.c:14304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_compile.c&lang=ru#line-14304)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_89a5671808c26ade).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_match_data_create_from_pattern_16`](../../docs/core_catalog/bindings/text.lm2#L4476)

  **Форма вызова [`pcre2_match_data_create_from_pattern_16`](../../docs/core_catalog/bindings/text.lm2#L4476):**

  ```lm2
  text\regex\pcre2\pcre2_match_data_create_from_pattern_16(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_match_data.c:81 (pcre2_match_data_create_from_pattern)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-81)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:4469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4469) · [pcre2_match_data.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-81)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_d6c188e5237e52d5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_match_data_create_from_pattern_32`](../../docs/core_catalog/bindings/text.lm2#L4635)

  **Форма вызова [`pcre2_match_data_create_from_pattern_32`](../../docs/core_catalog/bindings/text.lm2#L4635):**

  ```lm2
  text\regex\pcre2\pcre2_match_data_create_from_pattern_32(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_match_data.c:81 (pcre2_match_data_create_from_pattern)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-81)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:4628](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4628) · [pcre2_match_data.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-81)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_c30f2d594cbcce4d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_match_data_create_from_pattern_8`](../../docs/core_catalog/bindings/text.lm2#L4794)

  **Форма вызова [`pcre2_match_data_create_from_pattern_8`](../../docs/core_catalog/bindings/text.lm2#L4794):**

  ```lm2
  text\regex\pcre2\pcre2_match_data_create_from_pattern_8(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_match_data.c:81 (pcre2_match_data_create_from_pattern)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-81)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:4787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4787) · [pcre2_match_data.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-81)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_ac29cc71216764c1).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_pattern_convert_16`](../../docs/core_catalog/bindings/text.lm2#L4145)

  **Форма вызова [`pcre2_pattern_convert_16`](../../docs/core_catalog/bindings/text.lm2#L4145):**

  ```lm2
  text\regex\pcre2\pcre2_pattern_convert_16(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6)
  ```

  **Реализация C:** [pcre2_convert.c:1117 (pcre2_pattern_convert)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_convert.c&lang=ru#line-1117)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:4128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4128) · [pcre2_convert.c:1117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_convert.c&lang=ru#line-1117)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_03ea177f25055600).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_pattern_convert_32`](../../docs/core_catalog/bindings/text.lm2#L4187)

  **Форма вызова [`pcre2_pattern_convert_32`](../../docs/core_catalog/bindings/text.lm2#L4187):**

  ```lm2
  text\regex\pcre2\pcre2_pattern_convert_32(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6)
  ```

  **Реализация C:** [pcre2_convert.c:1117 (pcre2_pattern_convert)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_convert.c&lang=ru#line-1117)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:4170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4170) · [pcre2_convert.c:1117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_convert.c&lang=ru#line-1117)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_0b2eb0eda85950fc).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_pattern_convert_8`](../../docs/core_catalog/bindings/text.lm2#L4229)

  **Форма вызова [`pcre2_pattern_convert_8`](../../docs/core_catalog/bindings/text.lm2#L4229):**

  ```lm2
  text\regex\pcre2\pcre2_pattern_convert_8(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6)
  ```

  **Реализация C:** [pcre2_convert.c:1117 (pcre2_pattern_convert)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_convert.c&lang=ru#line-1117)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:4212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4212) · [pcre2_convert.c:1117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_convert.c&lang=ru#line-1117)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_db93798dad2d1afa).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_pattern_info_16`](../../docs/core_catalog/bindings/text.lm2#L4490)

  **Форма вызова [`pcre2_pattern_info_16`](../../docs/core_catalog/bindings/text.lm2#L4490):**

  ```lm2
  text\regex\pcre2\pcre2_pattern_info_16(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [pcre2_pattern_info.c:62 (pcre2_pattern_info)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_pattern_info.c&lang=ru#line-62)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:4481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4481) · [pcre2_pattern_info.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_pattern_info.c&lang=ru#line-62)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_4b1f487807b4b552).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_pattern_info_32`](../../docs/core_catalog/bindings/text.lm2#L4649)

  **Форма вызова [`pcre2_pattern_info_32`](../../docs/core_catalog/bindings/text.lm2#L4649):**

  ```lm2
  text\regex\pcre2\pcre2_pattern_info_32(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [pcre2_pattern_info.c:62 (pcre2_pattern_info)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_pattern_info.c&lang=ru#line-62)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:4640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4640) · [pcre2_pattern_info.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_pattern_info.c&lang=ru#line-62)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_70d1d05a90017579).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_pattern_info_8`](../../docs/core_catalog/bindings/text.lm2#L4808)

  **Форма вызова [`pcre2_pattern_info_8`](../../docs/core_catalog/bindings/text.lm2#L4808):**

  ```lm2
  text\regex\pcre2\pcre2_pattern_info_8(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [pcre2_pattern_info.c:62 (pcre2_pattern_info)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_pattern_info.c&lang=ru#line-62)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:4799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4799) · [pcre2_pattern_info.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_pattern_info.c&lang=ru#line-62)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_26d6952b33da226d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_compile_extra_options_16`](../../docs/core_catalog/bindings/text.lm2#L4924)

  **Форма вызова [`pcre2_set_compile_extra_options_16`](../../docs/core_catalog/bindings/text.lm2#L4924):**

  ```lm2
  text\regex\pcre2\pcre2_set_compile_extra_options_16(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_context.c:396 (pcre2_set_compile_extra_options)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-396)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:4911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4911) · [pcre2_context.c:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-396)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_8cf90c6e6a68c0d6).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_compile_extra_options_32`](../../docs/core_catalog/bindings/text.lm2#L5010)

  **Форма вызова [`pcre2_set_compile_extra_options_32`](../../docs/core_catalog/bindings/text.lm2#L5010):**

  ```lm2
  text\regex\pcre2\pcre2_set_compile_extra_options_32(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_context.c:396 (pcre2_set_compile_extra_options)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-396)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:4997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4997) · [pcre2_context.c:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-396)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_b96156a6938dd580).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_compile_extra_options_8`](../../docs/core_catalog/bindings/text.lm2#L5096)

  **Форма вызова [`pcre2_set_compile_extra_options_8`](../../docs/core_catalog/bindings/text.lm2#L5096):**

  ```lm2
  text\regex\pcre2\pcre2_set_compile_extra_options_8(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_context.c:396 (pcre2_set_compile_extra_options)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-396)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:5083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5083) · [pcre2_context.c:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-396)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_5db72d22ae77a968).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_compile_recursion_guard_16`](../../docs/core_catalog/bindings/text.lm2#L4888)

  **Форма вызова [`pcre2_set_compile_recursion_guard_16`](../../docs/core_catalog/bindings/text.lm2#L4888):**

  ```lm2
  text\regex\pcre2\pcre2_set_compile_recursion_guard_16(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [pcre2_context.c:403 (pcre2_set_compile_recursion_guard)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-403)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:4879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4879) · [pcre2_context.c:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-403)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_7c49024b02f75c18).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_compile_recursion_guard_32`](../../docs/core_catalog/bindings/text.lm2#L4974)

  **Форма вызова [`pcre2_set_compile_recursion_guard_32`](../../docs/core_catalog/bindings/text.lm2#L4974):**

  ```lm2
  text\regex\pcre2\pcre2_set_compile_recursion_guard_32(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [pcre2_context.c:403 (pcre2_set_compile_recursion_guard)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-403)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:4965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4965) · [pcre2_context.c:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-403)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_00da55609757d16b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_compile_recursion_guard_8`](../../docs/core_catalog/bindings/text.lm2#L5060)

  **Форма вызова [`pcre2_set_compile_recursion_guard_8`](../../docs/core_catalog/bindings/text.lm2#L5060):**

  ```lm2
  text\regex\pcre2\pcre2_set_compile_recursion_guard_8(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [pcre2_context.c:403 (pcre2_set_compile_recursion_guard)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-403)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:5051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5051) · [pcre2_context.c:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-403)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_171ccba2d2d648fa).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_max_pattern_compiled_length_16`](../../docs/core_catalog/bindings/text.lm2#L4900)

  **Форма вызова [`pcre2_set_max_pattern_compiled_length_16`](../../docs/core_catalog/bindings/text.lm2#L4900):**

  ```lm2
  text\regex\pcre2\pcre2_set_max_pattern_compiled_length_16(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_context.c:356 (pcre2_set_max_pattern_compiled_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-356)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:4893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4893) · [pcre2_context.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-356)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_46396bbee494de13).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_max_pattern_compiled_length_32`](../../docs/core_catalog/bindings/text.lm2#L4986)

  **Форма вызова [`pcre2_set_max_pattern_compiled_length_32`](../../docs/core_catalog/bindings/text.lm2#L4986):**

  ```lm2
  text\regex\pcre2\pcre2_set_max_pattern_compiled_length_32(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_context.c:356 (pcre2_set_max_pattern_compiled_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-356)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:4979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4979) · [pcre2_context.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-356)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_c07865cc50c58035).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_max_pattern_compiled_length_8`](../../docs/core_catalog/bindings/text.lm2#L5072)

  **Форма вызова [`pcre2_set_max_pattern_compiled_length_8`](../../docs/core_catalog/bindings/text.lm2#L5072):**

  ```lm2
  text\regex\pcre2\pcre2_set_max_pattern_compiled_length_8(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_context.c:356 (pcre2_set_max_pattern_compiled_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-356)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:5065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5065) · [pcre2_context.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-356)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_fa16763d5afd7f24).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_max_pattern_length_16`](../../docs/core_catalog/bindings/text.lm2#L4906)

  **Форма вызова [`pcre2_set_max_pattern_length_16`](../../docs/core_catalog/bindings/text.lm2#L4906):**

  ```lm2
  text\regex\pcre2\pcre2_set_max_pattern_length_16(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_context.c:349 (pcre2_set_max_pattern_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-349)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:4893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4893) · [pcre2_context.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-349)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_a2a88fc9cc3fd632).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_max_pattern_length_32`](../../docs/core_catalog/bindings/text.lm2#L4992)

  **Форма вызова [`pcre2_set_max_pattern_length_32`](../../docs/core_catalog/bindings/text.lm2#L4992):**

  ```lm2
  text\regex\pcre2\pcre2_set_max_pattern_length_32(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_context.c:349 (pcre2_set_max_pattern_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-349)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:4979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4979) · [pcre2_context.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-349)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_39f4b92ab13ecde5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_max_pattern_length_8`](../../docs/core_catalog/bindings/text.lm2#L5078)

  **Форма вызова [`pcre2_set_max_pattern_length_8`](../../docs/core_catalog/bindings/text.lm2#L5078):**

  ```lm2
  text\regex\pcre2\pcre2_set_max_pattern_length_8(input_arg1 input_arg2)
  ```

  <a id="worked-capi_fe4106436edcfb85"></a>
  **Пример на LMX · `pcre2_set_max_pattern_length_8`**

  Сверим ответ `pcre2_set_max_pattern_length_8` с контрольным значением `expected` того же типа.

  ```lm2
  int: observed := text\regex\pcre2\pcre2_set_max_pattern_length_8(inputPcre2CompileContext81 inputSizeT2)
  int: matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [pcre2_context.c:349 (pcre2_set_max_pattern_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-349)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:5065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5065) · [pcre2_context.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-349)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_fe4106436edcfb85).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_newline_16`](../../docs/core_catalog/bindings/text.lm2#L4936)

  **Форма вызова [`pcre2_set_newline_16`](../../docs/core_catalog/bindings/text.lm2#L4936):**

  ```lm2
  text\regex\pcre2\pcre2_set_newline_16(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_context.c:363 (pcre2_set_newline)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-363)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:4911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4911) · [pcre2_context.c:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-363)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_d469bf36becdb391).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_newline_32`](../../docs/core_catalog/bindings/text.lm2#L5022)

  **Форма вызова [`pcre2_set_newline_32`](../../docs/core_catalog/bindings/text.lm2#L5022):**

  ```lm2
  text\regex\pcre2\pcre2_set_newline_32(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_context.c:363 (pcre2_set_newline)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-363)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:4997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4997) · [pcre2_context.c:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-363)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_b76480aab98a0de0).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_newline_8`](../../docs/core_catalog/bindings/text.lm2#L5108)

  **Форма вызова [`pcre2_set_newline_8`](../../docs/core_catalog/bindings/text.lm2#L5108):**

  ```lm2
  text\regex\pcre2\pcre2_set_newline_8(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_context.c:363 (pcre2_set_newline)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-363)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:5083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5083) · [pcre2_context.c:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-363)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_a6eaa0025eff2ac4).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

<a id="purpose-matching"></a>
## Поиск и сопоставление

Сопоставление получает готовый шаблон, исходную строку и начальную позицию. Match data хранит пары смещений совпадения и захваченных групп; обычный и DFA-алгоритмы имеют разные наборы возможностей.

### Контекст и пределы поиска

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2` | У match_context_create arg1 — general context, у copy/free — match context. Set_match_limit получает match context в arg1 и предел шагов поиска в arg2. |

- [`text\regex\pcre2_match_context_copy_16`](../../docs/core_catalog/bindings/text.lm2#L7095)

  **Форма вызова [`pcre2_match_context_copy_16`](../../docs/core_catalog/bindings/text.lm2#L7095):**

  ```lm2
  text\regex\pcre2\pcre2_match_context_copy_16(input_arg1)
  ```

  **Реализация C:** [pcre2_context.c:255 (pcre2_match_context_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-255)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:7090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-7090) · [pcre2_context.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-255)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_8c80c14c4047f59d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_match_context_copy_32`](../../docs/core_catalog/bindings/text.lm2#L7113)

  **Форма вызова [`pcre2_match_context_copy_32`](../../docs/core_catalog/bindings/text.lm2#L7113):**

  ```lm2
  text\regex\pcre2\pcre2_match_context_copy_32(input_arg1)
  ```

  **Реализация C:** [pcre2_context.c:255 (pcre2_match_context_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-255)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:7108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-7108) · [pcre2_context.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-255)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_72a8aaf16ee3b2a5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_match_context_copy_8`](../../docs/core_catalog/bindings/text.lm2#L7131)

  **Форма вызова [`pcre2_match_context_copy_8`](../../docs/core_catalog/bindings/text.lm2#L7131):**

  ```lm2
  text\regex\pcre2\pcre2_match_context_copy_8(input_arg1)
  ```

  **Реализация C:** [pcre2_context.c:255 (pcre2_match_context_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-255)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:7126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-7126) · [pcre2_context.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-255)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_aedf370eea21446c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_match_context_create_16`](../../docs/core_catalog/bindings/text.lm2#L6927)

  **Форма вызова [`pcre2_match_context_create_16`](../../docs/core_catalog/bindings/text.lm2#L6927):**

  ```lm2
  text\regex\pcre2\pcre2_match_context_create_16(input_arg1)
  ```

  **Реализация C:** [pcre2_context.c:184 (pcre2_match_context_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-184)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:6922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6922) · [pcre2_context.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-184)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_f7a9daeb558f5359).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_match_context_create_32`](../../docs/core_catalog/bindings/text.lm2#L6986)

  **Форма вызова [`pcre2_match_context_create_32`](../../docs/core_catalog/bindings/text.lm2#L6986):**

  ```lm2
  text\regex\pcre2\pcre2_match_context_create_32(input_arg1)
  ```

  **Реализация C:** [pcre2_context.c:184 (pcre2_match_context_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-184)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:6981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6981) · [pcre2_context.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-184)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_8b166d035b2561c5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_match_context_create_8`](../../docs/core_catalog/bindings/text.lm2#L7045)

  **Форма вызова [`pcre2_match_context_create_8`](../../docs/core_catalog/bindings/text.lm2#L7045):**

  ```lm2
  text\regex\pcre2\pcre2_match_context_create_8(input_arg1)
  ```

  **Реализация C:** [pcre2_context.c:184 (pcre2_match_context_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-184)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:7040](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-7040) · [pcre2_context.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-184)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_ff54efdcaca9aebf).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_match_context_free_16`](../../docs/core_catalog/bindings/text.lm2#L7103)

  **Форма вызова [`pcre2_match_context_free_16`](../../docs/core_catalog/bindings/text.lm2#L7103):**

  ```lm2
  text\regex\pcre2\pcre2_match_context_free_16(input_arg1)
  ```

  **Реализация C:** [pcre2_context.c:299 (pcre2_match_context_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-299)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:7099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-7099) · [pcre2_context.c:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-299)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_d26f31de42929b4e).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_match_context_free_32`](../../docs/core_catalog/bindings/text.lm2#L7121)

  **Форма вызова [`pcre2_match_context_free_32`](../../docs/core_catalog/bindings/text.lm2#L7121):**

  ```lm2
  text\regex\pcre2\pcre2_match_context_free_32(input_arg1)
  ```

  **Реализация C:** [pcre2_context.c:299 (pcre2_match_context_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-299)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:7117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-7117) · [pcre2_context.c:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-299)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_a4506bb53eb73e0b).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_match_context_free_8`](../../docs/core_catalog/bindings/text.lm2#L7139)

  **Форма вызова [`pcre2_match_context_free_8`](../../docs/core_catalog/bindings/text.lm2#L7139):**

  ```lm2
  text\regex\pcre2\pcre2_match_context_free_8(input_arg1)
  ```

  **Реализация C:** [pcre2_context.c:299 (pcre2_match_context_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-299)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:7135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-7135) · [pcre2_context.c:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-299)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_b8536afc82c33f39).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_match_limit_16`](../../docs/core_catalog/bindings/text.lm2#L5323)

  **Форма вызова [`pcre2_set_match_limit_16`](../../docs/core_catalog/bindings/text.lm2#L5323):**

  ```lm2
  text\regex\pcre2\pcre2_set_match_limit_16(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_context.c:484 (pcre2_set_match_limit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-484)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:5304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5304) · [pcre2_context.c:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-484)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_14792b80377258ca).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_match_limit_32`](../../docs/core_catalog/bindings/text.lm2#L5439)

  **Форма вызова [`pcre2_set_match_limit_32`](../../docs/core_catalog/bindings/text.lm2#L5439):**

  ```lm2
  text\regex\pcre2\pcre2_set_match_limit_32(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_context.c:484 (pcre2_set_match_limit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-484)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:5420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5420) · [pcre2_context.c:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-484)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_794add0796a1f9f4).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_match_limit_8`](../../docs/core_catalog/bindings/text.lm2#L5555)

  **Форма вызова [`pcre2_set_match_limit_8`](../../docs/core_catalog/bindings/text.lm2#L5555):**

  ```lm2
  text\regex\pcre2\pcre2_set_match_limit_8(input_arg1 input_arg2)
  ```

  <a id="worked-capi_dafba33fdb91c090"></a>
  **Пример на LMX · `pcre2_set_match_limit_8`**

  Сверим ответ `pcre2_set_match_limit_8` с контрольным значением `expected` того же типа.

  ```lm2
  int: observed := text\regex\pcre2\pcre2_set_match_limit_8(inputPcre2MatchContext81 inputUint32T2)
  int: matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [pcre2_context.c:484 (pcre2_set_match_limit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-484)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:5536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5536) · [pcre2_context.c:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-484)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_dafba33fdb91c090).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

### Хранилище результатов поиска

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2` | У match_data_create arg1 — число пар смещений, arg2 — general context. Free и запросы размера принимают match data в arg1. |

- [`text\regex\pcre2_get_match_data_heapframes_size_16`](../../docs/core_catalog/bindings/text.lm2#L7167)

  **Форма вызова [`pcre2_get_match_data_heapframes_size_16`](../../docs/core_catalog/bindings/text.lm2#L7167):**

  ```lm2
  text\regex\pcre2\pcre2_get_match_data_heapframes_size_16(input_arg1)
  ```

  **Реализация C:** [pcre2_match_data.c:179 (pcre2_get_match_data_heapframes_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-179)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:7162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-7162) · [pcre2_match_data.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-179)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_31f9dde6373f062a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_get_match_data_heapframes_size_32`](../../docs/core_catalog/bindings/text.lm2#L7222)

  **Форма вызова [`pcre2_get_match_data_heapframes_size_32`](../../docs/core_catalog/bindings/text.lm2#L7222):**

  ```lm2
  text\regex\pcre2\pcre2_get_match_data_heapframes_size_32(input_arg1)
  ```

  **Реализация C:** [pcre2_match_data.c:179 (pcre2_get_match_data_heapframes_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-179)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:7217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-7217) · [pcre2_match_data.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-179)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_9be48b1f610321a3).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_get_match_data_heapframes_size_8`](../../docs/core_catalog/bindings/text.lm2#L7277)

  **Форма вызова [`pcre2_get_match_data_heapframes_size_8`](../../docs/core_catalog/bindings/text.lm2#L7277):**

  ```lm2
  text\regex\pcre2\pcre2_get_match_data_heapframes_size_8(input_arg1)
  ```

  **Реализация C:** [pcre2_match_data.c:179 (pcre2_get_match_data_heapframes_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-179)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:7272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-7272) · [pcre2_match_data.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-179)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_f0782d567b04fc1e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_get_match_data_size_16`](../../docs/core_catalog/bindings/text.lm2#L7172)

  **Форма вызова [`pcre2_get_match_data_size_16`](../../docs/core_catalog/bindings/text.lm2#L7172):**

  ```lm2
  text\regex\pcre2\pcre2_get_match_data_size_16(input_arg1)
  ```

  **Реализация C:** [pcre2_match_data.c:166 (pcre2_get_match_data_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-166)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:7162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-7162) · [pcre2_match_data.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-166)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_fe43963ca63d16fb).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_get_match_data_size_32`](../../docs/core_catalog/bindings/text.lm2#L7227)

  **Форма вызова [`pcre2_get_match_data_size_32`](../../docs/core_catalog/bindings/text.lm2#L7227):**

  ```lm2
  text\regex\pcre2\pcre2_get_match_data_size_32(input_arg1)
  ```

  **Реализация C:** [pcre2_match_data.c:166 (pcre2_get_match_data_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-166)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:7217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-7217) · [pcre2_match_data.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-166)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_4253fa7b7444eed8).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_get_match_data_size_8`](../../docs/core_catalog/bindings/text.lm2#L7282)

  **Форма вызова [`pcre2_get_match_data_size_8`](../../docs/core_catalog/bindings/text.lm2#L7282):**

  ```lm2
  text\regex\pcre2\pcre2_get_match_data_size_8(input_arg1)
  ```

  <a id="worked-capi_007a864eb88ddccb"></a>
  **Пример на LMX · `pcre2_get_match_data_size_8`**

  Сравним результат `pcre2_get_match_data_size_8` с порогом 16, включая саму границу.

  ```lm2
  size_t: measured := text\regex\pcre2\pcre2_get_match_data_size_8(inputPcre2MatchData81)
  int: atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [pcre2_match_data.c:166 (pcre2_get_match_data_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-166)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:7272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-7272) · [pcre2_match_data.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-166)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_007a864eb88ddccb).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_match_data_create_16`](../../docs/core_catalog/bindings/text.lm2#L6119)

  **Форма вызова [`pcre2_match_data_create_16`](../../docs/core_catalog/bindings/text.lm2#L6119):**

  ```lm2
  text\regex\pcre2\pcre2_match_data_create_16(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_match_data.c:54 (pcre2_match_data_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-54)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:6112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6112) · [pcre2_match_data.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-54)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_3e4f26e5505e1bb0).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_match_data_create_32`](../../docs/core_catalog/bindings/text.lm2#L6131)

  **Форма вызова [`pcre2_match_data_create_32`](../../docs/core_catalog/bindings/text.lm2#L6131):**

  ```lm2
  text\regex\pcre2\pcre2_match_data_create_32(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_match_data.c:54 (pcre2_match_data_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-54)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:6124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6124) · [pcre2_match_data.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-54)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_aa4cbb0df275ac1c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_match_data_create_8`](../../docs/core_catalog/bindings/text.lm2#L6143)

  **Форма вызова [`pcre2_match_data_create_8`](../../docs/core_catalog/bindings/text.lm2#L6143):**

  ```lm2
  text\regex\pcre2\pcre2_match_data_create_8(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_match_data.c:54 (pcre2_match_data_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-54)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:6136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6136) · [pcre2_match_data.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-54)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_af8adb9e1d0d062b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_match_data_free_16`](../../docs/core_catalog/bindings/text.lm2#L7194)

  **Форма вызова [`pcre2_match_data_free_16`](../../docs/core_catalog/bindings/text.lm2#L7194):**

  ```lm2
  text\regex\pcre2\pcre2_match_data_free_16(input_arg1)
  ```

  **Реализация C:** [pcre2_match_data.c:97 (pcre2_match_data_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-97)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:7190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-7190) · [pcre2_match_data.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-97)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_f57df5c732d112f8).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_match_data_free_32`](../../docs/core_catalog/bindings/text.lm2#L7249)

  **Форма вызова [`pcre2_match_data_free_32`](../../docs/core_catalog/bindings/text.lm2#L7249):**

  ```lm2
  text\regex\pcre2\pcre2_match_data_free_32(input_arg1)
  ```

  **Реализация C:** [pcre2_match_data.c:97 (pcre2_match_data_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-97)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:7245](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-7245) · [pcre2_match_data.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-97)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_35e1b9b029977bc6).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_match_data_free_8`](../../docs/core_catalog/bindings/text.lm2#L7304)

  **Форма вызова [`pcre2_match_data_free_8`](../../docs/core_catalog/bindings/text.lm2#L7304):**

  ```lm2
  text\regex\pcre2\pcre2_match_data_free_8(input_arg1)
  ```

  **Реализация C:** [pcre2_match_data.c:97 (pcre2_match_data_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-97)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:7300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-7300) · [pcre2_match_data.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-97)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_2abd6f533f29fb9f).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

### Поиск совпадений

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2`, `arg3`, `arg4`, `arg5` | В pcre2_match/dfa_match/jit_match: скомпилированный code, входная строка, её длина, начальная позиция и флаги поиска. Длина/позиция измеряются в кодовых единицах. |
| `arg6`, `arg7`, `arg8`, `arg9` | Arg6 — match data для результата, arg7 — match context. У dfa_match arg8/arg9 дополнительно задают целочисленный рабочий массив и его число элементов. |

- [`text\regex\pcre2_dfa_match_16`](../../docs/core_catalog/bindings/text.lm2#L4385)

  **Форма вызова [`pcre2_dfa_match_16`](../../docs/core_catalog/bindings/text.lm2#L4385):**

  ```lm2
  text\regex\pcre2\pcre2_dfa_match_16(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7 input_arg8 input_arg9)
  ```

  **Реализация C:** [pcre2_dfa_match.c:3370 (pcre2_dfa_match)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_dfa_match.c&lang=ru#line-3370)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:4364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4364) · [pcre2_dfa_match.c:3370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_dfa_match.c&lang=ru#line-3370)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_9053470de16475e8).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_dfa_match_32`](../../docs/core_catalog/bindings/text.lm2#L4544)

  **Форма вызова [`pcre2_dfa_match_32`](../../docs/core_catalog/bindings/text.lm2#L4544):**

  ```lm2
  text\regex\pcre2\pcre2_dfa_match_32(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7 input_arg8 input_arg9)
  ```

  **Реализация C:** [pcre2_dfa_match.c:3370 (pcre2_dfa_match)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_dfa_match.c&lang=ru#line-3370)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:4523](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4523) · [pcre2_dfa_match.c:3370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_dfa_match.c&lang=ru#line-3370)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_9ead8ddccc6541ea).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_dfa_match_8`](../../docs/core_catalog/bindings/text.lm2#L4703)

  **Форма вызова [`pcre2_dfa_match_8`](../../docs/core_catalog/bindings/text.lm2#L4703):**

  ```lm2
  text\regex\pcre2\pcre2_dfa_match_8(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7 input_arg8 input_arg9)
  ```

  **Реализация C:** [pcre2_dfa_match.c:3370 (pcre2_dfa_match)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_dfa_match.c&lang=ru#line-3370)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:4682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4682) · [pcre2_dfa_match.c:3370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_dfa_match.c&lang=ru#line-3370)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_bdcda5bdfa8e25f2).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_jit_match_16`](../../docs/core_catalog/bindings/text.lm2#L4438)

  **Форма вызова [`pcre2_jit_match_16`](../../docs/core_catalog/bindings/text.lm2#L4438):**

  ```lm2
  text\regex\pcre2\pcre2_jit_match_16(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7)
  ```

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:4421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4421) · [pcre2_jit_match_inc.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_match_inc.h&lang=ru#line-91) · [Адаптер LMX: text.lm2:4421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4421)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_b198d646232f63cc).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_jit_match_32`](../../docs/core_catalog/bindings/text.lm2#L4566)

  **Форма вызова [`pcre2_jit_match_32`](../../docs/core_catalog/bindings/text.lm2#L4566):**

  ```lm2
  text\regex\pcre2\pcre2_jit_match_32(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7)
  ```

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:4549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4549) · [pcre2_jit_match_inc.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_match_inc.h&lang=ru#line-91) · [Адаптер LMX: text.lm2:4549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4549)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_d119ea276cb4c71e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_jit_match_8`](../../docs/core_catalog/bindings/text.lm2#L4756)

  **Форма вызова [`pcre2_jit_match_8`](../../docs/core_catalog/bindings/text.lm2#L4756):**

  ```lm2
  text\regex\pcre2\pcre2_jit_match_8(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7)
  ```

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:4739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4739) · [pcre2_jit_match_inc.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_match_inc.h&lang=ru#line-91) · [Адаптер LMX: text.lm2:4739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4739)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_fa5c930b1ba20fd6).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_match_16`](../../docs/core_catalog/bindings/text.lm2#L4449)

  **Форма вызова [`pcre2_match_16`](../../docs/core_catalog/bindings/text.lm2#L4449):**

  ```lm2
  text\regex\pcre2\pcre2_match_16(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7)
  ```

  **Реализация C:** [pcre2_match.c:6973 (pcre2_match)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match.c&lang=ru#line-6973)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:4421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4421) · [pcre2_match.c:6973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match.c&lang=ru#line-6973)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_4802d4b577d9b13c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_match_32`](../../docs/core_catalog/bindings/text.lm2#L4577)

  **Форма вызова [`pcre2_match_32`](../../docs/core_catalog/bindings/text.lm2#L4577):**

  ```lm2
  text\regex\pcre2\pcre2_match_32(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7)
  ```

  **Реализация C:** [pcre2_match.c:6973 (pcre2_match)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match.c&lang=ru#line-6973)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:4549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4549) · [pcre2_match.c:6973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match.c&lang=ru#line-6973)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_e021647bff5e6038).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_match_8`](../../docs/core_catalog/bindings/text.lm2#L4767)

  **Форма вызова [`pcre2_match_8`](../../docs/core_catalog/bindings/text.lm2#L4767):**

  ```lm2
  text\regex\pcre2\pcre2_match_8(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7)
  ```

  **Реализация C:** [pcre2_match.c:6973 (pcre2_match)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match.c&lang=ru#line-6973)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:4739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4739) · [pcre2_match.c:6973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match.c&lang=ru#line-6973)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_8a39a9d24fd51cd9).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_next_match_16`](../../docs/core_catalog/bindings/text.lm2#L5635)

  **Форма вызова [`pcre2_next_match_16`](../../docs/core_catalog/bindings/text.lm2#L5635):**

  ```lm2
  text\regex\pcre2\pcre2_next_match_16(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [pcre2_match_next.c:97 (pcre2_next_match)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_next.c&lang=ru#line-97)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:5626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5626) · [pcre2_match_next.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_next.c&lang=ru#line-97)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_609165445f4a6786).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_next_match_32`](../../docs/core_catalog/bindings/text.lm2#L5755)

  **Форма вызова [`pcre2_next_match_32`](../../docs/core_catalog/bindings/text.lm2#L5755):**

  ```lm2
  text\regex\pcre2\pcre2_next_match_32(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [pcre2_match_next.c:97 (pcre2_next_match)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_next.c&lang=ru#line-97)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:5746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5746) · [pcre2_match_next.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_next.c&lang=ru#line-97)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_8f55d62929f15da6).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_next_match_8`](../../docs/core_catalog/bindings/text.lm2#L5875)

  **Форма вызова [`pcre2_next_match_8`](../../docs/core_catalog/bindings/text.lm2#L5875):**

  ```lm2
  text\regex\pcre2\pcre2_next_match_8(input_arg1 input_arg2 input_arg3)
  ```

  <a id="worked-capi_973b8559d04fec29"></a>
  **Пример на LMX · `pcre2_next_match_8`**

  Сверим ответ `pcre2_next_match_8` с контрольным значением `expected` того же типа.

  ```lm2
  int: observed := text\regex\pcre2\pcre2_next_match_8(inputPcre2MatchData81 inputSizeT2 inputUint32T3)
  int: matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [pcre2_match_next.c:97 (pcre2_next_match)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_next.c&lang=ru#line-97)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:5866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5866) · [pcre2_match_next.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_next.c&lang=ru#line-97)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_973b8559d04fec29).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_regexec`](../../docs/core_catalog/bindings/text.lm2#L4826)

  **Форма вызова [`pcre2_regexec`](../../docs/core_catalog/bindings/text.lm2#L4826):**

  ```lm2
  text\regex\pcre2\pcre2_regexec(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  **Реализация C:** [pcre2posix.c:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.c&lang=ru#line-355)

  Источник: [pcre2posix.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.h&lang=ru#line-160) · [Адаптер LMX: text.lm2:4813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4813) · [pcre2posix.c:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.c&lang=ru#line-355)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_851a4064028b0379).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

### Именованные группы

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2`, `arg3`, `arg4` | У substring_*_byname arg1 — match data, arg2 — имя группы; copy/get возвращают текст через arg3 и длину через arg4. Nametable_scan использует code и имя, затем возвращает границы записей таблицы. |

- [`text\regex\pcre2_substring_copy_byname_16`](../../docs/core_catalog/bindings/text.lm2#L5577)

  **Форма вызова [`pcre2_substring_copy_byname_16`](../../docs/core_catalog/bindings/text.lm2#L5577):**

  ```lm2
  text\regex\pcre2\pcre2_substring_copy_byname_16(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [pcre2_substring.c:69 (pcre2_substring_copy_byname)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-69)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:5566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5566) · [pcre2_substring.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-69)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_3807a4a261b55a6b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substring_copy_byname_32`](../../docs/core_catalog/bindings/text.lm2#L5697)

  **Форма вызова [`pcre2_substring_copy_byname_32`](../../docs/core_catalog/bindings/text.lm2#L5697):**

  ```lm2
  text\regex\pcre2\pcre2_substring_copy_byname_32(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [pcre2_substring.c:69 (pcre2_substring_copy_byname)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-69)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:5686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5686) · [pcre2_substring.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-69)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_d5331cf0ca2f3616).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substring_copy_byname_8`](../../docs/core_catalog/bindings/text.lm2#L5817)

  **Форма вызова [`pcre2_substring_copy_byname_8`](../../docs/core_catalog/bindings/text.lm2#L5817):**

  ```lm2
  text\regex\pcre2\pcre2_substring_copy_byname_8(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [pcre2_substring.c:69 (pcre2_substring_copy_byname)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-69)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:5806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5806) · [pcre2_substring.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-69)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_a4f866ea8ba60944).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substring_get_byname_16`](../../docs/core_catalog/bindings/text.lm2#L5593)

  **Форма вызова [`pcre2_substring_get_byname_16`](../../docs/core_catalog/bindings/text.lm2#L5593):**

  ```lm2
  text\regex\pcre2\pcre2_substring_get_byname_16(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [pcre2_substring.c:157 (pcre2_substring_get_byname)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-157)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:5582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5582) · [pcre2_substring.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-157)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_5e33f43f7d1e4681).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substring_get_byname_32`](../../docs/core_catalog/bindings/text.lm2#L5713)

  **Форма вызова [`pcre2_substring_get_byname_32`](../../docs/core_catalog/bindings/text.lm2#L5713):**

  ```lm2
  text\regex\pcre2\pcre2_substring_get_byname_32(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [pcre2_substring.c:157 (pcre2_substring_get_byname)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-157)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:5702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5702) · [pcre2_substring.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-157)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_c5cddd326851ac8e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substring_get_byname_8`](../../docs/core_catalog/bindings/text.lm2#L5833)

  **Форма вызова [`pcre2_substring_get_byname_8`](../../docs/core_catalog/bindings/text.lm2#L5833):**

  ```lm2
  text\regex\pcre2\pcre2_substring_get_byname_8(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [pcre2_substring.c:157 (pcre2_substring_get_byname)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-157)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:5822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5822) · [pcre2_substring.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-157)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_b585d7098e0a70dd).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substring_length_byname_16`](../../docs/core_catalog/bindings/text.lm2#L5607)

  **Форма вызова [`pcre2_substring_length_byname_16`](../../docs/core_catalog/bindings/text.lm2#L5607):**

  ```lm2
  text\regex\pcre2\pcre2_substring_length_byname_16(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [pcre2_substring.c:265 (pcre2_substring_length_byname)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-265)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:5598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5598) · [pcre2_substring.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-265)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_7d76d439a0e19678).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substring_length_byname_32`](../../docs/core_catalog/bindings/text.lm2#L5727)

  **Форма вызова [`pcre2_substring_length_byname_32`](../../docs/core_catalog/bindings/text.lm2#L5727):**

  ```lm2
  text\regex\pcre2\pcre2_substring_length_byname_32(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [pcre2_substring.c:265 (pcre2_substring_length_byname)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-265)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:5718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5718) · [pcre2_substring.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-265)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_e37280549006a58e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substring_length_byname_8`](../../docs/core_catalog/bindings/text.lm2#L5847)

  **Форма вызова [`pcre2_substring_length_byname_8`](../../docs/core_catalog/bindings/text.lm2#L5847):**

  ```lm2
  text\regex\pcre2\pcre2_substring_length_byname_8(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [pcre2_substring.c:265 (pcre2_substring_length_byname)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-265)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:5838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5838) · [pcre2_substring.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-265)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_fce6817944f28434).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substring_nametable_scan_16`](../../docs/core_catalog/bindings/text.lm2#L4359)

  **Форма вызова [`pcre2_substring_nametable_scan_16`](../../docs/core_catalog/bindings/text.lm2#L4359):**

  ```lm2
  text\regex\pcre2\pcre2_substring_nametable_scan_16(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [pcre2_substring.c:487 (pcre2_substring_nametable_scan)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-487)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:4348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4348) · [pcre2_substring.c:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-487)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_8b5bc2b010b24bf9).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substring_nametable_scan_32`](../../docs/core_catalog/bindings/text.lm2#L4518)

  **Форма вызова [`pcre2_substring_nametable_scan_32`](../../docs/core_catalog/bindings/text.lm2#L4518):**

  ```lm2
  text\regex\pcre2\pcre2_substring_nametable_scan_32(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [pcre2_substring.c:487 (pcre2_substring_nametable_scan)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-487)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:4507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4507) · [pcre2_substring.c:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-487)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_5b23088b2c07b1ad).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substring_nametable_scan_8`](../../docs/core_catalog/bindings/text.lm2#L4677)

  **Форма вызова [`pcre2_substring_nametable_scan_8`](../../docs/core_catalog/bindings/text.lm2#L4677):**

  ```lm2
  text\regex\pcre2\pcre2_substring_nametable_scan_8(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [pcre2_substring.c:487 (pcre2_substring_nametable_scan)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-487)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:4666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4666) · [pcre2_substring.c:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-487)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_df927dc471012952).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substring_number_from_name_16`](../../docs/core_catalog/bindings/text.lm2#L4343)

  **Форма вызова [`pcre2_substring_number_from_name_16`](../../docs/core_catalog/bindings/text.lm2#L4343):**

  ```lm2
  text\regex\pcre2\pcre2_substring_number_from_name_16(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_substring.c:548 (pcre2_substring_number_from_name)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-548)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:4336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4336) · [pcre2_substring.c:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-548)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_57188f2bc4aeaa7c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substring_number_from_name_32`](../../docs/core_catalog/bindings/text.lm2#L4502)

  **Форма вызова [`pcre2_substring_number_from_name_32`](../../docs/core_catalog/bindings/text.lm2#L4502):**

  ```lm2
  text\regex\pcre2\pcre2_substring_number_from_name_32(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_substring.c:548 (pcre2_substring_number_from_name)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-548)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:4495](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4495) · [pcre2_substring.c:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-548)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_aeed4339fcea3814).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substring_number_from_name_8`](../../docs/core_catalog/bindings/text.lm2#L4661)

  **Форма вызова [`pcre2_substring_number_from_name_8`](../../docs/core_catalog/bindings/text.lm2#L4661):**

  ```lm2
  text\regex\pcre2\pcre2_substring_number_from_name_8(input_arg1 input_arg2)
  ```

  <a id="worked-capi_5cae0161a2c56c27"></a>
  **Пример на LMX · `pcre2_substring_number_from_name_8`**

  В регулярном выражении у одной группы захвата есть имя. Найдём по нему номер группы для последующего чтения совпадения.

  ```lm2
  int: groupNumber := text\regex\pcre2\pcre2_substring_number_from_name_8(pattern groupName)
  int: found := groupNumber > 0
  ```

  Положительное число обозначает номер группы. Если имя отсутствует или ему соответствуют разные номера, получим отрицательный код.

  **Реализация C:** [pcre2_substring.c:548 (pcre2_substring_number_from_name)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-548)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:4654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4654) · [pcre2_substring.c:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-548)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_5cae0161a2c56c27).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

<a id="purpose-replacement"></a>
## Замена и разбиение

Substitute применяет шаблон и формирует строку замены в выходном буфере. Обработчики substitution позволяют проверять или изменять процесс; длину результата сверяют с ёмкостью назначения.

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2`, `arg3`, `arg4`, `arg5`, `arg6`, `arg7` | В pcre2_substitute первые семь позиций совпадают с pcre2_match: code, вход, длина, начальная позиция, flags, match data и match context. |
| `arg8`, `arg9`, `arg10`, `arg11` | В pcre2_substitute arg8/arg9 — строка замены и её длина, arg10 — выходной буфер, arg11 — его ёмкость на входе и длина результата на выходе, в кодовых единицах. |
| `arg1`, `arg2`, `arg3` | В set_substitute_* arg1 — match context, arg2 — обработчик замены или регистра, arg3 — передаваемое ему пользовательское состояние. |

- [`text\regex\pcre2_set_substitute_callout_16`](../../docs/core_catalog/bindings/text.lm2#L5272)

  **Форма вызова [`pcre2_set_substitute_callout_16`](../../docs/core_catalog/bindings/text.lm2#L5272):**

  ```lm2
  text\regex\pcre2\pcre2_set_substitute_callout_16(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [pcre2_context.c:456 (pcre2_set_substitute_callout)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-456)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:5262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5262) · [pcre2_context.c:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-456)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_6baf620022fe5e7e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_substitute_callout_32`](../../docs/core_catalog/bindings/text.lm2#L5388)

  **Форма вызова [`pcre2_set_substitute_callout_32`](../../docs/core_catalog/bindings/text.lm2#L5388):**

  ```lm2
  text\regex\pcre2\pcre2_set_substitute_callout_32(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [pcre2_context.c:456 (pcre2_set_substitute_callout)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-456)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:5378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5378) · [pcre2_context.c:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-456)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_281d863ab01039d5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_substitute_callout_8`](../../docs/core_catalog/bindings/text.lm2#L5504)

  **Форма вызова [`pcre2_set_substitute_callout_8`](../../docs/core_catalog/bindings/text.lm2#L5504):**

  ```lm2
  text\regex\pcre2\pcre2_set_substitute_callout_8(input_arg1 input_arg2 input_arg3)
  ```

  <a id="worked-capi_b56faff9bfddc8d7"></a>
  **Пример на LMX · `pcre2_set_substitute_callout_8`**

  Сверим ответ `pcre2_set_substitute_callout_8` с контрольным значением `expected` того же типа.

  ```lm2
  int: observed := text\regex\pcre2\pcre2_set_substitute_callout_8(inputPcre2MatchContext81 inputPcre2SetSubstituteCallout8Arg2Callback2 arg3)
  int: matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [pcre2_context.c:456 (pcre2_set_substitute_callout)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-456)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:5494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5494) · [pcre2_context.c:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-456)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_b56faff9bfddc8d7).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_substitute_case_callout_16`](../../docs/core_catalog/bindings/text.lm2#L5287)

  **Форма вызова [`pcre2_set_substitute_case_callout_16`](../../docs/core_catalog/bindings/text.lm2#L5287):**

  ```lm2
  text\regex\pcre2\pcre2_set_substitute_case_callout_16(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [pcre2_context.c:466 (pcre2_set_substitute_case_callout)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-466)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:5277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5277) · [pcre2_context.c:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-466)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_7dae3ef705b226dc).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_substitute_case_callout_32`](../../docs/core_catalog/bindings/text.lm2#L5403)

  **Форма вызова [`pcre2_set_substitute_case_callout_32`](../../docs/core_catalog/bindings/text.lm2#L5403):**

  ```lm2
  text\regex\pcre2\pcre2_set_substitute_case_callout_32(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [pcre2_context.c:466 (pcre2_set_substitute_case_callout)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-466)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:5393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5393) · [pcre2_context.c:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-466)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_80d25dc5aaa66d68).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_substitute_case_callout_8`](../../docs/core_catalog/bindings/text.lm2#L5519)

  **Форма вызова [`pcre2_set_substitute_case_callout_8`](../../docs/core_catalog/bindings/text.lm2#L5519):**

  ```lm2
  text\regex\pcre2\pcre2_set_substitute_case_callout_8(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [pcre2_context.c:466 (pcre2_set_substitute_case_callout)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-466)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:5509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5509) · [pcre2_context.c:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-466)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_8b6df1864a6ecf9f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substitute_16`](../../docs/core_catalog/bindings/text.lm2#L4416)

  **Форма вызова [`pcre2_substitute_16`](../../docs/core_catalog/bindings/text.lm2#L4416):**

  ```lm2
  text\regex\pcre2\pcre2_substitute_16(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7 input_arg8 input_arg9 input_arg10 input_arg11)
  ```

  **Реализация C:** [pcre2_substitute.c:743 (pcre2_substitute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substitute.c&lang=ru#line-743)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:4390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4390) · [pcre2_substitute.c:743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substitute.c&lang=ru#line-743)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_f92d64703d59b1df).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substitute_32`](../../docs/core_catalog/bindings/text.lm2#L4608)

  **Форма вызова [`pcre2_substitute_32`](../../docs/core_catalog/bindings/text.lm2#L4608):**

  ```lm2
  text\regex\pcre2\pcre2_substitute_32(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7 input_arg8 input_arg9 input_arg10 input_arg11)
  ```

  **Реализация C:** [pcre2_substitute.c:743 (pcre2_substitute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substitute.c&lang=ru#line-743)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:4582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4582) · [pcre2_substitute.c:743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substitute.c&lang=ru#line-743)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_f48d9a1799dfcbba).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substitute_8`](../../docs/core_catalog/bindings/text.lm2#L4734)

  **Форма вызова [`pcre2_substitute_8`](../../docs/core_catalog/bindings/text.lm2#L4734):**

  ```lm2
  text\regex\pcre2\pcre2_substitute_8(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7 input_arg8 input_arg9 input_arg10 input_arg11)
  ```

  **Реализация C:** [pcre2_substitute.c:743 (pcre2_substitute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substitute.c&lang=ru#line-743)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:4708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4708) · [pcre2_substitute.c:743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substitute.c&lang=ru#line-743)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_5d1f97bc7ea3ac38).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

<a id="purpose-resources"></a>
## Контексты, память и диагностика

Скомпилированный код, match data, контексты и JIT stack имеют отдельные операции создания и освобождения. Имена с одинаковой основой и разными суффиксами ширины выполняют одну задачу над разными кодовыми единицами.

### Скомпилированные шаблоны и сведения

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2`, `arg3`, `arg4`, `arg5` | Serialize_encode получает массив code, их число, места для байтов/размера и general context (arg1–5); decode — массив назначения, число, байты и context (arg1–4). |
| `arg1` | У code_copy/free arg1 — скомпилированный шаблон; у serialize_free/get_number_of_codes — сериализованные байты. |

- [`text\regex\pcre2_code_copy_16`](../../docs/core_catalog/bindings/text.lm2#L6705)

  **Форма вызова [`pcre2_code_copy_16`](../../docs/core_catalog/bindings/text.lm2#L6705):**

  ```lm2
  text\regex\pcre2\pcre2_code_copy_16(input_arg1)
  ```

  **Реализация C:** [pcre2_compile.c:1132 (pcre2_code_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=ru#line-1132)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:6700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6700) · [pcre2_compile.c:1132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=ru#line-1132)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_d5e51d8f79f48ad7).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_code_copy_32`](../../docs/core_catalog/bindings/text.lm2#L6720)

  **Форма вызова [`pcre2_code_copy_32`](../../docs/core_catalog/bindings/text.lm2#L6720):**

  ```lm2
  text\regex\pcre2\pcre2_code_copy_32(input_arg1)
  ```

  **Реализация C:** [pcre2_compile.c:1132 (pcre2_code_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=ru#line-1132)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:6715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6715) · [pcre2_compile.c:1132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=ru#line-1132)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_b19e64325a37c4d5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_code_copy_8`](../../docs/core_catalog/bindings/text.lm2#L6735)

  **Форма вызова [`pcre2_code_copy_8`](../../docs/core_catalog/bindings/text.lm2#L6735):**

  ```lm2
  text\regex\pcre2\pcre2_code_copy_8(input_arg1)
  ```

  **Реализация C:** [pcre2_compile.c:1132 (pcre2_code_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=ru#line-1132)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:6730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6730) · [pcre2_compile.c:1132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=ru#line-1132)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_ab5e736f4b9173a3).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_code_copy_with_tables_16`](../../docs/core_catalog/bindings/text.lm2#L6710)

  **Форма вызова [`pcre2_code_copy_with_tables_16`](../../docs/core_catalog/bindings/text.lm2#L6710):**

  ```lm2
  text\regex\pcre2\pcre2_code_copy_with_tables_16(input_arg1)
  ```

  **Реализация C:** [pcre2_compile.c:1166 (pcre2_code_copy_with_tables)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=ru#line-1166)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:6700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6700) · [pcre2_compile.c:1166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=ru#line-1166)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_60d83b46a3ef0d47).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_code_copy_with_tables_32`](../../docs/core_catalog/bindings/text.lm2#L6725)

  **Форма вызова [`pcre2_code_copy_with_tables_32`](../../docs/core_catalog/bindings/text.lm2#L6725):**

  ```lm2
  text\regex\pcre2\pcre2_code_copy_with_tables_32(input_arg1)
  ```

  **Реализация C:** [pcre2_compile.c:1166 (pcre2_code_copy_with_tables)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=ru#line-1166)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:6715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6715) · [pcre2_compile.c:1166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=ru#line-1166)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_49be99c31e3dd2fb).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_code_copy_with_tables_8`](../../docs/core_catalog/bindings/text.lm2#L6740)

  **Форма вызова [`pcre2_code_copy_with_tables_8`](../../docs/core_catalog/bindings/text.lm2#L6740):**

  ```lm2
  text\regex\pcre2\pcre2_code_copy_with_tables_8(input_arg1)
  ```

  **Реализация C:** [pcre2_compile.c:1166 (pcre2_code_copy_with_tables)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=ru#line-1166)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:6730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6730) · [pcre2_compile.c:1166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=ru#line-1166)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_24c9b02afbcaaca9).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_code_free_16`](../../docs/core_catalog/bindings/text.lm2#L6749)

  **Форма вызова [`pcre2_code_free_16`](../../docs/core_catalog/bindings/text.lm2#L6749):**

  ```lm2
  text\regex\pcre2\pcre2_code_free_16(input_arg1)
  ```

  **Реализация C:** [pcre2_compile.c:1201 (pcre2_code_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=ru#line-1201)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:6745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6745) · [pcre2_compile.c:1201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=ru#line-1201)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_46e8a35be165211a).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_code_free_32`](../../docs/core_catalog/bindings/text.lm2#L6758)

  **Форма вызова [`pcre2_code_free_32`](../../docs/core_catalog/bindings/text.lm2#L6758):**

  ```lm2
  text\regex\pcre2\pcre2_code_free_32(input_arg1)
  ```

  **Реализация C:** [pcre2_compile.c:1201 (pcre2_code_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=ru#line-1201)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6754) · [pcre2_compile.c:1201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=ru#line-1201)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_40b5e2ab1649f6df).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_code_free_8`](../../docs/core_catalog/bindings/text.lm2#L6767)

  **Форма вызова [`pcre2_code_free_8`](../../docs/core_catalog/bindings/text.lm2#L6767):**

  ```lm2
  text\regex\pcre2\pcre2_code_free_8(input_arg1)
  ```

  **Реализация C:** [pcre2_compile.c:1201 (pcre2_code_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=ru#line-1201)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:6763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6763) · [pcre2_compile.c:1201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=ru#line-1201)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_3964b79b85194e22).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_serialize_decode_16`](../../docs/core_catalog/bindings/text.lm2#L5991)

  **Форма вызова [`pcre2_serialize_decode_16`](../../docs/core_catalog/bindings/text.lm2#L5991):**

  ```lm2
  text\regex\pcre2\pcre2_serialize_decode_16(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [pcre2_serialize.c:161 (pcre2_serialize_decode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=ru#line-161)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:5980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5980) · [pcre2_serialize.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=ru#line-161)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_291c7f85e888e7d4).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_serialize_decode_32`](../../docs/core_catalog/bindings/text.lm2#L6007)

  **Форма вызова [`pcre2_serialize_decode_32`](../../docs/core_catalog/bindings/text.lm2#L6007):**

  ```lm2
  text\regex\pcre2\pcre2_serialize_decode_32(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [pcre2_serialize.c:161 (pcre2_serialize_decode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=ru#line-161)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:5996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5996) · [pcre2_serialize.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=ru#line-161)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_07a8ced2dcb54985).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_serialize_decode_8`](../../docs/core_catalog/bindings/text.lm2#L6023)

  **Форма вызова [`pcre2_serialize_decode_8`](../../docs/core_catalog/bindings/text.lm2#L6023):**

  ```lm2
  text\regex\pcre2\pcre2_serialize_decode_8(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [pcre2_serialize.c:161 (pcre2_serialize_decode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=ru#line-161)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:6012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6012) · [pcre2_serialize.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=ru#line-161)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_a294758c446da8b6).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_serialize_encode_16`](../../docs/core_catalog/bindings/text.lm2#L5939)

  **Форма вызова [`pcre2_serialize_encode_16`](../../docs/core_catalog/bindings/text.lm2#L5939):**

  ```lm2
  text\regex\pcre2\pcre2_serialize_encode_16(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  **Реализация C:** [pcre2_serialize.c:70 (pcre2_serialize_encode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=ru#line-70)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:5926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5926) · [pcre2_serialize.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=ru#line-70)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_b523b38bdc60c7ce).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_serialize_encode_32`](../../docs/core_catalog/bindings/text.lm2#L5957)

  **Форма вызова [`pcre2_serialize_encode_32`](../../docs/core_catalog/bindings/text.lm2#L5957):**

  ```lm2
  text\regex\pcre2\pcre2_serialize_encode_32(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  **Реализация C:** [pcre2_serialize.c:70 (pcre2_serialize_encode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=ru#line-70)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:5944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5944) · [pcre2_serialize.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=ru#line-70)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_9db43266f8f56392).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_serialize_encode_8`](../../docs/core_catalog/bindings/text.lm2#L5975)

  **Форма вызова [`pcre2_serialize_encode_8`](../../docs/core_catalog/bindings/text.lm2#L5975):**

  ```lm2
  text\regex\pcre2\pcre2_serialize_encode_8(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  **Реализация C:** [pcre2_serialize.c:70 (pcre2_serialize_encode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=ru#line-70)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:5962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5962) · [pcre2_serialize.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=ru#line-70)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_fa7af196a68e328e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_serialize_free_16`](../../docs/core_catalog/bindings/text.lm2#L7352)

  **Форма вызова [`pcre2_serialize_free_16`](../../docs/core_catalog/bindings/text.lm2#L7352):**

  ```lm2
  text\regex\pcre2\pcre2_serialize_free_16(input_arg1)
  ```

  **Реализация C:** [pcre2_serialize.c:286 (pcre2_serialize_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=ru#line-286)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:7348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-7348) · [pcre2_serialize.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=ru#line-286)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_54f0993615cc77d7).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_serialize_free_32`](../../docs/core_catalog/bindings/text.lm2#L7357)

  **Форма вызова [`pcre2_serialize_free_32`](../../docs/core_catalog/bindings/text.lm2#L7357):**

  ```lm2
  text\regex\pcre2\pcre2_serialize_free_32(input_arg1)
  ```

  **Реализация C:** [pcre2_serialize.c:286 (pcre2_serialize_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=ru#line-286)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:7348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-7348) · [pcre2_serialize.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=ru#line-286)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_cd6722dc66e2c4c6).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_serialize_free_8`](../../docs/core_catalog/bindings/text.lm2#L7362)

  **Форма вызова [`pcre2_serialize_free_8`](../../docs/core_catalog/bindings/text.lm2#L7362):**

  ```lm2
  text\regex\pcre2\pcre2_serialize_free_8(input_arg1)
  ```

  **Реализация C:** [pcre2_serialize.c:286 (pcre2_serialize_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=ru#line-286)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:7348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-7348) · [pcre2_serialize.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=ru#line-286)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_bd08d594f3e2c9dc).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_serialize_get_number_of_codes_16`](../../docs/core_catalog/bindings/text.lm2#L4083)

  **Форма вызова [`pcre2_serialize_get_number_of_codes_16`](../../docs/core_catalog/bindings/text.lm2#L4083):**

  ```lm2
  text\regex\pcre2\pcre2_serialize_get_number_of_codes_16(input_arg1)
  ```

  **Реализация C:** [pcre2_serialize.c:268 (pcre2_serialize_get_number_of_codes)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=ru#line-268)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:4078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4078) · [pcre2_serialize.c:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=ru#line-268)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_4abaa1f556bf9e84).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_serialize_get_number_of_codes_32`](../../docs/core_catalog/bindings/text.lm2#L4088)

  **Форма вызова [`pcre2_serialize_get_number_of_codes_32`](../../docs/core_catalog/bindings/text.lm2#L4088):**

  ```lm2
  text\regex\pcre2\pcre2_serialize_get_number_of_codes_32(input_arg1)
  ```

  **Реализация C:** [pcre2_serialize.c:268 (pcre2_serialize_get_number_of_codes)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=ru#line-268)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:4078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4078) · [pcre2_serialize.c:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=ru#line-268)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_55124a7b663ef95b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_serialize_get_number_of_codes_8`](../../docs/core_catalog/bindings/text.lm2#L4093)

  **Форма вызова [`pcre2_serialize_get_number_of_codes_8`](../../docs/core_catalog/bindings/text.lm2#L4093):**

  ```lm2
  text\regex\pcre2\pcre2_serialize_get_number_of_codes_8(input_arg1)
  ```

  <a id="worked-capi_5be393a8d5a237f2"></a>
  **Пример на LMX · `pcre2_serialize_get_number_of_codes_8`**

  Сравним результат `pcre2_serialize_get_number_of_codes_8` с порогом 16, включая саму границу.

  ```lm2
  int32_t: measured := text\regex\pcre2\pcre2_serialize_get_number_of_codes_8(inputUint8TPtr1)
  int: atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [pcre2_serialize.c:268 (pcre2_serialize_get_number_of_codes)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=ru#line-268)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:4078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4078) · [pcre2_serialize.c:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=ru#line-268)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_5be393a8d5a237f2).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

### Общие контексты и ограничения

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2`, `arg3`, `arg4` | В set_* arg1 — соответствующий compile/match/general context, следующие позиции задают параметр или callback с его данными. General_context_create получает malloc, free и memory_data (arg1–3). |

- [`text\regex\pcre2_convert_context_copy_16`](../../docs/core_catalog/bindings/text.lm2#L6832)

  **Форма вызова [`pcre2_convert_context_copy_16`](../../docs/core_catalog/bindings/text.lm2#L6832):**

  ```lm2
  text\regex\pcre2\pcre2_convert_context_copy_16(input_arg1)
  ```

  **Реализация C:** [pcre2_context.c:267 (pcre2_convert_context_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-267)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:6826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6826) · [pcre2_context.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-267)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_c8f4a4b0ecb9af2e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_convert_context_copy_32`](../../docs/core_catalog/bindings/text.lm2#L6852)

  **Форма вызова [`pcre2_convert_context_copy_32`](../../docs/core_catalog/bindings/text.lm2#L6852):**

  ```lm2
  text\regex\pcre2\pcre2_convert_context_copy_32(input_arg1)
  ```

  **Реализация C:** [pcre2_context.c:267 (pcre2_convert_context_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-267)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:6846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6846) · [pcre2_context.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-267)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_f301af3c0591d962).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_convert_context_copy_8`](../../docs/core_catalog/bindings/text.lm2#L6872)

  **Форма вызова [`pcre2_convert_context_copy_8`](../../docs/core_catalog/bindings/text.lm2#L6872):**

  ```lm2
  text\regex\pcre2\pcre2_convert_context_copy_8(input_arg1)
  ```

  **Реализация C:** [pcre2_context.c:267 (pcre2_convert_context_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-267)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:6866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6866) · [pcre2_context.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-267)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_c21a470c62548377).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_convert_context_create_16`](../../docs/core_catalog/bindings/text.lm2#L6918)

  **Форма вызова [`pcre2_convert_context_create_16`](../../docs/core_catalog/bindings/text.lm2#L6918):**

  ```lm2
  text\regex\pcre2\pcre2_convert_context_create_16(input_arg1)
  ```

  **Реализация C:** [pcre2_context.c:214 (pcre2_convert_context_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-214)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:6913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6913) · [pcre2_context.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-214)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_4ccce1012d31fcfc).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_convert_context_create_32`](../../docs/core_catalog/bindings/text.lm2#L6977)

  **Форма вызова [`pcre2_convert_context_create_32`](../../docs/core_catalog/bindings/text.lm2#L6977):**

  ```lm2
  text\regex\pcre2\pcre2_convert_context_create_32(input_arg1)
  ```

  **Реализация C:** [pcre2_context.c:214 (pcre2_convert_context_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-214)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:6972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6972) · [pcre2_context.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-214)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_453d425367a13a1a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_convert_context_create_8`](../../docs/core_catalog/bindings/text.lm2#L7036)

  **Форма вызова [`pcre2_convert_context_create_8`](../../docs/core_catalog/bindings/text.lm2#L7036):**

  ```lm2
  text\regex\pcre2\pcre2_convert_context_create_8(input_arg1)
  ```

  **Реализация C:** [pcre2_context.c:214 (pcre2_convert_context_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-214)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:7031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-7031) · [pcre2_context.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-214)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_9a828a3da29ca1d5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_convert_context_free_16`](../../docs/core_catalog/bindings/text.lm2#L6841)

  **Форма вызова [`pcre2_convert_context_free_16`](../../docs/core_catalog/bindings/text.lm2#L6841):**

  ```lm2
  text\regex\pcre2\pcre2_convert_context_free_16(input_arg1)
  ```

  **Реализация C:** [pcre2_context.c:307 (pcre2_convert_context_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-307)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:6836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6836) · [pcre2_context.c:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-307)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_3c5000505480370b).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_convert_context_free_32`](../../docs/core_catalog/bindings/text.lm2#L6861)

  **Форма вызова [`pcre2_convert_context_free_32`](../../docs/core_catalog/bindings/text.lm2#L6861):**

  ```lm2
  text\regex\pcre2\pcre2_convert_context_free_32(input_arg1)
  ```

  **Реализация C:** [pcre2_context.c:307 (pcre2_convert_context_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-307)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:6856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6856) · [pcre2_context.c:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-307)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_c94538699dc702c3).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_convert_context_free_8`](../../docs/core_catalog/bindings/text.lm2#L6881)

  **Форма вызова [`pcre2_convert_context_free_8`](../../docs/core_catalog/bindings/text.lm2#L6881):**

  ```lm2
  text\regex\pcre2\pcre2_convert_context_free_8(input_arg1)
  ```

  **Реализация C:** [pcre2_context.c:307 (pcre2_convert_context_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-307)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:6876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6876) · [pcre2_context.c:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-307)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_112c45e7cb14e47d).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_general_context_copy_16`](../../docs/core_catalog/bindings/text.lm2#L6891)

  **Форма вызова [`pcre2_general_context_copy_16`](../../docs/core_catalog/bindings/text.lm2#L6891):**

  ```lm2
  text\regex\pcre2\pcre2_general_context_copy_16(input_arg1)
  ```

  **Реализация C:** [pcre2_context.c:231 (pcre2_general_context_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-231)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:6886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6886) · [pcre2_context.c:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-231)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_a60d7dfb60bb9ee4).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_general_context_copy_32`](../../docs/core_catalog/bindings/text.lm2#L6950)

  **Форма вызова [`pcre2_general_context_copy_32`](../../docs/core_catalog/bindings/text.lm2#L6950):**

  ```lm2
  text\regex\pcre2\pcre2_general_context_copy_32(input_arg1)
  ```

  **Реализация C:** [pcre2_context.c:231 (pcre2_general_context_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-231)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:6945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6945) · [pcre2_context.c:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-231)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_cf13c67d8d8923b3).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_general_context_copy_8`](../../docs/core_catalog/bindings/text.lm2#L7009)

  **Форма вызова [`pcre2_general_context_copy_8`](../../docs/core_catalog/bindings/text.lm2#L7009):**

  ```lm2
  text\regex\pcre2\pcre2_general_context_copy_8(input_arg1)
  ```

  **Реализация C:** [pcre2_context.c:231 (pcre2_general_context_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-231)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:7004](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-7004) · [pcre2_context.c:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-231)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_7341db1fe9601a44).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_general_context_create_16`](../../docs/core_catalog/bindings/text.lm2#L4303)

  **Форма вызова [`pcre2_general_context_create_16`](../../docs/core_catalog/bindings/text.lm2#L4303):**

  ```lm2
  text\regex\pcre2\pcre2_general_context_create_16(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [pcre2_context.c:111 (pcre2_general_context_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-111)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:4294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4294) · [pcre2_context.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-111)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_48301d6027a1abf6).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_general_context_create_32`](../../docs/core_catalog/bindings/text.lm2#L4317)

  **Форма вызова [`pcre2_general_context_create_32`](../../docs/core_catalog/bindings/text.lm2#L4317):**

  ```lm2
  text\regex\pcre2\pcre2_general_context_create_32(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [pcre2_context.c:111 (pcre2_general_context_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-111)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:4308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4308) · [pcre2_context.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-111)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_a466018561340e4a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_general_context_create_8`](../../docs/core_catalog/bindings/text.lm2#L4331)

  **Форма вызова [`pcre2_general_context_create_8`](../../docs/core_catalog/bindings/text.lm2#L4331):**

  ```lm2
  text\regex\pcre2\pcre2_general_context_create_8(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [pcre2_context.c:111 (pcre2_general_context_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-111)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:4322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4322) · [pcre2_context.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-111)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_226c8e13d8ae6367).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_general_context_free_16`](../../docs/core_catalog/bindings/text.lm2#L6935)

  **Форма вызова [`pcre2_general_context_free_16`](../../docs/core_catalog/bindings/text.lm2#L6935):**

  ```lm2
  text\regex\pcre2\pcre2_general_context_free_16(input_arg1)
  ```

  **Реализация C:** [pcre2_context.c:283 (pcre2_general_context_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-283)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:6931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6931) · [pcre2_context.c:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-283)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_da5ab2033dccfc94).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_general_context_free_32`](../../docs/core_catalog/bindings/text.lm2#L6994)

  **Форма вызова [`pcre2_general_context_free_32`](../../docs/core_catalog/bindings/text.lm2#L6994):**

  ```lm2
  text\regex\pcre2\pcre2_general_context_free_32(input_arg1)
  ```

  **Реализация C:** [pcre2_context.c:283 (pcre2_general_context_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-283)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:6990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6990) · [pcre2_context.c:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-283)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_9d0e75e6688a9ecf).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_general_context_free_8`](../../docs/core_catalog/bindings/text.lm2#L7053)

  **Форма вызова [`pcre2_general_context_free_8`](../../docs/core_catalog/bindings/text.lm2#L7053):**

  ```lm2
  text\regex\pcre2\pcre2_general_context_free_8(input_arg1)
  ```

  **Реализация C:** [pcre2_context.c:283 (pcre2_general_context_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-283)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:7049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-7049) · [pcre2_context.c:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-283)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_e0b30ebb3a44a305).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_maketables_16`](../../docs/core_catalog/bindings/text.lm2#L6900)

  **Форма вызова [`pcre2_maketables_16`](../../docs/core_catalog/bindings/text.lm2#L6900):**

  ```lm2
  text\regex\pcre2\pcre2_maketables_16(input_arg1)
  ```

  **Реализация C:** [pcre2_maketables.c:81 (pcre2_maketables)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_maketables.c&lang=ru#line-81)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:6895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6895) · [pcre2_maketables.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_maketables.c&lang=ru#line-81)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_51ddab3aa80e5f63).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_maketables_32`](../../docs/core_catalog/bindings/text.lm2#L6959)

  **Форма вызова [`pcre2_maketables_32`](../../docs/core_catalog/bindings/text.lm2#L6959):**

  ```lm2
  text\regex\pcre2\pcre2_maketables_32(input_arg1)
  ```

  **Реализация C:** [pcre2_maketables.c:81 (pcre2_maketables)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_maketables.c&lang=ru#line-81)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:6954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6954) · [pcre2_maketables.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_maketables.c&lang=ru#line-81)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_a68a1a344d86b028).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_maketables_8`](../../docs/core_catalog/bindings/text.lm2#L7018)

  **Форма вызова [`pcre2_maketables_8`](../../docs/core_catalog/bindings/text.lm2#L7018):**

  ```lm2
  text\regex\pcre2\pcre2_maketables_8(input_arg1)
  ```

  **Реализация C:** [pcre2_maketables.c:81 (pcre2_maketables)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_maketables.c&lang=ru#line-81)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:7013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-7013) · [pcre2_maketables.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_maketables.c&lang=ru#line-81)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_dddf8a3369dd0416).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_maketables_free_16`](../../docs/core_catalog/bindings/text.lm2#L5191)

  **Форма вызова [`pcre2_maketables_free_16`](../../docs/core_catalog/bindings/text.lm2#L5191):**

  ```lm2
  text\regex\pcre2\pcre2_maketables_free_16(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_maketables.c:168 (pcre2_maketables_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_maketables.c&lang=ru#line-168)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:5185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5185) · [pcre2_maketables.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_maketables.c&lang=ru#line-168)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_db8f7cc299f686dd).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_maketables_free_32`](../../docs/core_catalog/bindings/text.lm2#L5202)

  **Форма вызова [`pcre2_maketables_free_32`](../../docs/core_catalog/bindings/text.lm2#L5202):**

  ```lm2
  text\regex\pcre2\pcre2_maketables_free_32(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_maketables.c:168 (pcre2_maketables_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_maketables.c&lang=ru#line-168)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:5196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5196) · [pcre2_maketables.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_maketables.c&lang=ru#line-168)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_1e2b5d517fa6141c).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_maketables_free_8`](../../docs/core_catalog/bindings/text.lm2#L5213)

  **Форма вызова [`pcre2_maketables_free_8`](../../docs/core_catalog/bindings/text.lm2#L5213):**

  ```lm2
  text\regex\pcre2\pcre2_maketables_free_8(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_maketables.c:168 (pcre2_maketables_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_maketables.c&lang=ru#line-168)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:5207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5207) · [pcre2_maketables.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_maketables.c&lang=ru#line-168)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_12460a7ecd699145).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_bsr_16`](../../docs/core_catalog/bindings/text.lm2#L4918)

  **Форма вызова [`pcre2_set_bsr_16`](../../docs/core_catalog/bindings/text.lm2#L4918):**

  ```lm2
  text\regex\pcre2\pcre2_set_bsr_16(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_context.c:334 (pcre2_set_bsr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-334)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:4911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4911) · [pcre2_context.c:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-334)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_2c1f087327bb17f4).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_bsr_32`](../../docs/core_catalog/bindings/text.lm2#L5004)

  **Форма вызова [`pcre2_set_bsr_32`](../../docs/core_catalog/bindings/text.lm2#L5004):**

  ```lm2
  text\regex\pcre2\pcre2_set_bsr_32(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_context.c:334 (pcre2_set_bsr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-334)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:4997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4997) · [pcre2_context.c:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-334)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_1b376dcf3d3c24f7).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_bsr_8`](../../docs/core_catalog/bindings/text.lm2#L5090)

  **Форма вызова [`pcre2_set_bsr_8`](../../docs/core_catalog/bindings/text.lm2#L5090):**

  ```lm2
  text\regex\pcre2\pcre2_set_bsr_8(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_context.c:334 (pcre2_set_bsr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-334)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:5083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5083) · [pcre2_context.c:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-334)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_51177eb04fdc1adc).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_callout_16`](../../docs/core_catalog/bindings/text.lm2#L5241)

  **Форма вызова [`pcre2_set_callout_16`](../../docs/core_catalog/bindings/text.lm2#L5241):**

  ```lm2
  text\regex\pcre2\pcre2_set_callout_16(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [pcre2_context.c:447 (pcre2_set_callout)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-447)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:5231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5231) · [pcre2_context.c:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-447)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_02ba9a766bdc55ed).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_callout_32`](../../docs/core_catalog/bindings/text.lm2#L5357)

  **Форма вызова [`pcre2_set_callout_32`](../../docs/core_catalog/bindings/text.lm2#L5357):**

  ```lm2
  text\regex\pcre2\pcre2_set_callout_32(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [pcre2_context.c:447 (pcre2_set_callout)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-447)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:5347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5347) · [pcre2_context.c:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-447)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_10f623aee4743407).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_callout_8`](../../docs/core_catalog/bindings/text.lm2#L5473)

  **Форма вызова [`pcre2_set_callout_8`](../../docs/core_catalog/bindings/text.lm2#L5473):**

  ```lm2
  text\regex\pcre2\pcre2_set_callout_8(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [pcre2_context.c:447 (pcre2_set_callout)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-447)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:5463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5463) · [pcre2_context.c:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-447)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_5db9064efa15c4e3).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_character_tables_16`](../../docs/core_catalog/bindings/text.lm2#L4874)

  **Форма вызова [`pcre2_set_character_tables_16`](../../docs/core_catalog/bindings/text.lm2#L4874):**

  ```lm2
  text\regex\pcre2\pcre2_set_character_tables_16(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_context.c:326 (pcre2_set_character_tables)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-326)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:4867](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4867) · [pcre2_context.c:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-326)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_2ce744dd1339bb18).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_character_tables_32`](../../docs/core_catalog/bindings/text.lm2#L4960)

  **Форма вызова [`pcre2_set_character_tables_32`](../../docs/core_catalog/bindings/text.lm2#L4960):**

  ```lm2
  text\regex\pcre2\pcre2_set_character_tables_32(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_context.c:326 (pcre2_set_character_tables)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-326)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:4953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4953) · [pcre2_context.c:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-326)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_504a111d5c19073b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_character_tables_8`](../../docs/core_catalog/bindings/text.lm2#L5046)

  **Форма вызова [`pcre2_set_character_tables_8`](../../docs/core_catalog/bindings/text.lm2#L5046):**

  ```lm2
  text\regex\pcre2\pcre2_set_character_tables_8(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_context.c:326 (pcre2_set_character_tables)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-326)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:5039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5039) · [pcre2_context.c:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-326)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_b410c9463e5d7bb5).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_depth_limit_16`](../../docs/core_catalog/bindings/text.lm2#L5311)

  **Форма вызова [`pcre2_set_depth_limit_16`](../../docs/core_catalog/bindings/text.lm2#L5311):**

  ```lm2
  text\regex\pcre2\pcre2_set_depth_limit_16(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_context.c:491 (pcre2_set_depth_limit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-491)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:5304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5304) · [pcre2_context.c:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-491)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_82f6e1d20a01ac7a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_depth_limit_32`](../../docs/core_catalog/bindings/text.lm2#L5427)

  **Форма вызова [`pcre2_set_depth_limit_32`](../../docs/core_catalog/bindings/text.lm2#L5427):**

  ```lm2
  text\regex\pcre2\pcre2_set_depth_limit_32(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_context.c:491 (pcre2_set_depth_limit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-491)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:5420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5420) · [pcre2_context.c:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-491)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_c81c8ea31f2d5c30).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_depth_limit_8`](../../docs/core_catalog/bindings/text.lm2#L5543)

  **Форма вызова [`pcre2_set_depth_limit_8`](../../docs/core_catalog/bindings/text.lm2#L5543):**

  ```lm2
  text\regex\pcre2\pcre2_set_depth_limit_8(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_context.c:491 (pcre2_set_depth_limit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-491)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:5536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5536) · [pcre2_context.c:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-491)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_a36432fba8576e64).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_glob_escape_16`](../../docs/core_catalog/bindings/text.lm2#L5133)

  **Форма вызова [`pcre2_set_glob_escape_16`](../../docs/core_catalog/bindings/text.lm2#L5133):**

  ```lm2
  text\regex\pcre2\pcre2_set_glob_escape_16(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_context.c:548 (pcre2_set_glob_escape)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-548)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:5125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5125) · [pcre2_context.c:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-548)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_e8bfcb648a150cda).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_glob_escape_32`](../../docs/core_catalog/bindings/text.lm2#L5153)

  **Форма вызова [`pcre2_set_glob_escape_32`](../../docs/core_catalog/bindings/text.lm2#L5153):**

  ```lm2
  text\regex\pcre2\pcre2_set_glob_escape_32(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_context.c:548 (pcre2_set_glob_escape)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-548)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:5145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5145) · [pcre2_context.c:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-548)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_72d26c6c40b6ee52).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_glob_escape_8`](../../docs/core_catalog/bindings/text.lm2#L5173)

  **Форма вызова [`pcre2_set_glob_escape_8`](../../docs/core_catalog/bindings/text.lm2#L5173):**

  ```lm2
  text\regex\pcre2\pcre2_set_glob_escape_8(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_context.c:548 (pcre2_set_glob_escape)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-548)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:5165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5165) · [pcre2_context.c:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-548)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_4e9c579ee234a994).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_glob_separator_16`](../../docs/core_catalog/bindings/text.lm2#L5140)

  **Форма вызова [`pcre2_set_glob_separator_16`](../../docs/core_catalog/bindings/text.lm2#L5140):**

  ```lm2
  text\regex\pcre2\pcre2_set_glob_separator_16(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_context.c:529 (pcre2_set_glob_separator)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-529)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:5125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5125) · [pcre2_context.c:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-529)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_33a6f348bdcac3c0).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_glob_separator_32`](../../docs/core_catalog/bindings/text.lm2#L5160)

  **Форма вызова [`pcre2_set_glob_separator_32`](../../docs/core_catalog/bindings/text.lm2#L5160):**

  ```lm2
  text\regex\pcre2\pcre2_set_glob_separator_32(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_context.c:529 (pcre2_set_glob_separator)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-529)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:5145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5145) · [pcre2_context.c:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-529)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_6be380eb3494045b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_glob_separator_8`](../../docs/core_catalog/bindings/text.lm2#L5180)

  **Форма вызова [`pcre2_set_glob_separator_8`](../../docs/core_catalog/bindings/text.lm2#L5180):**

  ```lm2
  text\regex\pcre2\pcre2_set_glob_separator_8(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_context.c:529 (pcre2_set_glob_separator)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-529)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:5165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5165) · [pcre2_context.c:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-529)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_1ffeba5c212f82b8).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_heap_limit_16`](../../docs/core_catalog/bindings/text.lm2#L5317)

  **Форма вызова [`pcre2_set_heap_limit_16`](../../docs/core_catalog/bindings/text.lm2#L5317):**

  ```lm2
  text\regex\pcre2\pcre2_set_heap_limit_16(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_context.c:477 (pcre2_set_heap_limit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-477)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:5304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5304) · [pcre2_context.c:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-477)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_45c276d37e79eeb7).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_heap_limit_32`](../../docs/core_catalog/bindings/text.lm2#L5433)

  **Форма вызова [`pcre2_set_heap_limit_32`](../../docs/core_catalog/bindings/text.lm2#L5433):**

  ```lm2
  text\regex\pcre2\pcre2_set_heap_limit_32(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_context.c:477 (pcre2_set_heap_limit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-477)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:5420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5420) · [pcre2_context.c:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-477)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_1ced021471262bf0).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_heap_limit_8`](../../docs/core_catalog/bindings/text.lm2#L5549)

  **Форма вызова [`pcre2_set_heap_limit_8`](../../docs/core_catalog/bindings/text.lm2#L5549):**

  ```lm2
  text\regex\pcre2\pcre2_set_heap_limit_8(input_arg1 input_arg2)
  ```

  <a id="worked-capi_569b3ecf5fe62978"></a>
  **Пример на LMX · `pcre2_set_heap_limit_8`**

  Сверим ответ `pcre2_set_heap_limit_8` с контрольным значением `expected` того же типа.

  ```lm2
  int: observed := text\regex\pcre2\pcre2_set_heap_limit_8(inputPcre2MatchContext81 inputUint32T2)
  int: matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [pcre2_context.c:477 (pcre2_set_heap_limit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-477)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:5536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5536) · [pcre2_context.c:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-477)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_569b3ecf5fe62978).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_max_varlookbehind_16`](../../docs/core_catalog/bindings/text.lm2#L4930)

  **Форма вызова [`pcre2_set_max_varlookbehind_16`](../../docs/core_catalog/bindings/text.lm2#L4930):**

  ```lm2
  text\regex\pcre2\pcre2_set_max_varlookbehind_16(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_context.c:382 (pcre2_set_max_varlookbehind)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-382)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:4911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4911) · [pcre2_context.c:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-382)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_b8d24bdae54aa26a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_max_varlookbehind_32`](../../docs/core_catalog/bindings/text.lm2#L5016)

  **Форма вызова [`pcre2_set_max_varlookbehind_32`](../../docs/core_catalog/bindings/text.lm2#L5016):**

  ```lm2
  text\regex\pcre2\pcre2_set_max_varlookbehind_32(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_context.c:382 (pcre2_set_max_varlookbehind)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-382)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:4997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4997) · [pcre2_context.c:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-382)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_2d33ce8589818c03).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_max_varlookbehind_8`](../../docs/core_catalog/bindings/text.lm2#L5102)

  **Форма вызова [`pcre2_set_max_varlookbehind_8`](../../docs/core_catalog/bindings/text.lm2#L5102):**

  ```lm2
  text\regex\pcre2\pcre2_set_max_varlookbehind_8(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_context.c:382 (pcre2_set_max_varlookbehind)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-382)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:5083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5083) · [pcre2_context.c:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-382)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_a15eda41dfadbae7).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_offset_limit_16`](../../docs/core_catalog/bindings/text.lm2#L5299)

  **Форма вызова [`pcre2_set_offset_limit_16`](../../docs/core_catalog/bindings/text.lm2#L5299):**

  ```lm2
  text\regex\pcre2\pcre2_set_offset_limit_16(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_context.c:498 (pcre2_set_offset_limit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-498)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:5292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5292) · [pcre2_context.c:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-498)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_6dfa940c6957720b).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_offset_limit_32`](../../docs/core_catalog/bindings/text.lm2#L5415)

  **Форма вызова [`pcre2_set_offset_limit_32`](../../docs/core_catalog/bindings/text.lm2#L5415):**

  ```lm2
  text\regex\pcre2\pcre2_set_offset_limit_32(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_context.c:498 (pcre2_set_offset_limit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-498)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:5408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5408) · [pcre2_context.c:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-498)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_6072c4c59da81e91).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_offset_limit_8`](../../docs/core_catalog/bindings/text.lm2#L5531)

  **Форма вызова [`pcre2_set_offset_limit_8`](../../docs/core_catalog/bindings/text.lm2#L5531):**

  ```lm2
  text\regex\pcre2\pcre2_set_offset_limit_8(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_context.c:498 (pcre2_set_offset_limit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-498)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:5524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5524) · [pcre2_context.c:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-498)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_5125e77efdfaabbe).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_optimize_16`](../../docs/core_catalog/bindings/text.lm2#L4942)

  **Форма вызова [`pcre2_set_optimize_16`](../../docs/core_catalog/bindings/text.lm2#L4942):**

  ```lm2
  text\regex\pcre2\pcre2_set_optimize_16(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_context.c:412 (pcre2_set_optimize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-412)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:4911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4911) · [pcre2_context.c:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-412)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_5c1425a8eee330c2).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_optimize_32`](../../docs/core_catalog/bindings/text.lm2#L5028)

  **Форма вызова [`pcre2_set_optimize_32`](../../docs/core_catalog/bindings/text.lm2#L5028):**

  ```lm2
  text\regex\pcre2\pcre2_set_optimize_32(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_context.c:412 (pcre2_set_optimize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-412)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:4997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4997) · [pcre2_context.c:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-412)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_ee2e2b1a5350d0a9).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_optimize_8`](../../docs/core_catalog/bindings/text.lm2#L5114)

  **Форма вызова [`pcre2_set_optimize_8`](../../docs/core_catalog/bindings/text.lm2#L5114):**

  ```lm2
  text\regex\pcre2\pcre2_set_optimize_8(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_context.c:412 (pcre2_set_optimize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-412)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:5083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5083) · [pcre2_context.c:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-412)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_b9774b62f24ac7ec).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_parens_nest_limit_16`](../../docs/core_catalog/bindings/text.lm2#L4948)

  **Форма вызова [`pcre2_set_parens_nest_limit_16`](../../docs/core_catalog/bindings/text.lm2#L4948):**

  ```lm2
  text\regex\pcre2\pcre2_set_parens_nest_limit_16(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_context.c:389 (pcre2_set_parens_nest_limit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-389)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:4911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4911) · [pcre2_context.c:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-389)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_a3170051d96fe7dd).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_parens_nest_limit_32`](../../docs/core_catalog/bindings/text.lm2#L5034)

  **Форма вызова [`pcre2_set_parens_nest_limit_32`](../../docs/core_catalog/bindings/text.lm2#L5034):**

  ```lm2
  text\regex\pcre2\pcre2_set_parens_nest_limit_32(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_context.c:389 (pcre2_set_parens_nest_limit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-389)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:4997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4997) · [pcre2_context.c:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-389)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_4e5f79af61dc4905).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_parens_nest_limit_8`](../../docs/core_catalog/bindings/text.lm2#L5120)

  **Форма вызова [`pcre2_set_parens_nest_limit_8`](../../docs/core_catalog/bindings/text.lm2#L5120):**

  ```lm2
  text\regex\pcre2\pcre2_set_parens_nest_limit_8(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_context.c:389 (pcre2_set_parens_nest_limit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-389)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:5083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5083) · [pcre2_context.c:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-389)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_5cebbb5a17e0bdd2).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_recursion_limit_16`](../../docs/core_catalog/bindings/text.lm2#L5329)

  **Форма вызова [`pcre2_set_recursion_limit_16`](../../docs/core_catalog/bindings/text.lm2#L5329):**

  ```lm2
  text\regex\pcre2\pcre2_set_recursion_limit_16(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_context.c:508 (pcre2_set_recursion_limit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-508)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:5304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5304) · [pcre2_context.c:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-508)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_abe4afda64af5b17).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_recursion_limit_32`](../../docs/core_catalog/bindings/text.lm2#L5445)

  **Форма вызова [`pcre2_set_recursion_limit_32`](../../docs/core_catalog/bindings/text.lm2#L5445):**

  ```lm2
  text\regex\pcre2\pcre2_set_recursion_limit_32(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_context.c:508 (pcre2_set_recursion_limit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-508)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:5420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5420) · [pcre2_context.c:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-508)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_1356946083cc0d04).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_recursion_limit_8`](../../docs/core_catalog/bindings/text.lm2#L5561)

  **Форма вызова [`pcre2_set_recursion_limit_8`](../../docs/core_catalog/bindings/text.lm2#L5561):**

  ```lm2
  text\regex\pcre2\pcre2_set_recursion_limit_8(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_context.c:508 (pcre2_set_recursion_limit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-508)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:5536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5536) · [pcre2_context.c:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-508)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_da82d771a2606a25).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_recursion_memory_management_16`](../../docs/core_catalog/bindings/text.lm2#L5257)

  **Форма вызова [`pcre2_set_recursion_memory_management_16`](../../docs/core_catalog/bindings/text.lm2#L5257):**

  ```lm2
  text\regex\pcre2\pcre2_set_recursion_memory_management_16(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [pcre2_context.c:514 (pcre2_set_recursion_memory_management)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-514)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:5246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5246) · [pcre2_context.c:514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-514)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_168593367d986178).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_recursion_memory_management_32`](../../docs/core_catalog/bindings/text.lm2#L5373)

  **Форма вызова [`pcre2_set_recursion_memory_management_32`](../../docs/core_catalog/bindings/text.lm2#L5373):**

  ```lm2
  text\regex\pcre2\pcre2_set_recursion_memory_management_32(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [pcre2_context.c:514 (pcre2_set_recursion_memory_management)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-514)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:5362](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5362) · [pcre2_context.c:514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-514)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_a0809e546af8625a).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_set_recursion_memory_management_8`](../../docs/core_catalog/bindings/text.lm2#L5489)

  **Форма вызова [`pcre2_set_recursion_memory_management_8`](../../docs/core_catalog/bindings/text.lm2#L5489):**

  ```lm2
  text\regex\pcre2\pcre2_set_recursion_memory_management_8(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [pcre2_context.c:514 (pcre2_set_recursion_memory_management)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-514)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:5478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5478) · [pcre2_context.c:514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-514)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_554cb32a7f1ecb2d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

### JIT и стеки

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2`, `arg3` | Jit_stack_create получает начальную/максимальную ёмкость и general context (arg1–3); jit_stack_assign — match context, callback выбора стека и его данные. Jit_stack_free принимает стек в arg1. |

- [`text\regex\pcre2_jit_free_unused_memory_16`](../../docs/core_catalog/bindings/text.lm2#L6940)

  **Форма вызова [`pcre2_jit_free_unused_memory_16`](../../docs/core_catalog/bindings/text.lm2#L6940):**

  ```lm2
  text\regex\pcre2\pcre2_jit_free_unused_memory_16(input_arg1)
  ```

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:6931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6931) · [pcre2_jit_misc_inc.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_misc_inc.h&lang=ru#line-107) · [Адаптер LMX: text.lm2:6931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6931)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_bcd903f217d76365).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_jit_free_unused_memory_32`](../../docs/core_catalog/bindings/text.lm2#L6999)

  **Форма вызова [`pcre2_jit_free_unused_memory_32`](../../docs/core_catalog/bindings/text.lm2#L6999):**

  ```lm2
  text\regex\pcre2\pcre2_jit_free_unused_memory_32(input_arg1)
  ```

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:6990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6990) · [pcre2_jit_misc_inc.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_misc_inc.h&lang=ru#line-107) · [Адаптер LMX: text.lm2:6990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6990)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_6cbef90ba7e51dae).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_jit_free_unused_memory_8`](../../docs/core_catalog/bindings/text.lm2#L7058)

  **Форма вызова [`pcre2_jit_free_unused_memory_8`](../../docs/core_catalog/bindings/text.lm2#L7058):**

  ```lm2
  text\regex\pcre2\pcre2_jit_free_unused_memory_8(input_arg1)
  ```

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:7049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-7049) · [pcre2_jit_misc_inc.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_misc_inc.h&lang=ru#line-107) · [Адаптер LMX: text.lm2:7049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-7049)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_791a72767aac6626).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_jit_stack_assign_16`](../../docs/core_catalog/bindings/text.lm2#L5226)

  **Форма вызова [`pcre2_jit_stack_assign_16`](../../docs/core_catalog/bindings/text.lm2#L5226):**

  ```lm2
  text\regex\pcre2\pcre2_jit_stack_assign_16(input_arg1 input_arg2 input_arg3)
  ```

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:5218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5218) · [pcre2_jit_misc_inc.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_misc_inc.h&lang=ru#line-166) · [Адаптер LMX: text.lm2:5218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5218)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_88e5b928605ab3c2).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_jit_stack_assign_32`](../../docs/core_catalog/bindings/text.lm2#L5342)

  **Форма вызова [`pcre2_jit_stack_assign_32`](../../docs/core_catalog/bindings/text.lm2#L5342):**

  ```lm2
  text\regex\pcre2\pcre2_jit_stack_assign_32(input_arg1 input_arg2 input_arg3)
  ```

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:5334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5334) · [pcre2_jit_misc_inc.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_misc_inc.h&lang=ru#line-166) · [Адаптер LMX: text.lm2:5334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5334)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_e4a157ebf31d94d8).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_jit_stack_assign_8`](../../docs/core_catalog/bindings/text.lm2#L5458)

  **Форма вызова [`pcre2_jit_stack_assign_8`](../../docs/core_catalog/bindings/text.lm2#L5458):**

  ```lm2
  text\regex\pcre2\pcre2_jit_stack_assign_8(input_arg1 input_arg2 input_arg3)
  ```

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:5450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5450) · [pcre2_jit_misc_inc.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_misc_inc.h&lang=ru#line-166) · [Адаптер LMX: text.lm2:5450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5450)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_042ea732ffa45a44).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_jit_stack_create_16`](../../docs/core_catalog/bindings/text.lm2#L6055)

  **Форма вызова [`pcre2_jit_stack_create_16`](../../docs/core_catalog/bindings/text.lm2#L6055):**

  ```lm2
  text\regex\pcre2\pcre2_jit_stack_create_16(input_arg1 input_arg2 input_arg3)
  ```

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:6046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6046) · [pcre2_jit_misc_inc.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_misc_inc.h&lang=ru#line-126) · [Адаптер LMX: text.lm2:6046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6046)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_3eed2abb33e53315).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_jit_stack_create_32`](../../docs/core_catalog/bindings/text.lm2#L6069)

  **Форма вызова [`pcre2_jit_stack_create_32`](../../docs/core_catalog/bindings/text.lm2#L6069):**

  ```lm2
  text\regex\pcre2\pcre2_jit_stack_create_32(input_arg1 input_arg2 input_arg3)
  ```

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:6060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6060) · [pcre2_jit_misc_inc.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_misc_inc.h&lang=ru#line-126) · [Адаптер LMX: text.lm2:6060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6060)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_64745ce6073b2f0e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_jit_stack_create_8`](../../docs/core_catalog/bindings/text.lm2#L6083)

  **Форма вызова [`pcre2_jit_stack_create_8`](../../docs/core_catalog/bindings/text.lm2#L6083):**

  ```lm2
  text\regex\pcre2\pcre2_jit_stack_create_8(input_arg1 input_arg2 input_arg3)
  ```

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:6074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6074) · [pcre2_jit_misc_inc.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_misc_inc.h&lang=ru#line-126) · [Адаптер LMX: text.lm2:6074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6074)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_29b095b03953d6d6).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_jit_stack_free_16`](../../docs/core_catalog/bindings/text.lm2#L7067)

  **Форма вызова [`pcre2_jit_stack_free_16`](../../docs/core_catalog/bindings/text.lm2#L7067):**

  ```lm2
  text\regex\pcre2\pcre2_jit_stack_free_16(input_arg1)
  ```

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:7063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-7063) · [pcre2_jit_misc_inc.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_misc_inc.h&lang=ru#line-188) · [Адаптер LMX: text.lm2:7063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-7063)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_e96f89a816fa88ec).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_jit_stack_free_32`](../../docs/core_catalog/bindings/text.lm2#L7076)

  **Форма вызова [`pcre2_jit_stack_free_32`](../../docs/core_catalog/bindings/text.lm2#L7076):**

  ```lm2
  text\regex\pcre2\pcre2_jit_stack_free_32(input_arg1)
  ```

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:7072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-7072) · [pcre2_jit_misc_inc.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_misc_inc.h&lang=ru#line-188) · [Адаптер LMX: text.lm2:7072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-7072)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_add64d96e0c115d4).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_jit_stack_free_8`](../../docs/core_catalog/bindings/text.lm2#L7085)

  **Форма вызова [`pcre2_jit_stack_free_8`](../../docs/core_catalog/bindings/text.lm2#L7085):**

  ```lm2
  text\regex\pcre2\pcre2_jit_stack_free_8(input_arg1)
  ```

  <a id="worked-capi_870bfbc9073975bf"></a>
  **Пример на LMX · `pcre2_jit_stack_free_8`**

  Завершим работу с ресурсом один раз, даже если до этого места можно дойти повторно.

  ```lm2
  if: releasePending
      text\regex\pcre2\pcre2_jit_stack_free_8(inputPcre2JitStack81)
      releasePending := 0
  ```

  Владелец устанавливает `releasePending` после получения ресурса. Повторный проход с нулевым флагом пропустит вызов `pcre2_jit_stack_free_8`.

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:7081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-7081) · [pcre2_jit_misc_inc.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_misc_inc.h&lang=ru#line-188) · [Адаптер LMX: text.lm2:7081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-7081)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_870bfbc9073975bf).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

### Обработчики, подстроки и диагностика

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2`, `arg3`, `arg4` | Substring_bynumber получает match data и номер группы, затем буфер/длину результата. Callout_enumerate получает code, callback и данные; get_error_message — код ошибки, буфер и ёмкость. |

- [`text\regex\pcre2_callout_enumerate_16`](../../docs/core_catalog/bindings/text.lm2#L4464)

  **Форма вызова [`pcre2_callout_enumerate_16`](../../docs/core_catalog/bindings/text.lm2#L4464):**

  ```lm2
  text\regex\pcre2\pcre2_callout_enumerate_16(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [pcre2_pattern_info.c:266 (pcre2_callout_enumerate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_pattern_info.c&lang=ru#line-266)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:4454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4454) · [pcre2_pattern_info.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_pattern_info.c&lang=ru#line-266)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_23c1eb7aa47a22f9).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_callout_enumerate_32`](../../docs/core_catalog/bindings/text.lm2#L4623)

  **Форма вызова [`pcre2_callout_enumerate_32`](../../docs/core_catalog/bindings/text.lm2#L4623):**

  ```lm2
  text\regex\pcre2\pcre2_callout_enumerate_32(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [pcre2_pattern_info.c:266 (pcre2_callout_enumerate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_pattern_info.c&lang=ru#line-266)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:4613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4613) · [pcre2_pattern_info.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_pattern_info.c&lang=ru#line-266)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_47ed3fdbd3bbfa02).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_callout_enumerate_8`](../../docs/core_catalog/bindings/text.lm2#L4782)

  **Форма вызова [`pcre2_callout_enumerate_8`](../../docs/core_catalog/bindings/text.lm2#L4782):**

  ```lm2
  text\regex\pcre2\pcre2_callout_enumerate_8(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [pcre2_pattern_info.c:266 (pcre2_callout_enumerate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_pattern_info.c&lang=ru#line-266)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:4772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4772) · [pcre2_pattern_info.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_pattern_info.c&lang=ru#line-266)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_6a832d44ea04d905).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_get_error_message_16`](../../docs/core_catalog/bindings/text.lm2#L4243)

  **Форма вызова [`pcre2_get_error_message_16`](../../docs/core_catalog/bindings/text.lm2#L4243):**

  ```lm2
  text\regex\pcre2\pcre2_get_error_message_16(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [pcre2_error.c:333 (pcre2_get_error_message)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_error.c&lang=ru#line-333)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:4234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4234) · [pcre2_error.c:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_error.c&lang=ru#line-333)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_dba1330896f79227).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_get_error_message_32`](../../docs/core_catalog/bindings/text.lm2#L4257)

  **Форма вызова [`pcre2_get_error_message_32`](../../docs/core_catalog/bindings/text.lm2#L4257):**

  ```lm2
  text\regex\pcre2\pcre2_get_error_message_32(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [pcre2_error.c:333 (pcre2_get_error_message)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_error.c&lang=ru#line-333)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:4248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4248) · [pcre2_error.c:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_error.c&lang=ru#line-333)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_acae1add0e6be54e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_get_error_message_8`](../../docs/core_catalog/bindings/text.lm2#L4271)

  **Форма вызова [`pcre2_get_error_message_8`](../../docs/core_catalog/bindings/text.lm2#L4271):**

  ```lm2
  text\regex\pcre2\pcre2_get_error_message_8(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [pcre2_error.c:333 (pcre2_get_error_message)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_error.c&lang=ru#line-333)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:4262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4262) · [pcre2_error.c:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_error.c&lang=ru#line-333)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_7dcd9c4c451e897f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_get_mark_16`](../../docs/core_catalog/bindings/text.lm2#L7149)

  **Форма вызова [`pcre2_get_mark_16`](../../docs/core_catalog/bindings/text.lm2#L7149):**

  ```lm2
  text\regex\pcre2\pcre2_get_mark_16(input_arg1)
  ```

  **Реализация C:** [pcre2_match_data.c:118 (pcre2_get_mark)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-118)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:7144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-7144) · [pcre2_match_data.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-118)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_d72c2899c9cd7dd4).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_get_mark_32`](../../docs/core_catalog/bindings/text.lm2#L7204)

  **Форма вызова [`pcre2_get_mark_32`](../../docs/core_catalog/bindings/text.lm2#L7204):**

  ```lm2
  text\regex\pcre2\pcre2_get_mark_32(input_arg1)
  ```

  **Реализация C:** [pcre2_match_data.c:118 (pcre2_get_mark)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-118)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:7199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-7199) · [pcre2_match_data.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-118)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_ca853e51a115403c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_get_mark_8`](../../docs/core_catalog/bindings/text.lm2#L7259)

  **Форма вызова [`pcre2_get_mark_8`](../../docs/core_catalog/bindings/text.lm2#L7259):**

  ```lm2
  text\regex\pcre2\pcre2_get_mark_8(input_arg1)
  ```

  **Реализация C:** [pcre2_match_data.c:118 (pcre2_get_mark)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-118)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:7254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-7254) · [pcre2_match_data.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-118)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_ba8fef296d69bc66).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_get_ovector_count_16`](../../docs/core_catalog/bindings/text.lm2#L7186)

  **Форма вызова [`pcre2_get_ovector_count_16`](../../docs/core_catalog/bindings/text.lm2#L7186):**

  ```lm2
  text\regex\pcre2\pcre2_get_ovector_count_16(input_arg1)
  ```

  <a id="worked-capi_1f2a32b07aed4bd4"></a>
  **Пример на LMX · `pcre2_get_ovector_count_16`**

  Сравним результат `pcre2_get_ovector_count_16` с порогом 16, включая саму границу.

  ```lm2
  uint32_t: measured := text\regex\pcre2\pcre2_get_ovector_count_16(inputPcre2MatchData161)
  int: atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [pcre2_match_data.c:142 (pcre2_get_ovector_count)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-142)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:7181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-7181) · [pcre2_match_data.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-142)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_1f2a32b07aed4bd4).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_get_ovector_count_32`](../../docs/core_catalog/bindings/text.lm2#L7241)

  **Форма вызова [`pcre2_get_ovector_count_32`](../../docs/core_catalog/bindings/text.lm2#L7241):**

  ```lm2
  text\regex\pcre2\pcre2_get_ovector_count_32(input_arg1)
  ```

  **Реализация C:** [pcre2_match_data.c:142 (pcre2_get_ovector_count)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-142)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:7236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-7236) · [pcre2_match_data.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-142)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_8c9b533b9c663673).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_get_ovector_count_8`](../../docs/core_catalog/bindings/text.lm2#L7296)

  **Форма вызова [`pcre2_get_ovector_count_8`](../../docs/core_catalog/bindings/text.lm2#L7296):**

  ```lm2
  text\regex\pcre2\pcre2_get_ovector_count_8(input_arg1)
  ```

  **Реализация C:** [pcre2_match_data.c:142 (pcre2_get_ovector_count)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-142)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:7291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-7291) · [pcre2_match_data.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-142)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_0000e6895c02782f).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_get_ovector_pointer_16`](../../docs/core_catalog/bindings/text.lm2#L7158)

  **Форма вызова [`pcre2_get_ovector_pointer_16`](../../docs/core_catalog/bindings/text.lm2#L7158):**

  ```lm2
  text\regex\pcre2\pcre2_get_ovector_pointer_16(input_arg1)
  ```

  **Реализация C:** [pcre2_match_data.c:130 (pcre2_get_ovector_pointer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-130)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:7153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-7153) · [pcre2_match_data.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-130)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_629fdc1aff74df2e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_get_ovector_pointer_32`](../../docs/core_catalog/bindings/text.lm2#L7213)

  **Форма вызова [`pcre2_get_ovector_pointer_32`](../../docs/core_catalog/bindings/text.lm2#L7213):**

  ```lm2
  text\regex\pcre2\pcre2_get_ovector_pointer_32(input_arg1)
  ```

  **Реализация C:** [pcre2_match_data.c:130 (pcre2_get_ovector_pointer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-130)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:7208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-7208) · [pcre2_match_data.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-130)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_cfebdaf566211030).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_get_ovector_pointer_8`](../../docs/core_catalog/bindings/text.lm2#L7268)

  **Форма вызова [`pcre2_get_ovector_pointer_8`](../../docs/core_catalog/bindings/text.lm2#L7268):**

  ```lm2
  text\regex\pcre2\pcre2_get_ovector_pointer_8(input_arg1)
  ```

  **Реализация C:** [pcre2_match_data.c:130 (pcre2_get_ovector_pointer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-130)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:7263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-7263) · [pcre2_match_data.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-130)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_b0c456b8b2afbc34).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_get_startchar_16`](../../docs/core_catalog/bindings/text.lm2#L7177)

  **Форма вызова [`pcre2_get_startchar_16`](../../docs/core_catalog/bindings/text.lm2#L7177):**

  ```lm2
  text\regex\pcre2\pcre2_get_startchar_16(input_arg1)
  ```

  **Реализация C:** [pcre2_match_data.c:154 (pcre2_get_startchar)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-154)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:7162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-7162) · [pcre2_match_data.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-154)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_44e00cc0c5ed136d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_get_startchar_32`](../../docs/core_catalog/bindings/text.lm2#L7232)

  **Форма вызова [`pcre2_get_startchar_32`](../../docs/core_catalog/bindings/text.lm2#L7232):**

  ```lm2
  text\regex\pcre2\pcre2_get_startchar_32(input_arg1)
  ```

  **Реализация C:** [pcre2_match_data.c:154 (pcre2_get_startchar)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-154)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:7217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-7217) · [pcre2_match_data.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-154)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_e1b8832355f65b0d).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_get_startchar_8`](../../docs/core_catalog/bindings/text.lm2#L7287)

  **Форма вызова [`pcre2_get_startchar_8`](../../docs/core_catalog/bindings/text.lm2#L7287):**

  ```lm2
  text\regex\pcre2\pcre2_get_startchar_8(input_arg1)
  ```

  **Реализация C:** [pcre2_match_data.c:154 (pcre2_get_startchar)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-154)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:7272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-7272) · [pcre2_match_data.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-154)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_f8d1ff0e5b4d0807).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_regcomp`](../../docs/core_catalog/bindings/text.lm2#L6041)

  function. Фактический код находится в function с именами pcre2_xxx для уникальности. Имена POSIX предоставляются в виде макросов для совместимости API с function регулярных выражений POSIX. Это сделано для того, чтобы гарантировать, что они всегда связаны с библиотекой PCRE2, а не случайно откуда-то еще (regex_t в других местах отличается по размеру).

  **Результат:** 0 в случае успеха различные ненулевые коды в случае неудачи

  **Форма вызова [`pcre2_regcomp`](../../docs/core_catalog/bindings/text.lm2#L6041):**

  ```lm2
  text\regex\pcre2\pcre2_regcomp(input_arg1 input_arg2 input_arg3)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  argument:
  preg указывает на structure для записи шаблона скомпилированного выражения шаблон для компиляции flag компиляции cflags

  </details>

  **Реализация C:** [pcre2posix.c:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.c&lang=ru#line-278)

  Источник: [pcre2posix.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.c&lang=ru#line-267) · [pcre2posix.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.h&lang=ru#line-153) · [Адаптер LMX: text.lm2:6028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6028)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_de314a25f8f512ed).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_regerror`](../../docs/core_catalog/bindings/text.lm2#L4289)

  ********************************************** Перевести error code в string * ***********************************************

  **Форма вызова [`pcre2_regerror`](../../docs/core_catalog/bindings/text.lm2#L4289):**

  ```lm2
  text\regex\pcre2\pcre2_regerror(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [pcre2posix.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.c&lang=ru#line-199)

  Источник: [pcre2posix.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.c&lang=ru#line-194) · [pcre2posix.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.h&lang=ru#line-162) · [Адаптер LMX: text.lm2:4276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4276)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_a9a9caa5d244430e).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_regfree`](../../docs/core_catalog/bindings/text.lm2#L7343)

  ********************************************** Свободное хранилище, хранимое с помощью регулярного выражения * ***********************************************

  **Форма вызова [`pcre2_regfree`](../../docs/core_catalog/bindings/text.lm2#L7343):**

  ```lm2
  text\regex\pcre2\pcre2_regfree(input_arg1)
  ```

  **Реализация C:** [pcre2posix.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.c&lang=ru#line-255)

  Источник: [pcre2posix.c:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.c&lang=ru#line-250) · [pcre2posix.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.h&lang=ru#line-163) · [Адаптер LMX: text.lm2:7336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-7336)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_3243759cbdf7a8ec).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substring_copy_bynumber_16`](../../docs/core_catalog/bindings/text.lm2#L5651)

  **Форма вызова [`pcre2_substring_copy_bynumber_16`](../../docs/core_catalog/bindings/text.lm2#L5651):**

  ```lm2
  text\regex\pcre2\pcre2_substring_copy_bynumber_16(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [pcre2_substring.c:117 (pcre2_substring_copy_bynumber)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-117)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:5640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5640) · [pcre2_substring.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-117)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_e1566c08f86181d6).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substring_copy_bynumber_32`](../../docs/core_catalog/bindings/text.lm2#L5771)

  **Форма вызова [`pcre2_substring_copy_bynumber_32`](../../docs/core_catalog/bindings/text.lm2#L5771):**

  ```lm2
  text\regex\pcre2\pcre2_substring_copy_bynumber_32(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [pcre2_substring.c:117 (pcre2_substring_copy_bynumber)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-117)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:5760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5760) · [pcre2_substring.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-117)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_3608bcaf42ce5134).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substring_copy_bynumber_8`](../../docs/core_catalog/bindings/text.lm2#L5891)

  **Форма вызова [`pcre2_substring_copy_bynumber_8`](../../docs/core_catalog/bindings/text.lm2#L5891):**

  ```lm2
  text\regex\pcre2\pcre2_substring_copy_bynumber_8(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [pcre2_substring.c:117 (pcre2_substring_copy_bynumber)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-117)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:5880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5880) · [pcre2_substring.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-117)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_a3f471d54fc24def).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substring_free_16`](../../docs/core_catalog/bindings/text.lm2#L6667)

  **Форма вызова [`pcre2_substring_free_16`](../../docs/core_catalog/bindings/text.lm2#L6667):**

  ```lm2
  text\regex\pcre2\pcre2_substring_free_16(input_arg1)
  ```

  **Реализация C:** [pcre2_substring.c:238 (pcre2_substring_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-238)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:6658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6658) · [pcre2_substring.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-238)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_5bc49f0e72b37529).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substring_free_32`](../../docs/core_catalog/bindings/text.lm2#L6681)

  **Форма вызова [`pcre2_substring_free_32`](../../docs/core_catalog/bindings/text.lm2#L6681):**

  ```lm2
  text\regex\pcre2\pcre2_substring_free_32(input_arg1)
  ```

  **Реализация C:** [pcre2_substring.c:238 (pcre2_substring_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-238)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:6672](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6672) · [pcre2_substring.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-238)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_31c4dc301f4cbaaa).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substring_free_8`](../../docs/core_catalog/bindings/text.lm2#L6695)

  **Форма вызова [`pcre2_substring_free_8`](../../docs/core_catalog/bindings/text.lm2#L6695):**

  ```lm2
  text\regex\pcre2\pcre2_substring_free_8(input_arg1)
  ```

  **Реализация C:** [pcre2_substring.c:238 (pcre2_substring_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-238)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:6686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6686) · [pcre2_substring.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-238)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_cb5479e8508abe69).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substring_get_bynumber_16`](../../docs/core_catalog/bindings/text.lm2#L5667)

  **Форма вызова [`pcre2_substring_get_bynumber_16`](../../docs/core_catalog/bindings/text.lm2#L5667):**

  ```lm2
  text\regex\pcre2\pcre2_substring_get_bynumber_16(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [pcre2_substring.c:205 (pcre2_substring_get_bynumber)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-205)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:5656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5656) · [pcre2_substring.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-205)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_841a4c19245ba892).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substring_get_bynumber_32`](../../docs/core_catalog/bindings/text.lm2#L5787)

  **Форма вызова [`pcre2_substring_get_bynumber_32`](../../docs/core_catalog/bindings/text.lm2#L5787):**

  ```lm2
  text\regex\pcre2\pcre2_substring_get_bynumber_32(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [pcre2_substring.c:205 (pcre2_substring_get_bynumber)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-205)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:5776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5776) · [pcre2_substring.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-205)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_5ec9b376899c8225).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substring_get_bynumber_8`](../../docs/core_catalog/bindings/text.lm2#L5907)

  **Форма вызова [`pcre2_substring_get_bynumber_8`](../../docs/core_catalog/bindings/text.lm2#L5907):**

  ```lm2
  text\regex\pcre2\pcre2_substring_get_bynumber_8(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [pcre2_substring.c:205 (pcre2_substring_get_bynumber)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-205)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:5896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5896) · [pcre2_substring.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-205)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_7a4b30dc312aed89).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substring_length_bynumber_16`](../../docs/core_catalog/bindings/text.lm2#L5681)

  **Форма вызова [`pcre2_substring_length_bynumber_16`](../../docs/core_catalog/bindings/text.lm2#L5681):**

  ```lm2
  text\regex\pcre2\pcre2_substring_length_bynumber_16(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [pcre2_substring.c:313 (pcre2_substring_length_bynumber)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-313)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:5672](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5672) · [pcre2_substring.c:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-313)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_d99f5ed7a5a81aa9).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substring_length_bynumber_32`](../../docs/core_catalog/bindings/text.lm2#L5801)

  **Форма вызова [`pcre2_substring_length_bynumber_32`](../../docs/core_catalog/bindings/text.lm2#L5801):**

  ```lm2
  text\regex\pcre2\pcre2_substring_length_bynumber_32(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [pcre2_substring.c:313 (pcre2_substring_length_bynumber)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-313)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:5792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5792) · [pcre2_substring.c:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-313)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_f267963bd4c30e57).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substring_length_bynumber_8`](../../docs/core_catalog/bindings/text.lm2#L5921)

  **Форма вызова [`pcre2_substring_length_bynumber_8`](../../docs/core_catalog/bindings/text.lm2#L5921):**

  ```lm2
  text\regex\pcre2\pcre2_substring_length_bynumber_8(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [pcre2_substring.c:313 (pcre2_substring_length_bynumber)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-313)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:5912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5912) · [pcre2_substring.c:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-313)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_8a46bb01cf6154b9).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substring_list_free_16`](../../docs/core_catalog/bindings/text.lm2#L7313)

  **Форма вызова [`pcre2_substring_list_free_16`](../../docs/core_catalog/bindings/text.lm2#L7313):**

  ```lm2
  text\regex\pcre2\pcre2_substring_list_free_16(input_arg1)
  ```

  **Реализация C:** [pcre2_substring.c:452 (pcre2_substring_list_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-452)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:7309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-7309) · [pcre2_substring.c:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-452)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_a19591ba2f237819).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substring_list_free_32`](../../docs/core_catalog/bindings/text.lm2#L7322)

  **Форма вызова [`pcre2_substring_list_free_32`](../../docs/core_catalog/bindings/text.lm2#L7322):**

  ```lm2
  text\regex\pcre2\pcre2_substring_list_free_32(input_arg1)
  ```

  **Реализация C:** [pcre2_substring.c:452 (pcre2_substring_list_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-452)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:7318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-7318) · [pcre2_substring.c:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-452)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_0626167113d2d90c).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substring_list_free_8`](../../docs/core_catalog/bindings/text.lm2#L7331)

  **Форма вызова [`pcre2_substring_list_free_8`](../../docs/core_catalog/bindings/text.lm2#L7331):**

  ```lm2
  text\regex\pcre2\pcre2_substring_list_free_8(input_arg1)
  ```

  **Реализация C:** [pcre2_substring.c:452 (pcre2_substring_list_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-452)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:7327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-7327) · [pcre2_substring.c:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-452)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_a149898277a4b1a4).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substring_list_get_16`](../../docs/core_catalog/bindings/text.lm2#L5621)

  **Форма вызова [`pcre2_substring_list_get_16`](../../docs/core_catalog/bindings/text.lm2#L5621):**

  ```lm2
  text\regex\pcre2\pcre2_substring_list_get_16(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [pcre2_substring.c:379 (pcre2_substring_list_get)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-379)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:5612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5612) · [pcre2_substring.c:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-379)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_3d8c599a769a8771).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substring_list_get_32`](../../docs/core_catalog/bindings/text.lm2#L5741)

  **Форма вызова [`pcre2_substring_list_get_32`](../../docs/core_catalog/bindings/text.lm2#L5741):**

  ```lm2
  text\regex\pcre2\pcre2_substring_list_get_32(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [pcre2_substring.c:379 (pcre2_substring_list_get)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-379)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:5732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5732) · [pcre2_substring.c:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-379)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_b85e59a90130615c).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

- [`text\regex\pcre2_substring_list_get_8`](../../docs/core_catalog/bindings/text.lm2#L5861)

  **Форма вызова [`pcre2_substring_list_get_8`](../../docs/core_catalog/bindings/text.lm2#L5861):**

  ```lm2
  text\regex\pcre2\pcre2_substring_list_get_8(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [pcre2_substring.c:379 (pcre2_substring_list_get)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-379)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:5852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5852) · [pcre2_substring.c:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-379)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_b855e573d6688b59).

  **По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

<a id="example-capi_0000e6895c02782f"></a>
#### Пример на LMX · `pcre2_get_ovector_count_8`

В PCRE2 выделим место для трёх пар границ совпадений через `pcre2_match_data_create_8`. Одна пара нужна всему совпадению.

```lm2
CaptureCapacity:
    @text\regex\pcre2\pcre2_match_data_8: matchData
    return: uint32_t
    run:
        uint32_t: pairs := text\regex\pcre2\pcre2_get_ovector_count_8(matchData)
        return: pairs - 1
```

Остаётся место для двух групп. После работы освободите данные через `pcre2_match_data_free_8`.

[`pcre2_get_ovector_count_8`](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_0000e6895c02782f) · [Исходные данные](../../docs/core_catalog/bindings/knowledge_extra_pcre2.help.lm2#L47) · [Проверка вызова](../../docs/core_catalog/bindings/knowledge_extra_pcre2.help.lm2#L60)

**Практические примеры**

- [Выделить группы регулярного выражения](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#scenario-more_data_pcre2_capture)
