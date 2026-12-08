# extras:tiny_regex_c — справка по методам

Закреплённая версия исходников: `pinned upstream HEAD`. Лицензия: Unlicense.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени аргумента, его типу и контексту функции; источники приведены у соответствующей функции.

<a id="method-capi_857e86208a906625"></a>
## `re_compile`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pattern` | `const_char_ptr` | Исходный текст регулярного выражения для компиляции либо сопоставления с входом. † |

**Тип результата LMX:** `re_t`.

```c
re_t re_compile ( const char * pattern )
```

Скомпилируйте шаблон string регулярного выражения в array regex_t.

**Нативный результат:** `re_t`.

**Форма вызова [`re_compile`](../text.lm2#L9574):**

```lm2
text\tiny_regex_c\re_compile(input_pattern)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [re.c:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftiny_regex_c%2Fre.c&lang=ru#line-109)

Источник: [re.h:49](https://github.com/kokke/tiny-regex-c/blob/f2632c6d9ed25272987471cdb8b70395c2460bdb/re.h#L49) · [re.h:50](https://github.com/kokke/tiny-regex-c/blob/f2632c6d9ed25272987471cdb8b70395c2460bdb/re.h#L50)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Регулярные выражения](https://ru.wikipedia.org/wiki/%D0%A0%D0%B5%D0%B3%D1%83%D0%BB%D1%8F%D1%80%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%80%D0%B0%D0%B6%D0%B5%D0%BD%D0%B8%D1%8F) · [Репозиторий: tiny_regex_c: re_compile](https://github.com/kokke/tiny-regex-c/blob/f2632c6d9ed25272987471cdb8b70395c2460bdb/re.h#L50)


<a id="method-capi_25f09bf8f4ed9160"></a>
## `re_match`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pattern` | `const_char_ptr` | Исходный текст регулярного выражения для компиляции либо сопоставления с входом. † |
| `text` | `const_char_ptr` | Символьные данные, обрабатываемые текстовой операцией. † |
| `matchlength` | `@int` | Принимает длину совпавшей входной подстроки в байтах. † |

**Тип результата LMX:** `int`.

```c
int re_match ( const char * pattern , const char * text , int * matchlength )
```

Найдите совпадения с шаблоном txt внутри текста (сначала скомпилируется автоматически).

Публичные function:

**Нативный результат:** `int`.

**Форма вызова [`re_match`](../text.lm2#L9589):**

```lm2
text\tiny_regex_c\re_match(input_pattern input_text input_matchlength)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [re.c:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftiny_regex_c%2Fre.c&lang=ru#line-73)

Источник: [re.c:72](https://github.com/kokke/tiny-regex-c/blob/f2632c6d9ed25272987471cdb8b70395c2460bdb/re.c#L72) · [re.h:57](https://github.com/kokke/tiny-regex-c/blob/f2632c6d9ed25272987471cdb8b70395c2460bdb/re.h#L57) · [re.h:58](https://github.com/kokke/tiny-regex-c/blob/f2632c6d9ed25272987471cdb8b70395c2460bdb/re.h#L58)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Регулярные выражения](https://ru.wikipedia.org/wiki/%D0%A0%D0%B5%D0%B3%D1%83%D0%BB%D1%8F%D1%80%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%80%D0%B0%D0%B6%D0%B5%D0%BD%D0%B8%D1%8F) · [Репозиторий: tiny_regex_c: re_match](https://github.com/kokke/tiny-regex-c/blob/f2632c6d9ed25272987471cdb8b70395c2460bdb/re.h#L58)


<a id="method-capi_c96d28a23380a292"></a>
## `re_matchp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pattern` | `re_t` | Ранее скомпилированный массив инструкций регулярного выражения для выполнения. † |
| `text` | `const_char_ptr` | Символьные данные, обрабатываемые текстовой операцией. † |
| `matchlength` | `@int` | Принимает длину совпавшей входной подстроки в байтах. † |

**Тип результата LMX:** `int`.

```c
int re_matchp ( re_t pattern , const char * text , int * matchlength )
```

Найдите совпадения скомпилированного шаблона внутри текста.

**Нативный результат:** `int`.

**Форма вызова [`re_matchp`](../text.lm2#L9604):**

```lm2
text\tiny_regex_c\re_matchp(input_pattern input_text input_matchlength)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [re.c:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftiny_regex_c%2Fre.c&lang=ru#line-78)

Источник: [re.h:53](https://github.com/kokke/tiny-regex-c/blob/f2632c6d9ed25272987471cdb8b70395c2460bdb/re.h#L53) · [re.h:54](https://github.com/kokke/tiny-regex-c/blob/f2632c6d9ed25272987471cdb8b70395c2460bdb/re.h#L54)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Регулярные выражения](https://ru.wikipedia.org/wiki/%D0%A0%D0%B5%D0%B3%D1%83%D0%BB%D1%8F%D1%80%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%80%D0%B0%D0%B6%D0%B5%D0%BD%D0%B8%D1%8F) · [Репозиторий: tiny_regex_c: re_matchp](https://github.com/kokke/tiny-regex-c/blob/f2632c6d9ed25272987471cdb8b70395c2460bdb/re.h#L54)
