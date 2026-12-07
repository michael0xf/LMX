# systems:jsmn — справка по методам

Закреплённая версия исходников: `v1.1.0`. Лицензия: MIT.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

<a id="method-capi_9ce7ca0b18ad1db1"></a>
## `jsmn_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `@c.jsmn_parser` | — |

```c
JSMN_API void jsmn_init ( jsmn_parser * parser )
```

Создайте parser JSON для array token.

**Native result:** `void`.

**Форма вызова [`jsmn_init`](../document.lm2#L60162):**

```lm2
document\json\jsmn\jsmn_init(input_parser)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [jsmn.h:89](https://github.com/zserge/jsmn/blob/fdcef3ebf886fa210d14956d3c068a653e76a24e/jsmn.h#L89) · [jsmn.h:92](https://github.com/zserge/jsmn/blob/fdcef3ebf886fa210d14956d3c068a653e76a24e/jsmn.h#L92)


<a id="method-capi_b68087f984a35ebb"></a>
## `jsmn_parse`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `parser` | `@c.jsmn_parser` | — |
| `js` | `c.lmx_systems_jsmn_readonly_char_ce5e7b48c5` | — |
| `len` | `c.lmx_systems_jsmn_readonly_size_t_eff0fa6a4c` | — |
| `tokens` | `@c.jsmntok_t` | — |
| `num_tokens` | `c.lmx_systems_jsmn_readonly_unsigned_int_9fd80b1acd` | — |

```c
JSMN_API int jsmn_parse ( jsmn_parser * parser , const char * js , const size_t len , jsmntok_t * tokens , const unsigned int num_tokens )
```

Запустите parser JSON. Он анализирует string данных JSON и формирует array token, каждый из которых описывает один object JSON.

**Native result:** `int`.

**Форма вызова [`jsmn_parse`](../document.lm2#L60152):**

```lm2
document\json\jsmn\jsmn_parse(input_parser input_js input_len input_tokens input_num_tokens)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [jsmn.h:94](https://github.com/zserge/jsmn/blob/fdcef3ebf886fa210d14956d3c068a653e76a24e/jsmn.h#L94) · [jsmn.h:99](https://github.com/zserge/jsmn/blob/fdcef3ebf886fa210d14956d3c068a653e76a24e/jsmn.h#L99)
