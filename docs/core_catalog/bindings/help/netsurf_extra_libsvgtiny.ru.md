# netsurf_extra:libsvgtiny — справка по методам

Закреплённая версия исходников: `0.1.8`. Лицензия: MIT.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

<a id="method-capi_6cf4d2e35be6982c"></a>
## `svgtiny_create`

### Аргументы

Без аргументов.

```c
struct svgtiny_diagram * svgtiny_create ( void )
```

Создайте новую structure svgtiny_diagram.

**Native result:** `struct svgtiny_diagram *`.

**Форма вызова [`svgtiny_create`](../image.lm2#L70839):**

```lm2
image\svg\libsvgtiny\svgtiny_create()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [svgtiny.c:1297](https://github.com/netsurf-browser/libsvgtiny/blob/848424e7328eb5bf1c96783250d322bc3edf1d57/src/svgtiny.c#L1297) · [svgtiny.h:66](https://github.com/netsurf-browser/libsvgtiny/blob/848424e7328eb5bf1c96783250d322bc3edf1d57/include/svgtiny.h#L66)


<a id="method-capi_352a1c0fb5fe6ac7"></a>
## `svgtiny_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `svg` | `c.lmx_netsurf_extra_libsvgtiny_struct_svgtiny_diagram_5da323e60f` | — |

```c
void svgtiny_free ( struct svgtiny_diagram * svg )
```

Освободите всю memory, используемую диаграммой.

**Native result:** `void`.

**Форма вызова [`svgtiny_free`](../image.lm2#L70808):**

```lm2
image\svg\libsvgtiny\svgtiny_free(input_svg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [svgtiny.c:1353](https://github.com/netsurf-browser/libsvgtiny/blob/848424e7328eb5bf1c96783250d322bc3edf1d57/src/svgtiny.c#L1353) · [svgtiny.h:70](https://github.com/netsurf-browser/libsvgtiny/blob/848424e7328eb5bf1c96783250d322bc3edf1d57/include/svgtiny.h#L70)


<a id="method-capi_58bd4a7e8160fa7a"></a>
## `svgtiny_parse`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `diagram` | `c.lmx_netsurf_extra_libsvgtiny_struct_svgtiny_diagram_5da323e60f` | — |
| `buffer` | `c.lmx_netsurf_extra_libsvgtiny_readonly_char_ad204fcef7` | — |
| `size` | `size_t` | — |
| `url` | `c.lmx_netsurf_extra_libsvgtiny_readonly_char_ad204fcef7` | — |
| `width` | `int` | — |
| `height` | `int` | — |

```c
svgtiny_code svgtiny_parse ( struct svgtiny_diagram * diagram , const char * buffer , size_t size , const char * url , int width , int height )
```

Разобрать блок memory на svgtiny_diagram.

**Native result:** `svgtiny_code`.

**Форма вызова [`svgtiny_parse`](../image.lm2#L70829):**

```lm2
image\svg\libsvgtiny\svgtiny_parse(input_diagram input_buffer input_size input_url input_width input_height)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [svgtiny.c:1310](https://github.com/netsurf-browser/libsvgtiny/blob/848424e7328eb5bf1c96783250d322bc3edf1d57/src/svgtiny.c#L1310) · [svgtiny.h:67](https://github.com/netsurf-browser/libsvgtiny/blob/848424e7328eb5bf1c96783250d322bc3edf1d57/include/svgtiny.h#L67)
