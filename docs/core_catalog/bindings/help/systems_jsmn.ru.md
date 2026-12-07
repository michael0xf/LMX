# systems:jsmn — справка по методам

Закреплённая версия исходников: `v1.1.0`. Лицензия: MIT.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

<a id="method-capi_9ce7ca0b18ad1db1"></a>
## `jsmn_init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `jsmn_parser *` | Параметр исходного C-объявления. |

```c
JSMN_API void jsmn_init ( jsmn_parser * parser )
```

Создайте parser JSON для array token.

**Native result:** `void`.

**Форма вызова:**

```lm2
document\json\jsmn\jsmn_init(parser := input_parser)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [jsmn.h:89](https://github.com/zserge/jsmn/blob/fdcef3ebf886fa210d14956d3c068a653e76a24e/jsmn.h#L89) · [jsmn.h:92](https://github.com/zserge/jsmn/blob/fdcef3ebf886fa210d14956d3c068a653e76a24e/jsmn.h#L92)


<a id="method-capi_b68087f984a35ebb"></a>
## `jsmn_parse`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `parser` | `jsmn_parser *` | Параметр исходного C-объявления. |
| `js` | `const char *` | Параметр исходного C-объявления. |
| `len` | `const size_t` | Параметр исходного C-объявления. |
| `tokens` | `jsmntok_t *` | Параметр исходного C-объявления. |
| `num_tokens` | `const unsigned int` | Параметр исходного C-объявления. |

```c
JSMN_API int jsmn_parse ( jsmn_parser * parser , const char * js , const size_t len , jsmntok_t * tokens , const unsigned int num_tokens )
```

Запустите parser JSON. Он анализирует string данных JSON и формирует array token, каждый из которых описывает один object JSON.

**Native result:** `int`.

**Форма вызова:**

```lm2
document\json\jsmn\jsmn_parse(parser := input_parser; js := input_js; len := input_len; tokens := input_tokens; num_tokens := input_num_tokens)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [jsmn.h:94](https://github.com/zserge/jsmn/blob/fdcef3ebf886fa210d14956d3c068a653e76a24e/jsmn.h#L94) · [jsmn.h:99](https://github.com/zserge/jsmn/blob/fdcef3ebf886fa210d14956d3c068a653e76a24e/jsmn.h#L99)
