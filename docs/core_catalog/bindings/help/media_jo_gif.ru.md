# media:jo_gif — справка по методам

Закреплённая версия исходников: `1.00 (2015-11-03)`. Лицензия: LicenseRef-Public-Domain-Jon-Olick.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

<a id="method-capi_b51b879aeb0dccae"></a>
## `jo_gif_end`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `gif` | `jo_gif_t *` | Параметр исходного C-объявления. |

```c
extern void jo_gif_end ( jo_gif_t * gif )
```

гиф | состояние (возвращено из jo_gif_start)

**Native result:** `void`.

**Форма вызова:**

```lm2
image\jo_gif\jo_gif_end(gif := input_gif)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [jo_gif.cpp:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/jo_gif/jo_gif.cpp#L46) · [jo_gif.cpp:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/jo_gif/jo_gif.cpp#L47)


<a id="method-capi_d0152a072505d0ae"></a>
## `jo_gif_frame`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `gif` | `jo_gif_t *` | Параметр исходного C-объявления. |
| `rgba` | `unsigned char *` | Параметр исходного C-объявления. |
| `delayCsec` | `short` | Параметр исходного C-объявления. |
| `localPalette` | `bool` | Параметр исходного C-объявления. |

```c
extern void jo_gif_frame ( jo_gif_t * gif , unsigned char * rgba , short delayCsec , bool localPalette )
```

гиф | состояние (возвращено из jo_gif_start) rgba | пиксели delayCsec | промежуток времени между frame (в сантисекундах) localPalette | true, если вы хотите, чтобы для этого frame была создана уникальная палитра (не влияет на будущие frame)

**Native result:** `void`.

**Форма вызова:**

```lm2
image\jo_gif\jo_gif_frame(gif := input_gif; rgba := input_rgba; delayCsec := input_delayCsec; localPalette := input_localPalette)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [jo_gif.cpp:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/jo_gif/jo_gif.cpp#L40) · [jo_gif.cpp:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/jo_gif/jo_gif.cpp#L44)


<a id="method-capi_004a3b6330597532"></a>
## `jo_gif_start`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `filename` | `const char *` | Параметр исходного C-объявления. |
| `width` | `short` | Параметр исходного C-объявления. |
| `height` | `short` | Параметр исходного C-объявления. |
| `repeat` | `short` | Параметр исходного C-объявления. |
| `palSize` | `int` | Параметр исходного C-объявления. |

```c
extern jo_gif_t jo_gif_start ( const char * filename , short width , short height , short repeat , int palSize )
```

ширина/высота | то же самое для каждого повтора frame | 0 = повторяться вечно, 1 = повторяться один раз и т. д. palSize | должна быть степенью 2 - 1. so, 255, а не 256.

**Native result:** `jo_gif_t`.

**Форма вызова:**

```lm2
image\jo_gif\jo_gif_start(filename := input_filename; width := input_width; height := input_height; repeat := input_repeat; palSize := input_palSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [jo_gif.cpp:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/jo_gif/jo_gif.cpp#L35) · [jo_gif.cpp:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/jo_gif/jo_gif.cpp#L38)
