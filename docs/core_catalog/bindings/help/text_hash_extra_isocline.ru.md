# text_hash_extra:isocline — справка по методам

Закреплённая версия исходников: `1.1.0`. Лицензия: MIT AND LicenseRef-Markus-Kuhn-wcwidth-permissive.

<a id="example"></a>
## Пример на LMX · `ic_char_is_digit`

Передадим Isocline один байт ASCII с символом `7`. Проверим, можно ли использовать этот символ как цифру.

```lm2
IsDigit:
    const: @char: text
    return: native_bool
    run:
        long: length := 1
        return: ui\terminal\isocline\ic_char_is_digit(text length)
```

Результат истинен. Для получения значения 7 останется вычесть код символа `0`.

[`ic_char_is_digit`](#method-capi_431c8368cb0a34c1)

## Практические примеры

- [Перемещаться по символам строки UTF-8](#scenario-more_systems_isocline_utf8_positions)

## Примеры вызовов

[`ic_char_is_white`](#worked-capi_d8ef1e0e6a226db6) · [`ic_enable_color`](#worked-capi_24d07236d0cdd56d) · [`ic_enable_hint`](#worked-capi_2322d43fc14d4e73) · [`ic_enable_history_duplicates`](#worked-capi_a2e86ada4ec39d1c)

[`ic_free`](#worked-capi_687bed36b02f2175) · [`ic_has_completions`](#worked-capi_997c2493e3e5d4c7) · [`ic_malloc`](#worked-capi_5e2f6139bac65a1b) · [`ic_prev_char`](#worked-capi_7bf81d9788fd6f6e)

[`ic_println`](#worked-capi_8622c71372dcb45a) · [`ic_readline`](#worked-capi_209ce23533dedb8d) · [`ic_stop_completing`](#worked-capi_5c9430ea973b3a65) · [`ic_style_close`](#worked-capi_38e0ba10921e93bd)

[`ic_style_open`](#worked-capi_b111cd99f579832a)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_21b85d747195a51c"></a>
## `ic_add_completion`

В callback завершения (обычно из ic_complete_word()) используйте эту function, чтобы добавить завершение. (string завершения копируется по изоклине, ее не нужно сохранять или выделять).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cenv` | `@ic_completion_env_t` | Окружение дополнения с вводом, курсором, контекстом обработчика и собранными предложениями. † |
| `completion` | `const: @char` | Текст замены, вставляемый при принятии пользователем этого дополнения. † |

**Тип результата LMX:** `native_bool`.

```c
bool ic_add_completion ( ic_completion_env_t * cenv , const char * completion )
```

**Нативный результат:** `bool`.

**Форма вызова [`ic_add_completion`](../ui.lm2#L11662):**

```lm2
ui\terminal\isocline\ic_add_completion(input_cenv input_completion)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Возвращает `true`, если callback должен продолжать попытки найти больше возможных завершений.
Если возвращается `false`, callback должен попытаться вернуться и не добавлять дополнительные завершения (для уменьшения задержки).

</details>

**Реализация C:** [completions.c:274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fcompletions.c&lang=ru#line-274)

Источник: [isocline.h:175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-175) · [Адаптер LMX: ui.lm2:11652](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11652) · [isocline.h:180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-180) · [Адаптер LMX: ui.lm2:11652](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11652)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:180 (isocline: ic_add_completion)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-180) · [Адаптер LMX: ui.lm2:11652](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11652)


<a id="method-capi_786036d83e0e4089"></a>
## `ic_add_completion_ex`

В callback завершения (обычно из ic_complete_word()) используйте эту function, чтобы добавить завершение. `display` используется для отображения завершения в меню завершения, а `help` отображается, например, для подсказок. По умолчанию оба могут быть `NULL`. (все копируются по изоклине и их не нужно сохранять или выделять).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cenv` | `@ic_completion_env_t` | Окружение дополнения с вводом, курсором, контекстом обработчика и собранными предложениями. † |
| `completion` | `const: @char` | Текст замены, вставляемый при принятии пользователем этого дополнения. † |
| `display` | `const: @char` | Необязательная подпись меню, показываемая вместо буквального текста дополнения. † |
| `help` | `const: @char` | Поясняющая подсказка, отображаемая рядом с вариантом дополнения. † |

**Тип результата LMX:** `native_bool`.

```c
bool ic_add_completion_ex ( ic_completion_env_t * cenv , const char * completion , const char * display , const char * help )
```

**Нативный результат:** `bool`.

**Форма вызова [`ic_add_completion_ex`](../ui.lm2#L11704):**

```lm2
ui\terminal\isocline\ic_add_completion_ex(input_cenv input_completion input_display input_help)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Возвращает `true`, если callback должен продолжать попытки найти больше возможных завершений.
Если возвращается `false`, callback должен попытаться вернуться и не добавлять дополнительные завершения (для уменьшения задержки).

</details>

**Реализация C:** [completions.c:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fcompletions.c&lang=ru#line-278)

Источник: [isocline.h:182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-182) · [Адаптер LMX: ui.lm2:11689](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11689) · [isocline.h:189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-189) · [Адаптер LMX: ui.lm2:11689](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11689)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:189 (isocline: ic_add_completion_ex)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-189) · [Адаптер LMX: ui.lm2:11689](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11689)


<a id="method-capi_9e8bb2abb1549007"></a>
## `ic_add_completion_prim`

Примитивное завершение, не может использоваться с большинством трансформаторов (таких как `ic_complete_word` и `ic_complete_qword`). По завершении `delete_before` _bytes_  удаляется перед позицией курсора, `delete_after` _bytes_  удаляется после курсора и, наконец, `completion` вставляется. `display` используется для отображения завершения в меню завершения, а `help` отображается с подсказкой. И `display`, и `help` могут быть NULL. (все копируются по изоклине и их не нужно сохранять или выделять).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cenv` | `@ic_completion_env_t` | Окружение дополнения с вводом, курсором, контекстом обработчика и собранными предложениями. † |
| `completion` | `const: @char` | Текст замены, вставляемый при принятии пользователем этого дополнения. † |
| `display` | `const: @char` | Необязательная подпись меню, показываемая вместо буквального текста дополнения. † |
| `help` | `const: @char` | Поясняющая подсказка, отображаемая рядом с вариантом дополнения. † |
| `delete_before` | `long` | Число входных байтов перед курсором, заменяемых дополнением. † |
| `delete_after` | `long` | Число входных байтов после курсора, заменяемых дополнением. † |

**Тип результата LMX:** `native_bool`.

```c
bool ic_add_completion_prim ( ic_completion_env_t * cenv , const char * completion , const char * display , const char * help , long delete_before , long delete_after )
```

**Нативный результат:** `bool`.

**Форма вызова [`ic_add_completion_prim`](../ui.lm2#L11729):**

```lm2
ui\terminal\isocline\ic_add_completion_prim(input_cenv input_completion input_display input_help input_delete_before input_delete_after)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Возвращает `true`, если callback должен продолжать попытки найти больше возможных завершений.
Если возвращается `false`, callback должен попытаться вернуться и не добавлять дополнительные завершения (для уменьшения задержки).

</details>

**Реализация C:** [completions.c:282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fcompletions.c&lang=ru#line-282)

Источник: [isocline.h:427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-427) · [Адаптер LMX: ui.lm2:11709](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11709) · [isocline.h:436](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-436) · [Адаптер LMX: ui.lm2:11709](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11709)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:436 (isocline: ic_add_completion_prim)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-436) · [Адаптер LMX: ui.lm2:11709](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11709)


<a id="method-capi_74fe044a4c08fee3"></a>
## `ic_add_completions`

В callback завершения (обычно из ic_complete_word()) используйте эту function для добавления дополнений. array `completions` должен завершаться элементом NULL, и все элементы добавляются как дополнения, если они начинаются с `prefix`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cenv` | `@ic_completion_env_t` | Окружение дополнения с вводом, курсором, контекстом обработчика и собранными предложениями. † |
| `prefix` | `const: @char` | Префикс ввода, для которого запрашиваются подходящие варианты дополнения. † |
| `completions` | `const: @@char` | Массив строк вариантов дополнения, завершаемый нулевым указателем. † |

**Тип результата LMX:** `native_bool`.

```c
bool ic_add_completions ( ic_completion_env_t * cenv , const char * prefix , const char * * completions )
```

**Нативный результат:** `bool`.

**Форма вызова [`ic_add_completions`](../ui.lm2#L11747):**

```lm2
ui\terminal\isocline\ic_add_completions(input_cenv input_prefix input_completions)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Возвращает `true`, если callback должен продолжать попытки найти больше возможных завершений.
Если возвращается `false`, callback должен попытаться вернуться и не добавлять дополнительные завершения (для уменьшения задержки).

------------------------------------------------------------- Полные function
-------------------------------------------------------------

</details>

**Реализация C:** [completions.c:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fcompletions.c&lang=ru#line-265)

Источник: [completions.c:261](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fcompletions.c&lang=ru#line-261) · [isocline.h:191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-191) · [Адаптер LMX: ui.lm2:11734](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11734) · [isocline.h:197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-197) · [Адаптер LMX: ui.lm2:11734](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11734)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:197 (isocline: ic_add_completions)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-197) · [Адаптер LMX: ui.lm2:11734](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11734)


<a id="method-capi_f93fe91368a8df4e"></a>
## `ic_async_stop`

------------------------------------------------------------ Интерфейс -------------------------------------------------------------

### Аргументы

Без аргументов.

**Тип результата LMX:** `native_bool`.

```c
bool ic_async_stop ( void )
```

**Нативный результат:** `bool`.

**Форма вызова [`ic_async_stop`](../ui.lm2#L11998):**

```lm2
ui\terminal\isocline\ic_async_stop()
```

**Реализация C:** [isocline.c:153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-153)

Источник: [isocline.c:149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-149) · [isocline.h:595](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-595) · [Адаптер LMX: ui.lm2:11991](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11991)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:595 (isocline: ic_async_stop)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-595) · [Адаптер LMX: ui.lm2:11991](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11991)


<a id="method-capi_431c8368cb0a34c1"></a>
## `ic_char_is_digit`

Удобство: class символов для цифр (`[0-9]`).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `const: @char` | Байты UTF-8 классифицируемого символа. † |
| `len` | `long` | Длина классифицируемого символа UTF-8 в байтах. † |

**Тип результата LMX:** `native_bool`.

```c
bool ic_char_is_digit ( const char * s , long len )
```

**Нативный результат:** `bool`.

**Форма вызова [`ic_char_is_digit`](../ui.lm2#L11438):**

```lm2
ui\terminal\isocline\ic_char_is_digit(input_s input_len)
```

**Реализация C:** [stringbuf.c:977](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=ru#line-977)

Источник: [stringbuf.c:976](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=ru#line-976) · [isocline.h:479](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-479) · [Адаптер LMX: ui.lm2:11430](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11430) · [isocline.h:480](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-480) · [Адаптер LMX: ui.lm2:11430](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11430)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:480 (isocline: ic_char_is_digit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-480) · [Адаптер LMX: ui.lm2:11430](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11430)


<a id="method-capi_4f68658d91d0157b"></a>
## `ic_char_is_filename_letter`

Удобство: class символов для букв имени файла (_not in_ " \t\r\n`@$><=;|&\{\}\(\)\[\]]").

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `const: @char` | Байты UTF-8 классифицируемого символа. † |
| `len` | `long` | Длина классифицируемого символа UTF-8 в байтах. † |

**Тип результата LMX:** `native_bool`.

```c
bool ic_char_is_filename_letter ( const char * s , long len )
```

**Нативный результат:** `bool`.

**Форма вызова [`ic_char_is_filename_letter`](../ui.lm2#L11445):**

```lm2
ui\terminal\isocline\ic_char_is_filename_letter(input_s input_len)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Удобство: class символов для букв имени файла (`[^ \t\r\n`@$><=;|&{(]`).

</details>

**Реализация C:** [stringbuf.c:1005](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=ru#line-1005)

Источник: [stringbuf.c:1004](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=ru#line-1004) · [isocline.h:488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-488) · [Адаптер LMX: ui.lm2:11430](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11430) · [isocline.h:489](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-489) · [Адаптер LMX: ui.lm2:11430](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11430)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:489 (isocline: ic_char_is_filename_letter)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-489) · [Адаптер LMX: ui.lm2:11430](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11430)


<a id="method-capi_383867abf4cdf41d"></a>
## `ic_char_is_hexdigit`

Удобство: class символов для шестнадцатеричных цифр (`[A-Fa-f0-9]`).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `const: @char` | Байты UTF-8 классифицируемого символа. † |
| `len` | `long` | Длина классифицируемого символа UTF-8 в байтах. † |

**Тип результата LMX:** `native_bool`.

```c
bool ic_char_is_hexdigit ( const char * s , long len )
```

**Нативный результат:** `bool`.

**Форма вызова [`ic_char_is_hexdigit`](../ui.lm2#L11452):**

```lm2
ui\terminal\isocline\ic_char_is_hexdigit(input_s input_len)
```

**Реализация C:** [stringbuf.c:984](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=ru#line-984)

Источник: [stringbuf.c:983](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=ru#line-983) · [isocline.h:482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-482) · [Адаптер LMX: ui.lm2:11430](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11430) · [isocline.h:483](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-483) · [Адаптер LMX: ui.lm2:11430](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11430)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:483 (isocline: ic_char_is_hexdigit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-483) · [Адаптер LMX: ui.lm2:11430](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11430)


<a id="method-capi_10c607ac1a8c31d5"></a>
## `ic_char_is_idletter`

Удобство: class символов для букв-идентификаторов (`[A-Za-z0-9_-]` и любой юникод > 0x80).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `const: @char` | Байты UTF-8 классифицируемого символа. † |
| `len` | `long` | Длина классифицируемого символа UTF-8 в байтах. † |

**Тип результата LMX:** `native_bool`.

```c
bool ic_char_is_idletter ( const char * s , long len )
```

**Нативный результат:** `bool`.

**Форма вызова [`ic_char_is_idletter`](../ui.lm2#L11459):**

```lm2
ui\terminal\isocline\ic_char_is_idletter(input_s input_len)
```

**Реализация C:** [stringbuf.c:998](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=ru#line-998)

Источник: [stringbuf.c:997](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=ru#line-997) · [isocline.h:485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-485) · [Адаптер LMX: ui.lm2:11430](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11430) · [isocline.h:486](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-486) · [Адаптер LMX: ui.lm2:11430](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11430)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:486 (isocline: ic_char_is_idletter)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-486) · [Адаптер LMX: ui.lm2:11430](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11430)


<a id="method-capi_b92b4ce8654985ba"></a>
## `ic_char_is_letter`

Удобство: class символов для букв (`[A-Za-z]` и любой юникод >0x80).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `const: @char` | Байты UTF-8 классифицируемого символа. † |
| `len` | `long` | Длина классифицируемого символа UTF-8 в байтах. † |

**Тип результата LMX:** `native_bool`.

```c
bool ic_char_is_letter ( const char * s , long len )
```

**Нативный результат:** `bool`.

**Форма вызова [`ic_char_is_letter`](../ui.lm2#L11466):**

```lm2
ui\terminal\isocline\ic_char_is_letter(input_s input_len)
```

**Реализация C:** [stringbuf.c:991](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=ru#line-991)

Источник: [stringbuf.c:990](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=ru#line-990) · [isocline.h:476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-476) · [Адаптер LMX: ui.lm2:11430](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11430) · [isocline.h:477](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-477) · [Адаптер LMX: ui.lm2:11430](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11430)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:477 (isocline: ic_char_is_letter)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-477) · [Адаптер LMX: ui.lm2:11430](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11430)


<a id="method-capi_e821a131fb52d595"></a>
## `ic_char_is_nonseparator`

Удобство: class символов для неразделителей.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `const: @char` | Байты UTF-8 классифицируемого символа. † |
| `len` | `long` | Длина классифицируемого символа UTF-8 в байтах. † |

**Тип результата LMX:** `native_bool`.

```c
bool ic_char_is_nonseparator ( const char * s , long len )
```

**Нативный результат:** `bool`.

**Форма вызова [`ic_char_is_nonseparator`](../ui.lm2#L11473):**

```lm2
ui\terminal\isocline\ic_char_is_nonseparator(input_s input_len)
```

**Реализация C:** [stringbuf.c:971](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=ru#line-971)

Источник: [stringbuf.c:970](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=ru#line-970) · [isocline.h:473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-473) · [Адаптер LMX: ui.lm2:11430](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11430) · [isocline.h:474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-474) · [Адаптер LMX: ui.lm2:11430](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11430)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:474 (isocline: ic_char_is_nonseparator)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-474) · [Адаптер LMX: ui.lm2:11430](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11430)


<a id="method-capi_179df7be17a1b099"></a>
## `ic_char_is_nonwhite`

Удобство: class символов для непробельных `[^ \t\r\n]`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `const: @char` | Байты UTF-8 классифицируемого символа. † |
| `len` | `long` | Длина классифицируемого символа UTF-8 в байтах. † |

**Тип результата LMX:** `native_bool`.

```c
bool ic_char_is_nonwhite ( const char * s , long len )
```

**Нативный результат:** `bool`.

**Форма вызова [`ic_char_is_nonwhite`](../ui.lm2#L11480):**

```lm2
ui\terminal\isocline\ic_char_is_nonwhite(input_s input_len)
```

**Реализация C:** [stringbuf.c:959](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=ru#line-959)

Источник: [stringbuf.c:958](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=ru#line-958) · [isocline.h:465](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-465) · [Адаптер LMX: ui.lm2:11430](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11430) · [isocline.h:466](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-466) · [Адаптер LMX: ui.lm2:11430](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11430)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:466 (isocline: ic_char_is_nonwhite)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-466) · [Адаптер LMX: ui.lm2:11430](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11430)


<a id="method-capi_d86adefe37be8572"></a>
## `ic_char_is_separator`

Удобство: class символов для разделителей. (``[ \t\r\n,.;:/\\(){}\[\]]``.) Используется для границ слов на изоклине.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `const: @char` | Байты UTF-8 классифицируемого символа. † |
| `len` | `long` | Длина классифицируемого символа UTF-8 в байтах. † |

**Тип результата LMX:** `native_bool`.

```c
bool ic_char_is_separator ( const char * s , long len )
```

**Нативный результат:** `bool`.

**Форма вызова [`ic_char_is_separator`](../ui.lm2#L11488):**

```lm2
ui\terminal\isocline\ic_char_is_separator(input_s input_len)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Удобство: class символов для разделителей `[ \t\r\n,.;:/\\\(\)\{\}\[\]]`.

</details>

**Реализация C:** [stringbuf.c:964](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=ru#line-964)

Источник: [stringbuf.c:963](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=ru#line-963) · [isocline.h:468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-468) · [Адаптер LMX: ui.lm2:11430](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11430) · [isocline.h:471](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-471) · [Адаптер LMX: ui.lm2:11430](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11430)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:471 (isocline: ic_char_is_separator)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-471) · [Адаптер LMX: ui.lm2:11430](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11430)


<a id="method-capi_d8ef1e0e6a226db6"></a>
## `ic_char_is_white`

Удобство: class символов для пробелов `[ \t\r\n]`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `const: @char` | Байты UTF-8 классифицируемого символа. † |
| `len` | `long` | Длина классифицируемого символа UTF-8 в байтах. † |

**Тип результата LMX:** `native_bool`.

```c
bool ic_char_is_white ( const char * s , long len )
```

**Нативный результат:** `bool`.

**Форма вызова [`ic_char_is_white`](../ui.lm2#L11495):**

```lm2
ui\terminal\isocline\ic_char_is_white(input_s input_len)
```

<a id="worked-capi_d8ef1e0e6a226db6"></a>
**Пример на LMX · `ic_char_is_white`**

Сохраним ответ `ic_char_is_white` и отметим его в счётчике истинных ответов.

```lm2
int: matches := 0
native_bool: flag := ui\terminal\isocline\ic_char_is_white(s len)
if: flag
    matches += 1
```

После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

**Реализация C:** [stringbuf.c:952](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=ru#line-952)

Источник: [stringbuf.c:951](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=ru#line-951) · [isocline.h:462](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-462) · [Адаптер LMX: ui.lm2:11430](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11430) · [isocline.h:463](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-463) · [Адаптер LMX: ui.lm2:11430](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11430)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:463 (isocline: ic_char_is_white)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-463) · [Адаптер LMX: ui.lm2:11430](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11430)


<a id="method-capi_5905a580de9b7c96"></a>
## `ic_complete_filename`

Заполните имя файла. Заполните имя файла, указав список корневых каталогов, разделенных точкой с запятой, `roots` и список возможных расширений, разделенных точкой с запятой (исключая каталоги). Если `roots` — NULL, текущий каталог является корневым (".").

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cenv` | `@ic_completion_env_t` | Окружение дополнения с вводом, курсором, контекстом обработчика и собранными предложениями. † |
| `prefix` | `const: @char` | Префикс ввода, для которого запрашиваются подходящие варианты дополнения. † |
| `dir_separator` | `char` | Разделитель, добавляемый после дополненного имени каталога, либо ноль без добавления. † |
| `roots` | `const: @char` | Список корневых каталогов через точку с запятой либо ноль для текущего каталога. † |
| `extensions` | `const: @char` | Список разрешённых расширений через точку с запятой либо ноль для любого расширения. † |

```c
void ic_complete_filename ( ic_completion_env_t * cenv , const char * prefix , char dir_separator , const char * roots , const char * extensions )
```

**Нативный результат:** `void`.

**Форма вызова [`ic_complete_filename`](../ui.lm2#L11684):**

```lm2
ui\terminal\isocline\ic_complete_filename(input_cenv input_prefix input_dir_separator input_roots input_extensions)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Заполните имя файла. Заполните имя файла, указав список корневых каталогов, разделенных точкой с запятой, `roots` и список возможных расширений, разделенных точкой с запятой (исключая каталоги). Если `roots` — NULL, текущий каталог является корневым (".").

Если `extensions` — это NULL, любое расширение будет соответствовать. Каждый корневой каталог должен заканчиваться разделителем каталогов _not_. Если каталог завершен, в конец добавляется `dir_separator`, если это не `0`.

Обычно `dir_separator` — это `/`, но в системах Windows его можно установить на `\\`. Например: ``` /ho --> /home/ /home/.ba --> /home/.bashrc ``` (здесь уже используется ic_complete_quoted_word(), поэтому не вызывайте его из обработчика слов).

</details>

**Реализация C:** [completers.c:673](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fcompleters.c&lang=ru#line-673)

Источник: [isocline.h:199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-199) · [Адаптер LMX: ui.lm2:11667](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11667) · [isocline.h:213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-213) · [Адаптер LMX: ui.lm2:11667](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11667)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:213 (isocline: ic_complete_filename)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-213) · [Адаптер LMX: ui.lm2:11667](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11667)


<a id="method-capi_5c5092158630d737"></a>
## `ic_complete_qword`

Заполните указанный _word_. Вызывает предоставленную пользователем function `fun` для завершения с учетом кавычек и escape-символов. Эту function должны использовать почти все средства завершения, предоставленные пользователем. `prefix`, передаваемый в `fun`, модифицируется так, чтобы его не заключали в кавычки и не экранировали, а любые результаты из `ic_add_completion` автоматически заключаются в кавычки и снова экранируются.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cenv` | `@ic_completion_env_t` | Окружение дополнения с вводом, курсором, контекстом обработчика и собранными предложениями. † |
| `prefix` | `const: @char` | Префикс ввода, для которого запрашиваются подходящие варианты дополнения. † |
| `fun` | `@ic_completer_fun_t` | Пользовательский обработчик вариантов дополнения текущего выделенного слова. † |
| `is_word_char` | `@ic_is_char_class_fun_t` | Обработчик класса символов, определяющий принадлежность символов UTF-8 дополняемому слову. † |

```c
void ic_complete_qword ( ic_completion_env_t * cenv , const char * prefix , ic_completer_fun_t * fun , ic_is_char_class_fun_t * is_word_char )
```

**Нативный результат:** `void`.

**Форма вызова [`ic_complete_qword`](../ui.lm2#L11792):**

```lm2
ui\terminal\isocline\ic_complete_qword(input_cenv input_prefix input_fun input_is_word_char)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Заполните указанный _word_. Вызывает предоставленную пользователем function `fun` для завершения с учетом кавычек и escape-символов. Эту function должны использовать почти все средства завершения, предоставленные пользователем. `prefix`, передаваемый в `fun`, модифицируется так, чтобы его не заключали в кавычки и не экранировали, а любые результаты из `ic_add_completion` автоматически заключаются в кавычки и снова экранируются.

Например, завершая `hello world`, `fun` всегда просто завершает `hel` или `hello w` до `hello world`, но в зависимости от ввода пользователя он будет завершен как: ``` hel --> hello\ world hello\ w --> hello\ world hello w --> # no completion, the word is just 'w'> "hel --> "hello world" "hello w --> "hello world" ``` с соответствующими кавычками и escape-символами. Если `is_word_char` — NULL, используется `&ic_char_is_nonseparator` по умолчанию.

см.: ic_complete_quoted_word() для настройки границы слова, кавычек и т. д.

</details>

**Реализация C:** [completers.c:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fcompleters.c&lang=ru#line-126)

Источник: [isocline.h:234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-234) · [Адаптер LMX: ui.lm2:11777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11777) · [isocline.h:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-251) · [Адаптер LMX: ui.lm2:11777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11777)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:251 (isocline: ic_complete_qword)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-251) · [Адаптер LMX: ui.lm2:11777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11777)


<a id="method-capi_348e806bef8cd59e"></a>
## `ic_complete_qword_ex`

Заполните _word_. Вызывает предоставленную пользователем function `fun` для завершения с учетом кавычек и escape-символов. Эту function должны использовать почти все средства завершения, предоставленные пользователем. `is_word_char` — это набор символов, которые являются частью "word". Используйте NULL по умолчанию (`&ic_char_is_nonseparator`). `escape_char` — это escape-символ, обычно `\`, но используйте 0, чтобы не было escape-символов. `quote_chars` определяет котировки, используйте NULL для котировок `"\'\""` по умолчанию.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cenv` | `@ic_completion_env_t` | Окружение дополнения с вводом, курсором, контекстом обработчика и собранными предложениями. † |
| `prefix` | `const: @char` | Префикс ввода, для которого запрашиваются подходящие варианты дополнения. † |
| `fun` | `ic_completer_fun_t` | Пользовательский обработчик вариантов дополнения текущего выделенного слова. † |
| `is_word_char` | `@ic_is_char_class_fun_t` | Обработчик класса символов, определяющий принадлежность символов UTF-8 дополняемому слову. † |
| `escape_char` | `char` | Символ экранирования специальных символов дополняемого слова в кавычках. † |
| `quote_chars` | `const: @char` | Набор символов кавычек, распознаваемых вокруг дополняемого слова. † |

```c
void ic_complete_qword_ex ( ic_completion_env_t * cenv , const char * prefix , ic_completer_fun_t fun , ic_is_char_class_fun_t * is_word_char , char escape_char , const char * quote_chars )
```

**Нативный результат:** `void`.

**Форма вызова [`ic_complete_qword_ex`](../ui.lm2#L11772):**

```lm2
ui\terminal\isocline\ic_complete_qword_ex(input_cenv input_prefix input_fun input_is_word_char input_escape_char input_quote_chars)
```

<details>
<summary>Подробности из документации библиотеки</summary>

см.: ic_complete_word(), который использует значения по умолчанию для `non_word_chars`, `quote_chars`  и `\` для escape-символов.

</details>

Источник: [isocline.h:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-255) · [Адаптер LMX: ui.lm2:11752](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11752) · [isocline.h:262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-262) · [Адаптер LMX: ui.lm2:11752](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11752)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:262 (isocline: ic_complete_qword_ex)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-262) · [Адаптер LMX: ui.lm2:11752](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11752)


<a id="method-capi_1d78493910db1d65"></a>
## `ic_complete_word`

Заполните _word_ (т. е. _token_).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cenv` | `@ic_completion_env_t` | Окружение дополнения с вводом, курсором, контекстом обработчика и собранными предложениями. † |
| `prefix` | `const: @char` | Префикс ввода, для которого запрашиваются подходящие варианты дополнения. † |
| `fun` | `@ic_completer_fun_t` | Пользовательский обработчик вариантов дополнения текущего выделенного слова. † |
| `is_word_char` | `@ic_is_char_class_fun_t` | Обработчик класса символов, определяющий принадлежность символов UTF-8 дополняемому слову. † |

```c
void ic_complete_word ( ic_completion_env_t * cenv , const char * prefix , ic_completer_fun_t * fun , ic_is_char_class_fun_t * is_word_char )
```

**Нативный результат:** `void`.

**Форма вызова [`ic_complete_word`](../ui.lm2#L11806):**

```lm2
ui\terminal\isocline\ic_complete_word(input_cenv input_prefix input_fun input_is_word_char)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Заполните _word_ (т. е. _token_). Вызывает предоставленную пользователем function `fun` для завершения на текущем _word_. Эту function должны использовать почти все средства завершения, предоставленные пользователем. Если `is_word_char` — NULL, используется значение по умолчанию `&ic_char_is_nonseparator`. `prefix`, переданный в `fun`, модифицируется так, чтобы содержать только текущее слово, а любые результаты из `ic_add_completion` автоматически корректируются для замены этой части. Например, при вводе "hello w" пользователь `fun` получает только `w` и может просто завершить "world", в результате чего получится "hello world" без необходимости учитывать `delete_before` и т. д.

см.: ic_complete_qword() для завершения цитируемых и экранированных token.

</details>

**Реализация C:** [completers.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fcompleters.c&lang=ru#line-40)

Источник: [isocline.h:222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-222) · [Адаптер LMX: ui.lm2:11777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11777) · [isocline.h:231](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-231) · [Адаптер LMX: ui.lm2:11777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11777)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:231 (isocline: ic_complete_word)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-231) · [Адаптер LMX: ui.lm2:11777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11777)


<a id="method-capi_629408f068cd8c4f"></a>
## `ic_completion_arg`

Получите argument завершения, переданный в `ic_set_completer`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cenv` | `const: @ic_completion_env_t` | Окружение дополнения с вводом, курсором, контекстом обработчика и собранными предложениями. † |

**Тип результата LMX:** `@`.

```c
void * ic_completion_arg ( const ic_completion_env_t * cenv )
```

**Нативный результат:** `void *`.

**Форма вызова [`ic_completion_arg`](../ui.lm2#L12084):**

```lm2
ui\terminal\isocline\ic_completion_arg(input_cenv)
```

**Реализация C:** [completions.c:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fcompletions.c&lang=ru#line-157)

Источник: [isocline.h:417](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-417) · [Адаптер LMX: ui.lm2:12077](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12077) · [isocline.h:418](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-418) · [Адаптер LMX: ui.lm2:12077](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12077)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:418 (isocline: ic_completion_arg)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-418) · [Адаптер LMX: ui.lm2:12077](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12077)


<a id="method-capi_2ba5b3b835203e44"></a>
## `ic_completion_input`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cenv` | `@ic_completion_env_t` | Окружение дополнения с вводом, курсором, контекстом обработчика и собранными предложениями. † |
| `cursor` | `@long` | Принимает текущую позицию курсора во входе дополнения. † |

**Тип результата LMX:** `const: @char`.

```c
const char * ic_completion_input ( ic_completion_env_t * cenv , long * cursor )
```

**Нативный результат:** `const char *`.

**Форма вызова `ic_completion_input`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

Источник: [isocline.h:415](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-415) · [Описание LMX: text_hash_extra_isocline.lmx:65](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_isocline.lmx&lang=ru#line-65)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:415 (isocline: ic_completion_input)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-415) · [Описание LMX: text_hash_extra_isocline.lmx:65](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_isocline.lmx&lang=ru#line-65)


<a id="method-capi_8b28f10be45f8b3b"></a>
## `ic_enable_auto_tab`

Отключите или включите автоматическое завершение табуляции после завершения, чтобы максимально расширить его, если завершения уникальны. (отключено по умолчанию). Возвращает предыдущую настройку.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `enable` | `native_bool` | Истина включает автоматическое дополнение после однозначного результата, ложь выключает. † |

**Тип результата LMX:** `native_bool`.

```c
bool ic_enable_auto_tab ( bool enable )
```

**Нативный результат:** `bool`.

**Форма вызова [`ic_enable_auto_tab`](../ui.lm2#L11863):**

```lm2
ui\terminal\isocline\ic_enable_auto_tab(input_enable)
```

**Реализация C:** [isocline.c:225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-225)

Источник: [isocline.h:350](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-350) · [Адаптер LMX: ui.lm2:11856](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11856) · [isocline.h:353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-353) · [Адаптер LMX: ui.lm2:11856](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11856)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:353 (isocline: ic_enable_auto_tab)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-353) · [Адаптер LMX: ui.lm2:11856](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11856)


<a id="method-capi_80c8c2b51174a179"></a>
## `ic_enable_beep`

Отключить или включить звук (включено по умолчанию). Звуковой сигнал используется, например, когда вкладка не может найти завершение. Возвращает предыдущую настройку.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `enable` | `native_bool` | Истина включает звуковой сигнал терминала, ложь выключает. † |

**Тип результата LMX:** `native_bool`.

```c
bool ic_enable_beep ( bool enable )
```

**Нативный результат:** `bool`.

**Форма вызова [`ic_enable_beep`](../ui.lm2#L11870):**

```lm2
ui\terminal\isocline\ic_enable_beep(input_enable)
```

**Реализация C:** [isocline.c:190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-190)

Источник: [isocline.h:337](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-337) · [Адаптер LMX: ui.lm2:11856](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11856) · [isocline.h:340](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-340) · [Адаптер LMX: ui.lm2:11856](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11856)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:340 (isocline: ic_enable_beep)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-340) · [Адаптер LMX: ui.lm2:11856](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11856)


<a id="method-capi_e8b4777b3c3a90ca"></a>
## `ic_enable_brace_insertion`

Включить автоматическую вставку скобок (включено по умолчанию).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `enable` | `native_bool` | Истина включает автоматическую вставку парных закрывающих скобок, ложь выключает. † |

**Тип результата LMX:** `native_bool`.

```c
bool ic_enable_brace_insertion ( bool enable )
```

**Нативный результат:** `bool`.

**Форма вызова [`ic_enable_brace_insertion`](../ui.lm2#L11876):**

```lm2
ui\terminal\isocline\ic_enable_brace_insertion(input_enable)
```

**Реализация C:** [isocline.c:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-300)

Источник: [isocline.h:395](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-395) · [Адаптер LMX: ui.lm2:11856](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11856) · [isocline.h:396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-396) · [Адаптер LMX: ui.lm2:11856](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11856)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:396 (isocline: ic_enable_brace_insertion)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-396) · [Адаптер LMX: ui.lm2:11856](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11856)


<a id="method-capi_15dd6f79bd8d6688"></a>
## `ic_enable_brace_matching`

Включить подсветку совпадающих фигурных скобок (и выделение несовпадающих фигурных скобок при ошибке).`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `enable` | `native_bool` | Истина включает визуальную подсветку парных скобок, ложь выключает. † |

**Тип результата LMX:** `native_bool`.

```c
bool ic_enable_brace_matching ( bool enable )
```

**Нативный результат:** `bool`.

**Форма вызова [`ic_enable_brace_matching`](../ui.lm2#L11882):**

```lm2
ui\terminal\isocline\ic_enable_brace_matching(input_enable)
```

**Реализация C:** [isocline.c:281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-281)

Источник: [isocline.h:388](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-388) · [Адаптер LMX: ui.lm2:11856](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11856) · [isocline.h:389](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-389) · [Адаптер LMX: ui.lm2:11856](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11856)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:389 (isocline: ic_enable_brace_matching)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-389) · [Адаптер LMX: ui.lm2:11856](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11856)


<a id="method-capi_24d07236d0cdd56d"></a>
## `ic_enable_color`

Отключите или включите цветной вывод (включено по умолчанию). Возвращает предыдущую настройку.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `enable` | `native_bool` | Истина включает цветной вывод терминала, ложь выключает. † |

**Тип результата LMX:** `native_bool`.

```c
bool ic_enable_color ( bool enable )
```

**Нативный результат:** `bool`.

**Форма вызова [`ic_enable_color`](../ui.lm2#L11888):**

```lm2
ui\terminal\isocline\ic_enable_color(input_enable)
```

<a id="worked-capi_24d07236d0cdd56d"></a>
**Пример на LMX · `ic_enable_color`**

Сохраним ответ `ic_enable_color` и отметим его в счётчике истинных ответов.

```lm2
int: matches := 0
native_bool: flag := ui\terminal\isocline\ic_enable_color(enable)
if: flag
    matches += 1
```

После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

**Реализация C:** [isocline.c:195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-195)

Источник: [isocline.h:342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-342) · [Адаптер LMX: ui.lm2:11856](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11856) · [isocline.h:344](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-344) · [Адаптер LMX: ui.lm2:11856](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11856)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:344 (isocline: ic_enable_color)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-344) · [Адаптер LMX: ui.lm2:11856](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11856)


<a id="method-capi_622cbac067f022e1"></a>
## `ic_enable_completion_preview`

Отключить или включить предварительный просмотр выбора завершения (включено по умолчанию). Возвращает предыдущий параметр.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `enable` | `native_bool` | Истина включает предпросмотр выбранного дополнения в редактируемой строке, ложь выключает. † |

**Тип результата LMX:** `native_bool`.

```c
bool ic_enable_completion_preview ( bool enable )
```

**Нативный результат:** `bool`.

**Форма вызова [`ic_enable_completion_preview`](../ui.lm2#L11894):**

```lm2
ui\terminal\isocline\ic_enable_completion_preview(input_enable)
```

**Реализация C:** [isocline.c:232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-232)

Источник: [isocline.h:355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-355) · [Адаптер LMX: ui.lm2:11856](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11856) · [isocline.h:357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-357) · [Адаптер LMX: ui.lm2:11856](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11856)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:357 (isocline: ic_enable_completion_preview)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-357) · [Адаптер LMX: ui.lm2:11856](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11856)


<a id="method-capi_2a95c471382a3a05"></a>
## `ic_enable_highlight`

Отключите или включите подсветку синтаксиса (включено по умолчанию). Это применяется независимо от того, был ли установлен callback подсветки синтаксиса (`ic_set_highlighter`). Возвращает предыдущую настройку.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `enable` | `native_bool` | Истина включает синтаксическую подсветку редактируемого ввода, ложь выключает. † |

**Тип результата LMX:** `native_bool`.

```c
bool ic_enable_highlight ( bool enable )
```

**Нативный результат:** `bool`.

**Форма вызова [`ic_enable_highlight`](../ui.lm2#L11901):**

```lm2
ui\terminal\isocline\ic_enable_highlight(input_enable)
```

**Реализация C:** [isocline.c:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-267)

Источник: [isocline.h:377](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-377) · [Адаптер LMX: ui.lm2:11856](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11856) · [isocline.h:380](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-380) · [Адаптер LMX: ui.lm2:11856](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11856)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:380 (isocline: ic_enable_highlight)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-380) · [Адаптер LMX: ui.lm2:11856](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11856)


<a id="method-capi_2322d43fc14d4e73"></a>
## `ic_enable_hint`

Отключить или включить подсказку (по умолчанию включено). Показывает встроенную подсказку, когда существует одно возможное завершение.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `enable` | `native_bool` | Истина включает подсказки дополнения внутри строки, ложь выключает. † |

**Тип результата LMX:** `native_bool`.

```c
bool ic_enable_hint ( bool enable )
```

**Результат:** предыдущую настройку.

**Форма вызова [`ic_enable_hint`](../ui.lm2#L11908):**

```lm2
ui\terminal\isocline\ic_enable_hint(input_enable)
```

<a id="worked-capi_2322d43fc14d4e73"></a>
**Пример на LMX · `ic_enable_hint`**

Сохраним ответ `ic_enable_hint` и отметим его в счётчике истинных ответов.

```lm2
int: matches := 0
native_bool: flag := ui\terminal\isocline\ic_enable_hint(enable)
if: flag
    matches += 1
```

После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

**Реализация C:** [isocline.c:246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-246)

Источник: [isocline.h:369](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-369) · [Адаптер LMX: ui.lm2:11856](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11856) · [isocline.h:372](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-372) · [Адаптер LMX: ui.lm2:11856](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11856)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:372 (isocline: ic_enable_hint)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-372) · [Адаптер LMX: ui.lm2:11856](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11856)


<a id="method-capi_a2e86ada4ec39d1c"></a>
## `ic_enable_history_duplicates`

Отключить или включить дублирование записей в истории (по умолчанию отключено). Возвращает предыдущую настройку.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `enable` | `native_bool` | Истина включает повторяющиеся записи истории команд, ложь выключает. † |

**Тип результата LMX:** `native_bool`.

```c
bool ic_enable_history_duplicates ( bool enable )
```

**Нативный результат:** `bool`.

**Форма вызова [`ic_enable_history_duplicates`](../ui.lm2#L11914):**

```lm2
ui\terminal\isocline\ic_enable_history_duplicates(input_enable)
```

<a id="worked-capi_a2e86ada4ec39d1c"></a>
**Пример на LMX · `ic_enable_history_duplicates`**

Сохраним ответ `ic_enable_history_duplicates` и отметим его в счётчике истинных ответов.

```lm2
int: matches := 0
native_bool: flag := ui\terminal\isocline\ic_enable_history_duplicates(enable)
if: flag
    matches += 1
```

После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

**Реализация C:** [isocline.c:200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-200)

Источник: [isocline.h:346](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-346) · [Адаптер LMX: ui.lm2:11856](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11856) · [isocline.h:348](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-348) · [Адаптер LMX: ui.lm2:11856](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11856)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:348 (isocline: ic_enable_history_duplicates)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-348) · [Адаптер LMX: ui.lm2:11856](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11856)


<a id="method-capi_dfc58e9acc2bffe6"></a>
## `ic_enable_inline_help`

Отключить или включить отображение коротких справочных сообщений для поиска по истории и т. д. (полная справка всегда отображается при нажатии F1, независимо от этой настройки)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `enable` | `native_bool` | Истина включает подсказки внутри строки для вариантов дополнения, ложь выключает. † |

**Тип результата LMX:** `native_bool`.

```c
bool ic_enable_inline_help ( bool enable )
```

**Результат:** предыдущую настройку.

**Форма вызова [`ic_enable_inline_help`](../ui.lm2#L11922):**

```lm2
ui\terminal\isocline\ic_enable_inline_help(input_enable)
```

**Реализация C:** [isocline.c:274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-274)

Источник: [isocline.h:364](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-364) · [Адаптер LMX: ui.lm2:11856](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11856) · [isocline.h:367](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-367) · [Адаптер LMX: ui.lm2:11856](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11856)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:367 (isocline: ic_enable_inline_help)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-367) · [Адаптер LMX: ui.lm2:11856](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11856)


<a id="method-capi_422d348f9b1d291d"></a>
## `ic_enable_multiline`

Отключите или включите многострочный ввод (включено по умолчанию). Возвращает предыдущую настройку.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `enable` | `native_bool` | Истина включает редактирование многострочного ввода, ложь выключает. † |

**Тип результата LMX:** `native_bool`.

```c
bool ic_enable_multiline ( bool enable )
```

**Нативный результат:** `bool`.

**Форма вызова [`ic_enable_multiline`](../ui.lm2#L11928):**

```lm2
ui\terminal\isocline\ic_enable_multiline(input_enable)
```

**Реализация C:** [isocline.c:183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-183)

Источник: [isocline.h:333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-333) · [Адаптер LMX: ui.lm2:11856](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11856) · [isocline.h:335](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-335) · [Адаптер LMX: ui.lm2:11856](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11856)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:335 (isocline: ic_enable_multiline)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-335) · [Адаптер LMX: ui.lm2:11856](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11856)


<a id="method-capi_98333dcc06c73619"></a>
## `ic_enable_multiline_indent`

Отключите или включите автоматическое определение строк продолжения при многострочном вводе, чтобы оно соответствовало первоначальному запросу. Возвращает предыдущую настройку.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `enable` | `native_bool` | Истина включает автоматический отступ строк продолжения, ложь выключает. † |

**Тип результата LMX:** `native_bool`.

```c
bool ic_enable_multiline_indent ( bool enable )
```

**Нативный результат:** `bool`.

**Форма вызова [`ic_enable_multiline_indent`](../ui.lm2#L11935):**

```lm2
ui\terminal\isocline\ic_enable_multiline_indent(input_enable)
```

**Реализация C:** [isocline.c:239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-239)

Источник: [isocline.h:359](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-359) · [Адаптер LMX: ui.lm2:11856](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11856) · [isocline.h:362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-362) · [Адаптер LMX: ui.lm2:11856](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11856)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:362 (isocline: ic_enable_multiline_indent)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-362) · [Адаптер LMX: ui.lm2:11856](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11856)


<a id="method-capi_687bed36b02f2175"></a>
## `ic_free`

Освободите потенциально пользовательский pointer выделения (в частности, результат, возвращаемый из `ic_readline`)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@` | Память, полученная функциями выделения либо чтения строки isocline, для освобождения. † |

```c
void ic_free ( void * p )
```

**Нативный результат:** `void`.

**Форма вызова [`ic_free`](../ui.lm2#L12054):**

```lm2
ui\terminal\isocline\ic_free(input_p)
```

<a id="worked-capi_687bed36b02f2175"></a>
**Пример на LMX · `ic_free`**

Завершим работу с ресурсом один раз, даже если до этого места можно дойти повторно.

```lm2
if: releasePending
    ui\terminal\isocline\ic_free(p)
    releasePending := 0
```

Владелец устанавливает `releasePending` после получения ресурса. Повторный проход с нулевым флагом пропустит вызов `ic_free`.

**Реализация C:** [isocline.c:334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-334)

Источник: [isocline.h:612](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-612) · [Адаптер LMX: ui.lm2:12049](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12049) · [isocline.h:613](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-613) · [Адаптер LMX: ui.lm2:12049](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12049)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:613 (isocline: ic_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-613) · [Адаптер LMX: ui.lm2:12049](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12049)


<a id="method-capi_5f0f01bf97f0d71a"></a>
## `ic_get_continuation_prompt_marker`

Получите текущий маркер приглашения продолжения.

### Аргументы

Без аргументов.

**Тип результата LMX:** `const: @char`.

```c
const char * ic_get_continuation_prompt_marker ( void )
```

**Нативный результат:** `const char *`.

**Форма вызова [`ic_get_continuation_prompt_marker`](../ui.lm2#L11972):**

```lm2
ui\terminal\isocline\ic_get_continuation_prompt_marker()
```

**Реализация C:** [isocline.c:173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-173)

Источник: [isocline.h:330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-330) · [Адаптер LMX: ui.lm2:11966](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11966) · [isocline.h:331](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-331) · [Адаптер LMX: ui.lm2:11966](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11966)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:331 (isocline: ic_get_continuation_prompt_marker)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-331) · [Адаптер LMX: ui.lm2:11966](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11966)


<a id="method-capi_2b0d81eabe873216"></a>
## `ic_get_prompt_marker`

Получите текущий маркер подсказки.

### Аргументы

Без аргументов.

**Тип результата LMX:** `const: @char`.

```c
const char * ic_get_prompt_marker ( void )
```

**Нативный результат:** `const char *`.

**Форма вызова [`ic_get_prompt_marker`](../ui.lm2#L11978):**

```lm2
ui\terminal\isocline\ic_get_prompt_marker()
```

**Реализация C:** [isocline.c:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-168)

Источник: [isocline.h:327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-327) · [Адаптер LMX: ui.lm2:11966](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11966) · [isocline.h:328](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-328) · [Адаптер LMX: ui.lm2:11966](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11966)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:328 (isocline: ic_get_prompt_marker)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-328) · [Адаптер LMX: ui.lm2:11966](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11966)


<a id="method-capi_997c2493e3e5d4c7"></a>
## `ic_has_completions`

Есть ли у нас уже какие-то доработки?

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cenv` | `const: @ic_completion_env_t` | Окружение дополнения с вводом, курсором, контекстом обработчика и собранными предложениями. † |

**Тип результата LMX:** `native_bool`.

```c
bool ic_has_completions ( const ic_completion_env_t * cenv )
```

**Нативный результат:** `bool`.

**Форма вызова [`ic_has_completions`](../ui.lm2#L12066):**

```lm2
ui\terminal\isocline\ic_has_completions(input_cenv)
```

<a id="worked-capi_997c2493e3e5d4c7"></a>
**Пример на LMX · `ic_has_completions`**

Сохраним ответ `ic_has_completions` и отметим его в счётчике истинных ответов.

```lm2
int: matches := 0
native_bool: flag := ui\terminal\isocline\ic_has_completions(cenv)
if: flag
    matches += 1
```

После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

**Реализация C:** [completions.c:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fcompletions.c&lang=ru#line-161)

Источник: [isocline.h:420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-420) · [Адаптер LMX: ui.lm2:12059](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12059) · [isocline.h:421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-421) · [Адаптер LMX: ui.lm2:12059](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12059)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:421 (isocline: ic_has_completions)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-421) · [Адаптер LMX: ui.lm2:12059](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12059)


<a id="method-capi_9741ce80f92e34e8"></a>
## `ic_highlight`

Установите стиль символов, начиная с позиции `pos`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `henv` | `@ic_highlight_env_t` | Окружение подсветки, связывающее стили участков с текущим редактируемым вводом. † |
| `pos` | `long` | Начальная позиция участка ввода, к которому применяется стиль. † |
| `count` | `long` | Число позиций ввода, охватываемых участком стиля. † |
| `style` | `const: @char` | Именованный стиль либо описание стиля для выбранного текста. † |

```c
void ic_highlight ( ic_highlight_env_t * henv , long pos , long count , const char * style )
```

**Нативный результат:** `void`.

**Форма вызова [`ic_highlight`](../ui.lm2#L11839):**

```lm2
ui\terminal\isocline\ic_highlight(input_henv input_pos input_count input_style)
```

**Реализация C:** [highlight.c:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fhighlight.c&lang=ru#line-106)

Источник: [isocline.h:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-283) · [Адаптер LMX: ui.lm2:11828](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11828) · [isocline.h:284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-284) · [Адаптер LMX: ui.lm2:11828](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11828)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:284 (isocline: ic_highlight)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-284) · [Адаптер LMX: ui.lm2:11828](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11828)


<a id="method-capi_d7f50b7bf1ecd77c"></a>
## `ic_highlight_formatted`

Экспериментально: Удобная function выделения с помощью bb-кодов. Может быть вызван в callback `ic_highlight_fun_t` для раскрашивания `input` с использованием предоставленного ввода `formatted`, который представляет собой стиль `input` с bb-кодами. Содержимое `formatted` без тегов bbcode должно точно соответствовать `input`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `henv` | `@ic_highlight_env_t` | Окружение подсветки, связывающее стили участков с текущим редактируемым вводом. † |
| `input` | `const: @char` | Исходный редактируемый текст, символы которого должны совпадать с форматированной версией после удаления тегов. † |
| `formatted` | `const: @char` | Тот же входной текст, снабжённый тегами стилей bbcode. † |

```c
void ic_highlight_formatted ( ic_highlight_env_t * henv , const char * input , const char * formatted )
```

**Нативный результат:** `void`.

**Форма вызова [`ic_highlight_formatted`](../ui.lm2#L11823):**

```lm2
ui\terminal\isocline\ic_highlight_formatted(input_henv input_input input_formatted)
```

**Реализация C:** [highlight.c:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fhighlight.c&lang=ru#line-111)

Источник: [isocline.h:290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-290) · [Адаптер LMX: ui.lm2:11811](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11811) · [isocline.h:294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-294) · [Адаптер LMX: ui.lm2:11811](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11811)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:294 (isocline: ic_highlight_formatted)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-294) · [Адаптер LMX: ui.lm2:11811](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11811)


<a id="method-capi_500d39e44a73e125"></a>
## `ic_history_add`

Добавить запись в историю

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `entry` | `const: @char` | Строка ввода, добавляемая в редактируемую историю команд. † |

```c
void ic_history_add ( const char * entry )
```

**Нативный результат:** `void`.

**Форма вызова [`ic_history_add`](../ui.lm2#L11200):**

```lm2
ui\terminal\isocline\ic_history_add(input_entry)
```

**Реализация C:** [isocline.c:215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-215)

Источник: [isocline.h:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-140) · [Адаптер LMX: ui.lm2:11195](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11195) · [isocline.h:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-141) · [Адаптер LMX: ui.lm2:11195](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11195)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:141 (isocline: ic_history_add)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-141) · [Адаптер LMX: ui.lm2:11195](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11195)


<a id="method-capi_abff5f08250e384c"></a>
## `ic_history_clear`

Очистите историю.

### Аргументы

Без аргументов.

```c
void ic_history_clear ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`ic_history_clear`](../ui.lm2#L12006):**

```lm2
ui\terminal\isocline\ic_history_clear()
```

**Реализация C:** [isocline.c:220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-220)

Источник: [isocline.h:137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-137) · [Адаптер LMX: ui.lm2:12001](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12001) · [isocline.h:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-138) · [Адаптер LMX: ui.lm2:12001](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12001)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:138 (isocline: ic_history_clear)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-138) · [Адаптер LMX: ui.lm2:12001](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12001)


<a id="method-capi_7421b425a9a54bdf"></a>
## `ic_history_remove_last`

Удалить последнюю запись в истории. Последний возвращенный ввод из ic_readline() автоматически добавляется в историю; эта function удаляет его.

### Аргументы

Без аргументов.

```c
void ic_history_remove_last ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`ic_history_remove_last`](../ui.lm2#L12013):**

```lm2
ui\terminal\isocline\ic_history_remove_last()
```

**Реализация C:** [isocline.c:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-210)

Источник: [isocline.h:133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-133) · [Адаптер LMX: ui.lm2:12001](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12001) · [isocline.h:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-135) · [Адаптер LMX: ui.lm2:12001](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12001)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:135 (isocline: ic_history_remove_last)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-135) · [Адаптер LMX: ui.lm2:12001](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12001)


<a id="method-capi_657f2b3320c8eced"></a>
## `ic_init_custom_alloc`

Инициализируйте с помощью пользовательских function распределения. Эту function следует вызывать как первую function в программе!

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `_malloc` | `@ic_malloc_fun_t` | Пользовательский обработчик выделения блока требуемого размера в байтах. † |
| `_realloc` | `@ic_realloc_fun_t` | Пользовательский обработчик изменения размера ранее выделенного блока. † |
| `_free` | `@ic_free_fun_t` | Пользовательский обработчик освобождения ранее выделенного блока. † |

```c
void ic_init_custom_alloc ( ic_malloc_fun_t * _malloc , ic_realloc_fun_t * _realloc , ic_free_fun_t * _free )
```

**Нативный результат:** `void`.

**Форма вызова `ic_init_custom_alloc`:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

Источник: [isocline.h:608](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-608) · [Описание LMX: text_hash_extra_isocline.lmx:90](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_isocline.lmx&lang=ru#line-90) · [isocline.h:610](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-610) · [Описание LMX: text_hash_extra_isocline.lmx:90](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_isocline.lmx&lang=ru#line-90)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:610 (isocline: ic_init_custom_alloc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-610) · [Описание LMX: text_hash_extra_isocline.lmx:90](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_isocline.lmx&lang=ru#line-90)


<a id="method-capi_bfb5c7eccd0dffdb"></a>
## `ic_is_token`

Удобство: если это начало token, верните длину. В противном случае верните 0.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `const: @char` | Текст, просматриваемый в поиске токена с заданной позиции. † |
| `pos` | `long` | Начальная позиция проверки совпадения токена. † |
| `is_token_char` | `@ic_is_char_class_fun_t` | Обработчик класса символов, определяющий принадлежность токену. † |

**Тип результата LMX:** `long`.

```c
long ic_is_token ( const char * s , long pos , ic_is_char_class_fun_t * is_token_char )
```

**Нативный результат:** `long`.

**Форма вызова [`ic_is_token`](../ui.lm2#L11531):**

```lm2
ui\terminal\isocline\ic_is_token(input_s input_pos input_is_token_char)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Удобство: если это начало token, возвращает длину (или <= 0, если не найден).

</details>

**Реализация C:** [stringbuf.c:1012](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=ru#line-1012)

Источник: [stringbuf.c:1011](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=ru#line-1011) · [isocline.h:492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-492) · [Адаптер LMX: ui.lm2:11521](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11521) · [isocline.h:493](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-493) · [Адаптер LMX: ui.lm2:11521](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11521)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:493 (isocline: ic_is_token)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-493) · [Адаптер LMX: ui.lm2:11521](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11521)


<a id="method-capi_641e05dcd89c8be1"></a>
## `ic_istarts_with`

Удобство: начинается ли string `s` с заданного `prefix`, игнорируя регистр (ascii)?

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `const: @char` | Текст, начальные символы которого сравниваются с префиксом. † |
| `prefix` | `const: @char` | Текст префикса для проверки начала входа. † |

**Тип результата LMX:** `native_bool`.

```c
bool ic_istarts_with ( const char * s , const char * prefix )
```

**Нативный результат:** `bool`.

**Форма вызова [`ic_istarts_with`](../ui.lm2#L11257):**

```lm2
ui\terminal\isocline\ic_istarts_with(input_s input_prefix)
```

**Реализация C:** [common.c:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fcommon.c&lang=ru#line-103)

Источник: [isocline.h:458](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-458) · [Адаптер LMX: ui.lm2:11249](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11249) · [isocline.h:459](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-459) · [Адаптер LMX: ui.lm2:11249](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11249)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:459 (isocline: ic_istarts_with)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-459) · [Адаптер LMX: ui.lm2:11249](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11249)


<a id="method-capi_5e2f6139bac65a1b"></a>
## `ic_malloc`

Выделить с помощью текущего memory allocator.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sz` | `size_t` | Число байтов, запрашиваемых у настроенного выделителя памяти. † |

**Тип результата LMX:** `@`.

```c
void * ic_malloc ( size_t sz )
```

**Нативный результат:** `void *`.

**Форма вызова [`ic_malloc`](../ui.lm2#L12095):**

```lm2
ui\terminal\isocline\ic_malloc(input_sz)
```

<a id="worked-capi_5e2f6139bac65a1b"></a>
**Пример на LMX · `ic_malloc`**

Сохраним адрес, возвращённый `ic_malloc`, и проверим его перед обращением к данным.

```lm2
@: address := ui\terminal\isocline\ic_malloc(sz)
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

**Реализация C:** [isocline.c:339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-339)

Источник: [isocline.h:615](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-615) · [Адаптер LMX: ui.lm2:12089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12089) · [isocline.h:616](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-616) · [Адаптер LMX: ui.lm2:12089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12089)

**По теме:** [DevDocs: malloc (связанная операция C)](https://devdocs.io/c/memory/malloc) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:616 (isocline: ic_malloc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-616) · [Адаптер LMX: ui.lm2:12089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12089)


<a id="method-capi_6ec3857fc0d04bd9"></a>
## `ic_match_any_token`

Удобство: совпадают ли какие-либо из указанных token? Гарантирует отсутствие совпадения префиксов или суффиксов и возвращает длину совпадения (в byte). Например. `ic_match_any_token("function",0,&ic_char_is_letter,{"fun","func",NULL})` возвращает 0. а `ic_match_any_token("func x",0,&ic_char_is_letter,{"fun","func",NULL})` возвращает 4.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `const: @char` | Текст, просматриваемый в поиске токена с заданной позиции. † |
| `pos` | `long` | Начальная позиция проверки совпадения токена. † |
| `is_token_char` | `@ic_is_char_class_fun_t` | Обработчик класса символов, определяющий принадлежность токену. † |
| `tokens` | `const: @@char` | Массив строк вариантов токенов, завершаемый нулевым указателем. † |

**Тип результата LMX:** `long`.

```c
long ic_match_any_token ( const char * s , long pos , ic_is_char_class_fun_t * is_token_char , const char * * tokens )
```

**Нативный результат:** `long`.

**Форма вызова [`ic_match_any_token`](../ui.lm2#L11569):**

```lm2
ui\terminal\isocline\ic_match_any_token(input_s input_pos input_is_token_char input_tokens)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Удобство: совпадают ли какие-либо из указанных token?
Гарантирует несовпадение префиксов или суффиксов и возвращает длину совпадения (в byte).
Гарантирует несовпадение префиксов или суффиксов.
Например. `ic_match_any_token("function",0,&ic_char_is_letter,{"fun","func",NULL})` возвращает 0.

</details>

**Реализация C:** [stringbuf.c:1045](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=ru#line-1045)

Источник: [stringbuf.c:1041](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=ru#line-1041) · [isocline.h:502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-502) · [Адаптер LMX: ui.lm2:11555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11555) · [isocline.h:506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-506) · [Адаптер LMX: ui.lm2:11555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11555)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:506 (isocline: ic_match_any_token)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-506) · [Адаптер LMX: ui.lm2:11555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11555)


<a id="method-capi_d6fdec3a5dc59fb4"></a>
## `ic_match_token`

Удобство: соответствует ли это указанному token? Гарантирует несовпадение префиксов или суффиксов и возвращает длину совпадения (в byte). Например. `ic_match_token("function",0,&ic_char_is_letter,"fun")` возвращает 0. а `ic_match_token("fun x",0,&ic_char_is_letter,"fun"})` возвращает 3.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `const: @char` | Текст, просматриваемый в поиске токена с заданной позиции. † |
| `pos` | `long` | Начальная позиция проверки совпадения токена. † |
| `is_token_char` | `@ic_is_char_class_fun_t` | Обработчик класса символов, определяющий принадлежность токену. † |
| `token` | `const: @char` | Текст токена для сравнения в выбранной позиции. † |

**Тип результата LMX:** `long`.

```c
long ic_match_token ( const char * s , long pos , ic_is_char_class_fun_t * is_token_char , const char * token )
```

**Нативный результат:** `long`.

**Форма вызова [`ic_match_token`](../ui.lm2#L11550):**

```lm2
ui\terminal\isocline\ic_match_token(input_s input_pos input_is_token_char input_token)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Удобство: соответствует ли это указанному token?
Гарантирует отсутствие совпадения префиксов или суффиксов и возвращает длину совпадения (в byte).
Например. `ic_match_token("function",0,&ic_char_is_letter,"fun")` возвращает 0.

</details>

**Реализация C:** [stringbuf.c:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=ru#line-1030)

Источник: [stringbuf.c:1027](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=ru#line-1027) · [isocline.h:495](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-495) · [Адаптер LMX: ui.lm2:11536](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11536) · [isocline.h:499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-499) · [Адаптер LMX: ui.lm2:11536](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11536)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:499 (isocline: ic_match_token)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-499) · [Адаптер LMX: ui.lm2:11536](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11536)


<a id="method-capi_9281e5076b28b044"></a>
## `ic_next_char`

Удобство: возвращает позицию следующей code point в string UTF-8  `s` из позиции `pos`. Возвращает `-1`, если `pos < 0` или `pos >= strlen(s)` (или другие ошибки).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `const: @char` | Текст UTF-8 для поиска соседней границы кодовой точки. † |
| `pos` | `long` | Текущее байтовое смещение, от которого ищется соседняя граница UTF-8. † |

**Тип результата LMX:** `long`.

```c
long ic_next_char ( const char * s , long pos )
```

**Нативный результат:** `long`.

**Форма вызова [`ic_next_char`](../ui.lm2#L11508):**

```lm2
ui\terminal\isocline\ic_next_char(input_s input_pos)
```

**Реализация C:** [stringbuf.c:926](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=ru#line-926)

Источник: [isocline.h:451](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-451) · [Адаптер LMX: ui.lm2:11499](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11499) · [isocline.h:453](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-453) · [Адаптер LMX: ui.lm2:11499](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11499)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:453 (isocline: ic_next_char)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-453) · [Адаптер LMX: ui.lm2:11499](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11499)

<a id="scenario-more_systems_isocline_utf8_positions"></a>
**Перемещаться по символам строки UTF-8**

В строке «Aé猫» кодовые точки занимают один, два и три байта. Попросим isocline найти границы следующего и предыдущего символа.

```lm3
include: "../bindings/ui.lm2"
include: "../bindings/standard.lm2"

MoreSystemsIsoclineUtf8Positions:
    return: int
    run:
        []char: text := "Aé猫"
        Standard\assert(ui\terminal\isocline\ic_next_char(@text[0] 0) = 1)
        Standard\assert(ui\terminal\isocline\ic_next_char(@text[0] 1) = 3)
        Standard\assert(ui\terminal\isocline\ic_next_char(@text[0] 3) = 6)
        Standard\assert(ui\terminal\isocline\ic_next_char(@text[0] 6) = -1)
        Standard\assert(ui\terminal\isocline\ic_prev_char(@text[0] 6) = 3)
        Standard\assert(ui\terminal\isocline\ic_prev_char(@text[0] 3) = 1)
        Standard\assert(ui\terminal\isocline\ic_prev_char(@text[0] 1) = 0)
        Standard\assert(ui\terminal\isocline\ic_prev_char(@text[0] 0) = -1)
        Standard\puts("UTF-8 boundaries = 0, 1, 3, 6")
        return: 0
```

Смещения вперёд равны 1, 3 и 6, назад — 3, 1 и 0. Попытка выйти за конец или начало возвращает −1.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_isocline_utf8_positions.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_isocline_utf8_positions.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_7bf81d9788fd6f6e"></a>
## `ic_prev_char`

------------------------------------------------------------- Строковые помощники -------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `const: @char` | Текст UTF-8 для поиска соседней границы кодовой точки. † |
| `pos` | `long` | Текущее байтовое смещение, от которого ищется соседняя граница UTF-8. † |

**Тип результата LMX:** `long`.

```c
long ic_prev_char ( const char * s , long pos )
```

**Нативный результат:** `long`.

**Форма вызова [`ic_prev_char`](../ui.lm2#L11516):**

```lm2
ui\terminal\isocline\ic_prev_char(input_s input_pos)
```

<a id="worked-capi_7bf81d9788fd6f6e"></a>
**Пример на LMX · `ic_prev_char`**

Сверим ответ `ic_prev_char` с контрольным значением `expected` того же типа.

```lm2
long: observed := ui\terminal\isocline\ic_prev_char(s pos)
int: matches := observed = expected
```

Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

**Реализация C:** [stringbuf.c:918](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=ru#line-918)

Источник: [stringbuf.c:914](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fstringbuf.c&lang=ru#line-914) · [isocline.h:449](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-449) · [Адаптер LMX: ui.lm2:11499](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11499)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:449 (isocline: ic_prev_char)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-449) · [Адаптер LMX: ui.lm2:11499](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11499)


<a id="method-capi_9da3a00da448844b"></a>
## `ic_print`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `const: @char` | Текст для записи в терминал. † |

```c
void ic_print ( const char * s )
```

**Нативный результат:** `void`.

**Форма вызова [`ic_print`](../ui.lm2#L11272):**

```lm2
ui\terminal\isocline\ic_print(input_s)
```

**Реализация C:** [isocline.c:123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-123)

Источник: [isocline.h:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-92) · [Адаптер LMX: ui.lm2:11268](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11268)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:92 (isocline: ic_print)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-92) · [Адаптер LMX: ui.lm2:11268](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11268)


<a id="method-capi_2e76b63a2d3af3e1"></a>
## `ic_printf`

Печать в формате с разметкой bbcode.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fmt` | `const: @char` | Строка формата, описывающая преобразование значений в текст или из текста. † |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

```c
void ic_printf ( const char * fmt , ... )
```

**Нативный результат:** `void`.

**Форма вызова `ic_printf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

<details>
<summary>Подробности из документации библиотеки</summary>

см.: ic_print()

</details>

**Реализация C:** [isocline.c:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-111)

Источник: [isocline.h:98](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-98) · [Описание LMX: text_hash_extra_isocline.lmx:101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_isocline.lmx&lang=ru#line-101) · [isocline.h:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-100) · [Описание LMX: text_hash_extra_isocline.lmx:101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_isocline.lmx&lang=ru#line-101)

**По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:100 (isocline: ic_printf)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-100) · [Описание LMX: text_hash_extra_isocline.lmx:101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_isocline.lmx&lang=ru#line-101)


<a id="method-capi_8622c71372dcb45a"></a>
## `ic_println`

Печать с разметкой bbcode, заканчивающейся новой строкой.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `const: @char` | Текст для записи в терминал. † |

```c
void ic_println ( const char * s )
```

**Нативный результат:** `void`.

**Форма вызова [`ic_println`](../ui.lm2#L11278):**

```lm2
ui\terminal\isocline\ic_println(input_s)
```

<a id="worked-capi_8622c71372dcb45a"></a>
**Пример на LMX · `ic_println`**

Посчитаем вызовы `ic_println` при обработке очередного элемента.

```lm2
if: hasItem
    ui\terminal\isocline\ic_println(s)
    calls += 1
```

Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

<details>
<summary>Подробности из документации библиотеки</summary>

см.: ic_print()

</details>

**Реализация C:** [isocline.c:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-128)

Источник: [isocline.h:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-94) · [Адаптер LMX: ui.lm2:11268](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11268) · [isocline.h:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-96) · [Адаптер LMX: ui.lm2:11268](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11268)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:96 (isocline: ic_println)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-96) · [Адаптер LMX: ui.lm2:11268](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11268)


<a id="method-capi_209ce23533dedb8d"></a>
## `ic_readline`

Прочитайте вводимые пользователем данные, используя широкие возможности редактирования.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `prompt_text` | `const: @char` | Текст подсказки может быть NULL по умолчанию (""). Отображаемое приглашение принимает вид `prompt_text`, за которым следует `prompt_marker` ("> ").. |

**Тип результата LMX:** `@char`.

```c
char * ic_readline ( const char * prompt_text )
```

**Результат:** в heap выделяются входные данные в случае успеха, которые вызывающей стороной должны быть `free`d.
Возвращает NULL в случае ошибки или если пользователь нажал ctrl+d или ctrl+c.

Если стандартный ввод (`stdin`) не имеет возможности редактирования (например, тупой терминал (например, `TERM`=`dumb`), , работающий в отладочной программе, канале или перенаправленном файле и т. д.), ввод считывается непосредственно из input stream до следующей строки без возможности редактирования.
См. также `ic_set_prompt_marker`(), `ic_style_def`().

**Форма вызова [`ic_readline`](../ui.lm2#L11235):**

```lm2
ui\terminal\isocline\ic_readline(input_prompt_text)
```

<a id="worked-capi_209ce23533dedb8d"></a>
**Пример на LMX · `ic_readline`**

Сохраним адрес, возвращённый `ic_readline`, и проверим его перед обращением к данным.

```lm2
@char: address := ui\terminal\isocline\ic_readline(prompt_text)
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

<details>
<summary>Подробности из документации библиотеки</summary>

см.: ic_set_prompt_marker(), ic_style_def()

</details>

**Реализация C:** [isocline.c:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-58)

Источник: [isocline.h:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-51) · [Адаптер LMX: ui.lm2:11223](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11223) · [isocline.h:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-64) · [Адаптер LMX: ui.lm2:11223](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11223)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:64 (isocline: ic_readline)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-64) · [Адаптер LMX: ui.lm2:11223](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11223)


<a id="method-capi_3452f8f3be11817e"></a>
## `ic_readline_ex`

------------------------------------------------------------ Линия чтения с временным заполнителем и маркером -------------------------------------------------------------

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `prompt_text` | `const: @char` | Текст приглашения перед редактируемой строкой ввода. † |
| `completer` | `@ic_completer_fun_t` | Обработчик вариантов дополнения этой строки ввода. † |
| `completer_arg` | `@` | Контекст приложения, передаваемый обработчику дополнения строки. † |
| `highlighter` | `@ic_highlight_fun_t` | Обработчик назначения синтаксических стилей редактируемому вводу. † |
| `highlighter_arg` | `@` | Контекст приложения, передаваемый обработчику подсветки строки. † |

**Тип результата LMX:** `@char`.

```c
char * ic_readline_ex ( const char * prompt_text , ic_completer_fun_t * completer , void * completer_arg , ic_highlight_fun_t * highlighter , void * highlighter_arg )
```

**Нативный результат:** `char *`.

**Форма вызова [`ic_readline_ex`](../ui.lm2#L11589):**

```lm2
ui\terminal\isocline\ic_readline_ex(input_prompt_text input_completer input_completer_arg input_highlighter input_highlighter_arg)
```

**Реализация C:** [isocline.c:459](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-459)

Источник: [isocline.c:455](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-455) · [isocline.h:309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-309) · [Адаптер LMX: ui.lm2:11574](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11574)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:309 (isocline: ic_readline_ex)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-309) · [Адаптер LMX: ui.lm2:11574](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11574)


<a id="method-capi_3393fa33dc42a126"></a>
## `ic_set_default_completer`

Установите обработчик завершения по умолчанию.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `completer` | `@ic_completer_fun_t` | function завершения |
| `arg` | `@` | argument передается в `completer.`. Может быть только одна function завершения по умолчанию, ее повторная установка отключает предыдущую. Первоначальный комплектатор использует `ic_complete_filename`. |

```c
void ic_set_default_completer ( ic_completer_fun_t * completer , void * arg )
```

**Нативный результат:** `void`.

**Форма вызова [`ic_set_default_completer`](../ui.lm2#L11647):**

```lm2
ui\terminal\isocline\ic_set_default_completer(input_completer input_arg)
```

**Реализация C:** [completions.c:291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fcompletions.c&lang=ru#line-291)

Источник: [isocline.h:167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-167) · [Адаптер LMX: ui.lm2:11639](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11639) · [isocline.h:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-172) · [Адаптер LMX: ui.lm2:11639](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11639)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:172 (isocline: ic_set_default_completer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-172) · [Адаптер LMX: ui.lm2:11639](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11639)


<a id="method-capi_8d62eb5031ab95ec"></a>
## `ic_set_default_highlighter`

Установите подсветку синтаксиса. Может быть только одна function выделения, повторная установка которой отключает предыдущую.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `highlighter` | `@ic_highlight_fun_t` | Обработчик назначения синтаксических стилей редактируемому вводу. † |
| `arg` | `@` | Контекст приложения, передаваемый обработчику подсветки по умолчанию. † |

```c
void ic_set_default_highlighter ( ic_highlight_fun_t * highlighter , void * arg )
```

**Нативный результат:** `void`.

**Форма вызова [`ic_set_default_highlighter`](../ui.lm2#L11851):**

```lm2
ui\terminal\isocline\ic_set_default_highlighter(input_highlighter input_arg)
```

**Реализация C:** [isocline.c:327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-327)

Источник: [isocline.h:279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-279) · [Адаптер LMX: ui.lm2:11844](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11844) · [isocline.h:281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-281) · [Адаптер LMX: ui.lm2:11844](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11844)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:281 (isocline: ic_set_default_highlighter)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-281) · [Адаптер LMX: ui.lm2:11844](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11844)


<a id="method-capi_92c9323cfd89adde"></a>
## `ic_set_hint_delay`

Установите задержку в миллисекундах перед отображением подсказки. Может быть нулевым. (500 мс по умолчанию).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `delay_ms` | `long` | Задержка в миллисекундах перед показом подсказки дополнения. † |

**Тип результата LMX:** `long`.

```c
long ic_set_hint_delay ( long delay_ms )
```

**Нативный результат:** `long`.

**Форма вызова [`ic_set_hint_delay`](../ui.lm2#L11402):**

```lm2
ui\terminal\isocline\ic_set_hint_delay(input_delay_ms)
```

**Реализация C:** [isocline.c:253](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-253)

Источник: [isocline.h:374](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-374) · [Адаптер LMX: ui.lm2:11396](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11396) · [isocline.h:375](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-375) · [Адаптер LMX: ui.lm2:11396](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11396)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:375 (isocline: ic_set_hint_delay)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-375) · [Адаптер LMX: ui.lm2:11396](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11396)


<a id="method-capi_614d49baf463b821"></a>
## `ic_set_history`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fname` | `const: @char` | Путь файла для сохранения истории команд либо ноль для хранения только в памяти. † |
| `max_entries` | `long` | Максимальное число сохраняемых записей истории команд. † |

```c
void ic_set_history ( const char * fname , long max_entries )
```

**Нативный результат:** `void`.

**Форма вызова [`ic_set_history`](../ui.lm2#L11426):**

```lm2
ui\terminal\isocline\ic_set_history(input_fname input_max_entries)
```

**Реализация C:** [isocline.c:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-205)

Источник: [isocline.h:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-131) · [Адаптер LMX: ui.lm2:11420](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11420)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:131 (isocline: ic_set_history)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-131) · [Адаптер LMX: ui.lm2:11420](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11420)


<a id="method-capi_a50a297a2d4013fe"></a>
## `ic_set_insertion_braces`

Установите соответствующие пары скобок для автоматической вставки. Передайте `NULL` для `()[]{}\"\"''` по умолчанию.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `brace_pairs` | `const: @char` | Парные открывающие и закрывающие символы для автоматической вставки либо поиска пары. † |

```c
void ic_set_insertion_braces ( const char * brace_pairs )
```

**Нативный результат:** `void`.

**Форма вызова [`ic_set_insertion_braces`](../ui.lm2#L11185):**

```lm2
ui\terminal\isocline\ic_set_insertion_braces(input_brace_pairs)
```

**Реализация C:** [isocline.c:307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-307)

Источник: [isocline.h:398](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-398) · [Адаптер LMX: ui.lm2:11180](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11180) · [isocline.h:400](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-400) · [Адаптер LMX: ui.lm2:11180](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11180)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:400 (isocline: ic_set_insertion_braces)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-400) · [Адаптер LMX: ui.lm2:11180](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11180)


<a id="method-capi_80a212c5dc28c113"></a>
## `ic_set_matching_braces`

Установите соответствующие пары скобок. Передайте `NULL` для `"()[]{}"` по умолчанию.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `brace_pairs` | `const: @char` | Парные открывающие и закрывающие символы для автоматической вставки либо поиска пары. † |

```c
void ic_set_matching_braces ( const char * brace_pairs )
```

**Нативный результат:** `void`.

**Форма вызова [`ic_set_matching_braces`](../ui.lm2#L11191):**

```lm2
ui\terminal\isocline\ic_set_matching_braces(input_brace_pairs)
```

**Реализация C:** [isocline.c:288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-288)

Источник: [isocline.h:391](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-391) · [Адаптер LMX: ui.lm2:11180](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11180) · [isocline.h:393](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-393) · [Адаптер LMX: ui.lm2:11180](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11180)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:393 (isocline: ic_set_matching_braces)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-393) · [Адаптер LMX: ui.lm2:11180](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11180)


<a id="method-capi_d8d999215646486a"></a>
## `ic_set_prompt_marker`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `prompt_marker` | `const: @char` | Маркер, показываемый с приглашением первой строки ввода. † |
| `continuation_prompt_marker` | `const: @char` | Маркер продолжения строк многострочного ввода. † |

```c
void ic_set_prompt_marker ( const char * prompt_marker , const char * continuation_prompt_marker )
```

**Нативный результат:** `void`.

**Форма вызова [`ic_set_prompt_marker`](../ui.lm2#L11219):**

```lm2
ui\terminal\isocline\ic_set_prompt_marker(input_prompt_marker input_continuation_prompt_marker)
```

**Реализация C:** [isocline.c:178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-178)

Источник: [isocline.h:325](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-325) · [Адаптер LMX: ui.lm2:11213](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11213)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:325 (isocline: ic_set_prompt_marker)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-325) · [Адаптер LMX: ui.lm2:11213](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11213)


<a id="method-capi_6c5fcf7acf42bfcd"></a>
## `ic_set_tty_esc_delay`

Установите задержку в миллисекундах для чтения escape-последовательностей, чтобы отличить одиночный ESC от начала escape-последовательности. По умолчанию установлено значение 100 мс и 10 мс, но оно может быть увеличено при работе с очень медленными терминалами.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `initial_delay_ms` | `long` | Тайм-аут в миллисекундах после начального байта Escape при ожидании последовательности клавиши терминала. † |
| `followup_delay_ms` | `long` | Тайм-аут в миллисекундах для последующих байтов управляющей последовательности терминала. † |

```c
void ic_set_tty_esc_delay ( long initial_delay_ms , long followup_delay_ms )
```

**Нативный результат:** `void`.

**Форма вызова [`ic_set_tty_esc_delay`](../ui.lm2#L11415):**

```lm2
ui\terminal\isocline\ic_set_tty_esc_delay(input_initial_delay_ms input_followup_delay_ms)
```

**Реализация C:** [isocline.c:260](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-260)

Источник: [isocline.h:383](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-383) · [Адаптер LMX: ui.lm2:11406](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11406) · [isocline.h:386](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-386) · [Адаптер LMX: ui.lm2:11406](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11406)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:386 (isocline: ic_set_tty_esc_delay)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-386) · [Адаптер LMX: ui.lm2:11406](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11406)


<a id="method-capi_687d1351069a49c0"></a>
## `ic_starts_with`

Удобство: string `s` начинается с заданного `prefix`?

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `const: @char` | Текст, начальные символы которого сравниваются с префиксом. † |
| `prefix` | `const: @char` | Текст префикса для проверки начала входа. † |

**Тип результата LMX:** `native_bool`.

```c
bool ic_starts_with ( const char * s , const char * prefix )
```

**Нативный результат:** `bool`.

**Форма вызова [`ic_starts_with`](../ui.lm2#L11264):**

```lm2
ui\terminal\isocline\ic_starts_with(input_s input_prefix)
```

<details>
<summary>Подробности из документации библиотеки</summary>

------------------------------------------------------------- Сопоставление string
-------------------------------------------------------------

</details>

**Реализация C:** [common.c:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fcommon.c&lang=ru#line-80)

Источник: [common.c:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fcommon.c&lang=ru#line-76) · [isocline.h:455](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-455) · [Адаптер LMX: ui.lm2:11249](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11249) · [isocline.h:456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-456) · [Адаптер LMX: ui.lm2:11249](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11249)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:456 (isocline: ic_starts_with)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-456) · [Адаптер LMX: ui.lm2:11249](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11249)


<a id="method-capi_5c9430ea973b3a65"></a>
## `ic_stop_completing`

Достаточно ли у нас уже завершенных проектов и стоит ли нам возвращаться, если это возможно? (для улучшения задержки)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cenv` | `const: @ic_completion_env_t` | Окружение дополнения с вводом, курсором, контекстом обработчика и собранными предложениями. † |

**Тип результата LMX:** `native_bool`.

```c
bool ic_stop_completing ( const ic_completion_env_t * cenv )
```

**Нативный результат:** `bool`.

**Форма вызова [`ic_stop_completing`](../ui.lm2#L12073):**

```lm2
ui\terminal\isocline\ic_stop_completing(input_cenv)
```

<a id="worked-capi_5c9430ea973b3a65"></a>
**Пример на LMX · `ic_stop_completing`**

Сохраним ответ `ic_stop_completing` и отметим его в счётчике истинных ответов.

```lm2
int: matches := 0
native_bool: flag := ui\terminal\isocline\ic_stop_completing(cenv)
if: flag
    matches += 1
```

После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

**Реализация C:** [completions.c:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fcompletions.c&lang=ru#line-165)

Источник: [isocline.h:423](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-423) · [Адаптер LMX: ui.lm2:12059](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12059) · [isocline.h:424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-424) · [Адаптер LMX: ui.lm2:12059](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12059)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:424 (isocline: ic_stop_completing)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-424) · [Адаптер LMX: ui.lm2:12059](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12059)


<a id="method-capi_cbe84f70431e3246"></a>
## `ic_strdup`

Дублируйте string, используя текущий memory allocator.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `const: @char` | Строка с завершающим нулём, копируемая настроенным выделителем isocline. † |

**Тип результата LMX:** `const: @char`.

```c
const char * ic_strdup ( const char * s )
```

**Нативный результат:** `const char *`.

**Форма вызова [`ic_strdup`](../ui.lm2#L11245):**

```lm2
ui\terminal\isocline\ic_strdup(input_s)
```

**Реализация C:** [isocline.c:344](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-344)

Источник: [isocline.h:618](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-618) · [Адаптер LMX: ui.lm2:11239](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11239) · [isocline.h:619](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-619) · [Адаптер LMX: ui.lm2:11239](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11239)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:619 (isocline: ic_strdup)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-619) · [Адаптер LMX: ui.lm2:11239](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11239)


<a id="method-capi_38e0ba10921e93bd"></a>
## `ic_style_close`

Покончить с глобальным стилем.

### Аргументы

Без аргументов.

```c
void ic_style_close ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`ic_style_close`](../ui.lm2#L12019):**

```lm2
ui\terminal\isocline\ic_style_close()
```

<a id="worked-capi_38e0ba10921e93bd"></a>
**Пример на LMX · `ic_style_close`**

Завершим работу с ресурсом один раз, даже если до этого места можно дойти повторно.

```lm2
if: releasePending
    ui\terminal\isocline\ic_style_close()
    releasePending := 0
```

Владелец устанавливает `releasePending` после получения ресурса. Повторный проход с нулевым флагом пропустит вызов `ic_style_close`.

**Реализация C:** [isocline.c:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-143)

Источник: [isocline.h:116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-116) · [Адаптер LMX: ui.lm2:12001](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12001) · [isocline.h:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-117) · [Адаптер LMX: ui.lm2:12001](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12001)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:117 (isocline: ic_style_close)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-117) · [Адаптер LMX: ui.lm2:12001](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12001)


<a id="method-capi_5f3f2441b053e3a5"></a>
## `ic_style_def`

Определите или переопределите стиль.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style_name` | `const: @char` | Название стиля. |
| `fmt` | `const: @char` | string `fmt` является содержимым тега и может содержать другие стили. Это очень полезно для оформления вывода программы путем назначения стандартных стилей, таких как `em` или `warning` и т. д. |

```c
void ic_style_def ( const char * style_name , const char * fmt )
```

**Нативный результат:** `void`.

**Форма вызова [`ic_style_def`](../ui.lm2#L11302):**

```lm2
ui\terminal\isocline\ic_style_def(input_style_name input_fmt)
```

**Реализация C:** [isocline.c:133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-133)

Источник: [isocline.h:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-106) · [Адаптер LMX: ui.lm2:11294](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11294) · [isocline.h:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-111) · [Адаптер LMX: ui.lm2:11294](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11294)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:111 (isocline: ic_style_def)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-111) · [Адаптер LMX: ui.lm2:11294](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11294)


<a id="method-capi_b111cd99f579832a"></a>
## `ic_style_open`

Запустите глобальный стиль, который сбрасывается только при вызове соответствующего ic_style_close().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fmt` | `const: @char` | Описание стиля, открываемого для последующего форматированного текста. † |

```c
void ic_style_open ( const char * fmt )
```

**Нативный результат:** `void`.

**Форма вызова [`ic_style_open`](../ui.lm2#L11209):**

```lm2
ui\terminal\isocline\ic_style_open(input_fmt)
```

<a id="worked-capi_b111cd99f579832a"></a>
**Пример на LMX · `ic_style_open`**

Посчитаем вызовы `ic_style_open` при обработке очередного элемента.

```lm2
if: hasItem
    ui\terminal\isocline\ic_style_open(fmt)
    calls += 1
```

Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

**Реализация C:** [isocline.c:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-138)

Источник: [isocline.h:113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-113) · [Адаптер LMX: ui.lm2:11204](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11204) · [isocline.h:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-114) · [Адаптер LMX: ui.lm2:11204](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11204)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:114 (isocline: ic_style_open)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-114) · [Адаптер LMX: ui.lm2:11204](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11204)


<a id="method-capi_28cc46224cff211a"></a>
## `ic_term_bold`

Установите атрибут текста полужирным шрифтом.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `enable` | `native_bool` | Истина включает полужирный текст, ложь выключает. † |

```c
void ic_term_bold ( bool enable )
```

**Нативный результат:** `void`.

**Форма вызова [`ic_term_bold`](../ui.lm2#L11944):**

```lm2
ui\terminal\isocline\ic_term_bold(input_enable)
```

**Реализация C:** [isocline.c:420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-420)

Источник: [isocline.h:548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-548) · [Адаптер LMX: ui.lm2:11939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11939) · [isocline.h:549](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:11939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11939)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:549 (isocline: ic_term_bold)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-549) · [Адаптер LMX: ui.lm2:11939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11939)


<a id="method-capi_3006fe08e240fc02"></a>
## `ic_term_color_ansi`

Установите для атрибута текста index цветовой палитры ansi между 0 и 255 (или 256 для цвета ANSI "default" ). (автоматическое сопоставление с меньшей палитрой, если не поддерживается)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `foreground` | `native_bool` | Истина выбирает цвет символов, ложь выбирает цвет фона. † |
| `color` | `int` | Индекс цвета палитры терминала ANSI. † |

```c
void ic_term_color_ansi ( bool foreground , int color )
```

**Нативный результат:** `void`.

**Форма вызова [`ic_term_color_ansi`](../ui.lm2#L11621):**

```lm2
ui\terminal\isocline\ic_term_color_ansi(input_foreground input_color)
```

**Реализация C:** [isocline.c:440](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-440)

Источник: [isocline.h:560](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-560) · [Адаптер LMX: ui.lm2:11613](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11613) · [isocline.h:562](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-562) · [Адаптер LMX: ui.lm2:11613](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11613)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:562 (isocline: ic_term_color_ansi)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-562) · [Адаптер LMX: ui.lm2:11613](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11613)


<a id="method-capi_e466eb5c034acf7b"></a>
## `ic_term_color_rgb`

Установите текстовый атрибут на цвет 24-bit RGB (между `0x000000` и `0xFFFFFF`). (автоматическое сопоставление с меньшей палитрой, если не поддерживается)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `foreground` | `native_bool` | Истина выбирает цвет символов, ложь выбирает цвет фона. † |
| `color` | `uint32_t` | Цвет RGB, упакованный в 24-битное значение. † |

```c
void ic_term_color_rgb ( bool foreground , uint32_t color )
```

**Нативный результат:** `void`.

**Форма вызова [`ic_term_color_rgb`](../ui.lm2#L11634):**

```lm2
ui\terminal\isocline\ic_term_color_rgb(input_foreground input_color)
```

**Реализация C:** [isocline.c:447](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-447)

Источник: [isocline.h:564](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-564) · [Адаптер LMX: ui.lm2:11626](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11626) · [isocline.h:566](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-566) · [Адаптер LMX: ui.lm2:11626](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11626)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:566 (isocline: ic_term_color_rgb)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-566) · [Адаптер LMX: ui.lm2:11626](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11626)


<a id="method-capi_e446d263db9c2f4d"></a>
## `ic_term_done`

Вызовите это, когда закончите с function терминала.

### Аргументы

Без аргументов.

```c
void ic_term_done ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`ic_term_done`](../ui.lm2#L12025):**

```lm2
ui\terminal\isocline\ic_term_done()
```

**Реализация C:** [isocline.c:365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-365)

Источник: [isocline.h:524](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-524) · [Адаптер LMX: ui.lm2:12001](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12001) · [isocline.h:525](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-525) · [Адаптер LMX: ui.lm2:12001](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12001)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:525 (isocline: ic_term_done)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-525) · [Адаптер LMX: ui.lm2:12001](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12001)


<a id="method-capi_a173d8b3151bc214"></a>
## `ic_term_flush`

Промойте выход терминала. (также происходит автоматически с символами новой строки ('\n')).

### Аргументы

Без аргументов.

```c
void ic_term_flush ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`ic_term_flush`](../ui.lm2#L12031):**

```lm2
ui\terminal\isocline\ic_term_flush()
```

**Реализация C:** [isocline.c:371](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-371)

Источник: [isocline.h:527](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-527) · [Адаптер LMX: ui.lm2:12001](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12001) · [isocline.h:529](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-529) · [Адаптер LMX: ui.lm2:12001](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12001)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:529 (isocline: ic_term_flush)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-529) · [Адаптер LMX: ui.lm2:12001](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12001)


<a id="method-capi_fbf6ed1ab4f53088"></a>
## `ic_term_get_color_bits`

Получите палитру, используемую терминалом: обычно она инициализируется из переменной среды COLORTERM. Возможные значения COLORTERM для каждой палитры указаны в скобках.

### Аргументы

Без аргументов.

**Тип результата LMX:** `int`.

```c
int ic_term_get_color_bits ( void )
```

**Нативный результат:** `int`.

**Форма вызова [`ic_term_get_color_bits`](../ui.lm2#L11988):**

```lm2
ui\terminal\isocline\ic_term_get_color_bits()
```

<details>
<summary>Подробности из документации библиотеки</summary>

- 1: монохромный terminal (`monochrome`)
- 3: старый ANSI terminal с 8 цветами; bold используется для ярких цветов (`8color`/`3bit`)
- 4: обычный ANSI terminal с 16 цветами.     (`16color`/`4bit`)
- 8: terminal с палитрой ANSI из 256 цветов.     (`256color`/`8bit`)
- 24: true-color terminal с полным набором RGB цветов. (`truecolor`/`24bit`/`direct`)

</details>

**Реализация C:** [isocline.c:414](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-414)

Источник: [isocline.h:571](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-571) · [Адаптер LMX: ui.lm2:11981](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11981) · [isocline.h:580](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-580) · [Адаптер LMX: ui.lm2:11981](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11981)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:580 (isocline: ic_term_get_color_bits)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-580) · [Адаптер LMX: ui.lm2:11981](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11981)


<a id="method-capi_3957c08faa95c2f2"></a>
## `ic_term_init`

------------------------------------------------------------ Терминал -------------------------------------------------------------

### Аргументы

Без аргументов.

```c
void ic_term_init ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`ic_term_init`](../ui.lm2#L12038):**

```lm2
ui\terminal\isocline\ic_term_init()
```

**Реализация C:** [isocline.c:359](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-359)

Источник: [isocline.c:355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-355) · [isocline.h:522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-522) · [Адаптер LMX: ui.lm2:12001](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12001)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:522 (isocline: ic_term_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-522) · [Адаптер LMX: ui.lm2:12001](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12001)


<a id="method-capi_29f3f8112c79c04e"></a>
## `ic_term_italic`

Установите для атрибута текста курсив.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `enable` | `native_bool` | Истина включает курсив, ложь выключает. † |

```c
void ic_term_italic ( bool enable )
```

**Нативный результат:** `void`.

**Форма вызова [`ic_term_italic`](../ui.lm2#L11950):**

```lm2
ui\terminal\isocline\ic_term_italic(input_enable)
```

**Реализация C:** [isocline.c:430](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-430)

Источник: [isocline.h:554](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-554) · [Адаптер LMX: ui.lm2:11939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11939) · [isocline.h:555](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-555) · [Адаптер LMX: ui.lm2:11939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11939)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:555 (isocline: ic_term_italic)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-555) · [Адаптер LMX: ui.lm2:11939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11939)


<a id="method-capi_fd31b148a34a0d13"></a>
## `ic_term_reset`

Сбросьте атрибуты текста.

### Аргументы

Без аргументов.

```c
void ic_term_reset ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`ic_term_reset`](../ui.lm2#L12044):**

```lm2
ui\terminal\isocline\ic_term_reset()
```

**Реализация C:** [isocline.c:402](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-402)

Источник: [isocline.h:568](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-568) · [Адаптер LMX: ui.lm2:12001](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12001) · [isocline.h:569](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-569) · [Адаптер LMX: ui.lm2:12001](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12001)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:569 (isocline: ic_term_reset)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-569) · [Адаптер LMX: ui.lm2:12001](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-12001)


<a id="method-capi_e1e6569a5de43718"></a>
## `ic_term_reverse`

Установите текстовый атрибут для обратного видео.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `enable` | `native_bool` | Истина включает обмен цветов текста и фона, ложь выключает. † |

```c
void ic_term_reverse ( bool enable )
```

**Нативный результат:** `void`.

**Форма вызова [`ic_term_reverse`](../ui.lm2#L11956):**

```lm2
ui\terminal\isocline\ic_term_reverse(input_enable)
```

**Реализация C:** [isocline.c:435](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-435)

Источник: [isocline.h:557](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-557) · [Адаптер LMX: ui.lm2:11939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11939) · [isocline.h:558](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-558) · [Адаптер LMX: ui.lm2:11939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11939)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:558 (isocline: ic_term_reverse)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-558) · [Адаптер LMX: ui.lm2:11939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11939)


<a id="method-capi_9f547aee30db0611"></a>
## `ic_term_style`

Установите атрибуты текста из стиля.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `style` | `const: @char` | Именованный стиль либо описание стиля для выбранного текста. † |

```c
void ic_term_style ( const char * style )
```

**Нативный результат:** `void`.

**Форма вызова [`ic_term_style`](../ui.lm2#L11311):**

```lm2
ui\terminal\isocline\ic_term_style(input_style)
```

**Реализация C:** [isocline.c:408](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-408)

Источник: [isocline.h:545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-545) · [Адаптер LMX: ui.lm2:11306](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11306) · [isocline.h:546](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-546) · [Адаптер LMX: ui.lm2:11306](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11306)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:546 (isocline: ic_term_style)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-546) · [Адаптер LMX: ui.lm2:11306](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11306)


<a id="method-capi_726446a333202550"></a>
## `ic_term_underline`

Установите для атрибута текста значение подчеркивания.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `enable` | `native_bool` | Истина включает подчёркнутый текст, ложь выключает. † |

```c
void ic_term_underline ( bool enable )
```

**Нативный результат:** `void`.

**Форма вызова [`ic_term_underline`](../ui.lm2#L11962):**

```lm2
ui\terminal\isocline\ic_term_underline(input_enable)
```

**Реализация C:** [isocline.c:425](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-425)

Источник: [isocline.h:551](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-551) · [Адаптер LMX: ui.lm2:11939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11939) · [isocline.h:552](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-552) · [Адаптер LMX: ui.lm2:11939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11939)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:552 (isocline: ic_term_underline)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-552) · [Адаптер LMX: ui.lm2:11939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11939)


<a id="method-capi_642ef950c2bf7970"></a>
## `ic_term_vwritef`

Запишите форматированную string в консоль.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fmt` | `const: @char` | Строка формата для построения вывода терминала. † |
| `args` | `va_list` | Нативный список аргументов переменной длины, используемый операцией. † |

```c
void ic_term_vwritef ( const char * fmt , va_list args )
```

**Нативный результат:** `void`.

**Форма вызова [`ic_term_vwritef`](../ui.lm2#L11601):**

```lm2
ui\terminal\isocline\ic_term_vwritef(input_fmt input_args)
```

**Реализация C:** [isocline.c:396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-396)

Источник: [isocline.h:542](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-542) · [Адаптер LMX: ui.lm2:11594](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11594) · [isocline.h:543](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-543) · [Адаптер LMX: ui.lm2:11594](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11594)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:543 (isocline: ic_term_vwritef)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-543) · [Адаптер LMX: ui.lm2:11594](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11594)


<a id="method-capi_4b36eaa0e0460bc7"></a>
## `ic_term_write`

Запишите string в консоль (и обработайте escape-последовательности CSI).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `const: @char` | Текст для записи в терминал. † |

```c
void ic_term_write ( const char * s )
```

**Нативный результат:** `void`.

**Форма вызова [`ic_term_write`](../ui.lm2#L11284):**

```lm2
ui\terminal\isocline\ic_term_write(input_s)
```

**Реализация C:** [isocline.c:377](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-377)

Источник: [isocline.h:531](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-531) · [Адаптер LMX: ui.lm2:11268](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11268) · [isocline.h:532](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-532) · [Адаптер LMX: ui.lm2:11268](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11268)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:532 (isocline: ic_term_write)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-532) · [Адаптер LMX: ui.lm2:11268](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11268)


<a id="method-capi_e01127a75d27b729"></a>
## `ic_term_writef`

Запишите форматированную string в консоль. (и обрабатывать escape-последовательности CSI)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fmt` | `const: @char` | Строка формата для построения вывода терминала. † |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

```c
void ic_term_writef ( const char * fmt , ... )
```

**Нативный результат:** `void`.

**Форма вызова `ic_term_writef`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [isocline.c:389](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-389)

Источник: [isocline.h:538](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-538) · [Описание LMX: text_hash_extra_isocline.lmx:134](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_isocline.lmx&lang=ru#line-134) · [isocline.h:540](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-540) · [Описание LMX: text_hash_extra_isocline.lmx:134](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_isocline.lmx&lang=ru#line-134)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:540 (isocline: ic_term_writef)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-540) · [Описание LMX: text_hash_extra_isocline.lmx:134](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_isocline.lmx&lang=ru#line-134)


<a id="method-capi_1e4f6762a2e26e9d"></a>
## `ic_term_writeln`

Напишите string в консоль и завершите ее новой string (и обработайте escape-последовательности CSI).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `const: @char` | Текст для записи в терминал. † |

```c
void ic_term_writeln ( const char * s )
```

**Нативный результат:** `void`.

**Форма вызова [`ic_term_writeln`](../ui.lm2#L11290):**

```lm2
ui\terminal\isocline\ic_term_writeln(input_s)
```

**Реализация C:** [isocline.c:383](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-383)

Источник: [isocline.h:534](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-534) · [Адаптер LMX: ui.lm2:11268](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11268) · [isocline.h:536](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-536) · [Адаптер LMX: ui.lm2:11268](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11268)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:536 (isocline: ic_term_writeln)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-536) · [Адаптер LMX: ui.lm2:11268](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11268)


<a id="method-capi_204c76298c197590"></a>
## `ic_vprintf`

Печать в формате с разметкой bbcode.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fmt` | `const: @char` | Строка формата, описывающая преобразование значений в текст или из текста. † |
| `args` | `va_list` | Нативный список аргументов переменной длины, используемый операцией. † |

```c
void ic_vprintf ( const char * fmt , va_list args )
```

**Нативный результат:** `void`.

**Форма вызова [`ic_vprintf`](../ui.lm2#L11608):**

```lm2
ui\terminal\isocline\ic_vprintf(input_fmt input_args)
```

<details>
<summary>Подробности из документации библиотеки</summary>

см.: ic_print

</details>

**Реализация C:** [isocline.c:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Fsrc%2Fisocline.c&lang=ru#line-118)

Источник: [isocline.h:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-102) · [Адаптер LMX: ui.lm2:11594](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11594) · [isocline.h:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-104) · [Адаптер LMX: ui.lm2:11594](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11594)

**По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Интерфейс командной строки](https://ru.wikipedia.org/wiki/%D0%98%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81_%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%BD%D0%BE%D0%B9_%D1%81%D1%82%D1%80%D0%BE%D0%BA%D0%B8) · [Исходник C: isocline.h:104 (isocline: ic_vprintf)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fisocline%2Finclude%2Fisocline.h&lang=ru#line-104) · [Адаптер LMX: ui.lm2:11594](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fui.lm2&lang=ru#line-11594)
