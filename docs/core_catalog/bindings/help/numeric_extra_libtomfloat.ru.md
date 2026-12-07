# numeric_extra:libtomfloat — справка по методам

Закреплённая версия исходников: `0.02 / e7812b59bbe1`. Лицензия: Общественное достояние или WTFPL-2.0 (двойное лицензирование исходной библиотеки).

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

<a id="method-capi_87cafad4034d4a0a"></a>
## `mpf_abs`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_float *` | Параметр исходного C-объявления. |
| `b` | `mp_float *` | Параметр исходного C-объявления. |

```c
int mpf_abs ( mp_float * a , mp_float * b )
```

operator знаков

LibTomFloat, библиотека операций с плавающей запятой многократной точности

LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libtomfloat\mpf_abs(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpf_abs.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_abs.c#L1) · [tomfloat.h:62](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L62) · [tomfloat.h:63](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L63)


<a id="method-capi_688b08b1817f98c5"></a>
## `mpf_acos`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_float *` | Параметр исходного C-объявления. |
| `b` | `mp_float *` | Параметр исходного C-объявления. |

```c
int mpf_acos ( mp_float * a , mp_float * b )
```

б = акос(а)

LibTomFloat, библиотека операций с плавающей запятой многократной точности

LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libtomfloat\mpf_acos(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpf_acos.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_acos.c#L1) · [tomfloat.h:97](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L97) · [tomfloat.h:97](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L97)


<a id="method-capi_ffcea5ccf6129986"></a>
## `mpf_add`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_float *` | Параметр исходного C-объявления. |
| `b` | `mp_float *` | Параметр исходного C-объявления. |
| `c` | `mp_float *` | Параметр исходного C-объявления. |

```c
int mpf_add ( mp_float * a , mp_float * b , mp_float * c )
```

в = а + б

LibTomFloat, библиотека операций с плавающей запятой многократной точности

LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libtomfloat\mpf_add(a := input_a; b := input_b; c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpf_add.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_add.c#L1) · [tomfloat.h:69](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L69) · [tomfloat.h:69](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L69)


<a id="method-capi_f44fa6912feb2c9e"></a>
## `mpf_add_d`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_float *` | Параметр исходного C-объявления. |
| `b` | `long` | Параметр исходного C-объявления. |
| `c` | `mp_float *` | Параметр исходного C-объявления. |

```c
int mpf_add_d ( mp_float * a , long b , mp_float * c )
```

в = а + б

LibTomFloat, библиотека операций с плавающей запятой многократной точности

LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libtomfloat\mpf_add_d(a := input_a; b := input_b; c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpf_add_d.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_add_d.c#L1) · [tomfloat.h:75](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L75) · [tomfloat.h:75](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L75)


<a id="method-capi_e70f465842658115"></a>
## `mpf_asin`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_float *` | Параметр исходного C-объявления. |
| `b` | `mp_float *` | Параметр исходного C-объявления. |

```c
int mpf_asin ( mp_float * a , mp_float * b )
```

б = асин(а)

LibTomFloat, библиотека операций с плавающей запятой многократной точности

LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libtomfloat\mpf_asin(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpf_asin.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_asin.c#L1) · [tomfloat.h:98](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L98) · [tomfloat.h:98](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L98)


<a id="method-capi_fc987d7507330bc2"></a>
## `mpf_atan`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_float *` | Параметр исходного C-объявления. |
| `b` | `mp_float *` | Параметр исходного C-объявления. |

```c
int mpf_atan ( mp_float * a , mp_float * b )
```

б = атан(а)

y = y - (tan(y) - x)/(tan(y+0.1)-tan(x))

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libtomfloat\mpf_atan(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpf_atan.c:15](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_atan.c#L15) · [tomfloat.h:99](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L99) · [tomfloat.h:99](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L99)


<a id="method-capi_20240fc501ba4d4f"></a>
## `mpf_clear`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_float *` | Параметр исходного C-объявления. |

```c
void mpf_clear ( mp_float * a )
```

LibTomFloat, библиотека операций с плавающей запятой многократной точности

LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

**Native result:** `void`.

**Форма вызова:**

```lm2
number\real\libtomfloat\mpf_clear(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpf_clear.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_clear.c#L1) · [tomfloat.h:27](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L27)


<a id="method-capi_2f1b4a09677d8ef8"></a>
## `mpf_clear_multi`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_float *` | Параметр исходного C-объявления. |
| `varargs` | `...` | Параметр исходного C-объявления. |

Дополнительные аргументы variadic; требуется конкретная native specialization.

```c
void mpf_clear_multi ( mp_float * a , ... )
```

**Native result:** `void`.

**Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

Источник: [tomfloat.h:30](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L30)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_48095c3c0ba9665c"></a>
## `mpf_cmp`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_float *` | Параметр исходного C-объявления. |
| `b` | `mp_float *` | Параметр исходного C-объявления. |

```c
int mpf_cmp ( mp_float * a , mp_float * b )
```

сравнивает

LibTomFloat, библиотека операций с плавающей запятой многократной точности

LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libtomfloat\mpf_cmp(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpf_cmp.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_cmp.c#L1) · [tomfloat.h:80](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L80) · [tomfloat.h:81](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L81)


<a id="method-capi_2f9408b56a46ad38"></a>
## `mpf_cmp_d`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_float *` | Параметр исходного C-объявления. |
| `b` | `long` | Параметр исходного C-объявления. |
| `res` | `int *` | Параметр исходного C-объявления. |

```c
int mpf_cmp_d ( mp_float * a , long b , int * res )
```

LibTomFloat, библиотека операций с плавающей запятой многократной точности

LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libtomfloat\mpf_cmp_d(a := input_a; b := input_b; res := input_res)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpf_cmp_d.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_cmp_d.c#L1) · [tomfloat.h:82](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L82)


<a id="method-capi_f730f5dac6fc7c4d"></a>
## `mpf_const_0`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_float *` | Параметр исходного C-объявления. |

```c
int mpf_const_0 ( mp_float * a )
```

константы

ноль определяется как 0 * 2^1

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libtomfloat\mpf_const_0(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpf_const_0.c:15](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_const_0.c#L15) · [tomfloat.h:42](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L42) · [tomfloat.h:43](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L43)


<a id="method-capi_98ca656df55090da"></a>
## `mpf_const_1pi`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_float *` | Параметр исходного C-объявления. |

```c
int mpf_const_1pi ( mp_float * a )
```

1/Пи

LibTomFloat, библиотека операций с плавающей запятой многократной точности

LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libtomfloat\mpf_const_1pi(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpf_const_1pi.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_const_1pi.c#L1) · [tomfloat.h:56](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L56) · [tomfloat.h:56](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L56)


<a id="method-capi_7b0ed449f1d4ffcc"></a>
## `mpf_const_1r2`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_float *` | Параметр исходного C-объявления. |

```c
int mpf_const_1r2 ( mp_float * a )
```

1/кв.(2)

LibTomFloat, библиотека операций с плавающей запятой многократной точности

LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libtomfloat\mpf_const_1r2(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpf_const_1r2.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_const_1r2.c#L1) · [tomfloat.h:60](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L60) · [tomfloat.h:60](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L60)


<a id="method-capi_7aa952d7cb6ac57f"></a>
## `mpf_const_2pi`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_float *` | Параметр исходного C-объявления. |

```c
int mpf_const_2pi ( mp_float * a )
```

2/Пи

LibTomFloat, библиотека операций с плавающей запятой многократной точности

LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libtomfloat\mpf_const_2pi(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpf_const_2pi.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_const_2pi.c#L1) · [tomfloat.h:57](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L57) · [tomfloat.h:57](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L57)


<a id="method-capi_c333f3df8b97b454"></a>
## `mpf_const_2rpi`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_float *` | Параметр исходного C-объявления. |

```c
int mpf_const_2rpi ( mp_float * a )
```

2/кв.(Пи)

LibTomFloat, библиотека операций с плавающей запятой многократной точности

LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libtomfloat\mpf_const_2rpi(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpf_const_2rpi.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_const_2rpi.c#L1) · [tomfloat.h:58](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L58) · [tomfloat.h:58](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L58)


<a id="method-capi_18a254230cc03683"></a>
## `mpf_const_d`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_float *` | Параметр исходного C-объявления. |
| `d` | `long` | Параметр исходного C-объявления. |

```c
int mpf_const_d ( mp_float * a , long d )
```

действительный д

LibTomFloat, библиотека операций с плавающей запятой многократной точности

LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libtomfloat\mpf_const_d(a := input_a; d := input_d)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpf_const_d.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_const_d.c#L1) · [tomfloat.h:44](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L44) · [tomfloat.h:44](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L44)


<a id="method-capi_a9c26559e130ddba"></a>
## `mpf_const_e`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_float *` | Параметр исходного C-объявления. |

```c
int mpf_const_e ( mp_float * a )
```

математические константы в том виде, в котором они представлены в math.h

LibTomFloat, библиотека операций с плавающей запятой многократной точности

LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libtomfloat\mpf_const_e(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpf_const_e.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_const_e.c#L1) · [tomfloat.h:48](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L48) · [tomfloat.h:49](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L49)


<a id="method-capi_d4cf5f51443d88f1"></a>
## `mpf_const_l10e`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_float *` | Параметр исходного C-объявления. |

```c
int mpf_const_l10e ( mp_float * a )
```

log_10 е

LibTomFloat, библиотека операций с плавающей запятой многократной точности

LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libtomfloat\mpf_const_l10e(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpf_const_l10e.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_const_l10e.c#L1) · [tomfloat.h:51](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L51) · [tomfloat.h:51](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L51)


<a id="method-capi_02d37ba18de7d7bc"></a>
## `mpf_const_l2e`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_float *` | Параметр исходного C-объявления. |

```c
int mpf_const_l2e ( mp_float * a )
```

log_2 е

LibTomFloat, библиотека операций с плавающей запятой многократной точности

LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libtomfloat\mpf_const_l2e(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpf_const_l2e.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_const_l2e.c#L1) · [tomfloat.h:50](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L50) · [tomfloat.h:50](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L50)


<a id="method-capi_007bc709b0f5f8a4"></a>
## `mpf_const_le2`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_float *` | Параметр исходного C-объявления. |

```c
int mpf_const_le2 ( mp_float * a )
```

log_e 2

LibTomFloat, библиотека операций с плавающей запятой многократной точности

LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libtomfloat\mpf_const_le2(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpf_const_le2.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_const_le2.c#L1) · [tomfloat.h:52](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L52) · [tomfloat.h:52](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L52)


<a id="method-capi_3fbe6e72764f71ef"></a>
## `mpf_const_ln_d`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_float *` | Параметр исходного C-объявления. |
| `b` | `long` | Параметр исходного C-объявления. |

```c
int mpf_const_ln_d ( mp_float * a , long b )
```

а = ln(б)

LibTomFloat, библиотека операций с плавающей запятой многократной точности

LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libtomfloat\mpf_const_ln_d(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpf_const_ln_d.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_const_ln_d.c#L1) · [tomfloat.h:45](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L45) · [tomfloat.h:45](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L45)


<a id="method-capi_84bae14db7413476"></a>
## `mpf_const_pi`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_float *` | Параметр исходного C-объявления. |

```c
int mpf_const_pi ( mp_float * a )
```

Пи

Пи = 4 Арктана(1)

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libtomfloat\mpf_const_pi(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpf_const_pi.c:16](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_const_pi.c#L16) · [tomfloat.h:53](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L53) · [tomfloat.h:53](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L53)


<a id="method-capi_e8c0c280fa256be8"></a>
## `mpf_const_pi2`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_float *` | Параметр исходного C-объявления. |

```c
int mpf_const_pi2 ( mp_float * a )
```

Пи/2

LibTomFloat, библиотека операций с плавающей запятой многократной точности

LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libtomfloat\mpf_const_pi2(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpf_const_pi2.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_const_pi2.c#L1) · [tomfloat.h:54](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L54) · [tomfloat.h:54](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L54)


<a id="method-capi_375b1c9ba8112b5c"></a>
## `mpf_const_pi4`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_float *` | Параметр исходного C-объявления. |

```c
int mpf_const_pi4 ( mp_float * a )
```

Пи/4

LibTomFloat, библиотека операций с плавающей запятой многократной точности

LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libtomfloat\mpf_const_pi4(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpf_const_pi4.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_const_pi4.c#L1) · [tomfloat.h:55](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L55) · [tomfloat.h:55](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L55)


<a id="method-capi_8a841622c7c8fd55"></a>
## `mpf_const_r2`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_float *` | Параметр исходного C-объявления. |

```c
int mpf_const_r2 ( mp_float * a )
```

кврт(2)

LibTomFloat, библиотека операций с плавающей запятой многократной точности

LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libtomfloat\mpf_const_r2(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpf_const_r2.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_const_r2.c#L1) · [tomfloat.h:59](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L59) · [tomfloat.h:59](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L59)


<a id="method-capi_fc0c8b3f89779159"></a>
## `mpf_const_sqrt_d`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_float *` | Параметр исходного C-объявления. |
| `b` | `long` | Параметр исходного C-объявления. |

```c
int mpf_const_sqrt_d ( mp_float * a , long b )
```

а = sqrt(б);

LibTomFloat, библиотека операций с плавающей запятой многократной точности

LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libtomfloat\mpf_const_sqrt_d(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpf_const_sqrt_d.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_const_sqrt_d.c#L1) · [tomfloat.h:46](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L46) · [tomfloat.h:46](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L46)


<a id="method-capi_2f421e9a36dd92d9"></a>
## `mpf_copy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `src` | `mp_float *` | Параметр исходного C-объявления. |
| `dest` | `mp_float *` | Параметр исходного C-объявления. |

```c
int mpf_copy ( mp_float * src , mp_float * dest )
```

LibTomFloat, библиотека операций с плавающей запятой многократной точности

LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libtomfloat\mpf_copy(src := input_src; dest := input_dest)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpf_copy.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_copy.c#L1) · [tomfloat.h:34](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L34)


<a id="method-capi_d5aa6643b3cc0f87"></a>
## `mpf_cos`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_float *` | Параметр исходного C-объявления. |
| `b` | `mp_float *` | Параметр исходного C-объявления. |

```c
int mpf_cos ( mp_float * a , mp_float * b )
```

Триг

используя cos x == \sum_{n=0}^{\infty} ((-1)^n/(2n)) * x^2n

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libtomfloat\mpf_cos(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpf_cos.c:15](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_cos.c#L15) · [tomfloat.h:93](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L93) · [tomfloat.h:94](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L94)


<a id="method-capi_03ccb17d61954630"></a>
## `mpf_div`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_float *` | Параметр исходного C-объявления. |
| `b` | `mp_float *` | Параметр исходного C-объявления. |
| `c` | `mp_float *` | Параметр исходного C-объявления. |

```c
int mpf_div ( mp_float * a , mp_float * b , mp_float * c )
```

с = а/б

LibTomFloat, библиотека операций с плавающей запятой многократной точности

LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libtomfloat\mpf_div(a := input_a; b := input_b; c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpf_div.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_div.c#L1) · [tomfloat.h:72](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L72) · [tomfloat.h:72](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L72)


<a id="method-capi_0aa63fe908b6a181"></a>
## `mpf_div_2`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_float *` | Параметр исходного C-объявления. |
| `b` | `mp_float *` | Параметр исходного C-объявления. |

```c
int mpf_div_2 ( mp_float * a , mp_float * b )
```

б = а/2

LibTomFloat, библиотека операций с плавающей запятой многократной точности

LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libtomfloat\mpf_div_2(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpf_div_2.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_div_2.c#L1) · [tomfloat.h:68](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L68) · [tomfloat.h:68](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L68)


<a id="method-capi_2744afd3163b7aa4"></a>
## `mpf_div_d`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_float *` | Параметр исходного C-объявления. |
| `b` | `long` | Параметр исходного C-объявления. |
| `c` | `mp_float *` | Параметр исходного C-объявления. |

```c
int mpf_div_d ( mp_float * a , long b , mp_float * c )
```

с = а/б

LibTomFloat, библиотека операций с плавающей запятой многократной точности

LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libtomfloat\mpf_div_d(a := input_a; b := input_b; c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpf_div_d.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_div_d.c#L1) · [tomfloat.h:78](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L78) · [tomfloat.h:78](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L78)


<a id="method-capi_8c46b35b56ad2f9b"></a>
## `mpf_exch`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_float *` | Параметр исходного C-объявления. |
| `b` | `mp_float *` | Параметр исходного C-объявления. |

```c
void mpf_exch ( mp_float * a , mp_float * b )
```

LibTomFloat, библиотека операций с плавающей запятой многократной точности

LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

**Native result:** `void`.

**Форма вызова:**

```lm2
number\real\libtomfloat\mpf_exch(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpf_exch.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_exch.c#L1) · [tomfloat.h:35](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L35)


<a id="method-capi_8cd3d17e7e95bc52"></a>
## `mpf_exp`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_float *` | Параметр исходного C-объявления. |
| `b` | `mp_float *` | Параметр исходного C-объявления. |

```c
int mpf_exp ( mp_float * a , mp_float * b )
```

Алгебра

вычислите b = e^a, используя e^x == \sum_{n=0}^{\infty} {1 \over n!}x^n

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libtomfloat\mpf_exp(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpf_exp.c:16](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_exp.c#L16) · [tomfloat.h:85](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L85) · [tomfloat.h:86](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L86)


<a id="method-capi_5abf8394302bb334"></a>
## `mpf_from_string`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_float *` | Параметр исходного C-объявления. |
| `str` | `const char *` | Параметр исходного C-объявления. |
| `radix` | `mp_digit` | Параметр исходного C-объявления. |

```c
int mpf_from_string ( mp_float * a , const char * str , mp_digit radix )
```

**Native result:** `int`.

**Форма вызова:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

Источник: [tomfloat.h:103](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L103)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8e03711a1c8704c5"></a>
## `mpf_init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_float *` | Параметр исходного C-объявления. |
| `radix` | `long` | Параметр исходного C-объявления. |

```c
int mpf_init ( mp_float * a , long radix )
```

инициализаторы

LibTomFloat, библиотека операций с плавающей запятой многократной точности

LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libtomfloat\mpf_init(a := input_a; radix := input_radix)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpf_init.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_init.c#L1) · [tomfloat.h:25](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L25) · [tomfloat.h:26](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L26)


<a id="method-capi_7311b870ffdbb78e"></a>
## `mpf_init_copy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_float *` | Параметр исходного C-объявления. |
| `b` | `mp_float *` | Параметр исходного C-объявления. |

```c
int mpf_init_copy ( mp_float * a , mp_float * b )
```

LibTomFloat, библиотека операций с плавающей запятой многократной точности

LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libtomfloat\mpf_init_copy(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpf_init_copy.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_init_copy.c#L1) · [tomfloat.h:32](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L32)


<a id="method-capi_b27014a0c9682c7b"></a>
## `mpf_init_multi`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `radix` | `long` | Параметр исходного C-объявления. |
| `a` | `mp_float *` | Параметр исходного C-объявления. |
| `varargs` | `...` | Параметр исходного C-объявления. |

Дополнительные аргументы variadic; требуется конкретная native specialization.

```c
int mpf_init_multi ( long radix , mp_float * a , ... )
```

**Native result:** `int`.

**Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

Источник: [tomfloat.h:29](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L29)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_19dc811c7ef17da6"></a>
## `mpf_inv`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_float *` | Параметр исходного C-объявления. |
| `b` | `mp_float *` | Параметр исходного C-объявления. |

```c
int mpf_inv ( mp_float * a , mp_float * b )
```

б = 1/а

вычислить 1/x по (1/sqrt(x))^2

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libtomfloat\mpf_inv(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpf_inv.c:15](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_inv.c#L15) · [tomfloat.h:90](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L90) · [tomfloat.h:90](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L90)


<a id="method-capi_afce5d2174c7764a"></a>
## `mpf_invsqrt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_float *` | Параметр исходного C-объявления. |
| `b` | `mp_float *` | Параметр исходного C-объявления. |

```c
int mpf_invsqrt ( mp_float * a , mp_float * b )
```

б = 1/кв.(а)

используя method Ньютонов, мы имеем 1/sqrt(x) = Y_{n+1} = y_n * ((3 - xy^2_n)/2)

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libtomfloat\mpf_invsqrt(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpf_invsqrt.c:15](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_invsqrt.c#L15) · [tomfloat.h:89](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L89) · [tomfloat.h:89](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L89)


<a id="method-capi_582d2cacdc5ad7c3"></a>
## `mpf_iterations`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_float *` | Параметр исходного C-объявления. |

```c
int mpf_iterations ( mp_float * a )
```

LibTomFloat, библиотека операций с плавающей запятой многократной точности

LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libtomfloat\mpf_iterations(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpf_iterations.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_iterations.c#L1) · [tomfloat.h:40](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L40)


<a id="method-capi_69c7250e3bd01b34"></a>
## `mpf_ln`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_float *` | Параметр исходного C-объявления. |
| `b` | `mp_float *` | Параметр исходного C-объявления. |

```c
int mpf_ln ( mp_float * a , mp_float * b )
```

б = ln а

Используя приближение Ньютона y1 = y - (e^y - x)/e^y

Который быстро сходится, и мы можем повторно использовать e^y, поэтому вычисляем его только один раз за цикл.

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libtomfloat\mpf_ln(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpf_ln.c:15](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_ln.c#L15) · [tomfloat.h:88](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L88) · [tomfloat.h:88](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L88)


<a id="method-capi_2186c8ebda070eb5"></a>
## `mpf_mul`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_float *` | Параметр исходного C-объявления. |
| `b` | `mp_float *` | Параметр исходного C-объявления. |
| `c` | `mp_float *` | Параметр исходного C-объявления. |

```c
int mpf_mul ( mp_float * a , mp_float * b , mp_float * c )
```

в = а * б

LibTomFloat, библиотека операций с плавающей запятой многократной точности

LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libtomfloat\mpf_mul(a := input_a; b := input_b; c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpf_mul.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_mul.c#L1) · [tomfloat.h:71](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L71) · [tomfloat.h:71](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L71)


<a id="method-capi_e6f12c286aebde9a"></a>
## `mpf_mul_2`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_float *` | Параметр исходного C-объявления. |
| `b` | `mp_float *` | Параметр исходного C-объявления. |

```c
int mpf_mul_2 ( mp_float * a , mp_float * b )
```

базовая математика

LibTomFloat, библиотека операций с плавающей запятой многократной точности

LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libtomfloat\mpf_mul_2(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpf_mul_2.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_mul_2.c#L1) · [tomfloat.h:66](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L66) · [tomfloat.h:67](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L67)


<a id="method-capi_e6c67d24cd0d5706"></a>
## `mpf_mul_d`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_float *` | Параметр исходного C-объявления. |
| `b` | `long` | Параметр исходного C-объявления. |
| `c` | `mp_float *` | Параметр исходного C-объявления. |

```c
int mpf_mul_d ( mp_float * a , long b , mp_float * c )
```

в = а * б

LibTomFloat, библиотека операций с плавающей запятой многократной точности

LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libtomfloat\mpf_mul_d(a := input_a; b := input_b; c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpf_mul_d.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_mul_d.c#L1) · [tomfloat.h:77](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L77) · [tomfloat.h:77](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L77)


<a id="method-capi_9df98605170586f7"></a>
## `mpf_neg`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_float *` | Параметр исходного C-объявления. |
| `b` | `mp_float *` | Параметр исходного C-объявления. |

```c
int mpf_neg ( mp_float * a , mp_float * b )
```

отрицание

LibTomFloat, библиотека операций с плавающей запятой многократной точности

LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libtomfloat\mpf_neg(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpf_neg.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_neg.c#L1) · [tomfloat.h:64](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L64) · [tomfloat.h:64](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L64)


<a id="method-capi_84d532432567cdf5"></a>
## `mpf_normalize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_float *` | Параметр исходного C-объявления. |

```c
int mpf_normalize ( mp_float * a )
```

сопровождающие/разное

LibTomFloat, библиотека операций с плавающей запятой многократной точности

LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libtomfloat\mpf_normalize(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpf_normalize.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_normalize.c#L1) · [tomfloat.h:37](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L37) · [tomfloat.h:38](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L38)


<a id="method-capi_936f2bedaf895c87"></a>
## `mpf_normalize_to`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_float *` | Параметр исходного C-объявления. |
| `radix` | `long` | Параметр исходного C-объявления. |

```c
int mpf_normalize_to ( mp_float * a , long radix )
```

LibTomFloat, библиотека операций с плавающей запятой многократной точности

LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libtomfloat\mpf_normalize_to(a := input_a; radix := input_radix)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpf_normalize_to.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_normalize_to.c#L1) · [tomfloat.h:39](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L39)


<a id="method-capi_b586c0bbce1f11e6"></a>
## `mpf_pow`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_float *` | Параметр исходного C-объявления. |
| `b` | `mp_float *` | Параметр исходного C-объявления. |
| `c` | `mp_float *` | Параметр исходного C-объявления. |

```c
int mpf_pow ( mp_float * a , mp_float * b , mp_float * c )
```

с = а^б

у нас есть e^x, так почему бы не написать a^b как e^(lna * b);-) w00t w00t

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libtomfloat\mpf_pow(a := input_a; b := input_b; c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpf_pow.c:15](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_pow.c#L15) · [tomfloat.h:87](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L87) · [tomfloat.h:87](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L87)


<a id="method-capi_466d7935555a7392"></a>
## `mpf_sin`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_float *` | Параметр исходного C-объявления. |
| `b` | `mp_float *` | Параметр исходного C-объявления. |

```c
int mpf_sin ( mp_float * a , mp_float * b )
```

б = грех(а)

используя sin x == \sum_{n=0}^{\infty} ((-1)^n/(2n+1)) * x^(2n+1)

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libtomfloat\mpf_sin(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpf_sin.c:15](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_sin.c#L15) · [tomfloat.h:95](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L95) · [tomfloat.h:95](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L95)


<a id="method-capi_f6f51896f924bded"></a>
## `mpf_sqr`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_float *` | Параметр исходного C-объявления. |
| `b` | `mp_float *` | Параметр исходного C-объявления. |

```c
int mpf_sqr ( mp_float * a , mp_float * b )
```

б = а^2

LibTomFloat, библиотека операций с плавающей запятой многократной точности

LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libtomfloat\mpf_sqr(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpf_sqr.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_sqr.c#L1) · [tomfloat.h:73](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L73) · [tomfloat.h:73](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L73)


<a id="method-capi_82518e7ce3f7f104"></a>
## `mpf_sqrt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_float *` | Параметр исходного C-объявления. |
| `b` | `mp_float *` | Параметр исходного C-объявления. |

```c
int mpf_sqrt ( mp_float * a , mp_float * b )
```

б = кврт(а)

вычислить, используя sqrt(x) = y_{n+1} = 0.5 * (y_{n} + x/y_{n})

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libtomfloat\mpf_sqrt(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpf_sqrt.c:15](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_sqrt.c#L15) · [tomfloat.h:91](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L91) · [tomfloat.h:91](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L91)


<a id="method-capi_12cbe832d8704371"></a>
## `mpf_sub`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_float *` | Параметр исходного C-объявления. |
| `b` | `mp_float *` | Параметр исходного C-объявления. |
| `c` | `mp_float *` | Параметр исходного C-объявления. |

```c
int mpf_sub ( mp_float * a , mp_float * b , mp_float * c )
```

в = а - б

LibTomFloat, библиотека операций с плавающей запятой многократной точности

LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libtomfloat\mpf_sub(a := input_a; b := input_b; c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpf_sub.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_sub.c#L1) · [tomfloat.h:70](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L70) · [tomfloat.h:70](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L70)


<a id="method-capi_82f606dc7085092e"></a>
## `mpf_sub_d`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_float *` | Параметр исходного C-объявления. |
| `b` | `long` | Параметр исходного C-объявления. |
| `c` | `mp_float *` | Параметр исходного C-объявления. |

```c
int mpf_sub_d ( mp_float * a , long b , mp_float * c )
```

в = а - б

LibTomFloat, библиотека операций с плавающей запятой многократной точности

LibTomFloat — это библиотека, которая обеспечивает арифметические операции с плавающей запятой многократной точности, а также тригонометрические функции.

Для этой библиотеки требуется установка общедоступной библиотеки LibTomMath.

Эта библиотека бесплатна для всех целей без каких-либо явных гарантий ее работы.

Том Сен-Дени, tomstdenis@iahu.ca, http://float.libtomcrypt.org

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libtomfloat\mpf_sub_d(a := input_a; b := input_b; c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpf_sub_d.c:1](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_sub_d.c#L1) · [tomfloat.h:76](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L76) · [tomfloat.h:76](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L76)


<a id="method-capi_d08816e66a905e52"></a>
## `mpf_tan`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_float *` | Параметр исходного C-объявления. |
| `b` | `mp_float *` | Параметр исходного C-объявления. |

```c
int mpf_tan ( mp_float * a , mp_float * b )
```

б = загар(а)

tan = sin/cos, возможно, исправим это позже

**Native result:** `int`.

**Форма вызова:**

```lm2
number\real\libtomfloat\mpf_tan(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mpf_tan.c:15](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/mpf_tan.c#L15) · [tomfloat.h:96](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L96) · [tomfloat.h:96](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L96)


<a id="method-capi_7ddf466f5c2f9226"></a>
## `mpf_to_string`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_float *` | Параметр исходного C-объявления. |
| `radix` | `mp_digit` | Параметр исходного C-объявления. |

```c
char * mpf_to_string ( mp_float * a , mp_digit radix )
```

ASCII <=> mp_float конверсии

**Native result:** `char *`.

**Форма вызова:** В сохранённом каталоге это объявление отмечено как нереализованное в закреплённой версии исходников или сборке

Источник: [tomfloat.h:101](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L101) · [tomfloat.h:102](https://github.com/libtom/libtomfloat/blob/e7812b59bbe10030f27e721c295535278dd09335/tomfloat.h#L102)
