# media:jo_gif — справка по методам

Закреплённая версия исходников: `1.00 (2015-11-03)`. Лицензия: LicenseRef-Public-Domain-Jon-Olick.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

<a id="method-capi_b51b879aeb0dccae"></a>
## `jo_gif_end`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `gif` | `@c.jo_gif_t` | — |

```c
extern void jo_gif_end ( jo_gif_t * gif )
```

гиф | состояние (возвращено из jo_gif_start)

**Native result:** `void`.

**Форма вызова [`jo_gif_end`](../image.lm2#L59812):**

```lm2
image\jo_gif\jo_gif_end(input_gif)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [jo_gif.cpp:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/jo_gif/jo_gif.cpp#L46) · [jo_gif.cpp:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/jo_gif/jo_gif.cpp#L47)


<a id="method-capi_d0152a072505d0ae"></a>
## `jo_gif_frame`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `gif` | `@c.jo_gif_t` | — |
| `rgba` | `c.lmx_media_jo_gif_unsigned_char_7868052dbf` | — |
| `delayCsec` | `c.short` | — |
| `localPalette` | `c.bool` | — |

```c
extern void jo_gif_frame ( jo_gif_t * gif , unsigned char * rgba , short delayCsec , bool localPalette )
```

гиф | состояние (возвращено из jo_gif_start) rgba | пиксели delayCsec | промежуток времени между frame (в сантисекундах) localPalette | true, если вы хотите, чтобы для этого frame была создана уникальная палитра (не влияет на будущие frame)

**Native result:** `void`.

**Форма вызова [`jo_gif_frame`](../image.lm2#L59802):**

```lm2
image\jo_gif\jo_gif_frame(input_gif input_rgba input_delayCsec input_localPalette)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [jo_gif.cpp:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/jo_gif/jo_gif.cpp#L40) · [jo_gif.cpp:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/jo_gif/jo_gif.cpp#L44)


<a id="method-capi_004a3b6330597532"></a>
## `jo_gif_start`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `c.lmx_media_jo_gif_readonly_char_ba6cb8fedb` | — |
| `width` | `c.short` | — |
| `height` | `c.short` | — |
| `repeat` | `c.short` | — |
| `palSize` | `int` | — |

```c
extern jo_gif_t jo_gif_start ( const char * filename , short width , short height , short repeat , int palSize )
```

ширина/высота | то же самое для каждого повтора frame | 0 = повторяться вечно, 1 = повторяться один раз и т. д. palSize | должна быть степенью 2 - 1. so, 255, а не 256.

**Native result:** `jo_gif_t`.

**Форма вызова [`jo_gif_start`](../image.lm2#L59784):**

```lm2
image\jo_gif\jo_gif_start(input_filename input_width input_height input_repeat input_palSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [jo_gif.cpp:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/jo_gif/jo_gif.cpp#L35) · [jo_gif.cpp:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/jo_gif/jo_gif.cpp#L38)
