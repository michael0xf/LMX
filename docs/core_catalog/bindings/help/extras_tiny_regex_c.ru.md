# extras:tiny_regex_c — справка по методам

Закреплённая версия исходников: `pinned upstream HEAD`. Лицензия: Unlicense.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

<a id="method-capi_857e86208a906625"></a>
## `re_compile`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pattern` | `c.lmx_extras_tiny_regex_c_readonly_char_778fcfd601` | — |

```c
re_t re_compile ( const char * pattern )
```

Скомпилируйте шаблон string регулярного выражения в array regex_t.

**Native result:** `re_t`.

**Форма вызова [`re_compile`](../text.lm2#L8313):**

```lm2
text\tiny_regex_c\re_compile(input_pattern)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [re.h:49](https://github.com/kokke/tiny-regex-c/blob/f2632c6d9ed25272987471cdb8b70395c2460bdb/re.h#L49) · [re.h:50](https://github.com/kokke/tiny-regex-c/blob/f2632c6d9ed25272987471cdb8b70395c2460bdb/re.h#L50)


<a id="method-capi_25f09bf8f4ed9160"></a>
## `re_match`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pattern` | `c.lmx_extras_tiny_regex_c_readonly_char_778fcfd601` | — |
| `text` | `c.lmx_extras_tiny_regex_c_readonly_char_778fcfd601` | — |
| `matchlength` | `@int` | — |

```c
int re_match ( const char * pattern , const char * text , int * matchlength )
```

Найдите совпадения с шаблоном txt внутри текста (сначала скомпилируется автоматически).

Публичные function:

**Native result:** `int`.

**Форма вызова [`re_match`](../text.lm2#L8328):**

```lm2
text\tiny_regex_c\re_match(input_pattern input_text input_matchlength)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [re.c:72](https://github.com/kokke/tiny-regex-c/blob/f2632c6d9ed25272987471cdb8b70395c2460bdb/re.c#L72) · [re.h:57](https://github.com/kokke/tiny-regex-c/blob/f2632c6d9ed25272987471cdb8b70395c2460bdb/re.h#L57) · [re.h:58](https://github.com/kokke/tiny-regex-c/blob/f2632c6d9ed25272987471cdb8b70395c2460bdb/re.h#L58)


<a id="method-capi_c96d28a23380a292"></a>
## `re_matchp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pattern` | `c.re_t` | — |
| `text` | `c.lmx_extras_tiny_regex_c_readonly_char_778fcfd601` | — |
| `matchlength` | `@int` | — |

```c
int re_matchp ( re_t pattern , const char * text , int * matchlength )
```

Найдите совпадения скомпилированного шаблона внутри текста.

**Native result:** `int`.

**Форма вызова [`re_matchp`](../text.lm2#L8343):**

```lm2
text\tiny_regex_c\re_matchp(input_pattern input_text input_matchlength)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [re.h:53](https://github.com/kokke/tiny-regex-c/blob/f2632c6d9ed25272987471cdb8b70395c2460bdb/re.h#L53) · [re.h:54](https://github.com/kokke/tiny-regex-c/blob/f2632c6d9ed25272987471cdb8b70395c2460bdb/re.h#L54)
