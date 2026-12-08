# micro_mlp:tinn — справка по методам

Закреплённая версия исходников: `pinned snapshot 2020-11-27`. Лицензия: MIT.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени аргумента, его типу и контексту функции; источники приведены у соответствующей функции.

<a id="method-capi_dc5efa89fe030619"></a>
## `xtbuild`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `nips` | `int` | Число входных признаков. † |
| `nhid` | `int` | Число нейронов единственного скрытого слоя. † |
| `nops` | `int` | Число выходных нейронов. † |

**Тип результата LMX:** `Tinn`.

```c
Tinn xtbuild ( int nips , int nhid , int nops )
```

**Нативный результат:** `Tinn`.

**Форма вызова [`xtbuild`](../ml.lm2#L7720):**

```lm2
ml\tinn\xtbuild(input_nips input_nhid input_nops)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [Tinn.c:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.c&lang=ru#line-112)

Источник: [Tinn.h:32](https://github.com/glouw/tinn/blob/815225a8f11c7aff2f3d008cb19980f40dc60de6/Tinn.h#L32)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: tinn: xtbuild](https://github.com/glouw/tinn/blob/815225a8f11c7aff2f3d008cb19980f40dc60de6/Tinn.h#L32)


<a id="method-capi_d55539903135f7aa"></a>
## `xtfree`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `Tinn` | Значение сети Tinn с массивами весов/смещений, буферами скрытого/выходного слоёв и размерами слоёв. † |

```c
void xtfree ( Tinn )
```

**Нативный результат:** `void`.

**Форма вызова [`xtfree`](../ml.lm2#L7696):**

```lm2
ml\tinn\xtfree(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [Tinn.c:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.c&lang=ru#line-161)

Источник: [Tinn.h:38](https://github.com/glouw/tinn/blob/815225a8f11c7aff2f3d008cb19980f40dc60de6/Tinn.h#L38)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: tinn: xtfree](https://github.com/glouw/tinn/blob/815225a8f11c7aff2f3d008cb19980f40dc60de6/Tinn.h#L38)


<a id="method-capi_eca9a9b4dece9642"></a>
## `xtload`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |

**Тип результата LMX:** `Tinn`.

```c
Tinn xtload ( const char * path )
```

**Нативный результат:** `Tinn`.

**Форма вызова [`xtload`](../ml.lm2#L7706):**

```lm2
ml\tinn\xtload(input_path)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [Tinn.c:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.c&lang=ru#line-143)

Источник: [Tinn.h:36](https://github.com/glouw/tinn/blob/815225a8f11c7aff2f3d008cb19980f40dc60de6/Tinn.h#L36)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: tinn: xtload](https://github.com/glouw/tinn/blob/815225a8f11c7aff2f3d008cb19980f40dc60de6/Tinn.h#L36)


<a id="method-capi_443aee4db27f1894"></a>
## `xtpredict`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `Tinn` | Значение сети Tinn с массивами весов/смещений, буферами скрытого/выходного слоёв и размерами слоёв. † |
| `in` | `const_float_ptr` | Массив входных признаков одного примера. † |

**Тип результата LMX:** `@float`.

```c
float * xtpredict ( Tinn , const float * in )
```

**Нативный результат:** `float *`.

**Форма вызова [`xtpredict`](../ml.lm2#L7743):**

```lm2
ml\tinn\xtpredict(input_arg1 input_in)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [Tinn.c:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.c&lang=ru#line-97)

Источник: [Tinn.h:28](https://github.com/glouw/tinn/blob/815225a8f11c7aff2f3d008cb19980f40dc60de6/Tinn.h#L28)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: tinn: xtpredict](https://github.com/glouw/tinn/blob/815225a8f11c7aff2f3d008cb19980f40dc60de6/Tinn.h#L28)


<a id="method-capi_6e5e534ece637e10"></a>
## `xtprint`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arr` | `const_float_ptr` | Массив float, элементы которого печатаются. † |
| `size` | `const_int` | Число выводимых элементов float. † |

```c
void xtprint ( const float * arr , const int size )
```

Печатает array чисел с плавающей запятой. Полезно для печати прогнозов.

**Нативный результат:** `void`.

**Форма вызова [`xtprint`](../ml.lm2#L7771):**

```lm2
ml\tinn\xtprint(input_arr input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [Tinn.c:170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.c&lang=ru#line-170)

Источник: [Tinn.c:169](https://github.com/glouw/tinn/blob/815225a8f11c7aff2f3d008cb19980f40dc60de6/Tinn.c#L169) · [Tinn.h:40](https://github.com/glouw/tinn/blob/815225a8f11c7aff2f3d008cb19980f40dc60de6/Tinn.h#L40)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: tinn: xtprint](https://github.com/glouw/tinn/blob/815225a8f11c7aff2f3d008cb19980f40dc60de6/Tinn.h#L40)


<a id="method-capi_9fbc28e9544b86e3"></a>
## `xtsave`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `Tinn` | Значение сети Tinn с массивами весов/смещений, буферами скрытого/выходного слоёв и размерами слоёв. † |
| `path` | `const_char_ptr` | Путь к файлу или каталогу, обрабатываемому операцией. † |

```c
void xtsave ( Tinn , const char * path )
```

**Нативный результат:** `void`.

**Форма вызова [`xtsave`](../ml.lm2#L7731):**

```lm2
ml\tinn\xtsave(input_arg1 input_path)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [Tinn.c:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.c&lang=ru#line-131)

Источник: [Tinn.h:34](https://github.com/glouw/tinn/blob/815225a8f11c7aff2f3d008cb19980f40dc60de6/Tinn.h#L34)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: tinn: xtsave](https://github.com/glouw/tinn/blob/815225a8f11c7aff2f3d008cb19980f40dc60de6/Tinn.h#L34)


<a id="method-capi_4fb2d4d5251fa733"></a>
## `xttrain`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `Tinn` | Значение сети Tinn с массивами весов/смещений, буферами скрытого/выходного слоёв и размерами слоёв. † |
| `in` | `const_float_ptr` | Массив входных признаков одного примера. † |
| `tg` | `const_float_ptr` | Массив целевых выходов для вычисления ошибки обучения. † |
| `rate` | `float` | Скорость обучения, масштабирующая обновление весов. † |

**Тип результата LMX:** `float`.

```c
float xttrain ( Tinn , const float * in , const float * tg , float rate )
```

**Нативный результат:** `float`.

**Форма вызова [`xttrain`](../ml.lm2#L7759):**

```lm2
ml\tinn\xttrain(input_arg1 input_in input_tg input_rate)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [Tinn.c:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinn%2FTinn.c&lang=ru#line-104)

Источник: [Tinn.h:30](https://github.com/glouw/tinn/blob/815225a8f11c7aff2f3d008cb19980f40dc60de6/Tinn.h#L30)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Метод обратного распространения ошибки](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%BE%D0%B4_%D0%BE%D0%B1%D1%80%D0%B0%D1%82%D0%BD%D0%BE%D0%B3%D0%BE_%D1%80%D0%B0%D1%81%D0%BF%D1%80%D0%BE%D1%81%D1%82%D1%80%D0%B0%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F_%D0%BE%D1%88%D0%B8%D0%B1%D0%BA%D0%B8) · [Википедия: Нейронная сеть](https://ru.wikipedia.org/wiki/%D0%9D%D0%B5%D0%B9%D1%80%D0%BE%D0%BD%D0%BD%D0%B0%D1%8F_%D1%81%D0%B5%D1%82%D1%8C) · [Репозиторий: tinn: xttrain](https://github.com/glouw/tinn/blob/815225a8f11c7aff2f3d008cb19980f40dc60de6/Tinn.h#L30)
