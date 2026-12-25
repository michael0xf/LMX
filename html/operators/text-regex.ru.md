# Регулярные выражения

Регулярные выражения — библиотека PCRE2.

[Все группы операторов](../operators.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `text.regex`.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| PCRE2 | [Справка](../../docs/core_catalog/bindings/knowledge_extra_pcre2.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/text.lm2#L3869) | Компиляция и сопоставление регулярных выражений с явными контекстами, хранилищем результатов и шириной кодовой единицы. |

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

- [`text.regex\pcre2_compile_16`](../../docs/core_catalog/bindings/text.lm2#L3968)

  **Форма вызова [`pcre2_compile_16`](../../docs/core_catalog/bindings/text.lm2#L3968):**

  ```lm2
  text.regex\pcre2\pcre2_compile_16(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6)
  ```

  **Реализация C:** [pcre2_compile.c:10308 (pcre2_compile)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=ru#line-10308)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:3953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3953) · [pcre2_compile.c:10308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=ru#line-10308)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_fc5693ebe692ac93).

  <a id="reading-method-capi_fc5693ebe692ac93"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_compile_32`](../../docs/core_catalog/bindings/text.lm2#L4010)

  **Форма вызова [`pcre2_compile_32`](../../docs/core_catalog/bindings/text.lm2#L4010):**

  ```lm2
  text.regex\pcre2\pcre2_compile_32(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6)
  ```

  **Реализация C:** [pcre2_compile.c:10308 (pcre2_compile)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=ru#line-10308)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:3995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3995) · [pcre2_compile.c:10308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=ru#line-10308)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_ce1271ec749975fd).

  <a id="reading-method-capi_ce1271ec749975fd"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_compile_8`](../../docs/core_catalog/bindings/text.lm2#L4052)

  **Форма вызова [`pcre2_compile_8`](../../docs/core_catalog/bindings/text.lm2#L4052):**

  ```lm2
  text.regex\pcre2\pcre2_compile_8(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6)
  ```

  **Реализация C:** [pcre2_compile.c:10308 (pcre2_compile)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=ru#line-10308)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:4037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4037) · [pcre2_compile.c:10308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=ru#line-10308)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_3b42b079f6eddae4).

  <a id="reading-method-capi_3b42b079f6eddae4"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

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

  Получаем полное совпадение и две группы: item и 42. Проверим смещения и отказ для item=x, затем освободим данные поиска и скомпилированное выражение.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_pcre2_capture.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_pcre2_capture.lm3&lang=ru&ref=main#line-1)

- [`text.regex\pcre2_compile_context_copy_16`](../../docs/core_catalog/bindings/text.lm2#L6097)

  **Форма вызова [`pcre2_compile_context_copy_16`](../../docs/core_catalog/bindings/text.lm2#L6097):**

  ```lm2
  text.regex\pcre2\pcre2_compile_context_copy_16(input_arg1)
  ```

  **Реализация C:** [pcre2_context.c:243 (pcre2_compile_context_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-243)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:6092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6092) · [pcre2_context.c:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-243)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_6ede87d66fae9b64).

  <a id="reading-method-capi_6ede87d66fae9b64"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_compile_context_copy_32`](../../docs/core_catalog/bindings/text.lm2#L6115)

  **Форма вызова [`pcre2_compile_context_copy_32`](../../docs/core_catalog/bindings/text.lm2#L6115):**

  ```lm2
  text.regex\pcre2\pcre2_compile_context_copy_32(input_arg1)
  ```

  **Реализация C:** [pcre2_context.c:243 (pcre2_compile_context_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-243)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:6110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6110) · [pcre2_context.c:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-243)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_68066e09cc1fb0a9).

  <a id="reading-method-capi_68066e09cc1fb0a9"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_compile_context_copy_8`](../../docs/core_catalog/bindings/text.lm2#L6133)

  **Форма вызова [`pcre2_compile_context_copy_8`](../../docs/core_catalog/bindings/text.lm2#L6133):**

  ```lm2
  text.regex\pcre2\pcre2_compile_context_copy_8(input_arg1)
  ```

  **Реализация C:** [pcre2_context.c:243 (pcre2_compile_context_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-243)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:6128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6128) · [pcre2_context.c:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-243)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_f6da28bd15752f43).

  <a id="reading-method-capi_f6da28bd15752f43"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_compile_context_create_16`](../../docs/core_catalog/bindings/text.lm2#L6229)

  **Форма вызова [`pcre2_compile_context_create_16`](../../docs/core_catalog/bindings/text.lm2#L6229):**

  ```lm2
  text.regex\pcre2\pcre2_compile_context_create_16(input_arg1)
  ```

  **Реализация C:** [pcre2_context.c:148 (pcre2_compile_context_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-148)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:6224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6224) · [pcre2_context.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-148)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_1c183883f0c6e9ab).

  <a id="reading-method-capi_1c183883f0c6e9ab"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_compile_context_create_32`](../../docs/core_catalog/bindings/text.lm2#L6288)

  **Форма вызова [`pcre2_compile_context_create_32`](../../docs/core_catalog/bindings/text.lm2#L6288):**

  ```lm2
  text.regex\pcre2\pcre2_compile_context_create_32(input_arg1)
  ```

  **Реализация C:** [pcre2_context.c:148 (pcre2_compile_context_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-148)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:6283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6283) · [pcre2_context.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-148)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_4a7b424a6c29ddcf).

  <a id="reading-method-capi_4a7b424a6c29ddcf"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_compile_context_create_8`](../../docs/core_catalog/bindings/text.lm2#L6347)

  **Форма вызова [`pcre2_compile_context_create_8`](../../docs/core_catalog/bindings/text.lm2#L6347):**

  ```lm2
  text.regex\pcre2\pcre2_compile_context_create_8(input_arg1)
  ```

  **Реализация C:** [pcre2_context.c:148 (pcre2_compile_context_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-148)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:6342](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6342) · [pcre2_context.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-148)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_cd811deca7129799).

  <a id="reading-method-capi_cd811deca7129799"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_compile_context_free_16`](../../docs/core_catalog/bindings/text.lm2#L6105)

  **Форма вызова [`pcre2_compile_context_free_16`](../../docs/core_catalog/bindings/text.lm2#L6105):**

  ```lm2
  text.regex\pcre2\pcre2_compile_context_free_16(input_arg1)
  ```

  **Реализация C:** [pcre2_context.c:291 (pcre2_compile_context_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-291)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:6101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6101) · [pcre2_context.c:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-291)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_f424479c390a09fd).

  <a id="reading-method-capi_f424479c390a09fd"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_compile_context_free_32`](../../docs/core_catalog/bindings/text.lm2#L6123)

  **Форма вызова [`pcre2_compile_context_free_32`](../../docs/core_catalog/bindings/text.lm2#L6123):**

  ```lm2
  text.regex\pcre2\pcre2_compile_context_free_32(input_arg1)
  ```

  **Реализация C:** [pcre2_context.c:291 (pcre2_compile_context_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-291)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:6119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6119) · [pcre2_context.c:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-291)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_171c2d389011cb72).

  <a id="reading-method-capi_171c2d389011cb72"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_compile_context_free_8`](../../docs/core_catalog/bindings/text.lm2#L6141)

  **Форма вызова [`pcre2_compile_context_free_8`](../../docs/core_catalog/bindings/text.lm2#L6141):**

  ```lm2
  text.regex\pcre2\pcre2_compile_context_free_8(input_arg1)
  ```

  **Реализация C:** [pcre2_context.c:291 (pcre2_compile_context_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-291)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:6137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6137) · [pcre2_context.c:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-291)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_4b712599bfae9ec0).

  <a id="reading-method-capi_4b712599bfae9ec0"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_config_16`](../../docs/core_catalog/bindings/text.lm2#L5925)

  **Форма вызова [`pcre2_config_16`](../../docs/core_catalog/bindings/text.lm2#L5925):**

  ```lm2
  text.regex\pcre2\pcre2_config_16(input_arg1 input_arg2)
  ```

  **Реализация C — варианты исходников:** [pcre2_config.c:71 (pcre2_config)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_config.c&lang=ru#line-71) · [pcre2test.c:2952 (pcre2_config)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2test.c&lang=ru#line-2952)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:5918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5918) · [pcre2_config.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_config.c&lang=ru#line-71)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_cf97f661c9b673d3).

  <a id="reading-method-capi_cf97f661c9b673d3"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_config_32`](../../docs/core_catalog/bindings/text.lm2#L5931)

  **Форма вызова [`pcre2_config_32`](../../docs/core_catalog/bindings/text.lm2#L5931):**

  ```lm2
  text.regex\pcre2\pcre2_config_32(input_arg1 input_arg2)
  ```

  **Реализация C — варианты исходников:** [pcre2_config.c:71 (pcre2_config)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_config.c&lang=ru#line-71) · [pcre2test.c:2952 (pcre2_config)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2test.c&lang=ru#line-2952)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:5918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5918) · [pcre2_config.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_config.c&lang=ru#line-71)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_c4df4574e8800ee9).

  <a id="reading-method-capi_c4df4574e8800ee9"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_config_8`](../../docs/core_catalog/bindings/text.lm2#L5937)

  **Форма вызова [`pcre2_config_8`](../../docs/core_catalog/bindings/text.lm2#L5937):**

  ```lm2
  text.regex\pcre2\pcre2_config_8(input_arg1 input_arg2)
  ```

  **Реализация C — варианты исходников:** [pcre2_config.c:71 (pcre2_config)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_config.c&lang=ru#line-71) · [pcre2test.c:2952 (pcre2_config)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2test.c&lang=ru#line-2952)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:5918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5918) · [pcre2_config.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_config.c&lang=ru#line-71)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_ab92873387d05efc).

  <a id="reading-method-capi_ab92873387d05efc"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_converted_pattern_free_16`](../../docs/core_catalog/bindings/text.lm2#L5982)

  **Форма вызова [`pcre2_converted_pattern_free_16`](../../docs/core_catalog/bindings/text.lm2#L5982):**

  ```lm2
  text.regex\pcre2\pcre2_converted_pattern_free_16(input_arg1)
  ```

  **Реализация C:** [pcre2_convert.c:1253 (pcre2_converted_pattern_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_convert.c&lang=ru#line-1253)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:5978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5978) · [pcre2_convert.c:1253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_convert.c&lang=ru#line-1253)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_a43970af5c7b0ff4).

  <a id="reading-method-capi_a43970af5c7b0ff4"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_converted_pattern_free_32`](../../docs/core_catalog/bindings/text.lm2#L5996)

  **Форма вызова [`pcre2_converted_pattern_free_32`](../../docs/core_catalog/bindings/text.lm2#L5996):**

  ```lm2
  text.regex\pcre2\pcre2_converted_pattern_free_32(input_arg1)
  ```

  **Реализация C:** [pcre2_convert.c:1253 (pcre2_converted_pattern_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_convert.c&lang=ru#line-1253)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:5992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5992) · [pcre2_convert.c:1253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_convert.c&lang=ru#line-1253)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_e6da2839c8eddf66).

  <a id="reading-method-capi_e6da2839c8eddf66"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_converted_pattern_free_8`](../../docs/core_catalog/bindings/text.lm2#L6010)

  **Форма вызова [`pcre2_converted_pattern_free_8`](../../docs/core_catalog/bindings/text.lm2#L6010):**

  ```lm2
  text.regex\pcre2\pcre2_converted_pattern_free_8(input_arg1)
  ```

  **Реализация C:** [pcre2_convert.c:1253 (pcre2_converted_pattern_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_convert.c&lang=ru#line-1253)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:6006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6006) · [pcre2_convert.c:1253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_convert.c&lang=ru#line-1253)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_1a6f2081b677227b).

  <a id="reading-method-capi_1a6f2081b677227b"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_jit_compile_16`](../../docs/core_catalog/bindings/text.lm2#L4671)

  **Форма вызова [`pcre2_jit_compile_16`](../../docs/core_catalog/bindings/text.lm2#L4671):**

  ```lm2
  text.regex\pcre2\pcre2_jit_compile_16(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_jit_compile.c:14304 (pcre2_jit_compile)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_compile.c&lang=ru#line-14304)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:4664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4664) · [pcre2_jit_compile.c:14304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_compile.c&lang=ru#line-14304)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_d81d981a45a38bb0).

  <a id="reading-method-capi_d81d981a45a38bb0"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_jit_compile_32`](../../docs/core_catalog/bindings/text.lm2#L4683)

  **Форма вызова [`pcre2_jit_compile_32`](../../docs/core_catalog/bindings/text.lm2#L4683):**

  ```lm2
  text.regex\pcre2\pcre2_jit_compile_32(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_jit_compile.c:14304 (pcre2_jit_compile)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_compile.c&lang=ru#line-14304)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:4676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4676) · [pcre2_jit_compile.c:14304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_compile.c&lang=ru#line-14304)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_f0d7c374e7d1e521).

  <a id="reading-method-capi_f0d7c374e7d1e521"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_jit_compile_8`](../../docs/core_catalog/bindings/text.lm2#L4695)

  **Форма вызова [`pcre2_jit_compile_8`](../../docs/core_catalog/bindings/text.lm2#L4695):**

  ```lm2
  text.regex\pcre2\pcre2_jit_compile_8(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_jit_compile.c:14304 (pcre2_jit_compile)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_compile.c&lang=ru#line-14304)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:4688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4688) · [pcre2_jit_compile.c:14304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_compile.c&lang=ru#line-14304)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_89a5671808c26ade).

  <a id="reading-method-capi_89a5671808c26ade"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_match_data_create_from_pattern_16`](../../docs/core_catalog/bindings/text.lm2#L4317)

  **Форма вызова [`pcre2_match_data_create_from_pattern_16`](../../docs/core_catalog/bindings/text.lm2#L4317):**

  ```lm2
  text.regex\pcre2\pcre2_match_data_create_from_pattern_16(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_match_data.c:81 (pcre2_match_data_create_from_pattern)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-81)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:4310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4310) · [pcre2_match_data.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-81)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_d6c188e5237e52d5).

  <a id="reading-method-capi_d6c188e5237e52d5"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_match_data_create_from_pattern_32`](../../docs/core_catalog/bindings/text.lm2#L4472)

  **Форма вызова [`pcre2_match_data_create_from_pattern_32`](../../docs/core_catalog/bindings/text.lm2#L4472):**

  ```lm2
  text.regex\pcre2\pcre2_match_data_create_from_pattern_32(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_match_data.c:81 (pcre2_match_data_create_from_pattern)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-81)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:4465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4465) · [pcre2_match_data.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-81)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_c30f2d594cbcce4d).

  <a id="reading-method-capi_c30f2d594cbcce4d"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_match_data_create_from_pattern_8`](../../docs/core_catalog/bindings/text.lm2#L4627)

  **Форма вызова [`pcre2_match_data_create_from_pattern_8`](../../docs/core_catalog/bindings/text.lm2#L4627):**

  ```lm2
  text.regex\pcre2\pcre2_match_data_create_from_pattern_8(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_match_data.c:81 (pcre2_match_data_create_from_pattern)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-81)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:4620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4620) · [pcre2_match_data.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-81)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_ac29cc71216764c1).

  <a id="reading-method-capi_ac29cc71216764c1"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_pattern_convert_16`](../../docs/core_catalog/bindings/text.lm2#L3990)

  **Форма вызова [`pcre2_pattern_convert_16`](../../docs/core_catalog/bindings/text.lm2#L3990):**

  ```lm2
  text.regex\pcre2\pcre2_pattern_convert_16(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6)
  ```

  **Реализация C:** [pcre2_convert.c:1117 (pcre2_pattern_convert)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_convert.c&lang=ru#line-1117)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:3973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3973) · [pcre2_convert.c:1117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_convert.c&lang=ru#line-1117)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_03ea177f25055600).

  <a id="reading-method-capi_03ea177f25055600"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_pattern_convert_32`](../../docs/core_catalog/bindings/text.lm2#L4032)

  **Форма вызова [`pcre2_pattern_convert_32`](../../docs/core_catalog/bindings/text.lm2#L4032):**

  ```lm2
  text.regex\pcre2\pcre2_pattern_convert_32(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6)
  ```

  **Реализация C:** [pcre2_convert.c:1117 (pcre2_pattern_convert)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_convert.c&lang=ru#line-1117)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:4015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4015) · [pcre2_convert.c:1117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_convert.c&lang=ru#line-1117)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_0b2eb0eda85950fc).

  <a id="reading-method-capi_0b2eb0eda85950fc"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_pattern_convert_8`](../../docs/core_catalog/bindings/text.lm2#L4074)

  **Форма вызова [`pcre2_pattern_convert_8`](../../docs/core_catalog/bindings/text.lm2#L4074):**

  ```lm2
  text.regex\pcre2\pcre2_pattern_convert_8(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6)
  ```

  **Реализация C:** [pcre2_convert.c:1117 (pcre2_pattern_convert)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_convert.c&lang=ru#line-1117)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:4057](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4057) · [pcre2_convert.c:1117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_convert.c&lang=ru#line-1117)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_db93798dad2d1afa).

  <a id="reading-method-capi_db93798dad2d1afa"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_pattern_info_16`](../../docs/core_catalog/bindings/text.lm2#L4331)

  **Форма вызова [`pcre2_pattern_info_16`](../../docs/core_catalog/bindings/text.lm2#L4331):**

  ```lm2
  text.regex\pcre2\pcre2_pattern_info_16(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [pcre2_pattern_info.c:62 (pcre2_pattern_info)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_pattern_info.c&lang=ru#line-62)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:4322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4322) · [pcre2_pattern_info.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_pattern_info.c&lang=ru#line-62)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_4b1f487807b4b552).

  <a id="reading-method-capi_4b1f487807b4b552"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_pattern_info_32`](../../docs/core_catalog/bindings/text.lm2#L4486)

  **Форма вызова [`pcre2_pattern_info_32`](../../docs/core_catalog/bindings/text.lm2#L4486):**

  ```lm2
  text.regex\pcre2\pcre2_pattern_info_32(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [pcre2_pattern_info.c:62 (pcre2_pattern_info)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_pattern_info.c&lang=ru#line-62)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:4477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4477) · [pcre2_pattern_info.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_pattern_info.c&lang=ru#line-62)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_70d1d05a90017579).

  <a id="reading-method-capi_70d1d05a90017579"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_pattern_info_8`](../../docs/core_catalog/bindings/text.lm2#L4641)

  **Форма вызова [`pcre2_pattern_info_8`](../../docs/core_catalog/bindings/text.lm2#L4641):**

  ```lm2
  text.regex\pcre2\pcre2_pattern_info_8(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [pcre2_pattern_info.c:62 (pcre2_pattern_info)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_pattern_info.c&lang=ru#line-62)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:4632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4632) · [pcre2_pattern_info.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_pattern_info.c&lang=ru#line-62)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_26d6952b33da226d).

  <a id="reading-method-capi_26d6952b33da226d"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_set_compile_extra_options_16`](../../docs/core_catalog/bindings/text.lm2#L4757)

  **Форма вызова [`pcre2_set_compile_extra_options_16`](../../docs/core_catalog/bindings/text.lm2#L4757):**

  ```lm2
  text.regex\pcre2\pcre2_set_compile_extra_options_16(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_context.c:396 (pcre2_set_compile_extra_options)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-396)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:4744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4744) · [pcre2_context.c:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-396)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_8cf90c6e6a68c0d6).

  <a id="reading-method-capi_8cf90c6e6a68c0d6"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_set_compile_extra_options_32`](../../docs/core_catalog/bindings/text.lm2#L4843)

  **Форма вызова [`pcre2_set_compile_extra_options_32`](../../docs/core_catalog/bindings/text.lm2#L4843):**

  ```lm2
  text.regex\pcre2\pcre2_set_compile_extra_options_32(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_context.c:396 (pcre2_set_compile_extra_options)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-396)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:4830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4830) · [pcre2_context.c:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-396)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_b96156a6938dd580).

  <a id="reading-method-capi_b96156a6938dd580"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_set_compile_extra_options_8`](../../docs/core_catalog/bindings/text.lm2#L4929)

  **Форма вызова [`pcre2_set_compile_extra_options_8`](../../docs/core_catalog/bindings/text.lm2#L4929):**

  ```lm2
  text.regex\pcre2\pcre2_set_compile_extra_options_8(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_context.c:396 (pcre2_set_compile_extra_options)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-396)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:4916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4916) · [pcre2_context.c:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-396)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_5db72d22ae77a968).

  <a id="reading-method-capi_5db72d22ae77a968"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_set_compile_recursion_guard_16`](../../docs/core_catalog/bindings/text.lm2#L4721)

  **Форма вызова [`pcre2_set_compile_recursion_guard_16`](../../docs/core_catalog/bindings/text.lm2#L4721):**

  ```lm2
  text.regex\pcre2\pcre2_set_compile_recursion_guard_16(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [pcre2_context.c:403 (pcre2_set_compile_recursion_guard)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-403)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:4712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4712) · [pcre2_context.c:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-403)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_7c49024b02f75c18).

  <a id="reading-method-capi_7c49024b02f75c18"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_set_compile_recursion_guard_32`](../../docs/core_catalog/bindings/text.lm2#L4807)

  **Форма вызова [`pcre2_set_compile_recursion_guard_32`](../../docs/core_catalog/bindings/text.lm2#L4807):**

  ```lm2
  text.regex\pcre2\pcre2_set_compile_recursion_guard_32(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [pcre2_context.c:403 (pcre2_set_compile_recursion_guard)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-403)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:4798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4798) · [pcre2_context.c:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-403)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_00da55609757d16b).

  <a id="reading-method-capi_00da55609757d16b"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_set_compile_recursion_guard_8`](../../docs/core_catalog/bindings/text.lm2#L4893)

  **Форма вызова [`pcre2_set_compile_recursion_guard_8`](../../docs/core_catalog/bindings/text.lm2#L4893):**

  ```lm2
  text.regex\pcre2\pcre2_set_compile_recursion_guard_8(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [pcre2_context.c:403 (pcre2_set_compile_recursion_guard)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-403)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:4884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4884) · [pcre2_context.c:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-403)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_171ccba2d2d648fa).

  <a id="reading-method-capi_171ccba2d2d648fa"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_set_max_pattern_compiled_length_16`](../../docs/core_catalog/bindings/text.lm2#L4733)

  **Форма вызова [`pcre2_set_max_pattern_compiled_length_16`](../../docs/core_catalog/bindings/text.lm2#L4733):**

  ```lm2
  text.regex\pcre2\pcre2_set_max_pattern_compiled_length_16(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_context.c:356 (pcre2_set_max_pattern_compiled_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-356)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:4726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4726) · [pcre2_context.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-356)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_46396bbee494de13).

  <a id="reading-method-capi_46396bbee494de13"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_set_max_pattern_compiled_length_32`](../../docs/core_catalog/bindings/text.lm2#L4819)

  **Форма вызова [`pcre2_set_max_pattern_compiled_length_32`](../../docs/core_catalog/bindings/text.lm2#L4819):**

  ```lm2
  text.regex\pcre2\pcre2_set_max_pattern_compiled_length_32(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_context.c:356 (pcre2_set_max_pattern_compiled_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-356)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:4812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4812) · [pcre2_context.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-356)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_c07865cc50c58035).

  <a id="reading-method-capi_c07865cc50c58035"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_set_max_pattern_compiled_length_8`](../../docs/core_catalog/bindings/text.lm2#L4905)

  **Форма вызова [`pcre2_set_max_pattern_compiled_length_8`](../../docs/core_catalog/bindings/text.lm2#L4905):**

  ```lm2
  text.regex\pcre2\pcre2_set_max_pattern_compiled_length_8(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_context.c:356 (pcre2_set_max_pattern_compiled_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-356)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:4898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4898) · [pcre2_context.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-356)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_fa16763d5afd7f24).

  <a id="reading-method-capi_fa16763d5afd7f24"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_set_max_pattern_length_16`](../../docs/core_catalog/bindings/text.lm2#L4739)

  **Форма вызова [`pcre2_set_max_pattern_length_16`](../../docs/core_catalog/bindings/text.lm2#L4739):**

  ```lm2
  text.regex\pcre2\pcre2_set_max_pattern_length_16(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_context.c:349 (pcre2_set_max_pattern_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-349)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:4726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4726) · [pcre2_context.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-349)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_a2a88fc9cc3fd632).

  <a id="reading-method-capi_a2a88fc9cc3fd632"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_set_max_pattern_length_32`](../../docs/core_catalog/bindings/text.lm2#L4825)

  **Форма вызова [`pcre2_set_max_pattern_length_32`](../../docs/core_catalog/bindings/text.lm2#L4825):**

  ```lm2
  text.regex\pcre2\pcre2_set_max_pattern_length_32(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_context.c:349 (pcre2_set_max_pattern_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-349)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:4812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4812) · [pcre2_context.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-349)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_39f4b92ab13ecde5).

  <a id="reading-method-capi_39f4b92ab13ecde5"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_set_max_pattern_length_8`](../../docs/core_catalog/bindings/text.lm2#L4911)

  **Форма вызова [`pcre2_set_max_pattern_length_8`](../../docs/core_catalog/bindings/text.lm2#L4911):**

  ```lm2
  text.regex\pcre2\pcre2_set_max_pattern_length_8(input_arg1 input_arg2)
  ```

  <a id="worked-capi_fe4106436edcfb85"></a>
  **Пример на LMX · `pcre2_set_max_pattern_length_8`**

  Сверим ответ `pcre2_set_max_pattern_length_8` с контрольным значением `expected` того же типа.

  ```lm2
  int:
      observed := text.regex\pcre2\pcre2_set_max_pattern_length_8(inputPcre2CompileContext81 inputSizeT2)
      matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [pcre2_context.c:349 (pcre2_set_max_pattern_length)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-349)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:4898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4898) · [pcre2_context.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-349)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_fe4106436edcfb85).

  <a id="reading-method-capi_fe4106436edcfb85"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_set_newline_16`](../../docs/core_catalog/bindings/text.lm2#L4769)

  **Форма вызова [`pcre2_set_newline_16`](../../docs/core_catalog/bindings/text.lm2#L4769):**

  ```lm2
  text.regex\pcre2\pcre2_set_newline_16(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_context.c:363 (pcre2_set_newline)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-363)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:4744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4744) · [pcre2_context.c:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-363)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_d469bf36becdb391).

  <a id="reading-method-capi_d469bf36becdb391"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_set_newline_32`](../../docs/core_catalog/bindings/text.lm2#L4855)

  **Форма вызова [`pcre2_set_newline_32`](../../docs/core_catalog/bindings/text.lm2#L4855):**

  ```lm2
  text.regex\pcre2\pcre2_set_newline_32(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_context.c:363 (pcre2_set_newline)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-363)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:4830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4830) · [pcre2_context.c:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-363)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_b76480aab98a0de0).

  <a id="reading-method-capi_b76480aab98a0de0"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_set_newline_8`](../../docs/core_catalog/bindings/text.lm2#L4941)

  **Форма вызова [`pcre2_set_newline_8`](../../docs/core_catalog/bindings/text.lm2#L4941):**

  ```lm2
  text.regex\pcre2\pcre2_set_newline_8(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_context.c:363 (pcre2_set_newline)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-363)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:4916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4916) · [pcre2_context.c:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-363)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_a6eaa0025eff2ac4).

  <a id="reading-method-capi_a6eaa0025eff2ac4"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

<a id="purpose-matching"></a>
## Поиск и сопоставление

Сопоставление получает готовый шаблон, исходную строку и начальную позицию. Match data хранит пары смещений совпадения и захваченных групп; обычный и DFA-алгоритмы имеют разные наборы возможностей.

### Контекст и пределы поиска

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2` | У match_context_create arg1 — general context, у copy/free — match context. Set_match_limit получает match context в arg1 и предел шагов поиска в arg2. |

- [`text.regex\pcre2_match_context_copy_16`](../../docs/core_catalog/bindings/text.lm2#L6415)

  **Форма вызова [`pcre2_match_context_copy_16`](../../docs/core_catalog/bindings/text.lm2#L6415):**

  ```lm2
  text.regex\pcre2\pcre2_match_context_copy_16(input_arg1)
  ```

  **Реализация C:** [pcre2_context.c:255 (pcre2_match_context_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-255)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:6410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6410) · [pcre2_context.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-255)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_8c80c14c4047f59d).

  <a id="reading-method-capi_8c80c14c4047f59d"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_match_context_copy_32`](../../docs/core_catalog/bindings/text.lm2#L6433)

  **Форма вызова [`pcre2_match_context_copy_32`](../../docs/core_catalog/bindings/text.lm2#L6433):**

  ```lm2
  text.regex\pcre2\pcre2_match_context_copy_32(input_arg1)
  ```

  **Реализация C:** [pcre2_context.c:255 (pcre2_match_context_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-255)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:6428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6428) · [pcre2_context.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-255)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_72a8aaf16ee3b2a5).

  <a id="reading-method-capi_72a8aaf16ee3b2a5"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_match_context_copy_8`](../../docs/core_catalog/bindings/text.lm2#L6451)

  **Форма вызова [`pcre2_match_context_copy_8`](../../docs/core_catalog/bindings/text.lm2#L6451):**

  ```lm2
  text.regex\pcre2\pcre2_match_context_copy_8(input_arg1)
  ```

  **Реализация C:** [pcre2_context.c:255 (pcre2_match_context_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-255)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:6446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6446) · [pcre2_context.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-255)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_aedf370eea21446c).

  <a id="reading-method-capi_aedf370eea21446c"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_match_context_create_16`](../../docs/core_catalog/bindings/text.lm2#L6247)

  **Форма вызова [`pcre2_match_context_create_16`](../../docs/core_catalog/bindings/text.lm2#L6247):**

  ```lm2
  text.regex\pcre2\pcre2_match_context_create_16(input_arg1)
  ```

  **Реализация C:** [pcre2_context.c:184 (pcre2_match_context_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-184)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:6242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6242) · [pcre2_context.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-184)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_f7a9daeb558f5359).

  <a id="reading-method-capi_f7a9daeb558f5359"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_match_context_create_32`](../../docs/core_catalog/bindings/text.lm2#L6306)

  **Форма вызова [`pcre2_match_context_create_32`](../../docs/core_catalog/bindings/text.lm2#L6306):**

  ```lm2
  text.regex\pcre2\pcre2_match_context_create_32(input_arg1)
  ```

  **Реализация C:** [pcre2_context.c:184 (pcre2_match_context_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-184)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:6301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6301) · [pcre2_context.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-184)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_8b166d035b2561c5).

  <a id="reading-method-capi_8b166d035b2561c5"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_match_context_create_8`](../../docs/core_catalog/bindings/text.lm2#L6365)

  **Форма вызова [`pcre2_match_context_create_8`](../../docs/core_catalog/bindings/text.lm2#L6365):**

  ```lm2
  text.regex\pcre2\pcre2_match_context_create_8(input_arg1)
  ```

  **Реализация C:** [pcre2_context.c:184 (pcre2_match_context_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-184)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:6360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6360) · [pcre2_context.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-184)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_ff54efdcaca9aebf).

  <a id="reading-method-capi_ff54efdcaca9aebf"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_match_context_free_16`](../../docs/core_catalog/bindings/text.lm2#L6423)

  **Форма вызова [`pcre2_match_context_free_16`](../../docs/core_catalog/bindings/text.lm2#L6423):**

  ```lm2
  text.regex\pcre2\pcre2_match_context_free_16(input_arg1)
  ```

  **Реализация C:** [pcre2_context.c:299 (pcre2_match_context_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-299)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:6419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6419) · [pcre2_context.c:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-299)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_d26f31de42929b4e).

  <a id="reading-method-capi_d26f31de42929b4e"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_match_context_free_32`](../../docs/core_catalog/bindings/text.lm2#L6441)

  **Форма вызова [`pcre2_match_context_free_32`](../../docs/core_catalog/bindings/text.lm2#L6441):**

  ```lm2
  text.regex\pcre2\pcre2_match_context_free_32(input_arg1)
  ```

  **Реализация C:** [pcre2_context.c:299 (pcre2_match_context_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-299)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:6437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6437) · [pcre2_context.c:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-299)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_a4506bb53eb73e0b).

  <a id="reading-method-capi_a4506bb53eb73e0b"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_match_context_free_8`](../../docs/core_catalog/bindings/text.lm2#L6459)

  **Форма вызова [`pcre2_match_context_free_8`](../../docs/core_catalog/bindings/text.lm2#L6459):**

  ```lm2
  text.regex\pcre2\pcre2_match_context_free_8(input_arg1)
  ```

  **Реализация C:** [pcre2_context.c:299 (pcre2_match_context_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-299)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:6455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6455) · [pcre2_context.c:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-299)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_b8536afc82c33f39).

  <a id="reading-method-capi_b8536afc82c33f39"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_set_match_limit_16`](../../docs/core_catalog/bindings/text.lm2#L5156)

  **Форма вызова [`pcre2_set_match_limit_16`](../../docs/core_catalog/bindings/text.lm2#L5156):**

  ```lm2
  text.regex\pcre2\pcre2_set_match_limit_16(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_context.c:484 (pcre2_set_match_limit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-484)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:5137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5137) · [pcre2_context.c:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-484)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_14792b80377258ca).

  <a id="reading-method-capi_14792b80377258ca"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_set_match_limit_32`](../../docs/core_catalog/bindings/text.lm2#L5272)

  **Форма вызова [`pcre2_set_match_limit_32`](../../docs/core_catalog/bindings/text.lm2#L5272):**

  ```lm2
  text.regex\pcre2\pcre2_set_match_limit_32(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_context.c:484 (pcre2_set_match_limit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-484)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:5253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5253) · [pcre2_context.c:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-484)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_794add0796a1f9f4).

  <a id="reading-method-capi_794add0796a1f9f4"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_set_match_limit_8`](../../docs/core_catalog/bindings/text.lm2#L5388)

  **Форма вызова [`pcre2_set_match_limit_8`](../../docs/core_catalog/bindings/text.lm2#L5388):**

  ```lm2
  text.regex\pcre2\pcre2_set_match_limit_8(input_arg1 input_arg2)
  ```

  <a id="worked-capi_dafba33fdb91c090"></a>
  **Пример на LMX · `pcre2_set_match_limit_8`**

  Сверим ответ `pcre2_set_match_limit_8` с контрольным значением `expected` того же типа.

  ```lm2
  int:
      observed := text.regex\pcre2\pcre2_set_match_limit_8(inputPcre2MatchContext81 inputUint32T2)
      matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [pcre2_context.c:484 (pcre2_set_match_limit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-484)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:5369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5369) · [pcre2_context.c:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-484)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_dafba33fdb91c090).

  <a id="reading-method-capi_dafba33fdb91c090"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

### Хранилище результатов поиска

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2` | У match_data_create arg1 — число пар смещений, arg2 — general context. Free и запросы размера принимают match data в arg1. |

- [`text.regex\pcre2_get_match_data_heapframes_size_16`](../../docs/core_catalog/bindings/text.lm2#L6487)

  **Форма вызова [`pcre2_get_match_data_heapframes_size_16`](../../docs/core_catalog/bindings/text.lm2#L6487):**

  ```lm2
  text.regex\pcre2\pcre2_get_match_data_heapframes_size_16(input_arg1)
  ```

  **Реализация C:** [pcre2_match_data.c:179 (pcre2_get_match_data_heapframes_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-179)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:6482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6482) · [pcre2_match_data.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-179)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_31f9dde6373f062a).

  <a id="reading-method-capi_31f9dde6373f062a"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_get_match_data_heapframes_size_32`](../../docs/core_catalog/bindings/text.lm2#L6542)

  **Форма вызова [`pcre2_get_match_data_heapframes_size_32`](../../docs/core_catalog/bindings/text.lm2#L6542):**

  ```lm2
  text.regex\pcre2\pcre2_get_match_data_heapframes_size_32(input_arg1)
  ```

  **Реализация C:** [pcre2_match_data.c:179 (pcre2_get_match_data_heapframes_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-179)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:6537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6537) · [pcre2_match_data.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-179)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_9be48b1f610321a3).

  <a id="reading-method-capi_9be48b1f610321a3"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_get_match_data_heapframes_size_8`](../../docs/core_catalog/bindings/text.lm2#L6597)

  **Форма вызова [`pcre2_get_match_data_heapframes_size_8`](../../docs/core_catalog/bindings/text.lm2#L6597):**

  ```lm2
  text.regex\pcre2\pcre2_get_match_data_heapframes_size_8(input_arg1)
  ```

  **Реализация C:** [pcre2_match_data.c:179 (pcre2_get_match_data_heapframes_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-179)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:6592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6592) · [pcre2_match_data.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-179)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_f0782d567b04fc1e).

  <a id="reading-method-capi_f0782d567b04fc1e"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_get_match_data_size_16`](../../docs/core_catalog/bindings/text.lm2#L6492)

  **Форма вызова [`pcre2_get_match_data_size_16`](../../docs/core_catalog/bindings/text.lm2#L6492):**

  ```lm2
  text.regex\pcre2\pcre2_get_match_data_size_16(input_arg1)
  ```

  **Реализация C:** [pcre2_match_data.c:166 (pcre2_get_match_data_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-166)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:6482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6482) · [pcre2_match_data.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-166)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_fe43963ca63d16fb).

  <a id="reading-method-capi_fe43963ca63d16fb"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_get_match_data_size_32`](../../docs/core_catalog/bindings/text.lm2#L6547)

  **Форма вызова [`pcre2_get_match_data_size_32`](../../docs/core_catalog/bindings/text.lm2#L6547):**

  ```lm2
  text.regex\pcre2\pcre2_get_match_data_size_32(input_arg1)
  ```

  **Реализация C:** [pcre2_match_data.c:166 (pcre2_get_match_data_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-166)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:6537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6537) · [pcre2_match_data.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-166)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_4253fa7b7444eed8).

  <a id="reading-method-capi_4253fa7b7444eed8"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_get_match_data_size_8`](../../docs/core_catalog/bindings/text.lm2#L6602)

  **Форма вызова [`pcre2_get_match_data_size_8`](../../docs/core_catalog/bindings/text.lm2#L6602):**

  ```lm2
  text.regex\pcre2\pcre2_get_match_data_size_8(input_arg1)
  ```

  <a id="worked-capi_007a864eb88ddccb"></a>
  **Пример на LMX · `pcre2_get_match_data_size_8`**

  Сравним результат `pcre2_get_match_data_size_8` с порогом 16, включая саму границу.

  ```lm2
  measured :size_t text.regex\pcre2\pcre2_get_match_data_size_8(inputPcre2MatchData81)
  atLeast16 :int (measured >= 16)
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [pcre2_match_data.c:166 (pcre2_get_match_data_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-166)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:6592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6592) · [pcre2_match_data.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-166)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_007a864eb88ddccb).

  <a id="reading-method-capi_007a864eb88ddccb"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_match_data_create_16`](../../docs/core_catalog/bindings/text.lm2#L5949)

  **Форма вызова [`pcre2_match_data_create_16`](../../docs/core_catalog/bindings/text.lm2#L5949):**

  ```lm2
  text.regex\pcre2\pcre2_match_data_create_16(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_match_data.c:54 (pcre2_match_data_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-54)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:5942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5942) · [pcre2_match_data.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-54)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_3e4f26e5505e1bb0).

  <a id="reading-method-capi_3e4f26e5505e1bb0"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_match_data_create_32`](../../docs/core_catalog/bindings/text.lm2#L5961)

  **Форма вызова [`pcre2_match_data_create_32`](../../docs/core_catalog/bindings/text.lm2#L5961):**

  ```lm2
  text.regex\pcre2\pcre2_match_data_create_32(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_match_data.c:54 (pcre2_match_data_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-54)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:5954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5954) · [pcre2_match_data.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-54)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_aa4cbb0df275ac1c).

  <a id="reading-method-capi_aa4cbb0df275ac1c"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_match_data_create_8`](../../docs/core_catalog/bindings/text.lm2#L5973)

  **Форма вызова [`pcre2_match_data_create_8`](../../docs/core_catalog/bindings/text.lm2#L5973):**

  ```lm2
  text.regex\pcre2\pcre2_match_data_create_8(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_match_data.c:54 (pcre2_match_data_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-54)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:5966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5966) · [pcre2_match_data.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-54)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_af8adb9e1d0d062b).

  <a id="reading-method-capi_af8adb9e1d0d062b"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_match_data_free_16`](../../docs/core_catalog/bindings/text.lm2#L6514)

  **Форма вызова [`pcre2_match_data_free_16`](../../docs/core_catalog/bindings/text.lm2#L6514):**

  ```lm2
  text.regex\pcre2\pcre2_match_data_free_16(input_arg1)
  ```

  **Реализация C:** [pcre2_match_data.c:97 (pcre2_match_data_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-97)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:6510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6510) · [pcre2_match_data.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-97)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_f57df5c732d112f8).

  <a id="reading-method-capi_f57df5c732d112f8"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_match_data_free_32`](../../docs/core_catalog/bindings/text.lm2#L6569)

  **Форма вызова [`pcre2_match_data_free_32`](../../docs/core_catalog/bindings/text.lm2#L6569):**

  ```lm2
  text.regex\pcre2\pcre2_match_data_free_32(input_arg1)
  ```

  **Реализация C:** [pcre2_match_data.c:97 (pcre2_match_data_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-97)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:6565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6565) · [pcre2_match_data.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-97)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_35e1b9b029977bc6).

  <a id="reading-method-capi_35e1b9b029977bc6"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_match_data_free_8`](../../docs/core_catalog/bindings/text.lm2#L6624)

  **Форма вызова [`pcre2_match_data_free_8`](../../docs/core_catalog/bindings/text.lm2#L6624):**

  ```lm2
  text.regex\pcre2\pcre2_match_data_free_8(input_arg1)
  ```

  **Реализация C:** [pcre2_match_data.c:97 (pcre2_match_data_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-97)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:6620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6620) · [pcre2_match_data.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-97)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_2abd6f533f29fb9f).

  <a id="reading-method-capi_2abd6f533f29fb9f"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

### Поиск совпадений

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2`, `arg3`, `arg4`, `arg5` | В pcre2_match/dfa_match/jit_match: скомпилированный code, входная строка, её длина, начальная позиция и флаги поиска. Длина/позиция измеряются в кодовых единицах. |
| `arg6`, `arg7`, `arg8`, `arg9` | Arg6 — match data для результата, arg7 — match context. У dfa_match arg8/arg9 дополнительно задают целочисленный рабочий массив и его число элементов. |

- [`text.regex\pcre2_dfa_match_16`](../../docs/core_catalog/bindings/text.lm2#L4228)

  **Форма вызова [`pcre2_dfa_match_16`](../../docs/core_catalog/bindings/text.lm2#L4228):**

  ```lm2
  text.regex\pcre2\pcre2_dfa_match_16(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7 input_arg8 input_arg9)
  ```

  **Реализация C:** [pcre2_dfa_match.c:3370 (pcre2_dfa_match)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_dfa_match.c&lang=ru#line-3370)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:4208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4208) · [pcre2_dfa_match.c:3370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_dfa_match.c&lang=ru#line-3370)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_9053470de16475e8).

  <a id="reading-method-capi_9053470de16475e8"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_dfa_match_32`](../../docs/core_catalog/bindings/text.lm2#L4383)

  **Форма вызова [`pcre2_dfa_match_32`](../../docs/core_catalog/bindings/text.lm2#L4383):**

  ```lm2
  text.regex\pcre2\pcre2_dfa_match_32(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7 input_arg8 input_arg9)
  ```

  **Реализация C:** [pcre2_dfa_match.c:3370 (pcre2_dfa_match)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_dfa_match.c&lang=ru#line-3370)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:4363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4363) · [pcre2_dfa_match.c:3370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_dfa_match.c&lang=ru#line-3370)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_9ead8ddccc6541ea).

  <a id="reading-method-capi_9ead8ddccc6541ea"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_dfa_match_8`](../../docs/core_catalog/bindings/text.lm2#L4538)

  **Форма вызова [`pcre2_dfa_match_8`](../../docs/core_catalog/bindings/text.lm2#L4538):**

  ```lm2
  text.regex\pcre2\pcre2_dfa_match_8(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7 input_arg8 input_arg9)
  ```

  **Реализация C:** [pcre2_dfa_match.c:3370 (pcre2_dfa_match)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_dfa_match.c&lang=ru#line-3370)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:4518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4518) · [pcre2_dfa_match.c:3370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_dfa_match.c&lang=ru#line-3370)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_bdcda5bdfa8e25f2).

  <a id="reading-method-capi_bdcda5bdfa8e25f2"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_jit_match_16`](../../docs/core_catalog/bindings/text.lm2#L4279)

  **Форма вызова [`pcre2_jit_match_16`](../../docs/core_catalog/bindings/text.lm2#L4279):**

  ```lm2
  text.regex\pcre2\pcre2_jit_match_16(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7)
  ```

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:4263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4263) · [pcre2_jit_match_inc.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_match_inc.h&lang=ru#line-91) · [LMX adapter: text.lm2:4263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4263)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_b198d646232f63cc).

  <a id="reading-method-capi_b198d646232f63cc"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_jit_match_32`](../../docs/core_catalog/bindings/text.lm2#L4404)

  **Форма вызова [`pcre2_jit_match_32`](../../docs/core_catalog/bindings/text.lm2#L4404):**

  ```lm2
  text.regex\pcre2\pcre2_jit_match_32(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7)
  ```

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:4388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4388) · [pcre2_jit_match_inc.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_match_inc.h&lang=ru#line-91) · [LMX adapter: text.lm2:4388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4388)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_d119ea276cb4c71e).

  <a id="reading-method-capi_d119ea276cb4c71e"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_jit_match_8`](../../docs/core_catalog/bindings/text.lm2#L4589)

  **Форма вызова [`pcre2_jit_match_8`](../../docs/core_catalog/bindings/text.lm2#L4589):**

  ```lm2
  text.regex\pcre2\pcre2_jit_match_8(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7)
  ```

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:4573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4573) · [pcre2_jit_match_inc.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_match_inc.h&lang=ru#line-91) · [LMX adapter: text.lm2:4573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4573)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_fa5c930b1ba20fd6).

  <a id="reading-method-capi_fa5c930b1ba20fd6"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_match_16`](../../docs/core_catalog/bindings/text.lm2#L4290)

  **Форма вызова [`pcre2_match_16`](../../docs/core_catalog/bindings/text.lm2#L4290):**

  ```lm2
  text.regex\pcre2\pcre2_match_16(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7)
  ```

  **Реализация C:** [pcre2_match.c:6973 (pcre2_match)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match.c&lang=ru#line-6973)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:4263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4263) · [pcre2_match.c:6973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match.c&lang=ru#line-6973)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_4802d4b577d9b13c).

  <a id="reading-method-capi_4802d4b577d9b13c"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_match_32`](../../docs/core_catalog/bindings/text.lm2#L4415)

  **Форма вызова [`pcre2_match_32`](../../docs/core_catalog/bindings/text.lm2#L4415):**

  ```lm2
  text.regex\pcre2\pcre2_match_32(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7)
  ```

  **Реализация C:** [pcre2_match.c:6973 (pcre2_match)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match.c&lang=ru#line-6973)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:4388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4388) · [pcre2_match.c:6973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match.c&lang=ru#line-6973)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_e021647bff5e6038).

  <a id="reading-method-capi_e021647bff5e6038"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_match_8`](../../docs/core_catalog/bindings/text.lm2#L4600)

  **Форма вызова [`pcre2_match_8`](../../docs/core_catalog/bindings/text.lm2#L4600):**

  ```lm2
  text.regex\pcre2\pcre2_match_8(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7)
  ```

  **Реализация C:** [pcre2_match.c:6973 (pcre2_match)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match.c&lang=ru#line-6973)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:4573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4573) · [pcre2_match.c:6973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match.c&lang=ru#line-6973)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_8a39a9d24fd51cd9).

  <a id="reading-method-capi_8a39a9d24fd51cd9"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_next_match_16`](../../docs/core_catalog/bindings/text.lm2#L5468)

  **Форма вызова [`pcre2_next_match_16`](../../docs/core_catalog/bindings/text.lm2#L5468):**

  ```lm2
  text.regex\pcre2\pcre2_next_match_16(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [pcre2_match_next.c:97 (pcre2_next_match)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_next.c&lang=ru#line-97)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:5459](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5459) · [pcre2_match_next.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_next.c&lang=ru#line-97)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_609165445f4a6786).

  <a id="reading-method-capi_609165445f4a6786"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_next_match_32`](../../docs/core_catalog/bindings/text.lm2#L5588)

  **Форма вызова [`pcre2_next_match_32`](../../docs/core_catalog/bindings/text.lm2#L5588):**

  ```lm2
  text.regex\pcre2\pcre2_next_match_32(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [pcre2_match_next.c:97 (pcre2_next_match)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_next.c&lang=ru#line-97)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:5579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5579) · [pcre2_match_next.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_next.c&lang=ru#line-97)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_8f55d62929f15da6).

  <a id="reading-method-capi_8f55d62929f15da6"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_next_match_8`](../../docs/core_catalog/bindings/text.lm2#L5708)

  **Форма вызова [`pcre2_next_match_8`](../../docs/core_catalog/bindings/text.lm2#L5708):**

  ```lm2
  text.regex\pcre2\pcre2_next_match_8(input_arg1 input_arg2 input_arg3)
  ```

  <a id="worked-capi_973b8559d04fec29"></a>
  **Пример на LMX · `pcre2_next_match_8`**

  Сверим ответ `pcre2_next_match_8` с контрольным значением `expected` того же типа.

  ```lm2
  int:
      observed := text.regex\pcre2\pcre2_next_match_8(inputPcre2MatchData81 inputSizeT2 inputUint32T3)
      matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [pcre2_match_next.c:97 (pcre2_next_match)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_next.c&lang=ru#line-97)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:5699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5699) · [pcre2_match_next.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_next.c&lang=ru#line-97)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_973b8559d04fec29).

  <a id="reading-method-capi_973b8559d04fec29"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_regexec`](../../docs/core_catalog/bindings/text.lm2#L4659)

  **Форма вызова [`pcre2_regexec`](../../docs/core_catalog/bindings/text.lm2#L4659):**

  ```lm2
  text.regex\pcre2\pcre2_regexec(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  **Реализация C:** [pcre2posix.c:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.c&lang=ru#line-355)

  Источник: [pcre2posix.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.h&lang=ru#line-160) · [LMX adapter: text.lm2:4646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4646) · [pcre2posix.c:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.c&lang=ru#line-355)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_851a4064028b0379).

  <a id="reading-method-capi_851a4064028b0379"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

### Именованные группы

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2`, `arg3`, `arg4` | У substring_*_byname arg1 — match data, arg2 — имя группы; copy/get возвращают текст через arg3 и длину через arg4. Nametable_scan использует code и имя, затем возвращает границы записей таблицы. |

- [`text.regex\pcre2_substring_copy_byname_16`](../../docs/core_catalog/bindings/text.lm2#L5410)

  **Форма вызова [`pcre2_substring_copy_byname_16`](../../docs/core_catalog/bindings/text.lm2#L5410):**

  ```lm2
  text.regex\pcre2\pcre2_substring_copy_byname_16(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [pcre2_substring.c:69 (pcre2_substring_copy_byname)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-69)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:5399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5399) · [pcre2_substring.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-69)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_3807a4a261b55a6b).

  <a id="reading-method-capi_3807a4a261b55a6b"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_substring_copy_byname_32`](../../docs/core_catalog/bindings/text.lm2#L5530)

  **Форма вызова [`pcre2_substring_copy_byname_32`](../../docs/core_catalog/bindings/text.lm2#L5530):**

  ```lm2
  text.regex\pcre2\pcre2_substring_copy_byname_32(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [pcre2_substring.c:69 (pcre2_substring_copy_byname)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-69)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:5519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5519) · [pcre2_substring.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-69)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_d5331cf0ca2f3616).

  <a id="reading-method-capi_d5331cf0ca2f3616"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_substring_copy_byname_8`](../../docs/core_catalog/bindings/text.lm2#L5650)

  **Форма вызова [`pcre2_substring_copy_byname_8`](../../docs/core_catalog/bindings/text.lm2#L5650):**

  ```lm2
  text.regex\pcre2\pcre2_substring_copy_byname_8(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [pcre2_substring.c:69 (pcre2_substring_copy_byname)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-69)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:5639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5639) · [pcre2_substring.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-69)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_a4f866ea8ba60944).

  <a id="reading-method-capi_a4f866ea8ba60944"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_substring_get_byname_16`](../../docs/core_catalog/bindings/text.lm2#L5426)

  **Форма вызова [`pcre2_substring_get_byname_16`](../../docs/core_catalog/bindings/text.lm2#L5426):**

  ```lm2
  text.regex\pcre2\pcre2_substring_get_byname_16(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [pcre2_substring.c:157 (pcre2_substring_get_byname)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-157)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:5415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5415) · [pcre2_substring.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-157)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_5e33f43f7d1e4681).

  <a id="reading-method-capi_5e33f43f7d1e4681"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_substring_get_byname_32`](../../docs/core_catalog/bindings/text.lm2#L5546)

  **Форма вызова [`pcre2_substring_get_byname_32`](../../docs/core_catalog/bindings/text.lm2#L5546):**

  ```lm2
  text.regex\pcre2\pcre2_substring_get_byname_32(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [pcre2_substring.c:157 (pcre2_substring_get_byname)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-157)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:5535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5535) · [pcre2_substring.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-157)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_c5cddd326851ac8e).

  <a id="reading-method-capi_c5cddd326851ac8e"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_substring_get_byname_8`](../../docs/core_catalog/bindings/text.lm2#L5666)

  **Форма вызова [`pcre2_substring_get_byname_8`](../../docs/core_catalog/bindings/text.lm2#L5666):**

  ```lm2
  text.regex\pcre2\pcre2_substring_get_byname_8(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [pcre2_substring.c:157 (pcre2_substring_get_byname)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-157)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:5655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5655) · [pcre2_substring.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-157)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_b585d7098e0a70dd).

  <a id="reading-method-capi_b585d7098e0a70dd"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_substring_length_byname_16`](../../docs/core_catalog/bindings/text.lm2#L5440)

  **Форма вызова [`pcre2_substring_length_byname_16`](../../docs/core_catalog/bindings/text.lm2#L5440):**

  ```lm2
  text.regex\pcre2\pcre2_substring_length_byname_16(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [pcre2_substring.c:265 (pcre2_substring_length_byname)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-265)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:5431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5431) · [pcre2_substring.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-265)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_7d76d439a0e19678).

  <a id="reading-method-capi_7d76d439a0e19678"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_substring_length_byname_32`](../../docs/core_catalog/bindings/text.lm2#L5560)

  **Форма вызова [`pcre2_substring_length_byname_32`](../../docs/core_catalog/bindings/text.lm2#L5560):**

  ```lm2
  text.regex\pcre2\pcre2_substring_length_byname_32(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [pcre2_substring.c:265 (pcre2_substring_length_byname)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-265)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:5551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5551) · [pcre2_substring.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-265)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_e37280549006a58e).

  <a id="reading-method-capi_e37280549006a58e"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_substring_length_byname_8`](../../docs/core_catalog/bindings/text.lm2#L5680)

  **Форма вызова [`pcre2_substring_length_byname_8`](../../docs/core_catalog/bindings/text.lm2#L5680):**

  ```lm2
  text.regex\pcre2\pcre2_substring_length_byname_8(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [pcre2_substring.c:265 (pcre2_substring_length_byname)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-265)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:5671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5671) · [pcre2_substring.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-265)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_fce6817944f28434).

  <a id="reading-method-capi_fce6817944f28434"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_substring_nametable_scan_16`](../../docs/core_catalog/bindings/text.lm2#L4203)

  **Форма вызова [`pcre2_substring_nametable_scan_16`](../../docs/core_catalog/bindings/text.lm2#L4203):**

  ```lm2
  text.regex\pcre2\pcre2_substring_nametable_scan_16(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [pcre2_substring.c:487 (pcre2_substring_nametable_scan)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-487)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:4193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4193) · [pcre2_substring.c:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-487)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_8b5bc2b010b24bf9).

  <a id="reading-method-capi_8b5bc2b010b24bf9"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_substring_nametable_scan_32`](../../docs/core_catalog/bindings/text.lm2#L4358)

  **Форма вызова [`pcre2_substring_nametable_scan_32`](../../docs/core_catalog/bindings/text.lm2#L4358):**

  ```lm2
  text.regex\pcre2\pcre2_substring_nametable_scan_32(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [pcre2_substring.c:487 (pcre2_substring_nametable_scan)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-487)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:4348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4348) · [pcre2_substring.c:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-487)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_5b23088b2c07b1ad).

  <a id="reading-method-capi_5b23088b2c07b1ad"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_substring_nametable_scan_8`](../../docs/core_catalog/bindings/text.lm2#L4513)

  **Форма вызова [`pcre2_substring_nametable_scan_8`](../../docs/core_catalog/bindings/text.lm2#L4513):**

  ```lm2
  text.regex\pcre2\pcre2_substring_nametable_scan_8(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [pcre2_substring.c:487 (pcre2_substring_nametable_scan)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-487)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:4503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4503) · [pcre2_substring.c:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-487)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_df927dc471012952).

  <a id="reading-method-capi_df927dc471012952"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_substring_number_from_name_16`](../../docs/core_catalog/bindings/text.lm2#L4188)

  **Форма вызова [`pcre2_substring_number_from_name_16`](../../docs/core_catalog/bindings/text.lm2#L4188):**

  ```lm2
  text.regex\pcre2\pcre2_substring_number_from_name_16(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_substring.c:548 (pcre2_substring_number_from_name)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-548)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:4181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4181) · [pcre2_substring.c:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-548)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_57188f2bc4aeaa7c).

  <a id="reading-method-capi_57188f2bc4aeaa7c"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_substring_number_from_name_32`](../../docs/core_catalog/bindings/text.lm2#L4343)

  **Форма вызова [`pcre2_substring_number_from_name_32`](../../docs/core_catalog/bindings/text.lm2#L4343):**

  ```lm2
  text.regex\pcre2\pcre2_substring_number_from_name_32(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_substring.c:548 (pcre2_substring_number_from_name)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-548)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:4336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4336) · [pcre2_substring.c:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-548)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_aeed4339fcea3814).

  <a id="reading-method-capi_aeed4339fcea3814"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_substring_number_from_name_8`](../../docs/core_catalog/bindings/text.lm2#L4498)

  **Форма вызова [`pcre2_substring_number_from_name_8`](../../docs/core_catalog/bindings/text.lm2#L4498):**

  ```lm2
  text.regex\pcre2\pcre2_substring_number_from_name_8(input_arg1 input_arg2)
  ```

  <a id="worked-capi_5cae0161a2c56c27"></a>
  **Пример на LMX · `pcre2_substring_number_from_name_8`**

  В регулярном выражении у одной группы захвата есть имя. Найдём по нему номер группы для последующего чтения совпадения.

  ```lm2
  int:
      groupNumber := text.regex\pcre2\pcre2_substring_number_from_name_8(pattern groupName)
      found := groupNumber > 0
  ```

  Положительное число обозначает номер группы. Если имя отсутствует или ему соответствуют разные номера, получим отрицательный код.

  **Реализация C:** [pcre2_substring.c:548 (pcre2_substring_number_from_name)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-548)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:4491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4491) · [pcre2_substring.c:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-548)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_5cae0161a2c56c27).

  <a id="reading-method-capi_5cae0161a2c56c27"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

<a id="purpose-replacement"></a>
## Замена и разбиение

Substitute применяет шаблон и формирует строку замены в выходном буфере. Обработчики substitution позволяют проверять или изменять процесс; длину результата сверяют с ёмкостью назначения.

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2`, `arg3`, `arg4`, `arg5`, `arg6`, `arg7` | В pcre2_substitute первые семь позиций совпадают с pcre2_match: code, вход, длина, начальная позиция, flags, match data и match context. |
| `arg8`, `arg9`, `arg10`, `arg11` | В pcre2_substitute arg8/arg9 — строка замены и её длина, arg10 — выходной буфер, arg11 — его ёмкость на входе и длина результата на выходе, в кодовых единицах. |
| `arg1`, `arg2`, `arg3` | В set_substitute_* arg1 — match context, arg2 — обработчик замены или регистра, arg3 — передаваемое ему пользовательское состояние. |

- [`text.regex\pcre2_set_substitute_callout_16`](../../docs/core_catalog/bindings/text.lm2#L5105)

  **Форма вызова [`pcre2_set_substitute_callout_16`](../../docs/core_catalog/bindings/text.lm2#L5105):**

  ```lm2
  text.regex\pcre2\pcre2_set_substitute_callout_16(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [pcre2_context.c:456 (pcre2_set_substitute_callout)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-456)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:5095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5095) · [pcre2_context.c:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-456)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_6baf620022fe5e7e).

  <a id="reading-method-capi_6baf620022fe5e7e"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_set_substitute_callout_32`](../../docs/core_catalog/bindings/text.lm2#L5221)

  **Форма вызова [`pcre2_set_substitute_callout_32`](../../docs/core_catalog/bindings/text.lm2#L5221):**

  ```lm2
  text.regex\pcre2\pcre2_set_substitute_callout_32(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [pcre2_context.c:456 (pcre2_set_substitute_callout)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-456)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:5211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5211) · [pcre2_context.c:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-456)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_281d863ab01039d5).

  <a id="reading-method-capi_281d863ab01039d5"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_set_substitute_callout_8`](../../docs/core_catalog/bindings/text.lm2#L5337)

  **Форма вызова [`pcre2_set_substitute_callout_8`](../../docs/core_catalog/bindings/text.lm2#L5337):**

  ```lm2
  text.regex\pcre2\pcre2_set_substitute_callout_8(input_arg1 input_arg2 input_arg3)
  ```

  <a id="worked-capi_b56faff9bfddc8d7"></a>
  **Пример на LMX · `pcre2_set_substitute_callout_8`**

  Сверим ответ `pcre2_set_substitute_callout_8` с контрольным значением `expected` того же типа.

  ```lm2
  int:
      observed := text.regex\pcre2\pcre2_set_substitute_callout_8(inputPcre2MatchContext81 inputPcre2SetSubstituteCallout8Arg2Callback2 arg3)
      matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [pcre2_context.c:456 (pcre2_set_substitute_callout)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-456)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:5327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5327) · [pcre2_context.c:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-456)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_b56faff9bfddc8d7).

  <a id="reading-method-capi_b56faff9bfddc8d7"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_set_substitute_case_callout_16`](../../docs/core_catalog/bindings/text.lm2#L5120)

  **Форма вызова [`pcre2_set_substitute_case_callout_16`](../../docs/core_catalog/bindings/text.lm2#L5120):**

  ```lm2
  text.regex\pcre2\pcre2_set_substitute_case_callout_16(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [pcre2_context.c:466 (pcre2_set_substitute_case_callout)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-466)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:5110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5110) · [pcre2_context.c:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-466)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_7dae3ef705b226dc).

  <a id="reading-method-capi_7dae3ef705b226dc"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_set_substitute_case_callout_32`](../../docs/core_catalog/bindings/text.lm2#L5236)

  **Форма вызова [`pcre2_set_substitute_case_callout_32`](../../docs/core_catalog/bindings/text.lm2#L5236):**

  ```lm2
  text.regex\pcre2\pcre2_set_substitute_case_callout_32(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [pcre2_context.c:466 (pcre2_set_substitute_case_callout)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-466)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:5226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5226) · [pcre2_context.c:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-466)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_80d25dc5aaa66d68).

  <a id="reading-method-capi_80d25dc5aaa66d68"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_set_substitute_case_callout_8`](../../docs/core_catalog/bindings/text.lm2#L5352)

  **Форма вызова [`pcre2_set_substitute_case_callout_8`](../../docs/core_catalog/bindings/text.lm2#L5352):**

  ```lm2
  text.regex\pcre2\pcre2_set_substitute_case_callout_8(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [pcre2_context.c:466 (pcre2_set_substitute_case_callout)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-466)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:5342](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5342) · [pcre2_context.c:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-466)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_8b6df1864a6ecf9f).

  <a id="reading-method-capi_8b6df1864a6ecf9f"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_substitute_16`](../../docs/core_catalog/bindings/text.lm2#L4258)

  **Форма вызова [`pcre2_substitute_16`](../../docs/core_catalog/bindings/text.lm2#L4258):**

  ```lm2
  text.regex\pcre2\pcre2_substitute_16(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7 input_arg8 input_arg9 input_arg10 input_arg11)
  ```

  **Реализация C:** [pcre2_substitute.c:743 (pcre2_substitute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substitute.c&lang=ru#line-743)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:4233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4233) · [pcre2_substitute.c:743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substitute.c&lang=ru#line-743)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_f92d64703d59b1df).

  <a id="reading-method-capi_f92d64703d59b1df"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_substitute_32`](../../docs/core_catalog/bindings/text.lm2#L4445)

  **Форма вызова [`pcre2_substitute_32`](../../docs/core_catalog/bindings/text.lm2#L4445):**

  ```lm2
  text.regex\pcre2\pcre2_substitute_32(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7 input_arg8 input_arg9 input_arg10 input_arg11)
  ```

  **Реализация C:** [pcre2_substitute.c:743 (pcre2_substitute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substitute.c&lang=ru#line-743)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:4420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4420) · [pcre2_substitute.c:743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substitute.c&lang=ru#line-743)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_f48d9a1799dfcbba).

  <a id="reading-method-capi_f48d9a1799dfcbba"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_substitute_8`](../../docs/core_catalog/bindings/text.lm2#L4568)

  **Форма вызова [`pcre2_substitute_8`](../../docs/core_catalog/bindings/text.lm2#L4568):**

  ```lm2
  text.regex\pcre2\pcre2_substitute_8(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7 input_arg8 input_arg9 input_arg10 input_arg11)
  ```

  **Реализация C:** [pcre2_substitute.c:743 (pcre2_substitute)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substitute.c&lang=ru#line-743)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:4543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4543) · [pcre2_substitute.c:743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substitute.c&lang=ru#line-743)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_5d1f97bc7ea3ac38).

  <a id="reading-method-capi_5d1f97bc7ea3ac38"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

<a id="purpose-resources"></a>
## Контексты, память и диагностика

Скомпилированный код, match data, контексты и JIT stack имеют отдельные операции создания и освобождения. Имена с одинаковой основой и разными суффиксами ширины выполняют одну задачу над разными кодовыми единицами.

### Скомпилированные шаблоны и сведения

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2`, `arg3`, `arg4`, `arg5` | Serialize_encode получает массив code, их число, места для байтов/размера и general context (arg1–5); decode — массив назначения, число, байты и context (arg1–4). |
| `arg1` | У code_copy/free arg1 — скомпилированный шаблон; у serialize_free/get_number_of_codes — сериализованные байты. |

- [`text.regex\pcre2_code_copy_16`](../../docs/core_catalog/bindings/text.lm2#L6025)

  **Форма вызова [`pcre2_code_copy_16`](../../docs/core_catalog/bindings/text.lm2#L6025):**

  ```lm2
  text.regex\pcre2\pcre2_code_copy_16(input_arg1)
  ```

  **Реализация C:** [pcre2_compile.c:1132 (pcre2_code_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=ru#line-1132)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:6020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6020) · [pcre2_compile.c:1132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=ru#line-1132)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_d5e51d8f79f48ad7).

  <a id="reading-method-capi_d5e51d8f79f48ad7"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_code_copy_32`](../../docs/core_catalog/bindings/text.lm2#L6040)

  **Форма вызова [`pcre2_code_copy_32`](../../docs/core_catalog/bindings/text.lm2#L6040):**

  ```lm2
  text.regex\pcre2\pcre2_code_copy_32(input_arg1)
  ```

  **Реализация C:** [pcre2_compile.c:1132 (pcre2_code_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=ru#line-1132)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:6035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6035) · [pcre2_compile.c:1132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=ru#line-1132)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_b19e64325a37c4d5).

  <a id="reading-method-capi_b19e64325a37c4d5"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_code_copy_8`](../../docs/core_catalog/bindings/text.lm2#L6055)

  **Форма вызова [`pcre2_code_copy_8`](../../docs/core_catalog/bindings/text.lm2#L6055):**

  ```lm2
  text.regex\pcre2\pcre2_code_copy_8(input_arg1)
  ```

  **Реализация C:** [pcre2_compile.c:1132 (pcre2_code_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=ru#line-1132)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:6050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6050) · [pcre2_compile.c:1132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=ru#line-1132)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_ab5e736f4b9173a3).

  <a id="reading-method-capi_ab5e736f4b9173a3"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_code_copy_with_tables_16`](../../docs/core_catalog/bindings/text.lm2#L6030)

  **Форма вызова [`pcre2_code_copy_with_tables_16`](../../docs/core_catalog/bindings/text.lm2#L6030):**

  ```lm2
  text.regex\pcre2\pcre2_code_copy_with_tables_16(input_arg1)
  ```

  **Реализация C:** [pcre2_compile.c:1166 (pcre2_code_copy_with_tables)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=ru#line-1166)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:6020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6020) · [pcre2_compile.c:1166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=ru#line-1166)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_60d83b46a3ef0d47).

  <a id="reading-method-capi_60d83b46a3ef0d47"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_code_copy_with_tables_32`](../../docs/core_catalog/bindings/text.lm2#L6045)

  **Форма вызова [`pcre2_code_copy_with_tables_32`](../../docs/core_catalog/bindings/text.lm2#L6045):**

  ```lm2
  text.regex\pcre2\pcre2_code_copy_with_tables_32(input_arg1)
  ```

  **Реализация C:** [pcre2_compile.c:1166 (pcre2_code_copy_with_tables)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=ru#line-1166)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:6035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6035) · [pcre2_compile.c:1166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=ru#line-1166)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_49be99c31e3dd2fb).

  <a id="reading-method-capi_49be99c31e3dd2fb"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_code_copy_with_tables_8`](../../docs/core_catalog/bindings/text.lm2#L6060)

  **Форма вызова [`pcre2_code_copy_with_tables_8`](../../docs/core_catalog/bindings/text.lm2#L6060):**

  ```lm2
  text.regex\pcre2\pcre2_code_copy_with_tables_8(input_arg1)
  ```

  **Реализация C:** [pcre2_compile.c:1166 (pcre2_code_copy_with_tables)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=ru#line-1166)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:6050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6050) · [pcre2_compile.c:1166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=ru#line-1166)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_24c9b02afbcaaca9).

  <a id="reading-method-capi_24c9b02afbcaaca9"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_code_free_16`](../../docs/core_catalog/bindings/text.lm2#L6069)

  **Форма вызова [`pcre2_code_free_16`](../../docs/core_catalog/bindings/text.lm2#L6069):**

  ```lm2
  text.regex\pcre2\pcre2_code_free_16(input_arg1)
  ```

  **Реализация C:** [pcre2_compile.c:1201 (pcre2_code_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=ru#line-1201)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:6065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6065) · [pcre2_compile.c:1201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=ru#line-1201)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_46e8a35be165211a).

  <a id="reading-method-capi_46e8a35be165211a"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_code_free_32`](../../docs/core_catalog/bindings/text.lm2#L6078)

  **Форма вызова [`pcre2_code_free_32`](../../docs/core_catalog/bindings/text.lm2#L6078):**

  ```lm2
  text.regex\pcre2\pcre2_code_free_32(input_arg1)
  ```

  **Реализация C:** [pcre2_compile.c:1201 (pcre2_code_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=ru#line-1201)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:6074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6074) · [pcre2_compile.c:1201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=ru#line-1201)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_40b5e2ab1649f6df).

  <a id="reading-method-capi_40b5e2ab1649f6df"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_code_free_8`](../../docs/core_catalog/bindings/text.lm2#L6087)

  **Форма вызова [`pcre2_code_free_8`](../../docs/core_catalog/bindings/text.lm2#L6087):**

  ```lm2
  text.regex\pcre2\pcre2_code_free_8(input_arg1)
  ```

  **Реализация C:** [pcre2_compile.c:1201 (pcre2_code_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=ru#line-1201)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:6083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6083) · [pcre2_compile.c:1201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=ru#line-1201)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_3964b79b85194e22).

  <a id="reading-method-capi_3964b79b85194e22"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_serialize_decode_16`](../../docs/core_catalog/bindings/text.lm2#L5824)

  **Форма вызова [`pcre2_serialize_decode_16`](../../docs/core_catalog/bindings/text.lm2#L5824):**

  ```lm2
  text.regex\pcre2\pcre2_serialize_decode_16(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [pcre2_serialize.c:161 (pcre2_serialize_decode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=ru#line-161)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:5813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5813) · [pcre2_serialize.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=ru#line-161)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_291c7f85e888e7d4).

  <a id="reading-method-capi_291c7f85e888e7d4"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_serialize_decode_32`](../../docs/core_catalog/bindings/text.lm2#L5840)

  **Форма вызова [`pcre2_serialize_decode_32`](../../docs/core_catalog/bindings/text.lm2#L5840):**

  ```lm2
  text.regex\pcre2\pcre2_serialize_decode_32(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [pcre2_serialize.c:161 (pcre2_serialize_decode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=ru#line-161)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:5829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5829) · [pcre2_serialize.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=ru#line-161)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_07a8ced2dcb54985).

  <a id="reading-method-capi_07a8ced2dcb54985"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_serialize_decode_8`](../../docs/core_catalog/bindings/text.lm2#L5856)

  **Форма вызова [`pcre2_serialize_decode_8`](../../docs/core_catalog/bindings/text.lm2#L5856):**

  ```lm2
  text.regex\pcre2\pcre2_serialize_decode_8(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [pcre2_serialize.c:161 (pcre2_serialize_decode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=ru#line-161)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:5845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5845) · [pcre2_serialize.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=ru#line-161)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_a294758c446da8b6).

  <a id="reading-method-capi_a294758c446da8b6"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_serialize_encode_16`](../../docs/core_catalog/bindings/text.lm2#L5772)

  **Форма вызова [`pcre2_serialize_encode_16`](../../docs/core_catalog/bindings/text.lm2#L5772):**

  ```lm2
  text.regex\pcre2\pcre2_serialize_encode_16(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  **Реализация C:** [pcre2_serialize.c:70 (pcre2_serialize_encode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=ru#line-70)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:5759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5759) · [pcre2_serialize.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=ru#line-70)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_b523b38bdc60c7ce).

  <a id="reading-method-capi_b523b38bdc60c7ce"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_serialize_encode_32`](../../docs/core_catalog/bindings/text.lm2#L5790)

  **Форма вызова [`pcre2_serialize_encode_32`](../../docs/core_catalog/bindings/text.lm2#L5790):**

  ```lm2
  text.regex\pcre2\pcre2_serialize_encode_32(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  **Реализация C:** [pcre2_serialize.c:70 (pcre2_serialize_encode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=ru#line-70)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:5777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5777) · [pcre2_serialize.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=ru#line-70)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_9db43266f8f56392).

  <a id="reading-method-capi_9db43266f8f56392"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_serialize_encode_8`](../../docs/core_catalog/bindings/text.lm2#L5808)

  **Форма вызова [`pcre2_serialize_encode_8`](../../docs/core_catalog/bindings/text.lm2#L5808):**

  ```lm2
  text.regex\pcre2\pcre2_serialize_encode_8(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
  ```

  **Реализация C:** [pcre2_serialize.c:70 (pcre2_serialize_encode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=ru#line-70)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:5795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5795) · [pcre2_serialize.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=ru#line-70)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_fa7af196a68e328e).

  <a id="reading-method-capi_fa7af196a68e328e"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_serialize_free_16`](../../docs/core_catalog/bindings/text.lm2#L6672)

  **Форма вызова [`pcre2_serialize_free_16`](../../docs/core_catalog/bindings/text.lm2#L6672):**

  ```lm2
  text.regex\pcre2\pcre2_serialize_free_16(input_arg1)
  ```

  **Реализация C:** [pcre2_serialize.c:286 (pcre2_serialize_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=ru#line-286)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:6668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6668) · [pcre2_serialize.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=ru#line-286)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_54f0993615cc77d7).

  <a id="reading-method-capi_54f0993615cc77d7"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_serialize_free_32`](../../docs/core_catalog/bindings/text.lm2#L6677)

  **Форма вызова [`pcre2_serialize_free_32`](../../docs/core_catalog/bindings/text.lm2#L6677):**

  ```lm2
  text.regex\pcre2\pcre2_serialize_free_32(input_arg1)
  ```

  **Реализация C:** [pcre2_serialize.c:286 (pcre2_serialize_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=ru#line-286)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:6668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6668) · [pcre2_serialize.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=ru#line-286)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_cd6722dc66e2c4c6).

  <a id="reading-method-capi_cd6722dc66e2c4c6"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_serialize_free_8`](../../docs/core_catalog/bindings/text.lm2#L6682)

  **Форма вызова [`pcre2_serialize_free_8`](../../docs/core_catalog/bindings/text.lm2#L6682):**

  ```lm2
  text.regex\pcre2\pcre2_serialize_free_8(input_arg1)
  ```

  **Реализация C:** [pcre2_serialize.c:286 (pcre2_serialize_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=ru#line-286)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:6668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6668) · [pcre2_serialize.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=ru#line-286)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_bd08d594f3e2c9dc).

  <a id="reading-method-capi_bd08d594f3e2c9dc"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_serialize_get_number_of_codes_16`](../../docs/core_catalog/bindings/text.lm2#L3938)

  **Форма вызова [`pcre2_serialize_get_number_of_codes_16`](../../docs/core_catalog/bindings/text.lm2#L3938):**

  ```lm2
  text.regex\pcre2\pcre2_serialize_get_number_of_codes_16(input_arg1)
  ```

  **Реализация C:** [pcre2_serialize.c:268 (pcre2_serialize_get_number_of_codes)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=ru#line-268)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:3933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3933) · [pcre2_serialize.c:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=ru#line-268)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_4abaa1f556bf9e84).

  <a id="reading-method-capi_4abaa1f556bf9e84"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_serialize_get_number_of_codes_32`](../../docs/core_catalog/bindings/text.lm2#L3943)

  **Форма вызова [`pcre2_serialize_get_number_of_codes_32`](../../docs/core_catalog/bindings/text.lm2#L3943):**

  ```lm2
  text.regex\pcre2\pcre2_serialize_get_number_of_codes_32(input_arg1)
  ```

  **Реализация C:** [pcre2_serialize.c:268 (pcre2_serialize_get_number_of_codes)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=ru#line-268)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:3933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3933) · [pcre2_serialize.c:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=ru#line-268)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_55124a7b663ef95b).

  <a id="reading-method-capi_55124a7b663ef95b"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_serialize_get_number_of_codes_8`](../../docs/core_catalog/bindings/text.lm2#L3948)

  **Форма вызова [`pcre2_serialize_get_number_of_codes_8`](../../docs/core_catalog/bindings/text.lm2#L3948):**

  ```lm2
  text.regex\pcre2\pcre2_serialize_get_number_of_codes_8(input_arg1)
  ```

  <a id="worked-capi_5be393a8d5a237f2"></a>
  **Пример на LMX · `pcre2_serialize_get_number_of_codes_8`**

  Сравним результат `pcre2_serialize_get_number_of_codes_8` с порогом 16, включая саму границу.

  ```lm2
  measured :int32_t text.regex\pcre2\pcre2_serialize_get_number_of_codes_8(inputUint8TPtr1)
  atLeast16 :int (measured >= 16)
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [pcre2_serialize.c:268 (pcre2_serialize_get_number_of_codes)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=ru#line-268)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:3933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3933) · [pcre2_serialize.c:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=ru#line-268)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_5be393a8d5a237f2).

  <a id="reading-method-capi_5be393a8d5a237f2"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

### Общие контексты и ограничения

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2`, `arg3`, `arg4` | В set_* arg1 — соответствующий compile/match/general context, следующие позиции задают параметр или callback с его данными. General_context_create получает malloc, free и memory_data (arg1–3). |

- [`text.regex\pcre2_convert_context_copy_16`](../../docs/core_catalog/bindings/text.lm2#L6152)

  **Форма вызова [`pcre2_convert_context_copy_16`](../../docs/core_catalog/bindings/text.lm2#L6152):**

  ```lm2
  text.regex\pcre2\pcre2_convert_context_copy_16(input_arg1)
  ```

  **Реализация C:** [pcre2_context.c:267 (pcre2_convert_context_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-267)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:6146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6146) · [pcre2_context.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-267)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_c8f4a4b0ecb9af2e).

  <a id="reading-method-capi_c8f4a4b0ecb9af2e"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_convert_context_copy_32`](../../docs/core_catalog/bindings/text.lm2#L6172)

  **Форма вызова [`pcre2_convert_context_copy_32`](../../docs/core_catalog/bindings/text.lm2#L6172):**

  ```lm2
  text.regex\pcre2\pcre2_convert_context_copy_32(input_arg1)
  ```

  **Реализация C:** [pcre2_context.c:267 (pcre2_convert_context_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-267)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:6166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6166) · [pcre2_context.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-267)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_f301af3c0591d962).

  <a id="reading-method-capi_f301af3c0591d962"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_convert_context_copy_8`](../../docs/core_catalog/bindings/text.lm2#L6192)

  **Форма вызова [`pcre2_convert_context_copy_8`](../../docs/core_catalog/bindings/text.lm2#L6192):**

  ```lm2
  text.regex\pcre2\pcre2_convert_context_copy_8(input_arg1)
  ```

  **Реализация C:** [pcre2_context.c:267 (pcre2_convert_context_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-267)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:6186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6186) · [pcre2_context.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-267)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_c21a470c62548377).

  <a id="reading-method-capi_c21a470c62548377"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_convert_context_create_16`](../../docs/core_catalog/bindings/text.lm2#L6238)

  **Форма вызова [`pcre2_convert_context_create_16`](../../docs/core_catalog/bindings/text.lm2#L6238):**

  ```lm2
  text.regex\pcre2\pcre2_convert_context_create_16(input_arg1)
  ```

  **Реализация C:** [pcre2_context.c:214 (pcre2_convert_context_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-214)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:6233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6233) · [pcre2_context.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-214)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_4ccce1012d31fcfc).

  <a id="reading-method-capi_4ccce1012d31fcfc"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_convert_context_create_32`](../../docs/core_catalog/bindings/text.lm2#L6297)

  **Форма вызова [`pcre2_convert_context_create_32`](../../docs/core_catalog/bindings/text.lm2#L6297):**

  ```lm2
  text.regex\pcre2\pcre2_convert_context_create_32(input_arg1)
  ```

  **Реализация C:** [pcre2_context.c:214 (pcre2_convert_context_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-214)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:6292](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6292) · [pcre2_context.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-214)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_453d425367a13a1a).

  <a id="reading-method-capi_453d425367a13a1a"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_convert_context_create_8`](../../docs/core_catalog/bindings/text.lm2#L6356)

  **Форма вызова [`pcre2_convert_context_create_8`](../../docs/core_catalog/bindings/text.lm2#L6356):**

  ```lm2
  text.regex\pcre2\pcre2_convert_context_create_8(input_arg1)
  ```

  **Реализация C:** [pcre2_context.c:214 (pcre2_convert_context_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-214)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:6351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6351) · [pcre2_context.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-214)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_9a828a3da29ca1d5).

  <a id="reading-method-capi_9a828a3da29ca1d5"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_convert_context_free_16`](../../docs/core_catalog/bindings/text.lm2#L6161)

  **Форма вызова [`pcre2_convert_context_free_16`](../../docs/core_catalog/bindings/text.lm2#L6161):**

  ```lm2
  text.regex\pcre2\pcre2_convert_context_free_16(input_arg1)
  ```

  **Реализация C:** [pcre2_context.c:307 (pcre2_convert_context_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-307)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:6156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6156) · [pcre2_context.c:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-307)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_3c5000505480370b).

  <a id="reading-method-capi_3c5000505480370b"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_convert_context_free_32`](../../docs/core_catalog/bindings/text.lm2#L6181)

  **Форма вызова [`pcre2_convert_context_free_32`](../../docs/core_catalog/bindings/text.lm2#L6181):**

  ```lm2
  text.regex\pcre2\pcre2_convert_context_free_32(input_arg1)
  ```

  **Реализация C:** [pcre2_context.c:307 (pcre2_convert_context_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-307)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:6176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6176) · [pcre2_context.c:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-307)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_c94538699dc702c3).

  <a id="reading-method-capi_c94538699dc702c3"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_convert_context_free_8`](../../docs/core_catalog/bindings/text.lm2#L6201)

  **Форма вызова [`pcre2_convert_context_free_8`](../../docs/core_catalog/bindings/text.lm2#L6201):**

  ```lm2
  text.regex\pcre2\pcre2_convert_context_free_8(input_arg1)
  ```

  **Реализация C:** [pcre2_context.c:307 (pcre2_convert_context_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-307)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:6196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6196) · [pcre2_context.c:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-307)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_112c45e7cb14e47d).

  <a id="reading-method-capi_112c45e7cb14e47d"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_general_context_copy_16`](../../docs/core_catalog/bindings/text.lm2#L6211)

  **Форма вызова [`pcre2_general_context_copy_16`](../../docs/core_catalog/bindings/text.lm2#L6211):**

  ```lm2
  text.regex\pcre2\pcre2_general_context_copy_16(input_arg1)
  ```

  **Реализация C:** [pcre2_context.c:231 (pcre2_general_context_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-231)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:6206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6206) · [pcre2_context.c:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-231)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_a60d7dfb60bb9ee4).

  <a id="reading-method-capi_a60d7dfb60bb9ee4"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_general_context_copy_32`](../../docs/core_catalog/bindings/text.lm2#L6270)

  **Форма вызова [`pcre2_general_context_copy_32`](../../docs/core_catalog/bindings/text.lm2#L6270):**

  ```lm2
  text.regex\pcre2\pcre2_general_context_copy_32(input_arg1)
  ```

  **Реализация C:** [pcre2_context.c:231 (pcre2_general_context_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-231)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:6265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6265) · [pcre2_context.c:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-231)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_cf13c67d8d8923b3).

  <a id="reading-method-capi_cf13c67d8d8923b3"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_general_context_copy_8`](../../docs/core_catalog/bindings/text.lm2#L6329)

  **Форма вызова [`pcre2_general_context_copy_8`](../../docs/core_catalog/bindings/text.lm2#L6329):**

  ```lm2
  text.regex\pcre2\pcre2_general_context_copy_8(input_arg1)
  ```

  **Реализация C:** [pcre2_context.c:231 (pcre2_general_context_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-231)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:6324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6324) · [pcre2_context.c:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-231)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_7341db1fe9601a44).

  <a id="reading-method-capi_7341db1fe9601a44"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_general_context_create_16`](../../docs/core_catalog/bindings/text.lm2#L4148)

  **Форма вызова [`pcre2_general_context_create_16`](../../docs/core_catalog/bindings/text.lm2#L4148):**

  ```lm2
  text.regex\pcre2\pcre2_general_context_create_16(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [pcre2_context.c:111 (pcre2_general_context_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-111)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:4139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4139) · [pcre2_context.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-111)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_48301d6027a1abf6).

  <a id="reading-method-capi_48301d6027a1abf6"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_general_context_create_32`](../../docs/core_catalog/bindings/text.lm2#L4162)

  **Форма вызова [`pcre2_general_context_create_32`](../../docs/core_catalog/bindings/text.lm2#L4162):**

  ```lm2
  text.regex\pcre2\pcre2_general_context_create_32(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [pcre2_context.c:111 (pcre2_general_context_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-111)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:4153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4153) · [pcre2_context.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-111)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_a466018561340e4a).

  <a id="reading-method-capi_a466018561340e4a"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_general_context_create_8`](../../docs/core_catalog/bindings/text.lm2#L4176)

  **Форма вызова [`pcre2_general_context_create_8`](../../docs/core_catalog/bindings/text.lm2#L4176):**

  ```lm2
  text.regex\pcre2\pcre2_general_context_create_8(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [pcre2_context.c:111 (pcre2_general_context_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-111)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:4167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4167) · [pcre2_context.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-111)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_226c8e13d8ae6367).

  <a id="reading-method-capi_226c8e13d8ae6367"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_general_context_free_16`](../../docs/core_catalog/bindings/text.lm2#L6255)

  **Форма вызова [`pcre2_general_context_free_16`](../../docs/core_catalog/bindings/text.lm2#L6255):**

  ```lm2
  text.regex\pcre2\pcre2_general_context_free_16(input_arg1)
  ```

  **Реализация C:** [pcre2_context.c:283 (pcre2_general_context_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-283)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:6251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6251) · [pcre2_context.c:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-283)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_da5ab2033dccfc94).

  <a id="reading-method-capi_da5ab2033dccfc94"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_general_context_free_32`](../../docs/core_catalog/bindings/text.lm2#L6314)

  **Форма вызова [`pcre2_general_context_free_32`](../../docs/core_catalog/bindings/text.lm2#L6314):**

  ```lm2
  text.regex\pcre2\pcre2_general_context_free_32(input_arg1)
  ```

  **Реализация C:** [pcre2_context.c:283 (pcre2_general_context_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-283)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:6310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6310) · [pcre2_context.c:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-283)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_9d0e75e6688a9ecf).

  <a id="reading-method-capi_9d0e75e6688a9ecf"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_general_context_free_8`](../../docs/core_catalog/bindings/text.lm2#L6373)

  **Форма вызова [`pcre2_general_context_free_8`](../../docs/core_catalog/bindings/text.lm2#L6373):**

  ```lm2
  text.regex\pcre2\pcre2_general_context_free_8(input_arg1)
  ```

  **Реализация C:** [pcre2_context.c:283 (pcre2_general_context_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-283)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:6369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6369) · [pcre2_context.c:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-283)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_e0b30ebb3a44a305).

  <a id="reading-method-capi_e0b30ebb3a44a305"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_maketables_16`](../../docs/core_catalog/bindings/text.lm2#L6220)

  **Форма вызова [`pcre2_maketables_16`](../../docs/core_catalog/bindings/text.lm2#L6220):**

  ```lm2
  text.regex\pcre2\pcre2_maketables_16(input_arg1)
  ```

  **Реализация C:** [pcre2_maketables.c:81 (pcre2_maketables)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_maketables.c&lang=ru#line-81)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:6215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6215) · [pcre2_maketables.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_maketables.c&lang=ru#line-81)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_51ddab3aa80e5f63).

  <a id="reading-method-capi_51ddab3aa80e5f63"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_maketables_32`](../../docs/core_catalog/bindings/text.lm2#L6279)

  **Форма вызова [`pcre2_maketables_32`](../../docs/core_catalog/bindings/text.lm2#L6279):**

  ```lm2
  text.regex\pcre2\pcre2_maketables_32(input_arg1)
  ```

  **Реализация C:** [pcre2_maketables.c:81 (pcre2_maketables)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_maketables.c&lang=ru#line-81)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:6274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6274) · [pcre2_maketables.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_maketables.c&lang=ru#line-81)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_a68a1a344d86b028).

  <a id="reading-method-capi_a68a1a344d86b028"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_maketables_8`](../../docs/core_catalog/bindings/text.lm2#L6338)

  **Форма вызова [`pcre2_maketables_8`](../../docs/core_catalog/bindings/text.lm2#L6338):**

  ```lm2
  text.regex\pcre2\pcre2_maketables_8(input_arg1)
  ```

  **Реализация C:** [pcre2_maketables.c:81 (pcre2_maketables)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_maketables.c&lang=ru#line-81)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:6333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6333) · [pcre2_maketables.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_maketables.c&lang=ru#line-81)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_dddf8a3369dd0416).

  <a id="reading-method-capi_dddf8a3369dd0416"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_maketables_free_16`](../../docs/core_catalog/bindings/text.lm2#L5024)

  **Форма вызова [`pcre2_maketables_free_16`](../../docs/core_catalog/bindings/text.lm2#L5024):**

  ```lm2
  text.regex\pcre2\pcre2_maketables_free_16(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_maketables.c:168 (pcre2_maketables_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_maketables.c&lang=ru#line-168)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:5018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5018) · [pcre2_maketables.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_maketables.c&lang=ru#line-168)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_db8f7cc299f686dd).

  <a id="reading-method-capi_db8f7cc299f686dd"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_maketables_free_32`](../../docs/core_catalog/bindings/text.lm2#L5035)

  **Форма вызова [`pcre2_maketables_free_32`](../../docs/core_catalog/bindings/text.lm2#L5035):**

  ```lm2
  text.regex\pcre2\pcre2_maketables_free_32(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_maketables.c:168 (pcre2_maketables_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_maketables.c&lang=ru#line-168)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:5029](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5029) · [pcre2_maketables.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_maketables.c&lang=ru#line-168)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_1e2b5d517fa6141c).

  <a id="reading-method-capi_1e2b5d517fa6141c"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_maketables_free_8`](../../docs/core_catalog/bindings/text.lm2#L5046)

  **Форма вызова [`pcre2_maketables_free_8`](../../docs/core_catalog/bindings/text.lm2#L5046):**

  ```lm2
  text.regex\pcre2\pcre2_maketables_free_8(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_maketables.c:168 (pcre2_maketables_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_maketables.c&lang=ru#line-168)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:5040](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5040) · [pcre2_maketables.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_maketables.c&lang=ru#line-168)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_12460a7ecd699145).

  <a id="reading-method-capi_12460a7ecd699145"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_set_bsr_16`](../../docs/core_catalog/bindings/text.lm2#L4751)

  **Форма вызова [`pcre2_set_bsr_16`](../../docs/core_catalog/bindings/text.lm2#L4751):**

  ```lm2
  text.regex\pcre2\pcre2_set_bsr_16(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_context.c:334 (pcre2_set_bsr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-334)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:4744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4744) · [pcre2_context.c:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-334)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_2c1f087327bb17f4).

  <a id="reading-method-capi_2c1f087327bb17f4"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_set_bsr_32`](../../docs/core_catalog/bindings/text.lm2#L4837)

  **Форма вызова [`pcre2_set_bsr_32`](../../docs/core_catalog/bindings/text.lm2#L4837):**

  ```lm2
  text.regex\pcre2\pcre2_set_bsr_32(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_context.c:334 (pcre2_set_bsr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-334)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:4830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4830) · [pcre2_context.c:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-334)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_1b376dcf3d3c24f7).

  <a id="reading-method-capi_1b376dcf3d3c24f7"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_set_bsr_8`](../../docs/core_catalog/bindings/text.lm2#L4923)

  **Форма вызова [`pcre2_set_bsr_8`](../../docs/core_catalog/bindings/text.lm2#L4923):**

  ```lm2
  text.regex\pcre2\pcre2_set_bsr_8(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_context.c:334 (pcre2_set_bsr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-334)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:4916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4916) · [pcre2_context.c:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-334)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_51177eb04fdc1adc).

  <a id="reading-method-capi_51177eb04fdc1adc"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_set_callout_16`](../../docs/core_catalog/bindings/text.lm2#L5074)

  **Форма вызова [`pcre2_set_callout_16`](../../docs/core_catalog/bindings/text.lm2#L5074):**

  ```lm2
  text.regex\pcre2\pcre2_set_callout_16(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [pcre2_context.c:447 (pcre2_set_callout)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-447)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:5064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5064) · [pcre2_context.c:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-447)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_02ba9a766bdc55ed).

  <a id="reading-method-capi_02ba9a766bdc55ed"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_set_callout_32`](../../docs/core_catalog/bindings/text.lm2#L5190)

  **Форма вызова [`pcre2_set_callout_32`](../../docs/core_catalog/bindings/text.lm2#L5190):**

  ```lm2
  text.regex\pcre2\pcre2_set_callout_32(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [pcre2_context.c:447 (pcre2_set_callout)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-447)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:5180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5180) · [pcre2_context.c:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-447)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_10f623aee4743407).

  <a id="reading-method-capi_10f623aee4743407"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_set_callout_8`](../../docs/core_catalog/bindings/text.lm2#L5306)

  **Форма вызова [`pcre2_set_callout_8`](../../docs/core_catalog/bindings/text.lm2#L5306):**

  ```lm2
  text.regex\pcre2\pcre2_set_callout_8(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [pcre2_context.c:447 (pcre2_set_callout)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-447)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:5296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5296) · [pcre2_context.c:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-447)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_5db9064efa15c4e3).

  <a id="reading-method-capi_5db9064efa15c4e3"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_set_character_tables_16`](../../docs/core_catalog/bindings/text.lm2#L4707)

  **Форма вызова [`pcre2_set_character_tables_16`](../../docs/core_catalog/bindings/text.lm2#L4707):**

  ```lm2
  text.regex\pcre2\pcre2_set_character_tables_16(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_context.c:326 (pcre2_set_character_tables)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-326)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:4700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4700) · [pcre2_context.c:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-326)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_2ce744dd1339bb18).

  <a id="reading-method-capi_2ce744dd1339bb18"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_set_character_tables_32`](../../docs/core_catalog/bindings/text.lm2#L4793)

  **Форма вызова [`pcre2_set_character_tables_32`](../../docs/core_catalog/bindings/text.lm2#L4793):**

  ```lm2
  text.regex\pcre2\pcre2_set_character_tables_32(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_context.c:326 (pcre2_set_character_tables)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-326)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:4786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4786) · [pcre2_context.c:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-326)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_504a111d5c19073b).

  <a id="reading-method-capi_504a111d5c19073b"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_set_character_tables_8`](../../docs/core_catalog/bindings/text.lm2#L4879)

  **Форма вызова [`pcre2_set_character_tables_8`](../../docs/core_catalog/bindings/text.lm2#L4879):**

  ```lm2
  text.regex\pcre2\pcre2_set_character_tables_8(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_context.c:326 (pcre2_set_character_tables)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-326)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:4872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4872) · [pcre2_context.c:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-326)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_b410c9463e5d7bb5).

  <a id="reading-method-capi_b410c9463e5d7bb5"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_set_depth_limit_16`](../../docs/core_catalog/bindings/text.lm2#L5144)

  **Форма вызова [`pcre2_set_depth_limit_16`](../../docs/core_catalog/bindings/text.lm2#L5144):**

  ```lm2
  text.regex\pcre2\pcre2_set_depth_limit_16(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_context.c:491 (pcre2_set_depth_limit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-491)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:5137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5137) · [pcre2_context.c:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-491)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_82f6e1d20a01ac7a).

  <a id="reading-method-capi_82f6e1d20a01ac7a"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_set_depth_limit_32`](../../docs/core_catalog/bindings/text.lm2#L5260)

  **Форма вызова [`pcre2_set_depth_limit_32`](../../docs/core_catalog/bindings/text.lm2#L5260):**

  ```lm2
  text.regex\pcre2\pcre2_set_depth_limit_32(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_context.c:491 (pcre2_set_depth_limit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-491)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:5253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5253) · [pcre2_context.c:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-491)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_c81c8ea31f2d5c30).

  <a id="reading-method-capi_c81c8ea31f2d5c30"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_set_depth_limit_8`](../../docs/core_catalog/bindings/text.lm2#L5376)

  **Форма вызова [`pcre2_set_depth_limit_8`](../../docs/core_catalog/bindings/text.lm2#L5376):**

  ```lm2
  text.regex\pcre2\pcre2_set_depth_limit_8(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_context.c:491 (pcre2_set_depth_limit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-491)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:5369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5369) · [pcre2_context.c:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-491)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_a36432fba8576e64).

  <a id="reading-method-capi_a36432fba8576e64"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_set_glob_escape_16`](../../docs/core_catalog/bindings/text.lm2#L4966)

  **Форма вызова [`pcre2_set_glob_escape_16`](../../docs/core_catalog/bindings/text.lm2#L4966):**

  ```lm2
  text.regex\pcre2\pcre2_set_glob_escape_16(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_context.c:548 (pcre2_set_glob_escape)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-548)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:4958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4958) · [pcre2_context.c:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-548)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_e8bfcb648a150cda).

  <a id="reading-method-capi_e8bfcb648a150cda"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_set_glob_escape_32`](../../docs/core_catalog/bindings/text.lm2#L4986)

  **Форма вызова [`pcre2_set_glob_escape_32`](../../docs/core_catalog/bindings/text.lm2#L4986):**

  ```lm2
  text.regex\pcre2\pcre2_set_glob_escape_32(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_context.c:548 (pcre2_set_glob_escape)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-548)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:4978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4978) · [pcre2_context.c:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-548)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_72d26c6c40b6ee52).

  <a id="reading-method-capi_72d26c6c40b6ee52"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_set_glob_escape_8`](../../docs/core_catalog/bindings/text.lm2#L5006)

  **Форма вызова [`pcre2_set_glob_escape_8`](../../docs/core_catalog/bindings/text.lm2#L5006):**

  ```lm2
  text.regex\pcre2\pcre2_set_glob_escape_8(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_context.c:548 (pcre2_set_glob_escape)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-548)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:4998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4998) · [pcre2_context.c:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-548)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_4e9c579ee234a994).

  <a id="reading-method-capi_4e9c579ee234a994"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_set_glob_separator_16`](../../docs/core_catalog/bindings/text.lm2#L4973)

  **Форма вызова [`pcre2_set_glob_separator_16`](../../docs/core_catalog/bindings/text.lm2#L4973):**

  ```lm2
  text.regex\pcre2\pcre2_set_glob_separator_16(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_context.c:529 (pcre2_set_glob_separator)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-529)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:4958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4958) · [pcre2_context.c:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-529)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_33a6f348bdcac3c0).

  <a id="reading-method-capi_33a6f348bdcac3c0"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_set_glob_separator_32`](../../docs/core_catalog/bindings/text.lm2#L4993)

  **Форма вызова [`pcre2_set_glob_separator_32`](../../docs/core_catalog/bindings/text.lm2#L4993):**

  ```lm2
  text.regex\pcre2\pcre2_set_glob_separator_32(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_context.c:529 (pcre2_set_glob_separator)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-529)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:4978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4978) · [pcre2_context.c:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-529)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_6be380eb3494045b).

  <a id="reading-method-capi_6be380eb3494045b"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_set_glob_separator_8`](../../docs/core_catalog/bindings/text.lm2#L5013)

  **Форма вызова [`pcre2_set_glob_separator_8`](../../docs/core_catalog/bindings/text.lm2#L5013):**

  ```lm2
  text.regex\pcre2\pcre2_set_glob_separator_8(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_context.c:529 (pcre2_set_glob_separator)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-529)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:4998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4998) · [pcre2_context.c:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-529)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_1ffeba5c212f82b8).

  <a id="reading-method-capi_1ffeba5c212f82b8"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_set_heap_limit_16`](../../docs/core_catalog/bindings/text.lm2#L5150)

  **Форма вызова [`pcre2_set_heap_limit_16`](../../docs/core_catalog/bindings/text.lm2#L5150):**

  ```lm2
  text.regex\pcre2\pcre2_set_heap_limit_16(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_context.c:477 (pcre2_set_heap_limit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-477)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:5137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5137) · [pcre2_context.c:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-477)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_45c276d37e79eeb7).

  <a id="reading-method-capi_45c276d37e79eeb7"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_set_heap_limit_32`](../../docs/core_catalog/bindings/text.lm2#L5266)

  **Форма вызова [`pcre2_set_heap_limit_32`](../../docs/core_catalog/bindings/text.lm2#L5266):**

  ```lm2
  text.regex\pcre2\pcre2_set_heap_limit_32(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_context.c:477 (pcre2_set_heap_limit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-477)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:5253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5253) · [pcre2_context.c:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-477)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_1ced021471262bf0).

  <a id="reading-method-capi_1ced021471262bf0"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_set_heap_limit_8`](../../docs/core_catalog/bindings/text.lm2#L5382)

  **Форма вызова [`pcre2_set_heap_limit_8`](../../docs/core_catalog/bindings/text.lm2#L5382):**

  ```lm2
  text.regex\pcre2\pcre2_set_heap_limit_8(input_arg1 input_arg2)
  ```

  <a id="worked-capi_569b3ecf5fe62978"></a>
  **Пример на LMX · `pcre2_set_heap_limit_8`**

  Сверим ответ `pcre2_set_heap_limit_8` с контрольным значением `expected` того же типа.

  ```lm2
  int:
      observed := text.regex\pcre2\pcre2_set_heap_limit_8(inputPcre2MatchContext81 inputUint32T2)
      matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [pcre2_context.c:477 (pcre2_set_heap_limit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-477)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:5369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5369) · [pcre2_context.c:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-477)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_569b3ecf5fe62978).

  <a id="reading-method-capi_569b3ecf5fe62978"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_set_max_varlookbehind_16`](../../docs/core_catalog/bindings/text.lm2#L4763)

  **Форма вызова [`pcre2_set_max_varlookbehind_16`](../../docs/core_catalog/bindings/text.lm2#L4763):**

  ```lm2
  text.regex\pcre2\pcre2_set_max_varlookbehind_16(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_context.c:382 (pcre2_set_max_varlookbehind)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-382)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:4744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4744) · [pcre2_context.c:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-382)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_b8d24bdae54aa26a).

  <a id="reading-method-capi_b8d24bdae54aa26a"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_set_max_varlookbehind_32`](../../docs/core_catalog/bindings/text.lm2#L4849)

  **Форма вызова [`pcre2_set_max_varlookbehind_32`](../../docs/core_catalog/bindings/text.lm2#L4849):**

  ```lm2
  text.regex\pcre2\pcre2_set_max_varlookbehind_32(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_context.c:382 (pcre2_set_max_varlookbehind)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-382)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:4830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4830) · [pcre2_context.c:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-382)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_2d33ce8589818c03).

  <a id="reading-method-capi_2d33ce8589818c03"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_set_max_varlookbehind_8`](../../docs/core_catalog/bindings/text.lm2#L4935)

  **Форма вызова [`pcre2_set_max_varlookbehind_8`](../../docs/core_catalog/bindings/text.lm2#L4935):**

  ```lm2
  text.regex\pcre2\pcre2_set_max_varlookbehind_8(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_context.c:382 (pcre2_set_max_varlookbehind)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-382)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:4916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4916) · [pcre2_context.c:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-382)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_a15eda41dfadbae7).

  <a id="reading-method-capi_a15eda41dfadbae7"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_set_offset_limit_16`](../../docs/core_catalog/bindings/text.lm2#L5132)

  **Форма вызова [`pcre2_set_offset_limit_16`](../../docs/core_catalog/bindings/text.lm2#L5132):**

  ```lm2
  text.regex\pcre2\pcre2_set_offset_limit_16(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_context.c:498 (pcre2_set_offset_limit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-498)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:5125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5125) · [pcre2_context.c:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-498)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_6dfa940c6957720b).

  <a id="reading-method-capi_6dfa940c6957720b"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_set_offset_limit_32`](../../docs/core_catalog/bindings/text.lm2#L5248)

  **Форма вызова [`pcre2_set_offset_limit_32`](../../docs/core_catalog/bindings/text.lm2#L5248):**

  ```lm2
  text.regex\pcre2\pcre2_set_offset_limit_32(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_context.c:498 (pcre2_set_offset_limit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-498)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:5241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5241) · [pcre2_context.c:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-498)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_6072c4c59da81e91).

  <a id="reading-method-capi_6072c4c59da81e91"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_set_offset_limit_8`](../../docs/core_catalog/bindings/text.lm2#L5364)

  **Форма вызова [`pcre2_set_offset_limit_8`](../../docs/core_catalog/bindings/text.lm2#L5364):**

  ```lm2
  text.regex\pcre2\pcre2_set_offset_limit_8(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_context.c:498 (pcre2_set_offset_limit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-498)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:5357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5357) · [pcre2_context.c:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-498)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_5125e77efdfaabbe).

  <a id="reading-method-capi_5125e77efdfaabbe"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_set_optimize_16`](../../docs/core_catalog/bindings/text.lm2#L4775)

  **Форма вызова [`pcre2_set_optimize_16`](../../docs/core_catalog/bindings/text.lm2#L4775):**

  ```lm2
  text.regex\pcre2\pcre2_set_optimize_16(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_context.c:412 (pcre2_set_optimize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-412)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:4744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4744) · [pcre2_context.c:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-412)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_5c1425a8eee330c2).

  <a id="reading-method-capi_5c1425a8eee330c2"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_set_optimize_32`](../../docs/core_catalog/bindings/text.lm2#L4861)

  **Форма вызова [`pcre2_set_optimize_32`](../../docs/core_catalog/bindings/text.lm2#L4861):**

  ```lm2
  text.regex\pcre2\pcre2_set_optimize_32(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_context.c:412 (pcre2_set_optimize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-412)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:4830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4830) · [pcre2_context.c:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-412)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_ee2e2b1a5350d0a9).

  <a id="reading-method-capi_ee2e2b1a5350d0a9"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_set_optimize_8`](../../docs/core_catalog/bindings/text.lm2#L4947)

  **Форма вызова [`pcre2_set_optimize_8`](../../docs/core_catalog/bindings/text.lm2#L4947):**

  ```lm2
  text.regex\pcre2\pcre2_set_optimize_8(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_context.c:412 (pcre2_set_optimize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-412)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:4916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4916) · [pcre2_context.c:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-412)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_b9774b62f24ac7ec).

  <a id="reading-method-capi_b9774b62f24ac7ec"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_set_parens_nest_limit_16`](../../docs/core_catalog/bindings/text.lm2#L4781)

  **Форма вызова [`pcre2_set_parens_nest_limit_16`](../../docs/core_catalog/bindings/text.lm2#L4781):**

  ```lm2
  text.regex\pcre2\pcre2_set_parens_nest_limit_16(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_context.c:389 (pcre2_set_parens_nest_limit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-389)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:4744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4744) · [pcre2_context.c:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-389)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_a3170051d96fe7dd).

  <a id="reading-method-capi_a3170051d96fe7dd"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_set_parens_nest_limit_32`](../../docs/core_catalog/bindings/text.lm2#L4867)

  **Форма вызова [`pcre2_set_parens_nest_limit_32`](../../docs/core_catalog/bindings/text.lm2#L4867):**

  ```lm2
  text.regex\pcre2\pcre2_set_parens_nest_limit_32(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_context.c:389 (pcre2_set_parens_nest_limit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-389)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:4830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4830) · [pcre2_context.c:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-389)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_4e5f79af61dc4905).

  <a id="reading-method-capi_4e5f79af61dc4905"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_set_parens_nest_limit_8`](../../docs/core_catalog/bindings/text.lm2#L4953)

  **Форма вызова [`pcre2_set_parens_nest_limit_8`](../../docs/core_catalog/bindings/text.lm2#L4953):**

  ```lm2
  text.regex\pcre2\pcre2_set_parens_nest_limit_8(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_context.c:389 (pcre2_set_parens_nest_limit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-389)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:4916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4916) · [pcre2_context.c:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-389)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_5cebbb5a17e0bdd2).

  <a id="reading-method-capi_5cebbb5a17e0bdd2"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_set_recursion_limit_16`](../../docs/core_catalog/bindings/text.lm2#L5162)

  **Форма вызова [`pcre2_set_recursion_limit_16`](../../docs/core_catalog/bindings/text.lm2#L5162):**

  ```lm2
  text.regex\pcre2\pcre2_set_recursion_limit_16(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_context.c:508 (pcre2_set_recursion_limit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-508)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:5137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5137) · [pcre2_context.c:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-508)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_abe4afda64af5b17).

  <a id="reading-method-capi_abe4afda64af5b17"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_set_recursion_limit_32`](../../docs/core_catalog/bindings/text.lm2#L5278)

  **Форма вызова [`pcre2_set_recursion_limit_32`](../../docs/core_catalog/bindings/text.lm2#L5278):**

  ```lm2
  text.regex\pcre2\pcre2_set_recursion_limit_32(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_context.c:508 (pcre2_set_recursion_limit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-508)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:5253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5253) · [pcre2_context.c:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-508)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_1356946083cc0d04).

  <a id="reading-method-capi_1356946083cc0d04"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_set_recursion_limit_8`](../../docs/core_catalog/bindings/text.lm2#L5394)

  **Форма вызова [`pcre2_set_recursion_limit_8`](../../docs/core_catalog/bindings/text.lm2#L5394):**

  ```lm2
  text.regex\pcre2\pcre2_set_recursion_limit_8(input_arg1 input_arg2)
  ```

  **Реализация C:** [pcre2_context.c:508 (pcre2_set_recursion_limit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-508)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:5369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5369) · [pcre2_context.c:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-508)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_da82d771a2606a25).

  <a id="reading-method-capi_da82d771a2606a25"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_set_recursion_memory_management_16`](../../docs/core_catalog/bindings/text.lm2#L5090)

  **Форма вызова [`pcre2_set_recursion_memory_management_16`](../../docs/core_catalog/bindings/text.lm2#L5090):**

  ```lm2
  text.regex\pcre2\pcre2_set_recursion_memory_management_16(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [pcre2_context.c:514 (pcre2_set_recursion_memory_management)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-514)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:5079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5079) · [pcre2_context.c:514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-514)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_168593367d986178).

  <a id="reading-method-capi_168593367d986178"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_set_recursion_memory_management_32`](../../docs/core_catalog/bindings/text.lm2#L5206)

  **Форма вызова [`pcre2_set_recursion_memory_management_32`](../../docs/core_catalog/bindings/text.lm2#L5206):**

  ```lm2
  text.regex\pcre2\pcre2_set_recursion_memory_management_32(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [pcre2_context.c:514 (pcre2_set_recursion_memory_management)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-514)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:5195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5195) · [pcre2_context.c:514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-514)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_a0809e546af8625a).

  <a id="reading-method-capi_a0809e546af8625a"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_set_recursion_memory_management_8`](../../docs/core_catalog/bindings/text.lm2#L5322)

  **Форма вызова [`pcre2_set_recursion_memory_management_8`](../../docs/core_catalog/bindings/text.lm2#L5322):**

  ```lm2
  text.regex\pcre2\pcre2_set_recursion_memory_management_8(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [pcre2_context.c:514 (pcre2_set_recursion_memory_management)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-514)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:5311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5311) · [pcre2_context.c:514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-514)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_554cb32a7f1ecb2d).

  <a id="reading-method-capi_554cb32a7f1ecb2d"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

### JIT и стеки

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2`, `arg3` | Jit_stack_create получает начальную/максимальную ёмкость и general context (arg1–3); jit_stack_assign — match context, callback выбора стека и его данные. Jit_stack_free принимает стек в arg1. |

- [`text.regex\pcre2_jit_free_unused_memory_16`](../../docs/core_catalog/bindings/text.lm2#L6260)

  **Форма вызова [`pcre2_jit_free_unused_memory_16`](../../docs/core_catalog/bindings/text.lm2#L6260):**

  ```lm2
  text.regex\pcre2\pcre2_jit_free_unused_memory_16(input_arg1)
  ```

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:6251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6251) · [pcre2_jit_misc_inc.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_misc_inc.h&lang=ru#line-107) · [LMX adapter: text.lm2:6251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6251)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_bcd903f217d76365).

  <a id="reading-method-capi_bcd903f217d76365"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_jit_free_unused_memory_32`](../../docs/core_catalog/bindings/text.lm2#L6319)

  **Форма вызова [`pcre2_jit_free_unused_memory_32`](../../docs/core_catalog/bindings/text.lm2#L6319):**

  ```lm2
  text.regex\pcre2\pcre2_jit_free_unused_memory_32(input_arg1)
  ```

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:6310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6310) · [pcre2_jit_misc_inc.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_misc_inc.h&lang=ru#line-107) · [LMX adapter: text.lm2:6310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6310)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_6cbef90ba7e51dae).

  <a id="reading-method-capi_6cbef90ba7e51dae"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_jit_free_unused_memory_8`](../../docs/core_catalog/bindings/text.lm2#L6378)

  **Форма вызова [`pcre2_jit_free_unused_memory_8`](../../docs/core_catalog/bindings/text.lm2#L6378):**

  ```lm2
  text.regex\pcre2\pcre2_jit_free_unused_memory_8(input_arg1)
  ```

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:6369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6369) · [pcre2_jit_misc_inc.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_misc_inc.h&lang=ru#line-107) · [LMX adapter: text.lm2:6369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6369)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_791a72767aac6626).

  <a id="reading-method-capi_791a72767aac6626"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_jit_stack_assign_16`](../../docs/core_catalog/bindings/text.lm2#L5059)

  **Форма вызова [`pcre2_jit_stack_assign_16`](../../docs/core_catalog/bindings/text.lm2#L5059):**

  ```lm2
  text.regex\pcre2\pcre2_jit_stack_assign_16(input_arg1 input_arg2 input_arg3)
  ```

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:5051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5051) · [pcre2_jit_misc_inc.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_misc_inc.h&lang=ru#line-166) · [LMX adapter: text.lm2:5051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5051)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_88e5b928605ab3c2).

  <a id="reading-method-capi_88e5b928605ab3c2"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_jit_stack_assign_32`](../../docs/core_catalog/bindings/text.lm2#L5175)

  **Форма вызова [`pcre2_jit_stack_assign_32`](../../docs/core_catalog/bindings/text.lm2#L5175):**

  ```lm2
  text.regex\pcre2\pcre2_jit_stack_assign_32(input_arg1 input_arg2 input_arg3)
  ```

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:5167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5167) · [pcre2_jit_misc_inc.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_misc_inc.h&lang=ru#line-166) · [LMX adapter: text.lm2:5167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5167)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_e4a157ebf31d94d8).

  <a id="reading-method-capi_e4a157ebf31d94d8"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_jit_stack_assign_8`](../../docs/core_catalog/bindings/text.lm2#L5291)

  **Форма вызова [`pcre2_jit_stack_assign_8`](../../docs/core_catalog/bindings/text.lm2#L5291):**

  ```lm2
  text.regex\pcre2\pcre2_jit_stack_assign_8(input_arg1 input_arg2 input_arg3)
  ```

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:5283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5283) · [pcre2_jit_misc_inc.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_misc_inc.h&lang=ru#line-166) · [LMX adapter: text.lm2:5283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5283)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_042ea732ffa45a44).

  <a id="reading-method-capi_042ea732ffa45a44"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_jit_stack_create_16`](../../docs/core_catalog/bindings/text.lm2#L5887)

  **Форма вызова [`pcre2_jit_stack_create_16`](../../docs/core_catalog/bindings/text.lm2#L5887):**

  ```lm2
  text.regex\pcre2\pcre2_jit_stack_create_16(input_arg1 input_arg2 input_arg3)
  ```

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:5879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5879) · [pcre2_jit_misc_inc.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_misc_inc.h&lang=ru#line-126) · [LMX adapter: text.lm2:5879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5879)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_3eed2abb33e53315).

  <a id="reading-method-capi_3eed2abb33e53315"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_jit_stack_create_32`](../../docs/core_catalog/bindings/text.lm2#L5900)

  **Форма вызова [`pcre2_jit_stack_create_32`](../../docs/core_catalog/bindings/text.lm2#L5900):**

  ```lm2
  text.regex\pcre2\pcre2_jit_stack_create_32(input_arg1 input_arg2 input_arg3)
  ```

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:5892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5892) · [pcre2_jit_misc_inc.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_misc_inc.h&lang=ru#line-126) · [LMX adapter: text.lm2:5892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5892)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_64745ce6073b2f0e).

  <a id="reading-method-capi_64745ce6073b2f0e"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_jit_stack_create_8`](../../docs/core_catalog/bindings/text.lm2#L5913)

  **Форма вызова [`pcre2_jit_stack_create_8`](../../docs/core_catalog/bindings/text.lm2#L5913):**

  ```lm2
  text.regex\pcre2\pcre2_jit_stack_create_8(input_arg1 input_arg2 input_arg3)
  ```

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:5905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5905) · [pcre2_jit_misc_inc.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_misc_inc.h&lang=ru#line-126) · [LMX adapter: text.lm2:5905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5905)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_29b095b03953d6d6).

  <a id="reading-method-capi_29b095b03953d6d6"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_jit_stack_free_16`](../../docs/core_catalog/bindings/text.lm2#L6387)

  **Форма вызова [`pcre2_jit_stack_free_16`](../../docs/core_catalog/bindings/text.lm2#L6387):**

  ```lm2
  text.regex\pcre2\pcre2_jit_stack_free_16(input_arg1)
  ```

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:6383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6383) · [pcre2_jit_misc_inc.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_misc_inc.h&lang=ru#line-188) · [LMX adapter: text.lm2:6383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6383)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_e96f89a816fa88ec).

  <a id="reading-method-capi_e96f89a816fa88ec"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_jit_stack_free_32`](../../docs/core_catalog/bindings/text.lm2#L6396)

  **Форма вызова [`pcre2_jit_stack_free_32`](../../docs/core_catalog/bindings/text.lm2#L6396):**

  ```lm2
  text.regex\pcre2\pcre2_jit_stack_free_32(input_arg1)
  ```

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:6392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6392) · [pcre2_jit_misc_inc.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_misc_inc.h&lang=ru#line-188) · [LMX adapter: text.lm2:6392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6392)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_add64d96e0c115d4).

  <a id="reading-method-capi_add64d96e0c115d4"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_jit_stack_free_8`](../../docs/core_catalog/bindings/text.lm2#L6405)

  **Форма вызова [`pcre2_jit_stack_free_8`](../../docs/core_catalog/bindings/text.lm2#L6405):**

  ```lm2
  text.regex\pcre2\pcre2_jit_stack_free_8(input_arg1)
  ```

  <a id="worked-capi_870bfbc9073975bf"></a>
  **Пример на LMX · `pcre2_jit_stack_free_8`**

  Завершим работу с ресурсом один раз, даже если до этого места можно дойти повторно.

  ```lm2
  if: releasePending
      text.regex\pcre2\pcre2_jit_stack_free_8(inputPcre2JitStack81)
      releasePending := 0
  ```

  Владелец устанавливает `releasePending` после получения ресурса. Повторный проход с нулевым флагом пропустит вызов `pcre2_jit_stack_free_8`.

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:6401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6401) · [pcre2_jit_misc_inc.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_misc_inc.h&lang=ru#line-188) · [LMX adapter: text.lm2:6401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6401)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_870bfbc9073975bf).

  <a id="reading-method-capi_870bfbc9073975bf"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

### Обработчики, подстроки и диагностика

| Аргументы | Назначение и использование |
| --- | --- |
| `arg1`, `arg2`, `arg3`, `arg4` | Substring_bynumber получает match data и номер группы, затем буфер/длину результата. Callout_enumerate получает code, callback и данные; get_error_message — код ошибки, буфер и ёмкость. |

- [`text.regex\pcre2_callout_enumerate_16`](../../docs/core_catalog/bindings/text.lm2#L4305)

  **Форма вызова [`pcre2_callout_enumerate_16`](../../docs/core_catalog/bindings/text.lm2#L4305):**

  ```lm2
  text.regex\pcre2\pcre2_callout_enumerate_16(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [pcre2_pattern_info.c:266 (pcre2_callout_enumerate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_pattern_info.c&lang=ru#line-266)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:4295](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4295) · [pcre2_pattern_info.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_pattern_info.c&lang=ru#line-266)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_23c1eb7aa47a22f9).

  <a id="reading-method-capi_23c1eb7aa47a22f9"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_callout_enumerate_32`](../../docs/core_catalog/bindings/text.lm2#L4460)

  **Форма вызова [`pcre2_callout_enumerate_32`](../../docs/core_catalog/bindings/text.lm2#L4460):**

  ```lm2
  text.regex\pcre2\pcre2_callout_enumerate_32(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [pcre2_pattern_info.c:266 (pcre2_callout_enumerate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_pattern_info.c&lang=ru#line-266)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:4450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4450) · [pcre2_pattern_info.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_pattern_info.c&lang=ru#line-266)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_47ed3fdbd3bbfa02).

  <a id="reading-method-capi_47ed3fdbd3bbfa02"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_callout_enumerate_8`](../../docs/core_catalog/bindings/text.lm2#L4615)

  **Форма вызова [`pcre2_callout_enumerate_8`](../../docs/core_catalog/bindings/text.lm2#L4615):**

  ```lm2
  text.regex\pcre2\pcre2_callout_enumerate_8(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [pcre2_pattern_info.c:266 (pcre2_callout_enumerate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_pattern_info.c&lang=ru#line-266)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:4605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4605) · [pcre2_pattern_info.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_pattern_info.c&lang=ru#line-266)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_6a832d44ea04d905).

  <a id="reading-method-capi_6a832d44ea04d905"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_get_error_message_16`](../../docs/core_catalog/bindings/text.lm2#L4088)

  **Форма вызова [`pcre2_get_error_message_16`](../../docs/core_catalog/bindings/text.lm2#L4088):**

  ```lm2
  text.regex\pcre2\pcre2_get_error_message_16(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [pcre2_error.c:333 (pcre2_get_error_message)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_error.c&lang=ru#line-333)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:4079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4079) · [pcre2_error.c:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_error.c&lang=ru#line-333)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_dba1330896f79227).

  <a id="reading-method-capi_dba1330896f79227"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_get_error_message_32`](../../docs/core_catalog/bindings/text.lm2#L4102)

  **Форма вызова [`pcre2_get_error_message_32`](../../docs/core_catalog/bindings/text.lm2#L4102):**

  ```lm2
  text.regex\pcre2\pcre2_get_error_message_32(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [pcre2_error.c:333 (pcre2_get_error_message)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_error.c&lang=ru#line-333)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:4093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4093) · [pcre2_error.c:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_error.c&lang=ru#line-333)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_acae1add0e6be54e).

  <a id="reading-method-capi_acae1add0e6be54e"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_get_error_message_8`](../../docs/core_catalog/bindings/text.lm2#L4116)

  **Форма вызова [`pcre2_get_error_message_8`](../../docs/core_catalog/bindings/text.lm2#L4116):**

  ```lm2
  text.regex\pcre2\pcre2_get_error_message_8(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [pcre2_error.c:333 (pcre2_get_error_message)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_error.c&lang=ru#line-333)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:4107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4107) · [pcre2_error.c:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_error.c&lang=ru#line-333)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_7dcd9c4c451e897f).

  <a id="reading-method-capi_7dcd9c4c451e897f"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_get_mark_16`](../../docs/core_catalog/bindings/text.lm2#L6469)

  **Форма вызова [`pcre2_get_mark_16`](../../docs/core_catalog/bindings/text.lm2#L6469):**

  ```lm2
  text.regex\pcre2\pcre2_get_mark_16(input_arg1)
  ```

  **Реализация C:** [pcre2_match_data.c:118 (pcre2_get_mark)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-118)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:6464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6464) · [pcre2_match_data.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-118)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_d72c2899c9cd7dd4).

  <a id="reading-method-capi_d72c2899c9cd7dd4"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_get_mark_32`](../../docs/core_catalog/bindings/text.lm2#L6524)

  **Форма вызова [`pcre2_get_mark_32`](../../docs/core_catalog/bindings/text.lm2#L6524):**

  ```lm2
  text.regex\pcre2\pcre2_get_mark_32(input_arg1)
  ```

  **Реализация C:** [pcre2_match_data.c:118 (pcre2_get_mark)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-118)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:6519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6519) · [pcre2_match_data.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-118)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_ca853e51a115403c).

  <a id="reading-method-capi_ca853e51a115403c"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_get_mark_8`](../../docs/core_catalog/bindings/text.lm2#L6579)

  **Форма вызова [`pcre2_get_mark_8`](../../docs/core_catalog/bindings/text.lm2#L6579):**

  ```lm2
  text.regex\pcre2\pcre2_get_mark_8(input_arg1)
  ```

  **Реализация C:** [pcre2_match_data.c:118 (pcre2_get_mark)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-118)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:6574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6574) · [pcre2_match_data.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-118)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_ba8fef296d69bc66).

  <a id="reading-method-capi_ba8fef296d69bc66"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_get_ovector_count_16`](../../docs/core_catalog/bindings/text.lm2#L6506)

  **Форма вызова [`pcre2_get_ovector_count_16`](../../docs/core_catalog/bindings/text.lm2#L6506):**

  ```lm2
  text.regex\pcre2\pcre2_get_ovector_count_16(input_arg1)
  ```

  <a id="worked-capi_1f2a32b07aed4bd4"></a>
  **Пример на LMX · `pcre2_get_ovector_count_16`**

  Сравним результат `pcre2_get_ovector_count_16` с порогом 16, включая саму границу.

  ```lm2
  measured :uint32_t text.regex\pcre2\pcre2_get_ovector_count_16(inputPcre2MatchData161)
  atLeast16 :int (measured >= 16)
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [pcre2_match_data.c:142 (pcre2_get_ovector_count)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-142)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:6501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6501) · [pcre2_match_data.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-142)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_1f2a32b07aed4bd4).

  <a id="reading-method-capi_1f2a32b07aed4bd4"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_get_ovector_count_32`](../../docs/core_catalog/bindings/text.lm2#L6561)

  **Форма вызова [`pcre2_get_ovector_count_32`](../../docs/core_catalog/bindings/text.lm2#L6561):**

  ```lm2
  text.regex\pcre2\pcre2_get_ovector_count_32(input_arg1)
  ```

  **Реализация C:** [pcre2_match_data.c:142 (pcre2_get_ovector_count)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-142)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:6556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6556) · [pcre2_match_data.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-142)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_8c9b533b9c663673).

  <a id="reading-method-capi_8c9b533b9c663673"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_get_ovector_count_8`](../../docs/core_catalog/bindings/text.lm2#L6616)

  **Форма вызова [`pcre2_get_ovector_count_8`](../../docs/core_catalog/bindings/text.lm2#L6616):**

  ```lm2
  text.regex\pcre2\pcre2_get_ovector_count_8(input_arg1)
  ```

  **Реализация C:** [pcre2_match_data.c:142 (pcre2_get_ovector_count)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-142)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:6611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6611) · [pcre2_match_data.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-142)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_0000e6895c02782f).

  <a id="reading-method-capi_0000e6895c02782f"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_get_ovector_pointer_16`](../../docs/core_catalog/bindings/text.lm2#L6478)

  **Форма вызова [`pcre2_get_ovector_pointer_16`](../../docs/core_catalog/bindings/text.lm2#L6478):**

  ```lm2
  text.regex\pcre2\pcre2_get_ovector_pointer_16(input_arg1)
  ```

  **Реализация C:** [pcre2_match_data.c:130 (pcre2_get_ovector_pointer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-130)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:6473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6473) · [pcre2_match_data.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-130)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_629fdc1aff74df2e).

  <a id="reading-method-capi_629fdc1aff74df2e"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_get_ovector_pointer_32`](../../docs/core_catalog/bindings/text.lm2#L6533)

  **Форма вызова [`pcre2_get_ovector_pointer_32`](../../docs/core_catalog/bindings/text.lm2#L6533):**

  ```lm2
  text.regex\pcre2\pcre2_get_ovector_pointer_32(input_arg1)
  ```

  **Реализация C:** [pcre2_match_data.c:130 (pcre2_get_ovector_pointer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-130)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:6528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6528) · [pcre2_match_data.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-130)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_cfebdaf566211030).

  <a id="reading-method-capi_cfebdaf566211030"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_get_ovector_pointer_8`](../../docs/core_catalog/bindings/text.lm2#L6588)

  **Форма вызова [`pcre2_get_ovector_pointer_8`](../../docs/core_catalog/bindings/text.lm2#L6588):**

  ```lm2
  text.regex\pcre2\pcre2_get_ovector_pointer_8(input_arg1)
  ```

  **Реализация C:** [pcre2_match_data.c:130 (pcre2_get_ovector_pointer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-130)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:6583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6583) · [pcre2_match_data.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-130)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_b0c456b8b2afbc34).

  <a id="reading-method-capi_b0c456b8b2afbc34"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_get_startchar_16`](../../docs/core_catalog/bindings/text.lm2#L6497)

  **Форма вызова [`pcre2_get_startchar_16`](../../docs/core_catalog/bindings/text.lm2#L6497):**

  ```lm2
  text.regex\pcre2\pcre2_get_startchar_16(input_arg1)
  ```

  **Реализация C:** [pcre2_match_data.c:154 (pcre2_get_startchar)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-154)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:6482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6482) · [pcre2_match_data.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-154)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_44e00cc0c5ed136d).

  <a id="reading-method-capi_44e00cc0c5ed136d"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_get_startchar_32`](../../docs/core_catalog/bindings/text.lm2#L6552)

  **Форма вызова [`pcre2_get_startchar_32`](../../docs/core_catalog/bindings/text.lm2#L6552):**

  ```lm2
  text.regex\pcre2\pcre2_get_startchar_32(input_arg1)
  ```

  **Реализация C:** [pcre2_match_data.c:154 (pcre2_get_startchar)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-154)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:6537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6537) · [pcre2_match_data.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-154)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_e1b8832355f65b0d).

  <a id="reading-method-capi_e1b8832355f65b0d"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_get_startchar_8`](../../docs/core_catalog/bindings/text.lm2#L6607)

  **Форма вызова [`pcre2_get_startchar_8`](../../docs/core_catalog/bindings/text.lm2#L6607):**

  ```lm2
  text.regex\pcre2\pcre2_get_startchar_8(input_arg1)
  ```

  **Реализация C:** [pcre2_match_data.c:154 (pcre2_get_startchar)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-154)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:6592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6592) · [pcre2_match_data.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-154)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_f8d1ff0e5b4d0807).

  <a id="reading-method-capi_f8d1ff0e5b4d0807"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_regcomp`](../../docs/core_catalog/bindings/text.lm2#L5874)

  function. Фактический код находится в function с именами pcre2_xxx для уникальности. Имена POSIX предоставляются в виде макросов для совместимости API с function регулярных выражений POSIX. Это сделано для того, чтобы гарантировать, что они всегда связаны с библиотекой PCRE2, а не случайно откуда-то еще (regex_t в других местах отличается по размеру).

  **Результат:** 0 в случае успеха различные ненулевые коды в случае неудачи

  **Форма вызова [`pcre2_regcomp`](../../docs/core_catalog/bindings/text.lm2#L5874):**

  ```lm2
  text.regex\pcre2\pcre2_regcomp(input_arg1 input_arg2 input_arg3)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  argument:
  preg указывает на structure для записи шаблона скомпилированного выражения шаблон для компиляции flag компиляции cflags

  </details>

  **Реализация C:** [pcre2posix.c:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.c&lang=ru#line-278)

  Источник: [pcre2posix.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.c&lang=ru#line-267) · [pcre2posix.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.h&lang=ru#line-153) · [LMX adapter: text.lm2:5861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5861)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_de314a25f8f512ed).

  <a id="reading-method-capi_de314a25f8f512ed"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_regerror`](../../docs/core_catalog/bindings/text.lm2#L4134)

  ********************************************** Перевести error code в string * ***********************************************

  **Форма вызова [`pcre2_regerror`](../../docs/core_catalog/bindings/text.lm2#L4134):**

  ```lm2
  text.regex\pcre2\pcre2_regerror(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [pcre2posix.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.c&lang=ru#line-199)

  Источник: [pcre2posix.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.c&lang=ru#line-194) · [pcre2posix.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.h&lang=ru#line-162) · [LMX adapter: text.lm2:4121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4121)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_a9a9caa5d244430e).

  <a id="reading-method-capi_a9a9caa5d244430e"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_regfree`](../../docs/core_catalog/bindings/text.lm2#L6663)

  ********************************************** Свободное хранилище, хранимое с помощью регулярного выражения * ***********************************************

  **Форма вызова [`pcre2_regfree`](../../docs/core_catalog/bindings/text.lm2#L6663):**

  ```lm2
  text.regex\pcre2\pcre2_regfree(input_arg1)
  ```

  **Реализация C:** [pcre2posix.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.c&lang=ru#line-255)

  Источник: [pcre2posix.c:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.c&lang=ru#line-250) · [pcre2posix.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.h&lang=ru#line-163) · [LMX adapter: text.lm2:6656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6656)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_3243759cbdf7a8ec).

  <a id="reading-method-capi_3243759cbdf7a8ec"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_substring_copy_bynumber_16`](../../docs/core_catalog/bindings/text.lm2#L5484)

  **Форма вызова [`pcre2_substring_copy_bynumber_16`](../../docs/core_catalog/bindings/text.lm2#L5484):**

  ```lm2
  text.regex\pcre2\pcre2_substring_copy_bynumber_16(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [pcre2_substring.c:117 (pcre2_substring_copy_bynumber)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-117)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:5473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5473) · [pcre2_substring.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-117)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_e1566c08f86181d6).

  <a id="reading-method-capi_e1566c08f86181d6"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_substring_copy_bynumber_32`](../../docs/core_catalog/bindings/text.lm2#L5604)

  **Форма вызова [`pcre2_substring_copy_bynumber_32`](../../docs/core_catalog/bindings/text.lm2#L5604):**

  ```lm2
  text.regex\pcre2\pcre2_substring_copy_bynumber_32(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [pcre2_substring.c:117 (pcre2_substring_copy_bynumber)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-117)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:5593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5593) · [pcre2_substring.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-117)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_3608bcaf42ce5134).

  <a id="reading-method-capi_3608bcaf42ce5134"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_substring_copy_bynumber_8`](../../docs/core_catalog/bindings/text.lm2#L5724)

  **Форма вызова [`pcre2_substring_copy_bynumber_8`](../../docs/core_catalog/bindings/text.lm2#L5724):**

  ```lm2
  text.regex\pcre2\pcre2_substring_copy_bynumber_8(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [pcre2_substring.c:117 (pcre2_substring_copy_bynumber)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-117)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:5713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5713) · [pcre2_substring.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-117)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_a3f471d54fc24def).

  <a id="reading-method-capi_a3f471d54fc24def"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_substring_free_16`](../../docs/core_catalog/bindings/text.lm2#L5987)

  **Форма вызова [`pcre2_substring_free_16`](../../docs/core_catalog/bindings/text.lm2#L5987):**

  ```lm2
  text.regex\pcre2\pcre2_substring_free_16(input_arg1)
  ```

  **Реализация C:** [pcre2_substring.c:238 (pcre2_substring_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-238)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:5978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5978) · [pcre2_substring.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-238)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_5bc49f0e72b37529).

  <a id="reading-method-capi_5bc49f0e72b37529"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_substring_free_32`](../../docs/core_catalog/bindings/text.lm2#L6001)

  **Форма вызова [`pcre2_substring_free_32`](../../docs/core_catalog/bindings/text.lm2#L6001):**

  ```lm2
  text.regex\pcre2\pcre2_substring_free_32(input_arg1)
  ```

  **Реализация C:** [pcre2_substring.c:238 (pcre2_substring_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-238)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:5992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5992) · [pcre2_substring.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-238)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_31c4dc301f4cbaaa).

  <a id="reading-method-capi_31c4dc301f4cbaaa"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_substring_free_8`](../../docs/core_catalog/bindings/text.lm2#L6015)

  **Форма вызова [`pcre2_substring_free_8`](../../docs/core_catalog/bindings/text.lm2#L6015):**

  ```lm2
  text.regex\pcre2\pcre2_substring_free_8(input_arg1)
  ```

  **Реализация C:** [pcre2_substring.c:238 (pcre2_substring_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-238)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:6006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6006) · [pcre2_substring.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-238)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_cb5479e8508abe69).

  <a id="reading-method-capi_cb5479e8508abe69"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_substring_get_bynumber_16`](../../docs/core_catalog/bindings/text.lm2#L5500)

  **Форма вызова [`pcre2_substring_get_bynumber_16`](../../docs/core_catalog/bindings/text.lm2#L5500):**

  ```lm2
  text.regex\pcre2\pcre2_substring_get_bynumber_16(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [pcre2_substring.c:205 (pcre2_substring_get_bynumber)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-205)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:5489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5489) · [pcre2_substring.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-205)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_841a4c19245ba892).

  <a id="reading-method-capi_841a4c19245ba892"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_substring_get_bynumber_32`](../../docs/core_catalog/bindings/text.lm2#L5620)

  **Форма вызова [`pcre2_substring_get_bynumber_32`](../../docs/core_catalog/bindings/text.lm2#L5620):**

  ```lm2
  text.regex\pcre2\pcre2_substring_get_bynumber_32(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [pcre2_substring.c:205 (pcre2_substring_get_bynumber)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-205)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:5609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5609) · [pcre2_substring.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-205)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_5ec9b376899c8225).

  <a id="reading-method-capi_5ec9b376899c8225"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_substring_get_bynumber_8`](../../docs/core_catalog/bindings/text.lm2#L5740)

  **Форма вызова [`pcre2_substring_get_bynumber_8`](../../docs/core_catalog/bindings/text.lm2#L5740):**

  ```lm2
  text.regex\pcre2\pcre2_substring_get_bynumber_8(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **Реализация C:** [pcre2_substring.c:205 (pcre2_substring_get_bynumber)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-205)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:5729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5729) · [pcre2_substring.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-205)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_7a4b30dc312aed89).

  <a id="reading-method-capi_7a4b30dc312aed89"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_substring_length_bynumber_16`](../../docs/core_catalog/bindings/text.lm2#L5514)

  **Форма вызова [`pcre2_substring_length_bynumber_16`](../../docs/core_catalog/bindings/text.lm2#L5514):**

  ```lm2
  text.regex\pcre2\pcre2_substring_length_bynumber_16(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [pcre2_substring.c:313 (pcre2_substring_length_bynumber)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-313)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:5505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5505) · [pcre2_substring.c:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-313)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_d99f5ed7a5a81aa9).

  <a id="reading-method-capi_d99f5ed7a5a81aa9"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_substring_length_bynumber_32`](../../docs/core_catalog/bindings/text.lm2#L5634)

  **Форма вызова [`pcre2_substring_length_bynumber_32`](../../docs/core_catalog/bindings/text.lm2#L5634):**

  ```lm2
  text.regex\pcre2\pcre2_substring_length_bynumber_32(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [pcre2_substring.c:313 (pcre2_substring_length_bynumber)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-313)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:5625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5625) · [pcre2_substring.c:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-313)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_f267963bd4c30e57).

  <a id="reading-method-capi_f267963bd4c30e57"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_substring_length_bynumber_8`](../../docs/core_catalog/bindings/text.lm2#L5754)

  **Форма вызова [`pcre2_substring_length_bynumber_8`](../../docs/core_catalog/bindings/text.lm2#L5754):**

  ```lm2
  text.regex\pcre2\pcre2_substring_length_bynumber_8(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [pcre2_substring.c:313 (pcre2_substring_length_bynumber)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-313)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:5745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5745) · [pcre2_substring.c:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-313)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_8a46bb01cf6154b9).

  <a id="reading-method-capi_8a46bb01cf6154b9"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_substring_list_free_16`](../../docs/core_catalog/bindings/text.lm2#L6633)

  **Форма вызова [`pcre2_substring_list_free_16`](../../docs/core_catalog/bindings/text.lm2#L6633):**

  ```lm2
  text.regex\pcre2\pcre2_substring_list_free_16(input_arg1)
  ```

  **Реализация C:** [pcre2_substring.c:452 (pcre2_substring_list_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-452)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:6629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6629) · [pcre2_substring.c:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-452)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_a19591ba2f237819).

  <a id="reading-method-capi_a19591ba2f237819"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_substring_list_free_32`](../../docs/core_catalog/bindings/text.lm2#L6642)

  **Форма вызова [`pcre2_substring_list_free_32`](../../docs/core_catalog/bindings/text.lm2#L6642):**

  ```lm2
  text.regex\pcre2\pcre2_substring_list_free_32(input_arg1)
  ```

  **Реализация C:** [pcre2_substring.c:452 (pcre2_substring_list_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-452)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:6638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6638) · [pcre2_substring.c:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-452)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_0626167113d2d90c).

  <a id="reading-method-capi_0626167113d2d90c"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_substring_list_free_8`](../../docs/core_catalog/bindings/text.lm2#L6651)

  **Форма вызова [`pcre2_substring_list_free_8`](../../docs/core_catalog/bindings/text.lm2#L6651):**

  ```lm2
  text.regex\pcre2\pcre2_substring_list_free_8(input_arg1)
  ```

  **Реализация C:** [pcre2_substring.c:452 (pcre2_substring_list_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-452)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:6647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6647) · [pcre2_substring.c:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-452)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_a149898277a4b1a4).

  <a id="reading-method-capi_a149898277a4b1a4"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_substring_list_get_16`](../../docs/core_catalog/bindings/text.lm2#L5454)

  **Форма вызова [`pcre2_substring_list_get_16`](../../docs/core_catalog/bindings/text.lm2#L5454):**

  ```lm2
  text.regex\pcre2\pcre2_substring_list_get_16(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [pcre2_substring.c:379 (pcre2_substring_list_get)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-379)

  Источник: [pcre2.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:5445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5445) · [pcre2_substring.c:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-379)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_3d8c599a769a8771).

  <a id="reading-method-capi_3d8c599a769a8771"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_substring_list_get_32`](../../docs/core_catalog/bindings/text.lm2#L5574)

  **Форма вызова [`pcre2_substring_list_get_32`](../../docs/core_catalog/bindings/text.lm2#L5574):**

  ```lm2
  text.regex\pcre2\pcre2_substring_list_get_32(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [pcre2_substring.c:379 (pcre2_substring_list_get)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-379)

  Источник: [pcre2.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:5565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5565) · [pcre2_substring.c:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-379)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_b85e59a90130615c).

  <a id="reading-method-capi_b85e59a90130615c"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

- [`text.regex\pcre2_substring_list_get_8`](../../docs/core_catalog/bindings/text.lm2#L5694)

  **Форма вызова [`pcre2_substring_list_get_8`](../../docs/core_catalog/bindings/text.lm2#L5694):**

  ```lm2
  text.regex\pcre2\pcre2_substring_list_get_8(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [pcre2_substring.c:379 (pcre2_substring_list_get)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-379)

  Источник: [pcre2.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:5685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5685) · [pcre2_substring.c:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-379)

  [Полная справка](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_b855e573d6688b59).

  <a id="reading-method-capi_b855e573d6688b59"></a>

  [По теме: Как regular expressions и parser раскрывают структуру текста](../read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

<a id="example-capi_0000e6895c02782f"></a>
#### Пример на LMX · `pcre2_get_ovector_count_8`

В PCRE2 выделим место для трёх пар границ совпадений через `pcre2_match_data_create_8`. Одна пара нужна всему совпадению.

```lm2
CaptureCapacity:
    matchData :@text.regex\pcre2\pcre2_match_data_8
    return: uint32_t
    run:
        pairs :uint32_t text.regex\pcre2\pcre2_get_ovector_count_8(matchData)
        return: pairs - 1
```

Остаётся место для двух групп. После работы освободите данные через `pcre2_match_data_free_8`.

[`pcre2_get_ovector_count_8`](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#method-capi_0000e6895c02782f) · [Исходные данные](../../docs/core_catalog/bindings/knowledge_extra_pcre2.help.lm2#L47) · [Проверка вызова](../../docs/core_catalog/bindings/knowledge_extra_pcre2.help.lm2#L60)

**Практические примеры**

- [Выделить группы регулярного выражения](../../docs/core_catalog/bindings/help/knowledge_extra_pcre2.ru.md#scenario-more_data_pcre2_capture)
