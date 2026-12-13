# bundles_extra:ea_libc — справка по методам

Закреплённая версия исходников: `snapshot 6f23cc0848d1`. Лицензия: MIT AND BSD-2-Clause AND BSD-3-Clause AND ISC AND TCL.

<a id="example"></a>
## Пример на LMX · `lmx_ea_abs`

На числовой прямой точка находится в позиции −17. Найдём расстояние до начала координат.

```lm2
DistanceFromOrigin:
    return: int
    run:
        int: coordinate := -17
        return: math\ea_libc\lmx_ea_abs(coordinate)
```

Модуль числа равен 17. Точка в позиции 17 находится на том же расстоянии.

[`lmx_ea_abs`](#method-capi_611d815c6d5a9e84)

## Практические примеры

- [Удалить префикс с перекрытием областей памяти](#scenario-more_systems_ea_overlap_move)

## Примеры вызовов

[`lmx_ea_iswalnum`](#worked-capi_6eeefe0602ba068d)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_611d815c6d5a9e84"></a>
## `lmx_ea_abs`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `int` | Знаковое целое либо значение с плавающей точкой, модуль которого запрашивается. † |

**Тип результата LMX:** `int`.

```c
int lmx_ea_abs ( int value )
```

**Нативный результат:** `int`.

**Пример LMX:**

```lm2
math\ea_libc\lmx_ea_abs(-17)
```

Ожидаемый результат — `17`.

**Форма вызова [`lmx_ea_abs`](../math.lm2#L1331):**

```lm2
math\ea_libc\lmx_ea_abs(input_value)
```

**Реализация C:** [abs.c:32 (abs)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Fabs.c&lang=ru#line-32)

Источник: [lmx_ea_libc.h:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-64) · [Адаптер LMX: math.lm2:1326](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1326)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_582f7d6d42446691"></a>
## `lmx_ea_bsearch`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `key` | `const: @` | Ключ, сравниваемый с элементами отсортированного массива. † |
| `base` | `const: @` | Первый элемент массива для поиска либо сортировки. † |
| `count` | `size_t` | Число элементов массива, участвующих в операции. † |
| `size` | `size_t` | Размер одного элемента массива в байтах. † |
| `compare` | `comparator` | Обработчик сравнения с отрицательным, нулевым либо положительным результатом согласно порядку элементов. † |

**Тип результата LMX:** `@`.

```c
void * lmx_ea_bsearch ( const void * key , const void * base , size_t count , size_t size , int ( * compare ) ( const void * , const void * ) )
```

**Нативный результат:** `void *`.

**Форма вызова [`lmx_ea_bsearch`](../seq.lm2#L2325):**

```lm2
seq\ea_libc\lmx_ea_bsearch(input_key input_base input_count input_size input_compare)
```

**Реализация C:** [bsearch.c:49 (bsearch)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Fbsearch.c&lang=ru#line-49)

Источник: [lmx_ea_libc.h:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-59) · [Адаптер LMX: seq.lm2:2313](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2313)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_1d19b0ee2943cd26"></a>
## `lmx_ea_calloc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `count` | `size_t` | Число выделяемых элементов с нулевым начальным содержимым. † |
| `size` | `size_t` | Размер одного выделяемого элемента в байтах. † |

**Тип результата LMX:** `@`.

```c
void * lmx_ea_calloc ( size_t count , size_t size )
```

**Нативный результат:** `void *`.

**Форма вызова [`lmx_ea_calloc`](../os.lm2#L4807):**

```lm2
os\memory\ea_libc\lmx_ea_calloc(input_count input_size)
```

**Реализация C:** [calloc.c:11 (calloc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Fcalloc.c&lang=ru#line-11)

Источник: [lmx_ea_libc.h:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-58) · [Адаптер LMX: os.lm2:4801](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4801)

**По теме:** [DevDocs: calloc (связанная операция C)](https://devdocs.io/c/memory/calloc) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_7a9c6b5ec7388ce2"></a>
## `lmx_ea_div`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `int` | Целое делимое для вычисления частного и остатка. † |
| `b` | `int` | Ненулевой целый делитель для вычисления частного и остатка. † |

**Тип результата LMX:** `div_t`.

```c
div_t lmx_ea_div ( int a , int b )
```

**Нативный результат:** `div_t`.

**Форма вызова [`lmx_ea_div`](../math.lm2#L1322):**

```lm2
math\ea_libc\lmx_ea_div(input_a input_b)
```

**Реализация C:** [div.c:35 (div)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Fdiv.c&lang=ru#line-35)

Источник: [lmx_ea_libc.h:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-68) · [Адаптер LMX: math.lm2:1316](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1316)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_81358cc9833f4734"></a>
## `lmx_ea_fabs`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `double` | Знаковое целое либо значение с плавающей точкой, модуль которого запрашивается. † |

**Тип результата LMX:** `double`.

```c
double lmx_ea_fabs ( double value )
```

**Нативный результат:** `double`.

**Форма вызова [`lmx_ea_fabs`](../math.lm2#L1289):**

```lm2
math\ea_libc\lmx_ea_fabs(input_value)
```

**Реализация C:** [fabs.c:4 (fabs)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fmath%2Ffabs.c&lang=ru#line-4)

Источник: [lmx_ea_libc.h:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-81) · [Адаптер LMX: math.lm2:1284](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1284)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_deabe52783243778"></a>
## `lmx_ea_fabsf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `float` | Знаковое целое либо значение с плавающей точкой, модуль которого запрашивается. † |

**Тип результата LMX:** `float`.

```c
float lmx_ea_fabsf ( float value )
```

**Нативный результат:** `float`.

**Форма вызова [`lmx_ea_fabsf`](../math.lm2#L1299):**

```lm2
math\ea_libc\lmx_ea_fabsf(input_value)
```

**Реализация C:** [fabsf.c:4 (fabsf)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fmath%2Ffabsf.c&lang=ru#line-4)

Источник: [lmx_ea_libc.h:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-80) · [Адаптер LMX: math.lm2:1294](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1294)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_f11f474f4e7dff2e"></a>
## `lmx_ea_fls`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `int` | Целое, позиция старшего единичного бита которого определяется. † |

**Тип результата LMX:** `int`.

```c
int lmx_ea_fls ( int value )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_ea_fls`](../math.lm2#L1336):**

```lm2
math\ea_libc\lmx_ea_fls(input_value)
```

**Реализация C — варианты исходников:** [fls.c:36 (fls)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fsupport%2Ffls.c&lang=ru#line-36) · [fls.c:66 (fls)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fsupport%2Ffls.c&lang=ru#line-66)

Источник: [lmx_ea_libc.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-77) · [Адаптер LMX: math.lm2:1326](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1326)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_2d108501493de904"></a>
## `lmx_ea_flsl`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `long` | Целое, позиция старшего единичного бита которого определяется. † |

**Тип результата LMX:** `int`.

```c
int lmx_ea_flsl ( long value )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_ea_flsl`](../math.lm2#L1385):**

```lm2
math\ea_libc\lmx_ea_flsl(input_value)
```

**Реализация C — варианты исходников:** [flsl.c:36 (flsl)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fsupport%2Fflsl.c&lang=ru#line-36) · [flsl.c:66 (flsl)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fsupport%2Fflsl.c&lang=ru#line-66)

Источник: [lmx_ea_libc.h:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-78) · [Адаптер LMX: math.lm2:1380](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1380)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_e92da7a5a91c5453"></a>
## `lmx_ea_flsll`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `longlong` | Целое, позиция старшего единичного бита которого определяется. † |

**Тип результата LMX:** `int`.

```c
int lmx_ea_flsll ( long long value )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_ea_flsll`](../math.lm2#L1414):**

```lm2
math\ea_libc\lmx_ea_flsll(input_value)
```

**Реализация C — варианты исходников:** [flsll.c:36 (flsll)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fsupport%2Fflsll.c&lang=ru#line-36) · [flsll.c:66 (flsll)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fsupport%2Fflsll.c&lang=ru#line-66)

Источник: [lmx_ea_libc.h:79](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-79) · [Адаптер LMX: math.lm2:1409](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1409)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_5469bac945ea6632"></a>
## `lmx_ea_heapsort`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `base` | `@` | Первый элемент массива для поиска либо сортировки. † |
| `count` | `size_t` | Число элементов массива, участвующих в операции. † |
| `size` | `size_t` | Размер одного элемента массива в байтах. † |
| `compare` | `comparator` | Обработчик сравнения с отрицательным, нулевым либо положительным результатом согласно порядку элементов. † |

**Тип результата LMX:** `int`.

```c
int lmx_ea_heapsort ( void * base , size_t count , size_t size , int ( * compare ) ( const void * , const void * ) )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_ea_heapsort`](../seq.lm2#L2341):**

```lm2
seq\ea_libc\lmx_ea_heapsort(input_base input_count input_size input_compare)
```

**Реализация C:** [heapsort.c:142 (heapsort)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Fheapsort.c&lang=ru#line-142)

Источник: [lmx_ea_libc.h:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-62) · [Адаптер LMX: seq.lm2:2330](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2330)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_4c1457398634b472"></a>
## `lmx_ea_heapsort_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `base` | `@` | Первый элемент массива для поиска либо сортировки. † |
| `count` | `size_t` | Число элементов массива, участвующих в операции. † |
| `size` | `size_t` | Размер одного элемента массива в байтах. † |
| `context` | `@` | Контекст приложения, передаваемый первым аргументом обработчика сравнения. † |
| `compare` | `context_comparator` | Обработчик сравнения с отрицательным, нулевым либо положительным результатом согласно порядку элементов. † |

**Тип результата LMX:** `int`.

```c
int lmx_ea_heapsort_r ( void * base , size_t count , size_t size , void * context , int ( * compare ) ( void * , const void * , const void * ) )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_ea_heapsort_r`](../seq.lm2#L2373):**

```lm2
seq\ea_libc\lmx_ea_heapsort_r(input_base input_count input_size input_context input_compare)
```

**Реализация C:** [heapsort_r.c:142 (heapsort_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Fheapsort_r.c&lang=ru#line-142)

Источник: [lmx_ea_libc.h:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-63) · [Адаптер LMX: seq.lm2:2360](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2360)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_d2948e57fe591eb2"></a>
## `lmx_ea_imaxabs`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `intmax_t` | Знаковое целое либо значение с плавающей точкой, модуль которого запрашивается. † |

**Тип результата LMX:** `intmax_t`.

```c
intmax_t lmx_ea_imaxabs ( intmax_t value )
```

**Нативный результат:** `intmax_t`.

**Форма вызова [`lmx_ea_imaxabs`](../math.lm2#L1356):**

```lm2
math\ea_libc\lmx_ea_imaxabs(input_value)
```

**Реализация C:** [imaxabs.c:29 (imaxabs)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Fimaxabs.c&lang=ru#line-29)

Источник: [lmx_ea_libc.h:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-67) · [Адаптер LMX: math.lm2:1351](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1351)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_23d06dff8a7bf394"></a>
## `lmx_ea_imaxdiv`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `intmax_t` | Целое делимое для вычисления частного и остатка. † |
| `b` | `intmax_t` | Ненулевой целый делитель для вычисления частного и остатка. † |

**Тип результата LMX:** `imaxdiv_t`.

```c
imaxdiv_t lmx_ea_imaxdiv ( intmax_t a , intmax_t b )
```

**Нативный результат:** `imaxdiv_t`.

**Форма вызова [`lmx_ea_imaxdiv`](../math.lm2#L1347):**

```lm2
math\ea_libc\lmx_ea_imaxdiv(input_a input_b)
```

**Реализация C:** [imaxdiv.c:30 (imaxdiv)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Fimaxdiv.c&lang=ru#line-30)

Источник: [lmx_ea_libc.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-71) · [Адаптер LMX: math.lm2:1341](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1341)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_e5bc4b24504078cb"></a>
## `lmx_ea_isalnum`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ch` | `int` | Входное значение символа, интерпретируемое правилами классификации и регистра ASCII этого интерфейса. † |

**Тип результата LMX:** `int`.

```c
int lmx_ea_isalnum ( int ch )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_ea_isalnum`](../text.lm2#L1452):**

```lm2
text\ea_libc\lmx_ea_isalnum(input_ch)
```

**Реализация C:** [isalnum.c:5 (isalnum)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fctype%2Fisalnum.c&lang=ru#line-5)

Источник: [lmx_ea_libc.h:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-18) · [Адаптер LMX: text.lm2:1447](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1447)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_3b4535afa504ce1c"></a>
## `lmx_ea_isalpha`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ch` | `int` | Входное значение символа, интерпретируемое правилами классификации и регистра ASCII этого интерфейса. † |

**Тип результата LMX:** `int`.

```c
int lmx_ea_isalpha ( int ch )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_ea_isalpha`](../text.lm2#L1457):**

```lm2
text\ea_libc\lmx_ea_isalpha(input_ch)
```

**Реализация C:** [isalpha.c:5 (isalpha)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fctype%2Fisalpha.c&lang=ru#line-5)

Источник: [lmx_ea_libc.h:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-19) · [Адаптер LMX: text.lm2:1447](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1447)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_cd2e82028847f303"></a>
## `lmx_ea_isascii`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ch` | `int` | Входное значение символа, интерпретируемое правилами классификации и регистра ASCII этого интерфейса. † |

**Тип результата LMX:** `int`.

```c
int lmx_ea_isascii ( int ch )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_ea_isascii`](../text.lm2#L1462):**

```lm2
text\ea_libc\lmx_ea_isascii(input_ch)
```

**Реализация C:** [isascii.c:5 (isascii)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fctype%2Fisascii.c&lang=ru#line-5)

Источник: [lmx_ea_libc.h:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-20) · [Адаптер LMX: text.lm2:1447](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1447)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_387a25d37a5c0768"></a>
## `lmx_ea_isblank`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ch` | `int` | Входное значение символа, интерпретируемое правилами классификации и регистра ASCII этого интерфейса. † |

**Тип результата LMX:** `int`.

```c
int lmx_ea_isblank ( int ch )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_ea_isblank`](../text.lm2#L1467):**

```lm2
text\ea_libc\lmx_ea_isblank(input_ch)
```

**Реализация C:** [isblank.c:5 (isblank)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fctype%2Fisblank.c&lang=ru#line-5)

Источник: [lmx_ea_libc.h:21](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-21) · [Адаптер LMX: text.lm2:1447](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1447)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_68c5efc446c2355c"></a>
## `lmx_ea_iscntrl`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ch` | `int` | Входное значение символа, интерпретируемое правилами классификации и регистра ASCII этого интерфейса. † |

**Тип результата LMX:** `int`.

```c
int lmx_ea_iscntrl ( int ch )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_ea_iscntrl`](../text.lm2#L1472):**

```lm2
text\ea_libc\lmx_ea_iscntrl(input_ch)
```

**Реализация C:** [iscntrl.c:5 (iscntrl)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fctype%2Fiscntrl.c&lang=ru#line-5)

Источник: [lmx_ea_libc.h:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-22) · [Адаптер LMX: text.lm2:1447](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1447)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_9a2aed75c5c48fc4"></a>
## `lmx_ea_isdigit`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ch` | `int` | Входное значение символа, интерпретируемое правилами классификации и регистра ASCII этого интерфейса. † |

**Тип результата LMX:** `int`.

```c
int lmx_ea_isdigit ( int ch )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_ea_isdigit`](../text.lm2#L1477):**

```lm2
text\ea_libc\lmx_ea_isdigit(input_ch)
```

**Реализация C:** [isdigit.c:5 (isdigit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fctype%2Fisdigit.c&lang=ru#line-5)

Источник: [lmx_ea_libc.h:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-23) · [Адаптер LMX: text.lm2:1447](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1447)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_88d2a49b6601dc3d"></a>
## `lmx_ea_isgraph`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ch` | `int` | Входное значение символа, интерпретируемое правилами классификации и регистра ASCII этого интерфейса. † |

**Тип результата LMX:** `int`.

```c
int lmx_ea_isgraph ( int ch )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_ea_isgraph`](../text.lm2#L1482):**

```lm2
text\ea_libc\lmx_ea_isgraph(input_ch)
```

**Реализация C:** [isgraph.c:5 (isgraph)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fctype%2Fisgraph.c&lang=ru#line-5)

Источник: [lmx_ea_libc.h:24](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-24) · [Адаптер LMX: text.lm2:1447](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1447)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_dae5ed49158f2718"></a>
## `lmx_ea_islower`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ch` | `int` | Входное значение символа, интерпретируемое правилами классификации и регистра ASCII этого интерфейса. † |

**Тип результата LMX:** `int`.

```c
int lmx_ea_islower ( int ch )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_ea_islower`](../text.lm2#L1487):**

```lm2
text\ea_libc\lmx_ea_islower(input_ch)
```

**Реализация C:** [islower.c:5 (islower)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fctype%2Fislower.c&lang=ru#line-5)

Источник: [lmx_ea_libc.h:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-25) · [Адаптер LMX: text.lm2:1447](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1447)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_444249b92f83877b"></a>
## `lmx_ea_isprint`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ch` | `int` | Входное значение символа, интерпретируемое правилами классификации и регистра ASCII этого интерфейса. † |

**Тип результата LMX:** `int`.

```c
int lmx_ea_isprint ( int ch )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_ea_isprint`](../text.lm2#L1492):**

```lm2
text\ea_libc\lmx_ea_isprint(input_ch)
```

**Реализация C:** [isprint.c:5 (isprint)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fctype%2Fisprint.c&lang=ru#line-5)

Источник: [lmx_ea_libc.h:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-26) · [Адаптер LMX: text.lm2:1447](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1447)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_4837bc69ae28d6db"></a>
## `lmx_ea_ispunct`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ch` | `int` | Входное значение символа, интерпретируемое правилами классификации и регистра ASCII этого интерфейса. † |

**Тип результата LMX:** `int`.

```c
int lmx_ea_ispunct ( int ch )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_ea_ispunct`](../text.lm2#L1497):**

```lm2
text\ea_libc\lmx_ea_ispunct(input_ch)
```

**Реализация C:** [ispunct.c:5 (ispunct)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fctype%2Fispunct.c&lang=ru#line-5)

Источник: [lmx_ea_libc.h:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-27) · [Адаптер LMX: text.lm2:1447](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1447)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_70b7e7aaec43040c"></a>
## `lmx_ea_isspace`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ch` | `int` | Входное значение символа, интерпретируемое правилами классификации и регистра ASCII этого интерфейса. † |

**Тип результата LMX:** `int`.

```c
int lmx_ea_isspace ( int ch )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_ea_isspace`](../text.lm2#L1502):**

```lm2
text\ea_libc\lmx_ea_isspace(input_ch)
```

**Реализация C:** [isspace.c:5 (isspace)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fctype%2Fisspace.c&lang=ru#line-5)

Источник: [lmx_ea_libc.h:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-28) · [Адаптер LMX: text.lm2:1447](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1447)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_c06fee2119988cf1"></a>
## `lmx_ea_isupper`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ch` | `int` | Входное значение символа, интерпретируемое правилами классификации и регистра ASCII этого интерфейса. † |

**Тип результата LMX:** `int`.

```c
int lmx_ea_isupper ( int ch )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_ea_isupper`](../text.lm2#L1507):**

```lm2
text\ea_libc\lmx_ea_isupper(input_ch)
```

**Реализация C:** [isupper.c:5 (isupper)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fctype%2Fisupper.c&lang=ru#line-5)

Источник: [lmx_ea_libc.h:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-29) · [Адаптер LMX: text.lm2:1447](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1447)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_6eeefe0602ba068d"></a>
## `lmx_ea_iswalnum`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `codepoint` | `lmx_ea_wint_t` | Значение широкого символа для классификации, преобразования регистра либо определения ширины в столбцах терминала. † |

**Тип результата LMX:** `int`.

```c
int lmx_ea_iswalnum ( lmx_ea_wint_t codepoint )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_ea_iswalnum`](../text.lm2#L9857):**

```lm2
text\unicode\ea_libc\lmx_ea_iswalnum(input_codepoint)
```

<a id="worked-capi_6eeefe0602ba068d"></a>
**Пример на LMX · `lmx_ea_iswalnum`**

Проверим, допустима ли цифра «7» в поле, которое принимает только буквы и цифры. Её кодовая точка равна 55.

```lm2
text\unicode\ea_libc\lmx_ea_wint_t: point := 55
int:
    classification := text\unicode\ea_libc\lmx_ea_iswalnum(point)
    allowed := classification != 0
```

Для «7» результат проверки ненулевой, поэтому `allowed` равно 1. Точное ненулевое значение сравнивать с единицей не требуется.

**Реализация C:** [iswalnum.c:3 (iswalnum)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fwchar%2Fiswalnum.c&lang=ru#line-3)

Источник: [lmx_ea_libc.h:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-82) · [Адаптер LMX: text.lm2:9851](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9851)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_948646d5de508299"></a>
## `lmx_ea_iswalpha`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `codepoint` | `lmx_ea_wint_t` | Значение широкого символа для классификации, преобразования регистра либо определения ширины в столбцах терминала. † |

**Тип результата LMX:** `int`.

```c
int lmx_ea_iswalpha ( lmx_ea_wint_t codepoint )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_ea_iswalpha`](../text.lm2#L9863):**

```lm2
text\unicode\ea_libc\lmx_ea_iswalpha(input_codepoint)
```

**Реализация C:** [iswalpha.c:7 (iswalpha)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fwchar%2Fiswalpha.c&lang=ru#line-7)

Источник: [lmx_ea_libc.h:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-83) · [Адаптер LMX: text.lm2:9851](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9851)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_6962c9adda983a8a"></a>
## `lmx_ea_iswblank`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `codepoint` | `lmx_ea_wint_t` | Значение широкого символа для классификации, преобразования регистра либо определения ширины в столбцах терминала. † |

**Тип результата LMX:** `int`.

```c
int lmx_ea_iswblank ( lmx_ea_wint_t codepoint )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_ea_iswblank`](../text.lm2#L9869):**

```lm2
text\unicode\ea_libc\lmx_ea_iswblank(input_codepoint)
```

**Реализация C:** [iswblank.c:4 (iswblank)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fwchar%2Fiswblank.c&lang=ru#line-4)

Источник: [lmx_ea_libc.h:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-84) · [Адаптер LMX: text.lm2:9851](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9851)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_4c4d278fdc6084fe"></a>
## `lmx_ea_iswcntrl`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `codepoint` | `lmx_ea_wint_t` | Значение широкого символа для классификации, преобразования регистра либо определения ширины в столбцах терминала. † |

**Тип результата LMX:** `int`.

```c
int lmx_ea_iswcntrl ( lmx_ea_wint_t codepoint )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_ea_iswcntrl`](../text.lm2#L9875):**

```lm2
text\unicode\ea_libc\lmx_ea_iswcntrl(input_codepoint)
```

**Реализация C:** [iswcntrl.c:3 (iswcntrl)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fwchar%2Fiswcntrl.c&lang=ru#line-3)

Источник: [lmx_ea_libc.h:85](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-85) · [Адаптер LMX: text.lm2:9851](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9851)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_925fe7e90e803d0c"></a>
## `lmx_ea_iswdigit`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `codepoint` | `lmx_ea_wint_t` | Значение широкого символа для классификации, преобразования регистра либо определения ширины в столбцах терминала. † |

**Тип результата LMX:** `int`.

```c
int lmx_ea_iswdigit ( lmx_ea_wint_t codepoint )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_ea_iswdigit`](../text.lm2#L9881):**

```lm2
text\unicode\ea_libc\lmx_ea_iswdigit(input_codepoint)
```

**Реализация C:** [iswdigit.c:3 (iswdigit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fwchar%2Fiswdigit.c&lang=ru#line-3)

Источник: [lmx_ea_libc.h:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-86) · [Адаптер LMX: text.lm2:9851](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9851)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_2807173db2507c60"></a>
## `lmx_ea_iswgraph`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `codepoint` | `lmx_ea_wint_t` | Значение широкого символа для классификации, преобразования регистра либо определения ширины в столбцах терминала. † |

**Тип результата LMX:** `int`.

```c
int lmx_ea_iswgraph ( lmx_ea_wint_t codepoint )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_ea_iswgraph`](../text.lm2#L9887):**

```lm2
text\unicode\ea_libc\lmx_ea_iswgraph(input_codepoint)
```

**Реализация C:** [iswgraph.c:3 (iswgraph)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fwchar%2Fiswgraph.c&lang=ru#line-3)

Источник: [lmx_ea_libc.h:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-87) · [Адаптер LMX: text.lm2:9851](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9851)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_6d928da308b2070e"></a>
## `lmx_ea_iswlower`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `codepoint` | `lmx_ea_wint_t` | Значение широкого символа для классификации, преобразования регистра либо определения ширины в столбцах терминала. † |

**Тип результата LMX:** `int`.

```c
int lmx_ea_iswlower ( lmx_ea_wint_t codepoint )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_ea_iswlower`](../text.lm2#L9893):**

```lm2
text\unicode\ea_libc\lmx_ea_iswlower(input_codepoint)
```

**Реализация C:** [iswlower.c:3 (iswlower)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fwchar%2Fiswlower.c&lang=ru#line-3)

Источник: [lmx_ea_libc.h:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-88) · [Адаптер LMX: text.lm2:9851](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9851)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_1829053fbb0edc07"></a>
## `lmx_ea_iswprint`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `codepoint` | `lmx_ea_wint_t` | Значение широкого символа для классификации, преобразования регистра либо определения ширины в столбцах терминала. † |

**Тип результата LMX:** `int`.

```c
int lmx_ea_iswprint ( lmx_ea_wint_t codepoint )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_ea_iswprint`](../text.lm2#L9899):**

```lm2
text\unicode\ea_libc\lmx_ea_iswprint(input_codepoint)
```

**Реализация C:** [iswprint.c:10 (iswprint)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fwchar%2Fiswprint.c&lang=ru#line-10)

Источник: [lmx_ea_libc.h:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-89) · [Адаптер LMX: text.lm2:9851](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9851)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_324696f2076e537b"></a>
## `lmx_ea_iswpunct`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `codepoint` | `lmx_ea_wint_t` | Значение широкого символа для классификации, преобразования регистра либо определения ширины в столбцах терминала. † |

**Тип результата LMX:** `int`.

```c
int lmx_ea_iswpunct ( lmx_ea_wint_t codepoint )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_ea_iswpunct`](../text.lm2#L9905):**

```lm2
text\unicode\ea_libc\lmx_ea_iswpunct(input_codepoint)
```

**Реализация C:** [iswpunct.c:7 (iswpunct)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fwchar%2Fiswpunct.c&lang=ru#line-7)

Источник: [lmx_ea_libc.h:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-90) · [Адаптер LMX: text.lm2:9851](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9851)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_c343c25b57e928b5"></a>
## `lmx_ea_iswspace`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `codepoint` | `lmx_ea_wint_t` | Значение широкого символа для классификации, преобразования регистра либо определения ширины в столбцах терминала. † |

**Тип результата LMX:** `int`.

```c
int lmx_ea_iswspace ( lmx_ea_wint_t codepoint )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_ea_iswspace`](../text.lm2#L9911):**

```lm2
text\unicode\ea_libc\lmx_ea_iswspace(input_codepoint)
```

**Реализация C:** [iswspace.c:8 (iswspace)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fwchar%2Fiswspace.c&lang=ru#line-8)

Источник: [lmx_ea_libc.h:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-91) · [Адаптер LMX: text.lm2:9851](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9851)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_882686ad9b257eb6"></a>
## `lmx_ea_iswupper`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `codepoint` | `lmx_ea_wint_t` | Значение широкого символа для классификации, преобразования регистра либо определения ширины в столбцах терминала. † |

**Тип результата LMX:** `int`.

```c
int lmx_ea_iswupper ( lmx_ea_wint_t codepoint )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_ea_iswupper`](../text.lm2#L9917):**

```lm2
text\unicode\ea_libc\lmx_ea_iswupper(input_codepoint)
```

**Реализация C:** [iswupper.c:3 (iswupper)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fwchar%2Fiswupper.c&lang=ru#line-3)

Источник: [lmx_ea_libc.h:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-92) · [Адаптер LMX: text.lm2:9851](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9851)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_ba7b1015a91ce359"></a>
## `lmx_ea_iswxdigit`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `codepoint` | `lmx_ea_wint_t` | Значение широкого символа для классификации, преобразования регистра либо определения ширины в столбцах терминала. † |

**Тип результата LMX:** `int`.

```c
int lmx_ea_iswxdigit ( lmx_ea_wint_t codepoint )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_ea_iswxdigit`](../text.lm2#L9923):**

```lm2
text\unicode\ea_libc\lmx_ea_iswxdigit(input_codepoint)
```

**Реализация C:** [iswxdigit.c:3 (iswxdigit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fwchar%2Fiswxdigit.c&lang=ru#line-3)

Источник: [lmx_ea_libc.h:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-93) · [Адаптер LMX: text.lm2:9851](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9851)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_a0ad1e46f99deb5a"></a>
## `lmx_ea_isxdigit`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ch` | `int` | Входное значение символа, интерпретируемое правилами классификации и регистра ASCII этого интерфейса. † |

**Тип результата LMX:** `int`.

```c
int lmx_ea_isxdigit ( int ch )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_ea_isxdigit`](../text.lm2#L1512):**

```lm2
text\ea_libc\lmx_ea_isxdigit(input_ch)
```

**Реализация C:** [isxdigit.c:5 (isxdigit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fctype%2Fisxdigit.c&lang=ru#line-5)

Источник: [lmx_ea_libc.h:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-30) · [Адаптер LMX: text.lm2:1447](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1447)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_b72175bf5ca4bcf3"></a>
## `lmx_ea_labs`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `long` | Знаковое целое либо значение с плавающей точкой, модуль которого запрашивается. † |

**Тип результата LMX:** `long`.

```c
long lmx_ea_labs ( long value )
```

**Нативный результат:** `long`.

**Форма вызова [`lmx_ea_labs`](../math.lm2#L1376):**

```lm2
math\ea_libc\lmx_ea_labs(input_value)
```

**Реализация C:** [labs.c:32 (labs)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Flabs.c&lang=ru#line-32)

Источник: [lmx_ea_libc.h:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-65) · [Адаптер LMX: math.lm2:1371](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1371)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_5988ffbe970a835a"></a>
## `lmx_ea_ldiv`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `long` | Целое делимое для вычисления частного и остатка. † |
| `b` | `long` | Ненулевой целый делитель для вычисления частного и остатка. † |

**Тип результата LMX:** `ldiv_t`.

```c
ldiv_t lmx_ea_ldiv ( long a , long b )
```

**Нативный результат:** `ldiv_t`.

**Форма вызова [`lmx_ea_ldiv`](../math.lm2#L1367):**

```lm2
math\ea_libc\lmx_ea_ldiv(input_a input_b)
```

**Реализация C:** [ldiv.c:35 (ldiv)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Fldiv.c&lang=ru#line-35)

Источник: [lmx_ea_libc.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-69) · [Адаптер LMX: math.lm2:1361](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1361)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_50165eb495cd789e"></a>
## `lmx_ea_llabs`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `value` | `longlong` | Знаковое целое либо значение с плавающей точкой, модуль которого запрашивается. † |

**Тип результата LMX:** `longlong`.

```c
long long lmx_ea_llabs ( long long value )
```

**Нативный результат:** `long long`.

**Форма вызова [`lmx_ea_llabs`](../math.lm2#L1405):**

```lm2
math\ea_libc\lmx_ea_llabs(input_value)
```

**Реализация C:** [llabs.c:29 (llabs)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Fllabs.c&lang=ru#line-29)

Источник: [lmx_ea_libc.h:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-66) · [Адаптер LMX: math.lm2:1400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1400)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_8d958d9728488890"></a>
## `lmx_ea_lldiv`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `longlong` | Целое делимое для вычисления частного и остатка. † |
| `b` | `longlong` | Ненулевой целый делитель для вычисления частного и остатка. † |

**Тип результата LMX:** `lldiv_t`.

```c
lldiv_t lmx_ea_lldiv ( long long a , long long b )
```

**Нативный результат:** `lldiv_t`.

**Форма вызова [`lmx_ea_lldiv`](../math.lm2#L1396):**

```lm2
math\ea_libc\lmx_ea_lldiv(input_a input_b)
```

**Реализация C:** [lldiv.c:30 (lldiv)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Flldiv.c&lang=ru#line-30)

Источник: [lmx_ea_libc.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-70) · [Адаптер LMX: math.lm2:1390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-1390)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_3b3ba37911e6f72b"></a>
## `lmx_ea_memchr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src` | `const: @` | Входная область памяти для поиска совпадающего байта. † |
| `value` | `int` | Искомое значение байта, получаемое преобразованием к беззнаковому символу. † |
| `n` | `size_t` | Число байтов для просмотра, копирования, перемещения либо заполнения. † |

**Тип результата LMX:** `@`.

```c
void * lmx_ea_memchr ( const void * src , int value , size_t n )
```

**Нативный результат:** `void *`.

**Форма вызова [`lmx_ea_memchr`](../os.lm2#L4738):**

```lm2
os\memory\ea_libc\lmx_ea_memchr(input_src input_value input_n)
```

**Реализация C:** [memchr.c:13 (memchr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fmemchr.c&lang=ru#line-13)

Источник: [lmx_ea_libc.h:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-38) · [Адаптер LMX: os.lm2:4729](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4729)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_e3d3c92578b9a147"></a>
## `lmx_ea_memcmp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @` | Одна из двух областей памяти, лексикографически сравниваемых как беззнаковые байты. † |
| `b` | `const: @` | Одна из двух областей памяти, лексикографически сравниваемых как беззнаковые байты. † |
| `n` | `size_t` | Число байтов для просмотра, копирования, перемещения либо заполнения. † |

**Тип результата LMX:** `int`.

```c
int lmx_ea_memcmp ( const void * a , const void * b , size_t n )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_ea_memcmp`](../os.lm2#L4724):**

```lm2
os\memory\ea_libc\lmx_ea_memcmp(input_a input_b input_n)
```

**Реализация C:** [memcmp.c:3 (memcmp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fmemcmp.c&lang=ru#line-3)

Источник: [lmx_ea_libc.h:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-37) · [Адаптер LMX: os.lm2:4716](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4716)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_195a6386dbe920a8"></a>
## `lmx_ea_memcpy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dst` | `@` | Целевое хранилище результата операции. † |
| `src` | `const: @` | Исходные данные операции. † |
| `n` | `size_t` | Число байтов для просмотра, копирования, перемещения либо заполнения. † |

**Тип результата LMX:** `@`.

```c
void * lmx_ea_memcpy ( void * dst , const void * src , size_t n )
```

**Нативный результат:** `void *`.

**Форма вызова [`lmx_ea_memcpy`](../os.lm2#L4775):**

```lm2
os\memory\ea_libc\lmx_ea_memcpy(input_dst input_src input_n)
```

**Реализация C:** [memcpy.c:49 (memcpy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fmemcpy.c&lang=ru#line-49)

Источник: [lmx_ea_libc.h:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-34) · [Адаптер LMX: os.lm2:4766](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4766)

**По теме:** [DevDocs: memcpy (связанная операция C)](https://devdocs.io/c/string/byte/memcpy) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_7d3aad6999a6938d"></a>
## `lmx_ea_memmem`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hay` | `const: @` | Ограниченная байтовая последовательность, в которой ищется образец. † |
| `hay_n` | `size_t` | Длина просматриваемой области памяти в байтах. † |
| `needle` | `const: @` | Байтовый образец для поиска в просматриваемой памяти. † |
| `needle_n` | `size_t` | Длина искомого образца в байтах. † |

**Тип результата LMX:** `@`.

```c
void * lmx_ea_memmem ( const void * hay , size_t hay_n , const void * needle , size_t needle_n )
```

**Нативный результат:** `void *`.

**Форма вызова [`lmx_ea_memmem`](../os.lm2#L4761):**

```lm2
os\memory\ea_libc\lmx_ea_memmem(input_hay input_hay_n input_needle input_needle_n)
```

**Реализация C:** [memmem.c:34 (memmem)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fmemmem.c&lang=ru#line-34)

Источник: [lmx_ea_libc.h:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-40) · [Адаптер LMX: os.lm2:4750](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4750)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_a801a34c83a6bb99"></a>
## `lmx_ea_memmove`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dst` | `@` | Целевое хранилище результата операции. † |
| `src` | `const: @` | Исходные данные операции. † |
| `n` | `size_t` | Число байтов для просмотра, копирования, перемещения либо заполнения. † |

**Тип результата LMX:** `@`.

```c
void * lmx_ea_memmove ( void * dst , const void * src , size_t n )
```

**Нативный результат:** `void *`.

**Форма вызова [`lmx_ea_memmove`](../os.lm2#L4782):**

```lm2
os\memory\ea_libc\lmx_ea_memmove(input_dst input_src input_n)
```

**Реализация C:** [memmove.c:3 (memmove)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fmemmove.c&lang=ru#line-3)

Источник: [lmx_ea_libc.h:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-35) · [Адаптер LMX: os.lm2:4766](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4766)

**По теме:** [DevDocs: memmove (связанная операция C)](https://devdocs.io/c/string/byte/memmove) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_9aec3123261ce331"></a>
## `lmx_ea_memrchr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src` | `const: @` | Входная область памяти для поиска совпадающего байта. † |
| `value` | `int` | Искомое значение байта, получаемое преобразованием к беззнаковому символу. † |
| `n` | `size_t` | Число байтов для просмотра, копирования, перемещения либо заполнения. † |

**Тип результата LMX:** `@`.

```c
void * lmx_ea_memrchr ( const void * src , int value , size_t n )
```

**Нативный результат:** `void *`.

**Форма вызова [`lmx_ea_memrchr`](../os.lm2#L4745):**

```lm2
os\memory\ea_libc\lmx_ea_memrchr(input_src input_value input_n)
```

**Реализация C:** [memrchr.c:7 (__memrchr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fmemrchr.c&lang=ru#line-7)

Источник: [lmx_ea_libc.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-39) · [Адаптер LMX: os.lm2:4729](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4729)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_186cf5fad08173b8"></a>
## `lmx_ea_memset`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dst` | `@` | Целевая область памяти для заполнения повторяющимся байтом. † |
| `value` | `int` | Значение, преобразуемое к беззнаковому байту и записываемое в каждую позицию цели. † |
| `n` | `size_t` | Число байтов для просмотра, копирования, перемещения либо заполнения. † |

**Тип результата LMX:** `@`.

```c
void * lmx_ea_memset ( void * dst , int value , size_t n )
```

**Нативный результат:** `void *`.

**Форма вызова [`lmx_ea_memset`](../os.lm2#L4796):**

```lm2
os\memory\ea_libc\lmx_ea_memset(input_dst input_value input_n)
```

**Реализация C:** [memset.c:7 (memset)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fmemset.c&lang=ru#line-7)

Источник: [lmx_ea_libc.h:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-36) · [Адаптер LMX: os.lm2:4787](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-4787)

**По теме:** [DevDocs: memset (связанная операция C)](https://devdocs.io/c/string/byte/memset) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_2b8cc9503a024faf"></a>
## `lmx_ea_qsort`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `base` | `@` | Первый элемент массива для поиска либо сортировки. † |
| `count` | `size_t` | Число элементов массива, участвующих в операции. † |
| `size` | `size_t` | Размер одного элемента массива в байтах. † |
| `compare` | `comparator` | Обработчик сравнения с отрицательным, нулевым либо положительным результатом согласно порядку элементов. † |

```c
void lmx_ea_qsort ( void * base , size_t count , size_t size , int ( * compare ) ( const void * , const void * ) )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_ea_qsort`](../seq.lm2#L2355):**

```lm2
seq\ea_libc\lmx_ea_qsort(input_base input_count input_size input_compare)
```

**Реализация C:** [qsort.c:255 (qsort)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Fqsort.c&lang=ru#line-255)

Источник: [lmx_ea_libc.h:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-60) · [Адаптер LMX: seq.lm2:2345](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2345)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_e095861ff5677b80"></a>
## `lmx_ea_qsort_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `base` | `@` | Первый элемент массива для поиска либо сортировки. † |
| `count` | `size_t` | Число элементов массива, участвующих в операции. † |
| `size` | `size_t` | Размер одного элемента массива в байтах. † |
| `context` | `@` | Контекст приложения, передаваемый первым аргументом обработчика сравнения. † |
| `compare` | `context_comparator` | Обработчик сравнения с отрицательным, нулевым либо положительным результатом согласно порядку элементов. † |

```c
void lmx_ea_qsort_r ( void * base , size_t count , size_t size , void * context , int ( * compare ) ( void * , const void * , const void * ) )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_ea_qsort_r`](../seq.lm2#L2389):**

```lm2
seq\ea_libc\lmx_ea_qsort_r(input_base input_count input_size input_context input_compare)
```

Источник: [lmx_ea_libc.h:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-61) · [Адаптер LMX: seq.lm2:2377](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2377)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_8a0f7e5dfb168d21"></a>
## `lmx_ea_rand`

### Аргументы

Без аргументов.

**Тип результата LMX:** `int`.

```c
int lmx_ea_rand ( void )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_ea_rand`](../random.lm2#L291):**

```lm2
random\ea_libc\lmx_ea_rand()
```

**Реализация C:** [rand.c:85 (rand)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Frand.c&lang=ru#line-85)

Источник: [lmx_ea_libc.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-74) · [Адаптер LMX: random.lm2:286](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-286)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_7f214dd7071225bf"></a>
## `lmx_ea_rand_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@uint` | Входное и выходное состояние генератора псевдослучайных чисел, продвигаемое для следующего результата. † |

**Тип результата LMX:** `int`.

```c
int lmx_ea_rand_r ( unsigned int * state )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_ea_rand_r`](../random.lm2#L301):**

```lm2
random\ea_libc\lmx_ea_rand_r(input_state)
```

**Реализация C:** [rand.c:76 (rand_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Frand.c&lang=ru#line-76)

Источник: [lmx_ea_libc.h:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-75) · [Адаптер LMX: random.lm2:296](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-296)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_477788641df03cf1"></a>
## `lmx_ea_srand`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `seed` | `uint` | Начальное значение состояния генератора псевдослучайных чисел. † |

```c
void lmx_ea_srand ( unsigned int seed )
```

**Нативный результат:** `void`.

**Форма вызова [`lmx_ea_srand`](../random.lm2#L310):**

```lm2
random\ea_libc\lmx_ea_srand(input_seed)
```

**Реализация C:** [rand.c:90 (srand)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Frand.c&lang=ru#line-90)

Источник: [lmx_ea_libc.h:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-76) · [Адаптер LMX: random.lm2:306](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=ru#line-306)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_3a6fd19398f31ffe"></a>
## `lmx_ea_strchr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `const: @char` | Исходный текст с завершающим нулём для просмотра, поиска либо копирования. † |
| `c` | `int` | Значение символа, первое либо последнее вхождение которого запрашивается. † |

**Тип результата LMX:** `@char`.

```c
char * lmx_ea_strchr ( const char * s , int c )
```

**Нативный результат:** `char *`.

**Форма вызова [`lmx_ea_strchr`](../text.lm2#L1564):**

```lm2
text\ea_libc\lmx_ea_strchr(input_s input_c)
```

**Реализация C:** [strchr.c:7 (strchr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrchr.c&lang=ru#line-7)

Источник: [lmx_ea_libc.h:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-46) · [Адаптер LMX: text.lm2:1557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1557)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_0d5d07337858b7a6"></a>
## `lmx_ea_strchrnul`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `const: @char` | Исходный текст с завершающим нулём для просмотра, поиска либо копирования. † |
| `c` | `int` | Значение символа, первое либо последнее вхождение которого запрашивается. † |

**Тип результата LMX:** `@char`.

```c
char * lmx_ea_strchrnul ( const char * s , int c )
```

**Нативный результат:** `char *`.

**Форма вызова [`lmx_ea_strchrnul`](../text.lm2#L1570):**

```lm2
text\ea_libc\lmx_ea_strchrnul(input_s input_c)
```

**Реализация C:** [strchrnul.c:13 (__strchrnul)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrchrnul.c&lang=ru#line-13)

Источник: [lmx_ea_libc.h:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-47) · [Адаптер LMX: text.lm2:1557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1557)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_f16b3223a7de23a8"></a>
## `lmx_ea_strcmp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @char` | Одна из двух строк с завершающим нулём, сравниваемых по порядку. † |
| `b` | `const: @char` | Одна из двух строк с завершающим нулём, сравниваемых по порядку. † |

**Тип результата LMX:** `int`.

```c
int lmx_ea_strcmp ( const char * a , const char * b )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_ea_strcmp`](../text.lm2#L1378):**

```lm2
text\ea_libc\lmx_ea_strcmp(input_a input_b)
```

**Реализация C:** [strcmp.c:12 (strcmp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrcmp.c&lang=ru#line-12)

Источник: [lmx_ea_libc.h:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-43) · [Адаптер LMX: text.lm2:1372](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1372)

**По теме:** [DevDocs: strcmp (связанная операция C)](https://devdocs.io/c/string/byte/strcmp) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_b424c41a817776bd"></a>
## `lmx_ea_strcoll`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @char` | Одна из двух строк с завершающим нулём, сравниваемых по порядку. † |
| `b` | `const: @char` | Одна из двух строк с завершающим нулём, сравниваемых по порядку. † |

**Тип результата LMX:** `int`.

```c
int lmx_ea_strcoll ( const char * a , const char * b )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_ea_strcoll`](../text.lm2#L1384):**

```lm2
text\ea_libc\lmx_ea_strcoll(input_a input_b)
```

**Реализация C:** [strcoll.c:3 (strcoll)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrcoll.c&lang=ru#line-3)

Источник: [lmx_ea_libc.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-45) · [Адаптер LMX: text.lm2:1372](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1372)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_4b4594aaf822e48b"></a>
## `lmx_ea_strcspn`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `const: @char` | Исходный текст с завершающим нулём для просмотра, поиска либо копирования. † |
| `reject` | `const: @char` | Набор символов, определяющий отклоняемую либо принимаемую часть просмотра. † |

**Тип результата LMX:** `size_t`.

```c
size_t lmx_ea_strcspn ( const char * s , const char * reject )
```

**Нативный результат:** `size_t`.

**Форма вызова [`lmx_ea_strcspn`](../text.lm2#L1424):**

```lm2
text\ea_libc\lmx_ea_strcspn(input_s input_reject)
```

**Реализация C:** [strcspn.c:8 (strcspn)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrcspn.c&lang=ru#line-8)

Источник: [lmx_ea_libc.h:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-52) · [Адаптер LMX: text.lm2:1418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1418)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)

<a id="scenario-more_systems_ea_overlap_move"></a>
**Удалить префикс с перекрытием областей памяти**

В строке «prefix:value» найдём двоеточие и сдвинем значение к началу. memmove корректно работает, когда исходная и целевая области перекрываются.

```lm3
include: "../bindings/os.lm2"
include: "../bindings/text.lm2"
include: "../bindings/standard.lm2"

MoreSystemsEaOverlapMove:
    return: int
    run:
        []char: buffer := "prefix:value"
        size_t: prefix := text\ea_libc\lmx_ea_strcspn(@buffer[0] ":")
        Standard\assert(prefix = 6)
        size_t: remaining := text\ea_libc\lmx_ea_strlen(@buffer[0]) - prefix
        Standard\assert(os\memory\ea_libc\lmx_ea_memmove(@buffer[0] @buffer[prefix + 1] remaining) = @buffer[0])
        Standard\assert(text\ea_libc\lmx_ea_strlen(@buffer[0]) = 5 && Standard\strcmp(@buffer[0] "value") = 0)
        Standard\puts("overlapping move: prefix:value -> value")
        return: 0
```

Получится строка «value» длиной 5. Завершающий нулевой байт переносится вместе с содержимым.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_ea_overlap_move.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_ea_overlap_move.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_4c096699a7ad0c90"></a>
## `lmx_ea_strdup`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `const: @char` | Исходный текст с завершающим нулём для просмотра, поиска либо копирования. † |

**Тип результата LMX:** `@char`.

```c
char * lmx_ea_strdup ( const char * s )
```

**Нативный результат:** `char *`.

**Форма вызова [`lmx_ea_strdup`](../text.lm2#L1433):**

```lm2
text\ea_libc\lmx_ea_strdup(input_s)
```

**Реализация C:** [strdup.c:42 (strdup)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrdup.c&lang=ru#line-42)

Источник: [lmx_ea_libc.h:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-56) · [Адаптер LMX: text.lm2:1428](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1428)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_0dafa6ac0fc5efb1"></a>
## `lmx_ea_strlen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `const: @char` | Исходный текст с завершающим нулём для просмотра, поиска либо копирования. † |

**Тип результата LMX:** `size_t`.

```c
size_t lmx_ea_strlen ( const char * s )
```

**Нативный результат:** `size_t`.

**Форма вызова [`lmx_ea_strlen`](../text.lm2#L1442):**

```lm2
text\ea_libc\lmx_ea_strlen(input_s)
```

**Реализация C:** [strlen.c:77 (strlen)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrlen.c&lang=ru#line-77)

Источник: [lmx_ea_libc.h:41](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-41) · [Адаптер LMX: text.lm2:1437](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1437)

**По теме:** [DevDocs: strlen (связанная операция C)](https://devdocs.io/c/string/byte/strlen) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_893acb003324ce93"></a>
## `lmx_ea_strncmp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `const: @char` | Одна из двух строк с завершающим нулём, сравниваемых по порядку. † |
| `b` | `const: @char` | Одна из двух строк с завершающим нулём, сравниваемых по порядку. † |
| `n` | `size_t` | Максимальное число сравниваемых байтов символов. † |

**Тип результата LMX:** `int`.

```c
int lmx_ea_strncmp ( const char * a , const char * b , size_t n )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_ea_strncmp`](../text.lm2#L1540):**

```lm2
text\ea_libc\lmx_ea_strncmp(input_a input_b input_n)
```

**Реализация C:** [strncmp.c:12 (strncmp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrncmp.c&lang=ru#line-12)

Источник: [lmx_ea_libc.h:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-44) · [Адаптер LMX: text.lm2:1532](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1532)

**По теме:** [DevDocs: strncmp (связанная операция C)](https://devdocs.io/c/string/byte/strncmp) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_af70e9b7496fadeb"></a>
## `lmx_ea_strndup`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `const: @char` | Исходный текст с завершающим нулём для просмотра, поиска либо копирования. † |
| `n` | `size_t` | Максимальное число копируемых исходных байтов перед добавлением завершающего нуля. † |

**Тип результата LMX:** `@char`.

```c
char * lmx_ea_strndup ( const char * s , size_t n )
```

**Нативный результат:** `char *`.

**Форма вызова [`lmx_ea_strndup`](../text.lm2#L1626):**

```lm2
text\ea_libc\lmx_ea_strndup(input_s input_n)
```

**Реализация C:** [strndup.c:41 (strndup)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrndup.c&lang=ru#line-41)

Источник: [lmx_ea_libc.h:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-57) · [Адаптер LMX: text.lm2:1619](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1619)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_b65c4b69b25773d0"></a>
## `lmx_ea_strnlen`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `const: @char` | Исходный текст с завершающим нулём для просмотра, поиска либо копирования. † |
| `max_n` | `size_t` | Максимальное число просматриваемых байтов при измерении длины строки. † |

**Тип результата LMX:** `size_t`.

```c
size_t lmx_ea_strnlen ( const char * s , size_t max_n )
```

**Нативный результат:** `size_t`.

**Форма вызова [`lmx_ea_strnlen`](../text.lm2#L1615):**

```lm2
text\ea_libc\lmx_ea_strnlen(input_s input_max_n)
```

**Реализация C:** [strnlen.c:21 (strnlen)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrnlen.c&lang=ru#line-21)

Источник: [lmx_ea_libc.h:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-42) · [Адаптер LMX: text.lm2:1608](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1608)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_b87fbb57672d5fc6"></a>
## `lmx_ea_strnstr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `const: @char` | Исходный текст с завершающим нулём для просмотра, поиска либо копирования. † |
| `needle` | `const: @char` | Подстрока с завершающим нулём, искомая во входной строке. † |
| `n` | `size_t` | Максимальное число входных байтов для поиска подстроки. † |

**Тип результата LMX:** `@char`.

```c
char * lmx_ea_strnstr ( const char * s , const char * needle , size_t n )
```

**Нативный результат:** `char *`.

**Форма вызова [`lmx_ea_strnstr`](../text.lm2#L1552):**

```lm2
text\ea_libc\lmx_ea_strnstr(input_s input_needle input_n)
```

**Реализация C:** [strnstr.c:48 (strnstr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrnstr.c&lang=ru#line-48)

Источник: [lmx_ea_libc.h:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-50) · [Адаптер LMX: text.lm2:1544](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1544)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_a052a2f5cfd18d9c"></a>
## `lmx_ea_strpbrk`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `const: @char` | Исходный текст с завершающим нулём для просмотра, поиска либо копирования. † |
| `accept` | `const: @char` | Набор символов, определяющий отклоняемую либо принимаемую часть просмотра. † |

**Тип результата LMX:** `@char`.

```c
char * lmx_ea_strpbrk ( const char * s , const char * accept )
```

**Нативный результат:** `char *`.

**Форма вызова [`lmx_ea_strpbrk`](../text.lm2#L1394):**

```lm2
text\ea_libc\lmx_ea_strpbrk(input_s input_accept)
```

**Реализация C:** [strpbrk.c:3 (strpbrk)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrpbrk.c&lang=ru#line-3)

Источник: [lmx_ea_libc.h:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-53) · [Адаптер LMX: text.lm2:1388](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1388)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_fe23867f572ba5f5"></a>
## `lmx_ea_strrchr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `const: @char` | Исходный текст с завершающим нулём для просмотра, поиска либо копирования. † |
| `c` | `int` | Значение символа, первое либо последнее вхождение которого запрашивается. † |

**Тип результата LMX:** `@char`.

```c
char * lmx_ea_strrchr ( const char * s , int c )
```

**Нативный результат:** `char *`.

**Форма вызова [`lmx_ea_strrchr`](../text.lm2#L1576):**

```lm2
text\ea_libc\lmx_ea_strrchr(input_s input_c)
```

**Реализация C:** [strrchr.c:7 (strrchr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrrchr.c&lang=ru#line-7)

Источник: [lmx_ea_libc.h:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-48) · [Адаптер LMX: text.lm2:1557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1557)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_4727878fa1459595"></a>
## `lmx_ea_strspn`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `const: @char` | Исходный текст с завершающим нулём для просмотра, поиска либо копирования. † |
| `accept` | `const: @char` | Набор символов, определяющий отклоняемую либо принимаемую часть просмотра. † |

**Тип результата LMX:** `size_t`.

```c
size_t lmx_ea_strspn ( const char * s , const char * accept )
```

**Нативный результат:** `size_t`.

**Форма вызова [`lmx_ea_strspn`](../text.lm2#L1404):**

```lm2
text\ea_libc\lmx_ea_strspn(input_s input_accept)
```

**Реализация C:** [strspn.c:7 (strspn)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrspn.c&lang=ru#line-7)

Источник: [lmx_ea_libc.h:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-51) · [Адаптер LMX: text.lm2:1398](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1398)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_aed8f20708db2b49"></a>
## `lmx_ea_strstr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `const: @char` | Исходный текст с завершающим нулём для просмотра, поиска либо копирования. † |
| `needle` | `const: @char` | Подстрока с завершающим нулём, искомая во входной строке. † |

**Тип результата LMX:** `@char`.

```c
char * lmx_ea_strstr ( const char * s , const char * needle )
```

**Нативный результат:** `char *`.

**Форма вызова [`lmx_ea_strstr`](../text.lm2#L1414):**

```lm2
text\ea_libc\lmx_ea_strstr(input_s input_needle)
```

**Реализация C:** [strstr.c:38 (strstr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrstr.c&lang=ru#line-38)

Источник: [lmx_ea_libc.h:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-49) · [Адаптер LMX: text.lm2:1408](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1408)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_c386dfe19cc64895"></a>
## `lmx_ea_strtok`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `@char` | Изменяемый текст для выделения токенов либо ноль для продолжения прежнего просмотра. † |
| `delimiters` | `const: @char` | Набор символов-разделителей токенов. † |

**Тип результата LMX:** `@char`.

```c
char * lmx_ea_strtok ( char * s , const char * delimiters )
```

**Нативный результат:** `char *`.

**Форма вызова [`lmx_ea_strtok`](../text.lm2#L1638):**

```lm2
text\ea_libc\lmx_ea_strtok(input_s input_delimiters)
```

**Реализация C:** [strtok.c:103 (strtok)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrtok.c&lang=ru#line-103)

Источник: [lmx_ea_libc.h:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-54) · [Адаптер LMX: text.lm2:1631](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1631)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_c9c6d0a2e021197d"></a>
## `lmx_ea_strtok_r`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `@char` | Изменяемый текст для выделения токенов либо ноль для продолжения прежнего просмотра. † |
| `delimiters` | `const: @char` | Набор символов-разделителей токенов. † |
| `state` | `@@char` | Входная и выходная позиция просмотра, сохраняемая между вызовами выделения токенов. † |

**Тип результата LMX:** `@char`.

```c
char * lmx_ea_strtok_r ( char * s , const char * delimiters , char * * state )
```

**Нативный результат:** `char *`.

**Форма вызова [`lmx_ea_strtok_r`](../text.lm2#L1652):**

```lm2
text\ea_libc\lmx_ea_strtok_r(input_s input_delimiters input_state)
```

**Реализация C:** [strtok.c:43 (__strtok_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fstrtok.c&lang=ru#line-43)

Источник: [lmx_ea_libc.h:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-55) · [Адаптер LMX: text.lm2:1643](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1643)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_200a47fe616baea8"></a>
## `lmx_ea_strtoll`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `const: @char` | Текстовое представление целого для разбора. † |
| `end` | `@@char` | Принимает указатель на первый символ, не использованный при разборе числа. † |
| `base` | `int` | Основание системы счисления от 2 до 36 либо ноль для автоматического определения по префиксу. † |

**Тип результата LMX:** `longlong`.

```c
long long lmx_ea_strtoll ( const char * s , char * * end , int base )
```

**Нативный результат:** `long long`.

**Форма вызова [`lmx_ea_strtoll`](../text.lm2#L1590):**

```lm2
text\ea_libc\lmx_ea_strtoll(input_s input_end input_base)
```

**Реализация C:** [strtoll.c:43 (strtoll)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Fstrtoll.c&lang=ru#line-43)

Источник: [lmx_ea_libc.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-72) · [Адаптер LMX: text.lm2:1581](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1581)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_6d1f6cefc50d5e7f"></a>
## `lmx_ea_strtoull`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `const: @char` | Текстовое представление целого для разбора. † |
| `end` | `@@char` | Принимает указатель на первый символ, не использованный при разборе числа. † |
| `base` | `int` | Основание системы счисления от 2 до 36 либо ноль для автоматического определения по префиксу. † |

**Тип результата LMX:** `ulonglong`.

```c
unsigned long long lmx_ea_strtoull ( const char * s , char * * end , int base )
```

**Нативный результат:** `unsigned long long`.

**Форма вызова [`lmx_ea_strtoull`](../text.lm2#L1603):**

```lm2
text\ea_libc\lmx_ea_strtoull(input_s input_end input_base)
```

**Реализация C:** [strtoull.c:44 (strtoull)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Fstrtoull.c&lang=ru#line-44)

Источник: [lmx_ea_libc.h:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-73) · [Адаптер LMX: text.lm2:1594](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1594)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_83bf3228014ee731"></a>
## `lmx_ea_toascii`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ch` | `int` | Входное значение символа, интерпретируемое правилами классификации и регистра ASCII этого интерфейса. † |

**Тип результата LMX:** `int`.

```c
int lmx_ea_toascii ( int ch )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_ea_toascii`](../text.lm2#L1517):**

```lm2
text\ea_libc\lmx_ea_toascii(input_ch)
```

**Реализация C:** [toascii.c:5 (toascii)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fctype%2Ftoascii.c&lang=ru#line-5)

Источник: [lmx_ea_libc.h:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-31) · [Адаптер LMX: text.lm2:1447](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1447)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_5ade8e04ec5676be"></a>
## `lmx_ea_tolower`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ch` | `int` | Входное значение символа, интерпретируемое правилами классификации и регистра ASCII этого интерфейса. † |

**Тип результата LMX:** `int`.

```c
int lmx_ea_tolower ( int ch )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_ea_tolower`](../text.lm2#L1522):**

```lm2
text\ea_libc\lmx_ea_tolower(input_ch)
```

**Реализация C:** [tolower.c:5 (tolower)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fctype%2Ftolower.c&lang=ru#line-5)

Источник: [lmx_ea_libc.h:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-32) · [Адаптер LMX: text.lm2:1447](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1447)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_d2556c868cc855f7"></a>
## `lmx_ea_toupper`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ch` | `int` | Входное значение символа, интерпретируемое правилами классификации и регистра ASCII этого интерфейса. † |

**Тип результата LMX:** `int`.

```c
int lmx_ea_toupper ( int ch )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_ea_toupper`](../text.lm2#L1527):**

```lm2
text\ea_libc\lmx_ea_toupper(input_ch)
```

**Реализация C:** [toupper.c:5 (toupper)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fctype%2Ftoupper.c&lang=ru#line-5)

Источник: [lmx_ea_libc.h:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-33) · [Адаптер LMX: text.lm2:1447](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-1447)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_6802a02e168f542e"></a>
## `lmx_ea_towlower`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `codepoint` | `lmx_ea_wint_t` | Значение широкого символа для классификации, преобразования регистра либо определения ширины в столбцах терминала. † |

**Тип результата LMX:** `lmx_ea_wint_t`.

```c
lmx_ea_wint_t lmx_ea_towlower ( lmx_ea_wint_t codepoint )
```

**Нативный результат:** `lmx_ea_wint_t`.

**Форма вызова [`lmx_ea_towlower`](../text.lm2#L9841):**

```lm2
text\unicode\ea_libc\lmx_ea_towlower(input_codepoint)
```

**Реализация C:** [towlower.c:4 (towlower)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fwchar%2Ftowlower.c&lang=ru#line-4)

Источник: [lmx_ea_libc.h:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-94) · [Адаптер LMX: text.lm2:9835](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9835)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_4f3011b6e5f53d8c"></a>
## `lmx_ea_towupper`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `codepoint` | `lmx_ea_wint_t` | Значение широкого символа для классификации, преобразования регистра либо определения ширины в столбцах терминала. † |

**Тип результата LMX:** `lmx_ea_wint_t`.

```c
lmx_ea_wint_t lmx_ea_towupper ( lmx_ea_wint_t codepoint )
```

**Нативный результат:** `lmx_ea_wint_t`.

**Форма вызова [`lmx_ea_towupper`](../text.lm2#L9847):**

```lm2
text\unicode\ea_libc\lmx_ea_towupper(input_codepoint)
```

**Реализация C:** [towupper.c:4 (towupper)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fwchar%2Ftowupper.c&lang=ru#line-4)

Источник: [lmx_ea_libc.h:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-95) · [Адаптер LMX: text.lm2:9835](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9835)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_6afd8f3ab868a826"></a>
## `lmx_ea_wcswidth`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `text` | `const: @lmx_ea_wchar_t` | Текст из широких символов, ширина отображения которого измеряется. † |
| `count` | `size_t` | Максимальное число просматриваемых элементов широких символов. † |

**Тип результата LMX:** `int`.

```c
int lmx_ea_wcswidth ( const lmx_ea_wchar_t * text , size_t count )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_ea_wcswidth`](../text.lm2#L9935):**

```lm2
text\unicode\ea_libc\lmx_ea_wcswidth(input_text input_count)
```

**Реализация C:** [wcswidth.c:3 (wcswidth)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fwchar%2Fwcswidth.c&lang=ru#line-3)

Источник: [lmx_ea_libc.h:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-97) · [Адаптер LMX: text.lm2:9928](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9928)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)


<a id="method-capi_b60b4a06924be000"></a>
## `lmx_ea_wcwidth`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `codepoint` | `lmx_ea_wchar_t` | Значение широкого символа для классификации, преобразования регистра либо определения ширины в столбцах терминала. † |

**Тип результата LMX:** `int`.

```c
int lmx_ea_wcwidth ( lmx_ea_wchar_t codepoint )
```

**Нативный результат:** `int`.

**Форма вызова [`lmx_ea_wcwidth`](../text.lm2#L9818):**

```lm2
text\unicode\ea_libc\lmx_ea_wcwidth(input_codepoint)
```

**Реализация C:** [wcwidth.c:14 (wcwidth)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fwchar%2Fwcwidth.c&lang=ru#line-14)

Источник: [lmx_ea_libc.h:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=ru#line-96) · [Адаптер LMX: text.lm2:9812](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-9812)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: Стандартная библиотека языка Си](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F_%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0_%D1%8F%D0%B7%D1%8B%D0%BA%D0%B0_%D0%A1%D0%B8) · [Репозиторий: ea_libc](https://github.com/embeddedartistry/libc)
