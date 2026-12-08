# media:jo_gif — справка по методам

Закреплённая версия исходников: `1.00 (2015-11-03)`. Лицензия: LicenseRef-Public-Domain-Jon-Olick.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени аргумента, его типу и контексту функции; источники приведены у соответствующей функции.

<a id="method-capi_b51b879aeb0dccae"></a>
## `jo_gif_end`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `gif` | `@jo_gif_t` | Состояние вывода GIF с файлом, общей палитрой и размерами анимации. † |

```c
extern void jo_gif_end ( jo_gif_t * gif )
```

гиф | состояние (возвращено из jo_gif_start)

**Нативный результат:** `void`.

**Форма вызова [`jo_gif_end`](../image.lm2#L67072):**

```lm2
image\jo_gif\jo_gif_end(input_gif)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [jo_gif.cpp:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/jo_gif/jo_gif.cpp#L46) · [jo_gif.cpp:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/jo_gif/jo_gif.cpp#L47)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: GIF](https://ru.wikipedia.org/wiki/GIF) · [Исходники автора: jo_gif](https://www.jonolick.com/code.html)


<a id="method-capi_d0152a072505d0ae"></a>
## `jo_gif_frame`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `gif` | `@jo_gif_t` | Состояние вывода GIF с файлом, общей палитрой и размерами анимации. † |
| `rgba` | `@uchar` | Массив пикселей кадра с чередующимися байтами красного, зелёного, синего и альфа-канала. † |
| `delayCsec` | `short` | Задержка показа этого кадра в сотых долях секунды. † |
| `localPalette` | `native_bool` | Истина создаёт палитру для данного кадра без замены палитр последующих кадров. † |

```c
extern void jo_gif_frame ( jo_gif_t * gif , unsigned char * rgba , short delayCsec , bool localPalette )
```

гиф | состояние (возвращено из jo_gif_start) rgba | пиксели delayCsec | промежуток времени между frame (в сантисекундах) localPalette | true, если вы хотите, чтобы для этого frame была создана уникальная палитра (не влияет на будущие frame)

**Нативный результат:** `void`.

**Форма вызова [`jo_gif_frame`](../image.lm2#L67062):**

```lm2
image\jo_gif\jo_gif_frame(input_gif input_rgba input_delayCsec input_localPalette)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [jo_gif.cpp:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/jo_gif/jo_gif.cpp#L40) · [jo_gif.cpp:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/jo_gif/jo_gif.cpp#L44)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: GIF](https://ru.wikipedia.org/wiki/GIF) · [Исходники автора: jo_gif](https://www.jonolick.com/code.html)


<a id="method-capi_004a3b6330597532"></a>
## `jo_gif_start`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `filename` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |
| `width` | `short` | Общая для всех кадров анимации ширина в пикселях. † |
| `height` | `short` | Общая для всех кадров анимации высота в пикселях. † |
| `repeat` | `short` | Число повторов анимации; ноль запрашивает бесконечное повторение. † |
| `palSize` | `int` | Параметр размера палитры в виде степени двойки минус один, например 255 для 256 цветов. † |

**Тип результата LMX:** `jo_gif_t`.

```c
extern jo_gif_t jo_gif_start ( const char * filename , short width , short height , short repeat , int palSize )
```

ширина/высота | то же самое для каждого повтора frame | 0 = повторяться вечно, 1 = повторяться один раз и т. д. palSize | должна быть степенью 2 - 1. so, 255, а не 256.

**Нативный результат:** `jo_gif_t`.

**Форма вызова [`jo_gif_start`](../image.lm2#L67044):**

```lm2
image\jo_gif\jo_gif_start(input_filename input_width input_height input_repeat input_palSize)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [jo_gif.cpp:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/jo_gif/jo_gif.cpp#L35) · [jo_gif.cpp:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/jo_gif/jo_gif.cpp#L38)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: GIF](https://ru.wikipedia.org/wiki/GIF) · [Исходники автора: jo_gif](https://www.jonolick.com/code.html)
