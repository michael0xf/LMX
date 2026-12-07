# base:libtommath — справка по методам

Закреплённая версия исходников: `1.3.0`. Лицензия: Unlicense.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

<a id="method-capi_7bf0305c58d102b4"></a>
## `mp_2expt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_int *` | Параметр исходного C-объявления. |
| `b` | `int` | Параметр исходного C-объявления. |

```c
mp_err mp_2expt ( mp_int * a , int b ) MP_WUR
```

вычисляет a = 2**b

вычисляет a = 2**b

Простой алгоритм, который обнуляет int, увеличивает его, а затем просто устанавливает один bit по мере необходимости.

**Native result:** `mp_err`.

**Форма вызова:**

```lm2
number\bigint\libtommath\op_2expt(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bn_mp_2expt.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_2expt.c#L6) · [tommath.h:417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L417) · [tommath.h:418](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L418)


<a id="method-capi_f48f701633b0e71e"></a>
## `mp_abs`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mp_int *` | Параметр исходного C-объявления. |
| `b` | `mp_int *` | Параметр исходного C-объявления. |

```c
mp_err mp_abs ( const mp_int * a , mp_int * b ) MP_WUR
```

б = |а|

б = |а|

Простая function копирует входные данные и фиксирует положительный знак.

**Native result:** `mp_err`.

**Форма вызова:**

```lm2
number\bigint\libtommath\abs(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bn_mp_abs.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_abs.c#L6) · [tommath.h:474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L474) · [tommath.h:475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L475)


<a id="method-capi_03a2cbfe161da319"></a>
## `mp_add`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mp_int *` | Параметр исходного C-объявления. |
| `b` | `const mp_int *` | Параметр исходного C-объявления. |
| `c` | `mp_int *` | Параметр исходного C-объявления. |

```c
mp_err mp_add ( const mp_int * a , const mp_int * b , mp_int * c ) MP_WUR
```

в = а + б

дополнение высокого уровня (обрабатывает знаки)

**Native result:** `mp_err`.

**Форма вызова:**

```lm2
number\bigint\libtommath\add(a := input_a; b := input_b; c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bn_mp_add.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_add.c#L6) · [tommath.h:483](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L483) · [tommath.h:484](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L484)


<a id="method-capi_6c2c62ecfa3479fe"></a>
## `mp_add_d`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mp_int *` | Параметр исходного C-объявления. |
| `b` | `mp_digit` | Параметр исходного C-объявления. |
| `c` | `mp_int *` | Параметр исходного C-объявления. |

```c
mp_err mp_add_d ( const mp_int * a , mp_digit b , mp_int * c ) MP_WUR
```

в = а + б

сложение одной цифры

**Native result:** `mp_err`.

**Форма вызова:**

```lm2
number\bigint\libtommath\add_d(a := input_a; b := input_b; c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bn_mp_add_d.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_add_d.c#L6) · [tommath.h:512](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L512) · [tommath.h:513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L513)


<a id="method-capi_9255715cc5162f3a"></a>
## `mp_addmod`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mp_int *` | Параметр исходного C-объявления. |
| `b` | `const mp_int *` | Параметр исходного C-объявления. |
| `c` | `const mp_int *` | Параметр исходного C-объявления. |
| `d` | `mp_int *` | Параметр исходного C-объявления. |

```c
mp_err mp_addmod ( const mp_int * a , const mp_int * b , const mp_int * c , mp_int * d ) MP_WUR
```

d = a + b (по модулю c)

**Native result:** `mp_err`.

**Форма вызова:**

```lm2
number\bigint\libtommath\addmod(a := input_a; b := input_b; c := input_c; d := input_d)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bn_mp_addmod.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_addmod.c#L6) · [tommath.h:529](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L529) · [tommath.h:530](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L530)


<a id="method-capi_a961e3c61cc8ca81"></a>
## `mp_and`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mp_int *` | Параметр исходного C-объявления. |
| `b` | `const mp_int *` | Параметр исходного C-объявления. |
| `c` | `mp_int *` | Параметр исходного C-объявления. |

```c
mp_err mp_and ( const mp_int * a , const mp_int * b , mp_int * c ) MP_WUR
```

два дополнения и

**Native result:** `mp_err`.

**Форма вызова:**

```lm2
number\bigint\libtommath\and(a := input_a; b := input_b; c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bn_mp_and.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_and.c#L6) · [tommath.h:460](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L460)


<a id="method-capi_f8d948a89afb2526"></a>
## `mp_clamp`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_int *` | Параметр исходного C-объявления. |

```c
void mp_clamp ( mp_int * a )
```

обрезать неиспользуемые цифры

обрезать неиспользуемые цифры

Это используется для того, чтобы гарантировать, что начальные нулевые цифры будут обрезаны, а первая цифра "used" будет ненулевой. Обычно очень быстро.  Также исправляет знак, если ведущих цифр больше нет.

**Native result:** `void`.

**Форма вызова:**

```lm2
number\bigint\libtommath\clamp(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bn_mp_clamp.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_clamp.c#L6) · [tommath.h:369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L369) · [tommath.h:370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L370)


<a id="method-capi_b2d0947fc601d6d9"></a>
## `mp_clear`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_int *` | Параметр исходного C-объявления. |

```c
void mp_clear ( mp_int * a )
```

освободить бигнум

очистить один (освобождает)

**Native result:** `void`.

**Форма вызова:**

```lm2
number\bigint\libtommath\clear(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bn_mp_clear.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_clear.c#L6) · [tommath.h:270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L270) · [tommath.h:271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L271)


<a id="method-capi_b740e224d8a03aea"></a>
## `mp_clear_multi`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mp` | `mp_int *` | Параметр исходного C-объявления. |
| `varargs` | `...` | Параметр исходного C-объявления. |

Дополнительные аргументы variadic; требуется конкретная native specialization.

```c
void mp_clear_multi ( mp_int * mp , ... ) MP_NULL_TERMINATED
```

очистить серию argument, оканчивающуюся нулем

**Native result:** `void`.

**Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

Источник: [tommath.h:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L276) · [tommath.h:277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L277)


<a id="method-capi_704cd97626f0a092"></a>
## `mp_cmp`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mp_int *` | Параметр исходного C-объявления. |
| `b` | `const mp_int *` | Параметр исходного C-объявления. |

```c
mp_ord mp_cmp ( const mp_int * a , const mp_int * b ) MP_WUR
```

сравнить а и б

сравнить два целых числа (со знаком)

**Native result:** `mp_ord`.

**Форма вызова:**

```lm2
number\bigint\libtommath\cmp(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bn_mp_cmp.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_cmp.c#L6) · [tommath.h:477](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L477) · [tommath.h:478](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L478)


<a id="method-capi_534f0222676992be"></a>
## `mp_cmp_d`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mp_int *` | Параметр исходного C-объявления. |
| `b` | `mp_digit` | Параметр исходного C-объявления. |

```c
mp_ord mp_cmp_d ( const mp_int * a , mp_digit b ) MP_WUR
```

сравнить с одной цифрой

сравнить цифру

**Native result:** `mp_ord`.

**Форма вызова:**

```lm2
number\bigint\libtommath\cmp_d(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bn_mp_cmp_d.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_cmp_d.c#L6) · [tommath.h:509](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L509) · [tommath.h:510](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L510)


<a id="method-capi_9c6423daf619404a"></a>
## `mp_cmp_mag`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mp_int *` | Параметр исходного C-объявления. |
| `b` | `const mp_int *` | Параметр исходного C-объявления. |

```c
mp_ord mp_cmp_mag ( const mp_int * a , const mp_int * b ) MP_WUR
```

сравнить |а| до |b|

сравнить величину двух целых чисел (без знака)

**Native result:** `mp_ord`.

**Форма вызова:**

```lm2
number\bigint\libtommath\cmp_mag(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bn_mp_cmp_mag.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_cmp_mag.c#L6) · [tommath.h:480](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L480) · [tommath.h:481](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L481)


<a id="method-capi_9670897f3a7aa1e7"></a>
## `mp_cnt_lsb`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mp_int *` | Параметр исходного C-объявления. |

```c
int mp_cnt_lsb ( const mp_int * a ) MP_WUR
```

Подсчитывает количество младших разрядов, которые равны нулю перед первым нулевым bit.

**Native result:** `int`.

**Форма вызова:**

```lm2
number\bigint\libtommath\cnt_lsb(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bn_mp_cnt_lsb.c:10](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_cnt_lsb.c#L10) · [tommath.h:420](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L420) · [tommath.h:421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L421)


<a id="method-capi_43aee53d3bdb5673"></a>
## `mp_complement`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mp_int *` | Параметр исходного C-объявления. |
| `b` | `mp_int *` | Параметр исходного C-объявления. |

```c
mp_err mp_complement ( const mp_int * a , mp_int * b ) MP_WUR
```

b = ~a (побитовое нет, два дополнения)

б = ~а

**Native result:** `mp_err`.

**Форма вызова:**

```lm2
number\bigint\libtommath\complement(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bn_mp_complement.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_complement.c#L6) · [tommath.h:462](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L462) · [tommath.h:463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L463)


<a id="method-capi_f505c364daa01929"></a>
## `mp_copy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mp_int *` | Параметр исходного C-объявления. |
| `b` | `mp_int *` | Параметр исходного C-объявления. |

```c
mp_err mp_copy ( const mp_int * a , mp_int * b ) MP_WUR
```

копия, б = а

**Native result:** `mp_err`.

**Форма вызова:**

```lm2
number\bigint\libtommath\copy(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bn_mp_copy.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_copy.c#L6) · [tommath.h:363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L363) · [tommath.h:364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L364)


<a id="method-capi_4bbad46bb4a08c8e"></a>
## `mp_count_bits`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mp_int *` | Параметр исходного C-объявления. |

```c
int mp_count_bits ( const mp_int * a ) MP_WUR
```

---> преобразование системы счисления <---

возвращает количество bit в int

**Native result:** `int`.

**Форма вызова:**

```lm2
number\bigint\libtommath\count_bits(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bn_mp_count_bits.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_count_bits.c#L6) · [tommath.h:730](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L730) · [tommath.h:731](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L731)


<a id="method-capi_4f3c05bc6a799252"></a>
## `mp_decr`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_int *` | Параметр исходного C-объявления. |

```c
mp_err mp_decr ( mp_int * a ) MP_WUR
```

Уменьшите "a" на единицу, например "a--". Меняет ввод!

**Native result:** `mp_err`.

**Форма вызова:**

```lm2
number\bigint\libtommath\decr(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bn_mp_decr.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_decr.c#L6) · [tommath.h:504](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L504) · [tommath.h:505](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L505)


<a id="method-capi_c19155abc8c40dd9"></a>
## `mp_div`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mp_int *` | Параметр исходного C-объявления. |
| `b` | `const mp_int *` | Параметр исходного C-объявления. |
| `c` | `mp_int *` | Параметр исходного C-объявления. |
| `d` | `mp_int *` | Параметр исходного C-объявления. |

```c
mp_err mp_div ( const mp_int * a , const mp_int * b , mp_int * c , mp_int * d ) MP_WUR
```

a/b => cb + d == а

**Native result:** `mp_err`.

**Форма вызова:**

```lm2
number\bigint\libtommath\div(a := input_a; b := input_b; c := input_c; d := input_d)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tommath.h:495](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L495) · [tommath.h:496](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L496)


<a id="method-capi_64a128886b35665d"></a>
## `mp_div_2`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mp_int *` | Параметр исходного C-объявления. |
| `b` | `mp_int *` | Параметр исходного C-объявления. |

```c
mp_err mp_div_2 ( const mp_int * a , mp_int * b ) MP_WUR
```

б = а/2

**Native result:** `mp_err`.

**Форма вызова:**

```lm2
number\bigint\libtommath\div_2(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bn_mp_div_2.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_div_2.c#L6) · [tommath.h:402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L402) · [tommath.h:403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L403)


<a id="method-capi_d587a1e8459aa0f1"></a>
## `mp_div_2d`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mp_int *` | Параметр исходного C-объявления. |
| `b` | `int` | Параметр исходного C-объявления. |
| `c` | `mp_int *` | Параметр исходного C-объявления. |
| `d` | `mp_int *` | Параметр исходного C-объявления. |

```c
mp_err mp_div_2d ( const mp_int * a , int b , mp_int * c , mp_int * d ) MP_WUR
```

c = a / 2**b, реализовано как c = a >> b

сдвиг вправо на определенное количество bit (сохраните частное в c, необязательный остаток в d)

**Native result:** `mp_err`.

**Форма вызова:**

```lm2
number\bigint\libtommath\div_2d(a := input_a; b := input_b; c := input_c; d := input_d)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bn_mp_div_2d.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_div_2d.c#L6) · [tommath.h:399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L399) · [tommath.h:400](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L400)


<a id="method-capi_3f7d19478fbf95a1"></a>
## `mp_div_3`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mp_int *` | Параметр исходного C-объявления. |
| `c` | `mp_int *` | Параметр исходного C-объявления. |
| `d` | `mp_digit *` | Параметр исходного C-объявления. |

```c
MP_DEPRECATED ( mp_div_d ) mp_err mp_div_3 ( const mp_int * a , mp_int * c , mp_digit * d ) MP_WUR
```

а/3 => 3c + d == а

**Native result:** `MP_DEPRECATED ( mp_div_d ) mp_err`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [tommath.h:405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L405) · [tommath.h:406](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L406)


<a id="method-capi_23b30b0685478908"></a>
## `mp_div_d`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mp_int *` | Параметр исходного C-объявления. |
| `b` | `mp_digit` | Параметр исходного C-объявления. |
| `c` | `mp_int *` | Параметр исходного C-объявления. |
| `d` | `mp_digit *` | Параметр исходного C-объявления. |

```c
mp_err mp_div_d ( const mp_int * a , mp_digit b , mp_int * c , mp_digit * d ) MP_WUR
```

a/b => cb + d == а

деление одной цифры (на основе процедуры из MPI)

**Native result:** `mp_err`.

**Форма вызова:**

```lm2
number\bigint\libtommath\div_d(a := input_a; b := input_b; c := input_c; d := input_d)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bn_mp_div_d.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_div_d.c#L6) · [tommath.h:521](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L521) · [tommath.h:522](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L522)


<a id="method-capi_1fcb3bc6774ec982"></a>
## `mp_dr_is_modulus`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mp_int *` | Параметр исходного C-объявления. |

```c
mp_bool mp_dr_is_modulus ( const mp_int * a ) MP_WUR
```

возвращает 1, если a является допустимым модулем DR

определяет, является ли число действительным модулем DR

**Native result:** `mp_bool`.

**Форма вызова:**

```lm2
number\bigint\libtommath\dr_is_modulus(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bn_mp_dr_is_modulus.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_dr_is_modulus.c#L6) · [tommath.h:608](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L608) · [tommath.h:609](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L609)


<a id="method-capi_9978f7ce57f85710"></a>
## `mp_dr_reduce`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `mp_int *` | Параметр исходного C-объявления. |
| `n` | `const mp_int *` | Параметр исходного C-объявления. |
| `k` | `mp_digit` | Параметр исходного C-объявления. |

```c
mp_err mp_dr_reduce ( mp_int * x , const mp_int * n , mp_digit k ) MP_WUR
```

уменьшает по модулю n, используя method уменьшенного основания

уменьшите "x" по модулю "n", используя алгоритм уменьшенного основания.

На основе алгоритма из статьи

"Generating Efficient Primes for Discrete Log Cryptosystems" Чхэ Хун Лим, Пиль Джун Ли, POSTECH Лаборатории информационных исследований

Модуль должен иметь специальный format [см. руководство]

Был изменен для использования вместо него алгоритма 7.10 из книги LTM.

Входной сигнал x должен находиться в диапазоне 0 <= x <= (n-1)**2

**Native result:** `mp_err`.

**Форма вызова:**

```lm2
number\bigint\libtommath\dr_reduce(x := input_x; n := input_n; k := input_k)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bn_mp_dr_reduce.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_dr_reduce.c#L6) · [tommath.h:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L614) · [tommath.h:615](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L615)


<a id="method-capi_9ad190ad064b1d0c"></a>
## `mp_dr_setup`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mp_int *` | Параметр исходного C-объявления. |
| `d` | `mp_digit *` | Параметр исходного C-объявления. |

```c
void mp_dr_setup ( const mp_int * a , mp_digit * d )
```

устанавливает значение "d", необходимое для mp_dr_reduce

определяет значение настройки

**Native result:** `void`.

**Форма вызова:**

```lm2
number\bigint\libtommath\dr_setup(a := input_a; d := input_d)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bn_mp_dr_setup.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_dr_setup.c#L6) · [tommath.h:611](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L611) · [tommath.h:612](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L612)


<a id="method-capi_55f02c9fae6fb6c6"></a>
## `mp_error_to_string`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `code` | `mp_err` | Параметр исходного C-объявления. |

```c
const char * mp_error_to_string ( mp_err code ) MP_WUR
```

error code в string char*

вернуть string char * для заданного кода

**Native result:** `const char *`.

**Форма вызова:**

```lm2
number\bigint\libtommath\error_to_string(code := input_code)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bn_mp_error_to_string.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_error_to_string.c#L6) · [tommath.h:263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L263) · [tommath.h:264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L264)


<a id="method-capi_91fa7c0c1f9a25a4"></a>
## `mp_exch`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_int *` | Параметр исходного C-объявления. |
| `b` | `mp_int *` | Параметр исходного C-объявления. |

```c
void mp_exch ( mp_int * a , mp_int * b )
```

поменять два целых числа

поменяйте местами элементы двух целых чисел, в тех случаях, когда вы не можете просто поменять местами pointer mp_int.

**Native result:** `void`.

**Форма вызова:**

```lm2
number\bigint\libtommath\exch(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bn_mp_exch.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_exch.c#L6) · [tommath.h:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L279) · [tommath.h:280](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L280)


<a id="method-capi_0fc6532b84edda47"></a>
## `mp_export`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rop` | `void *` | Параметр исходного C-объявления. |
| `countp` | `size_t *` | Параметр исходного C-объявления. |
| `order` | `int` | Параметр исходного C-объявления. |
| `size` | `size_t` | Параметр исходного C-объявления. |
| `endian` | `int` | Параметр исходного C-объявления. |
| `nails` | `size_t` | Параметр исходного C-объявления. |
| `op` | `const mp_int *` | Параметр исходного C-объявления. |

```c
MP_DEPRECATED ( mp_pack ) mp_err mp_export ( void * rop , size_t * countp , int order , size_t size , int endian , size_t nails , const mp_int * op ) MP_WUR
```

экспортировать двоичные данные

**Native result:** `MP_DEPRECATED ( mp_pack ) mp_err`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [tommath.h:373](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L373) · [tommath.h:374](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L374)


<a id="method-capi_e51991dbf753d87d"></a>
## `mp_expt_d`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mp_int *` | Параметр исходного C-объявления. |
| `b` | `mp_digit` | Параметр исходного C-объявления. |
| `c` | `mp_int *` | Параметр исходного C-объявления. |

```c
MP_DEPRECATED ( mp_expt_n ) mp_err mp_expt_d ( const mp_int * a , mp_digit b , mp_int * c ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_expt_n ) mp_err`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [tommath.h:560](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L560)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_faa180432200c00b"></a>
## `mp_expt_d_ex`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mp_int *` | Параметр исходного C-объявления. |
| `b` | `mp_digit` | Параметр исходного C-объявления. |
| `c` | `mp_int *` | Параметр исходного C-объявления. |
| `fast` | `int` | Параметр исходного C-объявления. |

```c
MP_DEPRECATED ( mp_expt_n ) mp_err mp_expt_d_ex ( const mp_int * a , mp_digit b , mp_int * c , int fast ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_expt_n ) mp_err`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [tommath.h:561](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L561)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a780d15b3d001aeb"></a>
## `mp_expt_n`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mp_int *` | Параметр исходного C-объявления. |
| `b` | `int` | Параметр исходного C-объявления. |
| `c` | `mp_int *` | Параметр исходного C-объявления. |

```c
mp_err mp_expt_n ( const mp_int * a , int b , mp_int * c ) MP_WUR
```

с = а**б

вычислить c = a**b, используя алгоритм умножения на квадрат

**Native result:** `mp_err`.

**Форма вызова:**

```lm2
number\bigint\libtommath\expt_n(a := input_a; b := input_b; c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bn_mp_expt_n.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_expt_n.c#L6) · [tommath.h:557](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L557) · [tommath.h:558](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L558)


<a id="method-capi_e96d4cc438076720"></a>
## `mp_expt_u32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mp_int *` | Параметр исходного C-объявления. |
| `b` | `uint32_t` | Параметр исходного C-объявления. |
| `c` | `mp_int *` | Параметр исходного C-объявления. |

```c
MP_DEPRECATED ( mp_expt_n ) mp_err mp_expt_u32 ( const mp_int * a , uint32_t b , mp_int * c ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_expt_n ) mp_err`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [tommath.h:559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L559)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5d958ebb15a49453"></a>
## `mp_exptmod`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `G` | `const mp_int *` | Параметр исходного C-объявления. |
| `X` | `const mp_int *` | Параметр исходного C-объявления. |
| `P` | `const mp_int *` | Параметр исходного C-объявления. |
| `Y` | `mp_int *` | Параметр исходного C-объявления. |

```c
mp_err mp_exptmod ( const mp_int * G , const mp_int * X , const mp_int * P , mp_int * Y ) MP_WUR
```

Y = G**X (мод. P)

это function оболочки, которая вызывает либо нормальную function, либо function Montgomery exptmod.  Первоначально вызов кода Монтгомери был встроен в обычную function, но это тратило много места в stack впустую (поскольку 99% времени вызова кода Монтгомери)

**Native result:** `mp_err`.

**Форма вызова:**

```lm2
number\bigint\libtommath\exptmod(G := input_G; X := input_X; P := input_P; Y := input_Y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bn_mp_exptmod.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_exptmod.c#L6) · [tommath.h:635](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L635) · [tommath.h:636](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L636)


<a id="method-capi_cf3d22fd7e46915b"></a>
## `mp_exteuclid`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mp_int *` | Параметр исходного C-объявления. |
| `b` | `const mp_int *` | Параметр исходного C-объявления. |
| `U1` | `mp_int *` | Параметр исходного C-объявления. |
| `U2` | `mp_int *` | Параметр исходного C-объявления. |
| `U3` | `mp_int *` | Параметр исходного C-объявления. |

```c
mp_err mp_exteuclid ( const mp_int * a , const mp_int * b , mp_int * U1 , mp_int * U2 , mp_int * U3 ) MP_WUR
```

выдает такое значение, что U1*a + U2*b = U3

Расширенный евклидов алгоритм (a, b) дает a*u1 + b*u2 = u3

**Native result:** `mp_err`.

**Форма вызова:**

```lm2
number\bigint\libtommath\exteuclid(a := input_a; b := input_b; U1 := input_U1; U2 := input_U2; U3 := input_U3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bn_mp_exteuclid.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_exteuclid.c#L6) · [tommath.h:547](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L547) · [tommath.h:548](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L548)


<a id="method-capi_608cf2ee02bed00d"></a>
## `mp_fread`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_int *` | Параметр исходного C-объявления. |
| `radix` | `int` | Параметр исходного C-объявления. |
| `stream` | `FILE *` | Параметр исходного C-объявления. |

```c
mp_err mp_fread ( mp_int * a , int radix , FILE * stream ) MP_WUR
```

прочитать bigint из файлового stream в ASCII

**Native result:** `mp_err`.

**Форма вызова:**

```lm2
number\bigint\libtommath\fread(a := input_a; radix := input_radix; stream := input_stream)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bn_mp_fread.c:7](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_fread.c#L7) · [tommath.h:759](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L759)


<a id="method-capi_426a4324c0e76b23"></a>
## `mp_from_sbin`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_int *` | Параметр исходного C-объявления. |
| `buf` | `const unsigned char *` | Параметр исходного C-объявления. |
| `size` | `size_t` | Параметр исходного C-объявления. |

```c
mp_err mp_from_sbin ( mp_int * a , const unsigned char * buf , size_t size ) MP_WUR
```

чтение ячейки со знаком, обратный порядок byte, первый byte 0==положительный или 1==отрицательный

**Native result:** `mp_err`.

**Форма вызова:**

```lm2
number\bigint\libtommath\from_sbin(a := input_a; buf := input_buf; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bn_mp_from_sbin.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_from_sbin.c#L6) · [tommath.h:749](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L749)


<a id="method-capi_09b55f04473abaa4"></a>
## `mp_from_ubin`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_int *` | Параметр исходного C-объявления. |
| `buf` | `const unsigned char *` | Параметр исходного C-объявления. |
| `size` | `size_t` | Параметр исходного C-объявления. |

```c
mp_err mp_from_ubin ( mp_int * a , const unsigned char * buf , size_t size ) MP_WUR
```

читает unsigned array char, предполагает, что старший бит сохраняется первым [с прямым порядком байтов]

**Native result:** `mp_err`.

**Форма вызова:**

```lm2
number\bigint\libtommath\from_ubin(a := input_a; buf := input_buf; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bn_mp_from_ubin.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_from_ubin.c#L6) · [tommath.h:745](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L745)


<a id="method-capi_925a00adad70bbc7"></a>
## `mp_fwrite`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mp_int *` | Параметр исходного C-объявления. |
| `radix` | `int` | Параметр исходного C-объявления. |
| `stream` | `FILE *` | Параметр исходного C-объявления. |

```c
mp_err mp_fwrite ( const mp_int * a , int radix , FILE * stream ) MP_WUR
```

**Native result:** `mp_err`.

**Форма вызова:**

```lm2
number\bigint\libtommath\fwrite(a := input_a; radix := input_radix; stream := input_stream)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tommath.h:760](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L760)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_957948db98088987"></a>
## `mp_gcd`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mp_int *` | Параметр исходного C-объявления. |
| `b` | `const mp_int *` | Параметр исходного C-объявления. |
| `c` | `mp_int *` | Параметр исходного C-объявления. |

```c
mp_err mp_gcd ( const mp_int * a , const mp_int * b , mp_int * c ) MP_WUR
```

в = (а, б)

Наибольший общий делитель с использованием двоичного method.

**Native result:** `mp_err`.

**Форма вызова:**

```lm2
number\bigint\libtommath\gcd(a := input_a; b := input_b; c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bn_mp_gcd.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_gcd.c#L6) · [tommath.h:544](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L544) · [tommath.h:545](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L545)


<a id="method-capi_32cab9aadde67e17"></a>
## `mp_get_bit`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mp_int *` | Параметр исходного C-объявления. |
| `b` | `int` | Параметр исходного C-объявления. |

```c
MP_DEPRECATED ( s_mp_get_bit ) int mp_get_bit ( const mp_int * a , int b ) MP_WUR
```

Проверяет bit в позиции b и возвращает MP_YES, если bit равен 1, MP_NO , если это 0, и MP_VAL в случае ошибки.

**Native result:** `MP_DEPRECATED ( s_mp_get_bit ) int`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [tommath.h:444](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L444) · [tommath.h:448](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L448)


<a id="method-capi_7bb8b38fbbb2da64"></a>
## `mp_get_double`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mp_int *` | Параметр исходного C-объявления. |

```c
double mp_get_double ( const mp_int * a ) MP_WUR
```

получить и установить дубли

**Native result:** `double`.

**Форма вызова:**

```lm2
number\bigint\libtommath\get_double(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tommath.h:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L300) · [tommath.h:301](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L301)


<a id="method-capi_e7123a0906c409f3"></a>
## `mp_get_i32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mp_int *` | Параметр исходного C-объявления. |

```c
int32_t mp_get_i32 ( const mp_int * a ) MP_WUR
```

получить integer, установить integer и инициализировать integer (int32_t)

**Native result:** `int32_t`.

**Форма вызова:**

```lm2
number\bigint\libtommath\get_i32(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tommath.h:304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L304) · [tommath.h:305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L305)


<a id="method-capi_c9350ec5cc24ef65"></a>
## `mp_get_i64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mp_int *` | Параметр исходного C-объявления. |

```c
int64_t mp_get_i64 ( const mp_int * a ) MP_WUR
```

получить integer, установить integer и инициализировать integer (int64_t)

**Native result:** `int64_t`.

**Форма вызова:**

```lm2
number\bigint\libtommath\get_i64(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tommath.h:314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L314) · [tommath.h:315](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L315)


<a id="method-capi_08da9e5ced56110e"></a>
## `mp_get_int`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mp_int *` | Параметр исходного C-объявления. |

```c
MP_DEPRECATED ( mp_get_mag_u32 / mp_get_u32 ) unsigned long mp_get_int ( const mp_int * a ) MP_WUR
```

получить integer, установить integer и инициализировать integer (устарело)

**Native result:** `MP_DEPRECATED ( mp_get_mag_u32 / mp_get_u32 ) unsigned long`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [tommath.h:354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L354) · [tommath.h:355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L355)


<a id="method-capi_067256a088606b31"></a>
## `mp_get_l`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mp_int *` | Параметр исходного C-объявления. |

```c
long mp_get_l ( const mp_int * a ) MP_WUR
```

получить integer, установить integer (длинное)

**Native result:** `long`.

**Форма вызова:**

```lm2
number\bigint\libtommath\get_l(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tommath.h:330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L330) · [tommath.h:331](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L331)


<a id="method-capi_98c2e1e97bce49da"></a>
## `mp_get_ll`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mp_int *` | Параметр исходного C-объявления. |

```c
MP_DEPRECATED ( mp_get_i64 ) long long mp_get_ll ( const mp_int * a ) MP_WUR
```

получить integer, установить integer (длинное длинное)

**Native result:** `MP_DEPRECATED ( mp_get_i64 ) long long`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [tommath.h:340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L340) · [tommath.h:341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L341)


<a id="method-capi_e22a4119a07b9d1e"></a>
## `mp_get_long`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mp_int *` | Параметр исходного C-объявления. |

```c
MP_DEPRECATED ( mp_get_mag_ul / mp_get_ul ) unsigned long mp_get_long ( const mp_int * a ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_get_mag_ul / mp_get_ul ) unsigned long`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [tommath.h:356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L356)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d8e24dc8034caa63"></a>
## `mp_get_long_long`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mp_int *` | Параметр исходного C-объявления. |

```c
MP_DEPRECATED ( mp_get_mag_u64 / mp_get_u64 ) unsigned long long mp_get_long_long ( const mp_int * a ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_get_mag_u64 / mp_get_u64 ) unsigned long long`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [tommath.h:357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L357)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2981800eef7812b1"></a>
## `mp_get_mag_u32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mp_int *` | Параметр исходного C-объявления. |

```c
uint32_t mp_get_mag_u32 ( const mp_int * a ) MP_WUR
```

получить величину

**Native result:** `uint32_t`.

**Форма вызова:**

```lm2
number\bigint\libtommath\get_mag_u32(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tommath.h:324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L324) · [tommath.h:325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L325)


<a id="method-capi_7f39d6886f66be56"></a>
## `mp_get_mag_u64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mp_int *` | Параметр исходного C-объявления. |

```c
uint64_t mp_get_mag_u64 ( const mp_int * a ) MP_WUR
```

**Native result:** `uint64_t`.

**Форма вызова:**

```lm2
number\bigint\libtommath\get_mag_u64(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tommath.h:326](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L326)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1c72f443e540b268"></a>
## `mp_get_mag_ul`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mp_int *` | Параметр исходного C-объявления. |

```c
unsigned long mp_get_mag_ul ( const mp_int * a ) MP_WUR
```

**Native result:** `unsigned long`.

**Форма вызова:**

```lm2
number\bigint\libtommath\get_mag_ul(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tommath.h:327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L327)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_80db944468b6045c"></a>
## `mp_get_mag_ull`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mp_int *` | Параметр исходного C-объявления. |

```c
MP_DEPRECATED ( mp_get_mag_u64 ) unsigned long long mp_get_mag_ull ( const mp_int * a ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_get_mag_u64 ) unsigned long long`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [tommath.h:328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L328)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_07adb676375e08b3"></a>
## `mp_grow`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_int *` | Параметр исходного C-объявления. |
| `size` | `int` | Параметр исходного C-объявления. |

```c
mp_err mp_grow ( mp_int * a , int size ) MP_WUR
```

вырастить int до заданного размера

расти по мере необходимости

**Native result:** `mp_err`.

**Форма вызова:**

```lm2
number\bigint\libtommath\grow(a := input_a; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bn_mp_grow.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_grow.c#L6) · [tommath.h:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L285) · [tommath.h:286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L286)


<a id="method-capi_c6f34384de7490a4"></a>
## `mp_import`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rop` | `mp_int *` | Параметр исходного C-объявления. |
| `count` | `size_t` | Параметр исходного C-объявления. |
| `order` | `int` | Параметр исходного C-объявления. |
| `size` | `size_t` | Параметр исходного C-объявления. |
| `endian` | `int` | Параметр исходного C-объявления. |
| `nails` | `size_t` | Параметр исходного C-объявления. |
| `op` | `const void *` | Параметр исходного C-объявления. |

```c
MP_DEPRECATED ( mp_unpack ) mp_err mp_import ( mp_int * rop , size_t count , int order , size_t size , int endian , size_t nails , const void * op ) MP_WUR
```

импортировать двоичные данные

**Native result:** `MP_DEPRECATED ( mp_unpack ) mp_err`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [tommath.h:377](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L377) · [tommath.h:378](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L378)


<a id="method-capi_1f7658d910c8c9ee"></a>
## `mp_incr`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_int *` | Параметр исходного C-объявления. |

```c
mp_err mp_incr ( mp_int * a ) MP_WUR
```

Увеличьте "a" на единицу, например "a++". Меняет ввод!

**Native result:** `mp_err`.

**Форма вызова:**

```lm2
number\bigint\libtommath\incr(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bn_mp_incr.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_incr.c#L6) · [tommath.h:501](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L501) · [tommath.h:502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L502)


<a id="method-capi_cb2a6d9bbfc3fddf"></a>
## `mp_init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_int *` | Параметр исходного C-объявления. |

```c
mp_err mp_init ( mp_int * a ) MP_WUR
```

инициализировать большое число

инициализировать новый mp_int

**Native result:** `mp_err`.

**Форма вызова:**

```lm2
number\bigint\libtommath\init(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bn_mp_init.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_init.c#L6) · [tommath.h:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L267) · [tommath.h:268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L268)


<a id="method-capi_53d36f2f4c60e9fb"></a>
## `mp_init_copy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_int *` | Параметр исходного C-объявления. |
| `b` | `const mp_int *` | Параметр исходного C-объявления. |

```c
mp_err mp_init_copy ( mp_int * a , const mp_int * b ) MP_WUR
```

инициализации и копии, a = b

создает "a", а затем копирует в него b

**Native result:** `mp_err`.

**Форма вызова:**

```lm2
number\bigint\libtommath\init_copy(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bn_mp_init_copy.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_init_copy.c#L6) · [tommath.h:366](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L366) · [tommath.h:367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L367)


<a id="method-capi_8a5a7cf8d76bf5f0"></a>
## `mp_init_i32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_int *` | Параметр исходного C-объявления. |
| `b` | `int32_t` | Параметр исходного C-объявления. |

```c
mp_err mp_init_i32 ( mp_int * a , int32_t b ) MP_WUR
```

**Native result:** `mp_err`.

**Форма вызова:**

```lm2
number\bigint\libtommath\init_i32(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tommath.h:307](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L307)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_91a9cbdd4e4e1854"></a>
## `mp_init_i64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_int *` | Параметр исходного C-объявления. |
| `b` | `int64_t` | Параметр исходного C-объявления. |

```c
mp_err mp_init_i64 ( mp_int * a , int64_t b ) MP_WUR
```

**Native result:** `mp_err`.

**Форма вызова:**

```lm2
number\bigint\libtommath\init_i64(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tommath.h:317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L317)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_dc50ad3b4609725e"></a>
## `mp_init_l`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_int *` | Параметр исходного C-объявления. |
| `b` | `long` | Параметр исходного C-объявления. |

```c
mp_err mp_init_l ( mp_int * a , long b ) MP_WUR
```

**Native result:** `mp_err`.

**Форма вызова:**

```lm2
number\bigint\libtommath\init_l(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tommath.h:333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L333)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_599af3be7720a827"></a>
## `mp_init_ll`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_int *` | Параметр исходного C-объявления. |
| `b` | `long long` | Параметр исходного C-объявления. |

```c
MP_DEPRECATED ( mp_init_i64 ) mp_err mp_init_ll ( mp_int * a , long long b ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_init_i64 ) mp_err`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [tommath.h:343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L343)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d55bf0188cd67d83"></a>
## `mp_init_multi`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mp` | `mp_int *` | Параметр исходного C-объявления. |
| `varargs` | `...` | Параметр исходного C-объявления. |

Дополнительные аргументы variadic; требуется конкретная native specialization.

```c
mp_err mp_init_multi ( mp_int * mp , ... ) MP_NULL_TERMINATED MP_WUR
```

инициализировать серию argument, завершающуюся нулем

**Native result:** `mp_err`.

**Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

Источник: [tommath.h:273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L273) · [tommath.h:274](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L274)


<a id="method-capi_3db1938bde4a60f0"></a>
## `mp_init_set`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_int *` | Параметр исходного C-объявления. |
| `b` | `mp_digit` | Параметр исходного C-объявления. |

```c
mp_err mp_init_set ( mp_int * a , mp_digit b ) MP_WUR
```

инициализировать и установить цифру

**Native result:** `mp_err`.

**Форма вызова:**

```lm2
number\bigint\libtommath\init_set(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bn_mp_init_set.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_init_set.c#L6) · [tommath.h:352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L352)


<a id="method-capi_31a7332a96b2a366"></a>
## `mp_init_set_int`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_int *` | Параметр исходного C-объявления. |
| `b` | `unsigned long` | Параметр исходного C-объявления. |

```c
MP_DEPRECATED ( mp_init_ul ) mp_err mp_init_set_int ( mp_int * a , unsigned long b ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_init_ul ) mp_err`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [tommath.h:361](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L361)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e5ca473c67c58de4"></a>
## `mp_init_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_int *` | Параметр исходного C-объявления. |
| `size` | `int` | Параметр исходного C-объявления. |

```c
mp_err mp_init_size ( mp_int * a , int size ) MP_WUR
```

инициализировать заданное количество цифр

инициализировать mp_init для заданного размера

**Native result:** `mp_err`.

**Форма вызова:**

```lm2
number\bigint\libtommath\init_size(a := input_a; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bn_mp_init_size.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_init_size.c#L6) · [tommath.h:288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L288) · [tommath.h:289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L289)


<a id="method-capi_f47b19ba33c66943"></a>
## `mp_init_u32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_int *` | Параметр исходного C-объявления. |
| `b` | `uint32_t` | Параметр исходного C-объявления. |

```c
mp_err mp_init_u32 ( mp_int * a , uint32_t b ) MP_WUR
```

**Native result:** `mp_err`.

**Форма вызова:**

```lm2
number\bigint\libtommath\init_u32(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tommath.h:312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L312)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_63dfcf291fca99f5"></a>
## `mp_init_u64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_int *` | Параметр исходного C-объявления. |
| `b` | `uint64_t` | Параметр исходного C-объявления. |

```c
mp_err mp_init_u64 ( mp_int * a , uint64_t b ) MP_WUR
```

**Native result:** `mp_err`.

**Форма вызова:**

```lm2
number\bigint\libtommath\init_u64(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tommath.h:322](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L322)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_dfffac776edb1703"></a>
## `mp_init_ul`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_int *` | Параметр исходного C-объявления. |
| `b` | `unsigned long` | Параметр исходного C-объявления. |

```c
mp_err mp_init_ul ( mp_int * a , unsigned long b ) MP_WUR
```

**Native result:** `mp_err`.

**Форма вызова:**

```lm2
number\bigint\libtommath\init_ul(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tommath.h:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L338)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c355d766de326d31"></a>
## `mp_init_ull`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_int *` | Параметр исходного C-объявления. |
| `b` | `unsigned long long` | Параметр исходного C-объявления. |

```c
MP_DEPRECATED ( mp_init_u64 ) mp_err mp_init_ull ( mp_int * a , unsigned long long b ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_init_u64 ) mp_err`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [tommath.h:348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L348)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2c63e5d25bbf9a8d"></a>
## `mp_invmod`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mp_int *` | Параметр исходного C-объявления. |
| `b` | `const mp_int *` | Параметр исходного C-объявления. |
| `c` | `mp_int *` | Параметр исходного C-объявления. |

```c
mp_err mp_invmod ( const mp_int * a , const mp_int * b , mp_int * c ) MP_WUR
```

c = 1/a (мод b)

hac 14.61, стр. 608

**Native result:** `mp_err`.

**Форма вызова:**

```lm2
number\bigint\libtommath\invmod(a := input_a; b := input_b; c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bn_mp_invmod.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_invmod.c#L6) · [tommath.h:541](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L541) · [tommath.h:542](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L542)


<a id="method-capi_3cb3a209ffa2e9ec"></a>
## `mp_is_square`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg` | `const mp_int *` | Параметр исходного C-объявления. |
| `ret` | `mp_bool *` | Параметр исходного C-объявления. |

```c
mp_err mp_is_square ( const mp_int * arg , mp_bool * ret ) MP_WUR
```

число квадратное?

Сохраните ненулевое значение для возврата, если arg квадратное, и ноль, если нет.

**Native result:** `mp_err`.

**Форма вызова:**

```lm2
number\bigint\libtommath\is_square(arg := input_arg; ret := input_ret)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bn_mp_is_square.c:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_is_square.c#L28) · [tommath.h:578](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L578) · [tommath.h:579](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L579)


<a id="method-capi_61830b6d38b9039d"></a>
## `mp_iseven`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mp_int *` | Параметр исходного C-объявления. |

```c
mp_bool mp_iseven ( const mp_int * a ) MP_WUR
```

---> Основные манипуляции <---

**Native result:** `mp_bool`.

**Форма вызова:**

```lm2
number\bigint\libtommath\iseven(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tommath.h:291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L291) · [tommath.h:293](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L293)


<a id="method-capi_d7e4ae3a77aee60e"></a>
## `mp_isodd`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mp_int *` | Параметр исходного C-объявления. |

```c
mp_bool mp_isodd ( const mp_int * a ) MP_WUR
```

**Native result:** `mp_bool`.

**Форма вызова:**

```lm2
number\bigint\libtommath\isodd(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tommath.h:294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L294)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_07e0ef36e514c2ef"></a>
## `mp_jacobi`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mp_int *` | Параметр исходного C-объявления. |
| `n` | `const mp_int *` | Параметр исходного C-объявления. |
| `c` | `int *` | Параметр исходного C-объявления. |

```c
MP_DEPRECATED ( mp_kronecker ) mp_err mp_jacobi ( const mp_int * a , const mp_int * n , int * c ) MP_WUR
```

вычисляет Якоби c = (a | n) (или Лежандра, если b простое число)

**Native result:** `MP_DEPRECATED ( mp_kronecker ) mp_err`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [tommath.h:581](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L581) · [tommath.h:582](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L582)


<a id="method-capi_fad1032de6d70a03"></a>
## `mp_kronecker`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mp_int *` | Параметр исходного C-объявления. |
| `p` | `const mp_int *` | Параметр исходного C-объявления. |
| `c` | `int *` | Параметр исходного C-объявления. |

```c
mp_err mp_kronecker ( const mp_int * a , const mp_int * p , int * c ) MP_WUR
```

вычисляет символ Кронекера c = (a | p) (как jacobi(), но с {a,p} в Z

Символ Кронекера (a|p) Простая реализация алгоритма 1.4.10  в Анри Коэне: "A Course in Computational Algebraic Number Theory"

{cohen2013course, title={Курс вычислительной алгебраической теории чисел}, автор={Коэн, Анри}, том={138}, год={2013}, издатель={Springer Science \& Business Media} }

**Native result:** `mp_err`.

**Форма вызова:**

```lm2
number\bigint\libtommath\kronecker(a := input_a; p := input_p; c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bn_mp_kronecker.c:7](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_kronecker.c#L7) · [tommath.h:584](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L584) · [tommath.h:585](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L585)


<a id="method-capi_fb359c2124716241"></a>
## `mp_lcm`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mp_int *` | Параметр исходного C-объявления. |
| `b` | `const mp_int *` | Параметр исходного C-объявления. |
| `c` | `mp_int *` | Параметр исходного C-объявления. |

```c
mp_err mp_lcm ( const mp_int * a , const mp_int * b , mp_int * c ) MP_WUR
```

c = [a, b] или (a*b)/(a, b)

вычисляет наименьшее общее кратное как |a*b|/(a, b)

**Native result:** `mp_err`.

**Форма вызова:**

```lm2
number\bigint\libtommath\lcm(a := input_a; b := input_b; c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bn_mp_lcm.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_lcm.c#L6) · [tommath.h:550](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L550) · [tommath.h:551](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L551)


<a id="method-capi_d5b4081c9fd2e24d"></a>
## `mp_log_n`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mp_int *` | Параметр исходного C-объявления. |
| `base` | `int` | Параметр исходного C-объявления. |
| `c` | `int *` | Параметр исходного C-объявления. |

```c
mp_err mp_log_n ( const mp_int * a , int base , int * c ) MP_WUR
```

integer логарифм по основанию integer

**Native result:** `mp_err`.

**Форма вызова:**

```lm2
number\bigint\libtommath\log_n(a := input_a; base := input_base; c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tommath.h:553](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L553) · [tommath.h:554](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L554)


<a id="method-capi_77d4ecf2485fd4db"></a>
## `mp_log_u32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mp_int *` | Параметр исходного C-объявления. |
| `base` | `uint32_t` | Параметр исходного C-объявления. |
| `c` | `uint32_t *` | Параметр исходного C-объявления. |

```c
MP_DEPRECATED ( mp_log_n ) mp_err mp_log_u32 ( const mp_int * a , uint32_t base , uint32_t * c ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_log_n ) mp_err`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [tommath.h:555](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L555)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b09432b6bd8cbebd"></a>
## `mp_lshd`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_int *` | Параметр исходного C-объявления. |
| `b` | `int` | Параметр исходного C-объявления. |

```c
mp_err mp_lshd ( mp_int * a , int b ) MP_WUR
```

сдвиг влево на цифры "b"

сдвиг влево на определенное количество цифр

**Native result:** `mp_err`.

**Форма вызова:**

```lm2
number\bigint\libtommath\lshd(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bn_mp_lshd.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_lshd.c#L6) · [tommath.h:396](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L396) · [tommath.h:397](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L397)


<a id="method-capi_3eefdf9ddf1279f9"></a>
## `mp_mod`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mp_int *` | Параметр исходного C-объявления. |
| `b` | `const mp_int *` | Параметр исходного C-объявления. |
| `c` | `mp_int *` | Параметр исходного C-объявления. |

```c
mp_err mp_mod ( const mp_int * a , const mp_int * b , mp_int * c ) MP_WUR
```

c = a mod b, 0 <= c < b

c = a mod b, 0 <= c < b, если b > 0, b < c <= 0, если b < 0

**Native result:** `mp_err`.

**Форма вызова:**

```lm2
number\bigint\libtommath\mod(a := input_a; b := input_b; c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bn_mp_mod.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_mod.c#L6) · [tommath.h:498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L498) · [tommath.h:499](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L499)


<a id="method-capi_9134862c7215b2b2"></a>
## `mp_mod_2d`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mp_int *` | Параметр исходного C-объявления. |
| `b` | `int` | Параметр исходного C-объявления. |
| `c` | `mp_int *` | Параметр исходного C-объявления. |

```c
mp_err mp_mod_2d ( const mp_int * a , int b , mp_int * c ) MP_WUR
```

c = мод 2**b

вычислить значение мод. 2**b

**Native result:** `mp_err`.

**Форма вызова:**

```lm2
number\bigint\libtommath\mod_2d(a := input_a; b := input_b; c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bn_mp_mod_2d.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_mod_2d.c#L6) · [tommath.h:414](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L414) · [tommath.h:415](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L415)


<a id="method-capi_244c199681f044b3"></a>
## `mp_mod_d`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mp_int *` | Параметр исходного C-объявления. |
| `b` | `mp_digit` | Параметр исходного C-объявления. |
| `c` | `mp_digit *` | Параметр исходного C-объявления. |

```c
mp_err mp_mod_d ( const mp_int * a , mp_digit b , mp_digit * c ) MP_WUR
```

c = a mod b, 0 <= c < b

**Native result:** `mp_err`.

**Форма вызова:**

```lm2
number\bigint\libtommath\mod_d(a := input_a; b := input_b; c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tommath.h:524](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L524) · [tommath.h:525](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L525)


<a id="method-capi_266cc35cff4714bc"></a>
## `mp_montgomery_calc_normalization`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_int *` | Параметр исходного C-объявления. |
| `b` | `const mp_int *` | Параметр исходного C-объявления. |

```c
mp_err mp_montgomery_calc_normalization ( mp_int * a , const mp_int * b ) MP_WUR
```

вычисляет a = B**n mod b без деления и умножения, что полезно для нормализации чисел в системе Монтгомери.

сдвигается с вычитанием, когда результат больше b.

method немного модифицирован для безусловного сдвига B чуть ниже ведущего bit b.  Это экономит много прецизионного переключения передач.

**Native result:** `mp_err`.

**Форма вызова:**

```lm2
number\bigint\libtommath\montgomery_calc_normalization(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bn_mp_montgomery_calc_normalization.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_montgomery_calc_normalization.c#L6) · [tommath.h:600](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L600) · [tommath.h:603](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L603)


<a id="method-capi_b5f6805170af69c2"></a>
## `mp_montgomery_reduce`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `mp_int *` | Параметр исходного C-объявления. |
| `n` | `const mp_int *` | Параметр исходного C-объявления. |
| `rho` | `mp_digit` | Параметр исходного C-объявления. |

```c
mp_err mp_montgomery_reduce ( mp_int * x , const mp_int * n , mp_digit rho ) MP_WUR
```

вычисляет x/R == x (mod N) с помощью сокращения Монтгомери

вычисляет xR**-1 == x (модуль N) с помощью сокращения Монтгомери

**Native result:** `mp_err`.

**Форма вызова:**

```lm2
number\bigint\libtommath\montgomery_reduce(x := input_x; n := input_n; rho := input_rho)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bn_mp_montgomery_reduce.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_montgomery_reduce.c#L6) · [tommath.h:605](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L605) · [tommath.h:606](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L606)


<a id="method-capi_049ed31fad62616e"></a>
## `mp_montgomery_setup`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `const mp_int *` | Параметр исходного C-объявления. |
| `rho` | `mp_digit *` | Параметр исходного C-объявления. |

```c
mp_err mp_montgomery_setup ( const mp_int * n , mp_digit * rho ) MP_WUR
```

настраивает редукцию Монтгомери

настраивает функцию сокращения Монтгомери

**Native result:** `mp_err`.

**Форма вызова:**

```lm2
number\bigint\libtommath\montgomery_setup(n := input_n; rho := input_rho)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bn_mp_montgomery_setup.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_montgomery_setup.c#L6) · [tommath.h:597](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L597) · [tommath.h:598](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L598)


<a id="method-capi_36b2e2a232e5145c"></a>
## `mp_mul`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mp_int *` | Параметр исходного C-объявления. |
| `b` | `const mp_int *` | Параметр исходного C-объявления. |
| `c` | `mp_int *` | Параметр исходного C-объявления. |

```c
mp_err mp_mul ( const mp_int * a , const mp_int * b , mp_int * c ) MP_WUR
```

в = а * б

умножение высокого уровня (обрабатывает знак)

**Native result:** `mp_err`.

**Форма вызова:**

```lm2
number\bigint\libtommath\mul(a := input_a; b := input_b; c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bn_mp_mul.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_mul.c#L6) · [tommath.h:489](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L489) · [tommath.h:490](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L490)


<a id="method-capi_486af8a475fa80f7"></a>
## `mp_mul_2`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mp_int *` | Параметр исходного C-объявления. |
| `b` | `mp_int *` | Параметр исходного C-объявления. |

```c
mp_err mp_mul_2 ( const mp_int * a , mp_int * b ) MP_WUR
```

б = а*2

**Native result:** `mp_err`.

**Форма вызова:**

```lm2
number\bigint\libtommath\mul_2(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bn_mp_mul_2.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_mul_2.c#L6) · [tommath.h:411](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L411) · [tommath.h:412](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L412)


<a id="method-capi_20dda597d58ddc90"></a>
## `mp_mul_2d`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mp_int *` | Параметр исходного C-объявления. |
| `b` | `int` | Параметр исходного C-объявления. |
| `c` | `mp_int *` | Параметр исходного C-объявления. |

```c
mp_err mp_mul_2d ( const mp_int * a , int b , mp_int * c ) MP_WUR
```

c = a * 2**b, реализовано как c = a << b

сдвиг влево на определенное количество bit

**Native result:** `mp_err`.

**Форма вызова:**

```lm2
number\bigint\libtommath\mul_2d(a := input_a; b := input_b; c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bn_mp_mul_2d.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_mul_2d.c#L6) · [tommath.h:408](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L408) · [tommath.h:409](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L409)


<a id="method-capi_e80714d0610555ea"></a>
## `mp_mul_d`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mp_int *` | Параметр исходного C-объявления. |
| `b` | `mp_digit` | Параметр исходного C-объявления. |
| `c` | `mp_int *` | Параметр исходного C-объявления. |

```c
mp_err mp_mul_d ( const mp_int * a , mp_digit b , mp_int * c ) MP_WUR
```

в = а * б

умножить на цифру

**Native result:** `mp_err`.

**Форма вызова:**

```lm2
number\bigint\libtommath\mul_d(a := input_a; b := input_b; c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bn_mp_mul_d.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_mul_d.c#L6) · [tommath.h:518](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L518) · [tommath.h:519](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L519)


<a id="method-capi_b3cc9f9592b75f54"></a>
## `mp_mulmod`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mp_int *` | Параметр исходного C-объявления. |
| `b` | `const mp_int *` | Параметр исходного C-объявления. |
| `c` | `const mp_int *` | Параметр исходного C-объявления. |
| `d` | `mp_int *` | Параметр исходного C-объявления. |

```c
mp_err mp_mulmod ( const mp_int * a , const mp_int * b , const mp_int * c , mp_int * d ) MP_WUR
```

d = a * b (модуль c)

**Native result:** `mp_err`.

**Форма вызова:**

```lm2
number\bigint\libtommath\mulmod(a := input_a; b := input_b; c := input_c; d := input_d)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bn_mp_mulmod.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_mulmod.c#L6) · [tommath.h:535](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L535) · [tommath.h:536](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L536)


<a id="method-capi_d91ded948cc87e45"></a>
## `mp_n_root`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mp_int *` | Параметр исходного C-объявления. |
| `b` | `mp_digit` | Параметр исходного C-объявления. |
| `c` | `mp_int *` | Параметр исходного C-объявления. |

```c
MP_DEPRECATED ( mp_root_n ) mp_err mp_n_root ( const mp_int * a , mp_digit b , mp_int * c ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_root_n ) mp_err`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [tommath.h:569](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L569)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c0e5e0c8808e062d"></a>
## `mp_n_root_ex`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mp_int *` | Параметр исходного C-объявления. |
| `b` | `mp_digit` | Параметр исходного C-объявления. |
| `c` | `mp_int *` | Параметр исходного C-объявления. |
| `fast` | `int` | Параметр исходного C-объявления. |

```c
MP_DEPRECATED ( mp_root_n ) mp_err mp_n_root_ex ( const mp_int * a , mp_digit b , mp_int * c , int fast ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_root_n ) mp_err`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [tommath.h:570](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L570)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_500cb103e5b222ac"></a>
## `mp_neg`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mp_int *` | Параметр исходного C-объявления. |
| `b` | `mp_int *` | Параметр исходного C-объявления. |

```c
mp_err mp_neg ( const mp_int * a , mp_int * b ) MP_WUR
```

б = -а

**Native result:** `mp_err`.

**Форма вызова:**

```lm2
number\bigint\libtommath\neg(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bn_mp_neg.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_neg.c#L6) · [tommath.h:471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L471) · [tommath.h:472](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L472)


<a id="method-capi_3681e4c001570eff"></a>
## `mp_or`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mp_int *` | Параметр исходного C-объявления. |
| `b` | `const mp_int *` | Параметр исходного C-объявления. |
| `c` | `mp_int *` | Параметр исходного C-объявления. |

```c
mp_err mp_or ( const mp_int * a , const mp_int * b , mp_int * c ) MP_WUR
```

два дополнения или

**Native result:** `mp_err`.

**Форма вызова:**

```lm2
number\bigint\libtommath\or(a := input_a; b := input_b; c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bn_mp_or.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_or.c#L6) · [tommath.h:456](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L456)


<a id="method-capi_c27f9d4f1a89b30f"></a>
## `mp_pack`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rop` | `void *` | Параметр исходного C-объявления. |
| `maxcount` | `size_t` | Параметр исходного C-объявления. |
| `written` | `size_t *` | Параметр исходного C-объявления. |
| `order` | `mp_order` | Параметр исходного C-объявления. |
| `size` | `size_t` | Параметр исходного C-объявления. |
| `endian` | `mp_endian` | Параметр исходного C-объявления. |
| `nails` | `size_t` | Параметр исходного C-объявления. |
| `op` | `const mp_int *` | Параметр исходного C-объявления. |

```c
mp_err mp_pack ( void * rop , size_t maxcount , size_t * written , mp_order order , size_t size , mp_endian endian , size_t nails , const mp_int * op ) MP_WUR
```

на основе GMP mpz_export. см. http://gmplib.org/manual/Integer-Import-and-Export.html

**Native result:** `mp_err`.

**Форма вызова:**

```lm2
number\bigint\libtommath\pack(rop := input_rop; maxcount := input_maxcount; written := input_written; order := input_order; size := input_size; endian := input_endian; nails := input_nails; op := input_op)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bn_mp_pack.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_pack.c#L6) · [tommath.h:388](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L388)


<a id="method-capi_83901ec919793590"></a>
## `mp_pack_count`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mp_int *` | Параметр исходного C-объявления. |
| `nails` | `size_t` | Параметр исходного C-объявления. |
| `size` | `size_t` | Параметр исходного C-объявления. |

```c
size_t mp_pack_count ( const mp_int * a , size_t nails , size_t size ) MP_WUR
```

упаковать двоичные данные

**Native result:** `size_t`.

**Форма вызова:**

```lm2
number\bigint\libtommath\pack_count(a := input_a; nails := input_nails; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tommath.h:386](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L386) · [tommath.h:387](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L387)


<a id="method-capi_c0a71bb2daac7a72"></a>
## `mp_prime_fermat`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mp_int *` | Параметр исходного C-объявления. |
| `b` | `const mp_int *` | Параметр исходного C-объявления. |
| `result` | `mp_bool *` | Параметр исходного C-объявления. |

```c
mp_err mp_prime_fermat ( const mp_int * a , const mp_int * b , mp_bool * result ) MP_WUR
```

выполняет один тест Ферма "a" с использованием базы "b". Устанавливает результат 0, если составной, или 1, если вероятно простое число.

выполняет один тест Ферма.

Если бы "a" было простым, то b**a == b (mod a), поскольку порядок мультипликативной подгруппы был бы phi(a) = a-1.  Это означает, что это будет то же самое, что b**(a mod (a-1)) == b**1 == b (mod a).

Устанавливает результат в 1, если сравнение выполнено, или в ноль в противном случае.

**Native result:** `mp_err`.

**Форма вызова:**

```lm2
number\bigint\libtommath\prime_fermat(a := input_a; b := input_b; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bn_mp_prime_fermat.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_prime_fermat.c#L6) · [tommath.h:654](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L654) · [tommath.h:657](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L657)


<a id="method-capi_78856e9a69c32405"></a>
## `mp_prime_frobenius_underwood`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `N` | `const mp_int *` | Параметр исходного C-объявления. |
| `result` | `mp_bool *` | Параметр исходного C-объявления. |

```c
mp_err mp_prime_frobenius_underwood ( const mp_int * N , mp_bool * result ) MP_WUR
```

выполняет один тест Фробениуса "a", как описано Полом Андервудом. Устанавливает результат 0, если составной, или 1, если вероятно простое число.

уровень положительного решения (2^16)-1 = (a+4)*(2*a+5)
TODO: Оба значения меньше N^(1/4),  пришлось бы использовать вместо a bigint, но любые числа, превышающие примерно 120, уже настолько редки, что их можно игнорировать и все еще получают достаточно псевдопростых чисел.
Но это по-прежнему ограничение набора доступных псевдопростых чисел, что делает эту реализацию менее безопасной при автономном использовании.

**Native result:** `mp_err`.

**Форма вызова:**

```lm2
number\bigint\libtommath\prime_frobenius_underwood(N := input_N; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bn_mp_prime_frobenius_underwood.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_prime_frobenius_underwood.c#L13) · [tommath.h:674](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L674) · [tommath.h:677](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L677)


<a id="method-capi_3643562065c28013"></a>
## `mp_prime_is_divisible`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mp_int *` | Параметр исходного C-объявления. |
| `result` | `mp_bool *` | Параметр исходного C-объявления. |

```c
MP_DEPRECATED ( mp_prime_is_prime ) mp_err mp_prime_is_divisible ( const mp_int * a , mp_bool * result ) MP_WUR
```

result=1, если a делится на одно из первых простых чисел PRIME_SIZE

**Native result:** `MP_DEPRECATED ( mp_prime_is_prime ) mp_err`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [tommath.h:651](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L651) · [tommath.h:652](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L652)


<a id="method-capi_641289b3554a64c4"></a>
## `mp_prime_is_prime`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mp_int *` | Параметр исходного C-объявления. |
| `t` | `int` | Параметр исходного C-объявления. |
| `result` | `mp_bool *` | Параметр исходного C-объявления. |

```c
mp_err mp_prime_is_prime ( const mp_int * a , int t , mp_bool * result ) MP_WUR
```

выполняет t случайных раундов Миллера-Рабина на "a" дополнительно к базам 2 и 3. Также выполняет начальное сито пробного деления. Определяет, является ли "a" простым числом с вероятностью ошибки не более (1/4)**t). Во время компиляции доступны как сильный тест Лукаса-Селфриджа для завершения теста BPSW, так и отдельный тест Фробениуса. При t<0 выполняется детерминированный тест для простых чисел до 318665857834031151167461. С t<13 (abs(t)-13) дополнительные тесты с последовательными маленькими простыми числами выполняются, начиная с 43. Соответствует ли Fips 186.4, если вызывается с t, вычисленным mp_prime_rabin_miller_trials();

Устанавливает результат в 1, если вероятно простое число, 0 в противном случае.

**Native result:** `mp_err`.

**Форма вызова:**

```lm2
number\bigint\libtommath\prime_is_prime(a := input_a; t := input_t; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tommath.h:679](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L679) · [tommath.h:693](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L693)


<a id="method-capi_016e56216d0bc901"></a>
## `mp_prime_miller_rabin`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mp_int *` | Параметр исходного C-объявления. |
| `b` | `const mp_int *` | Параметр исходного C-объявления. |
| `result` | `mp_bool *` | Параметр исходного C-объявления. |

```c
mp_err mp_prime_miller_rabin ( const mp_int * a , const mp_int * b , mp_bool * result ) MP_WUR
```

выполняет один тест Миллера-Рабина "a" с использованием базы "b". Устанавливает результат 0, если составной, или 1, если вероятно простое число.

Тест Миллера-Рабина от "a" до основания "b", как описано в HAC, стр. 139 Алгоритм 4.24

Устанавливает результат 0, если он определенно составной, или 1, если он, вероятно, простой.
В случайном порядке вероятность ошибки не превышает 1/4 , а зачастую и намного ниже.

**Native result:** `mp_err`.

**Форма вызова:**

```lm2
number\bigint\libtommath\prime_miller_rabin(a := input_a; b := input_b; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bn_mp_prime_miller_rabin.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_prime_miller_rabin.c#L6) · [tommath.h:659](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L659) · [tommath.h:662](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L662)


<a id="method-capi_1b4d6b38da939111"></a>
## `mp_prime_next_prime`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_int *` | Параметр исходного C-объявления. |
| `t` | `int` | Параметр исходного C-объявления. |
| `bbs_style` | `int` | Параметр исходного C-объявления. |

```c
mp_err mp_prime_next_prime ( mp_int * a , int t , int bbs_style ) MP_WUR
```

находит следующее простое число после числа "a", используя "t" испытания Миллера-Рабина.

bbs_style = 1  означает, что штрих должен соответствовать модулю 3 4.

**Native result:** `mp_err`.

**Форма вызова:**

```lm2
number\bigint\libtommath\prime_next_prime(a := input_a; t := input_t; bbs_style := input_bbs_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bn_mp_prime_next_prime.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_prime_next_prime.c#L6) · [tommath.h:695](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L695) · [tommath.h:700](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L700)


<a id="method-capi_b86a2b9115a978ef"></a>
## `mp_prime_rabin_miller_trials`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `size` | `int` | Параметр исходного C-объявления. |

```c
int mp_prime_rabin_miller_trials ( int size ) MP_WUR
```

Это дает [для заданного размера bit] необходимое количество попыток, при котором Миллер-Рабин дает вероятность отказа ниже, чем 2^-96.

возвращает количество попыток RM, необходимых для заданного размера bit.

**Native result:** `int`.

**Пример LMX:**

```lm2
number\bigint\libtommath\prime_rabin_miller_trials(2048)
```

Пример из справки компонента, составленный по исходникам. Ожидаемый результат: 6. Пример не запускался (NOT_RUN).

**Форма вызова:**

```lm2
number\bigint\libtommath\prime_rabin_miller_trials(size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bn_mp_prime_rabin_miller_trials.c:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_prime_rabin_miller_trials.c#L31) · [tommath.h:664](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L664) · [tommath.h:667](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L667)


<a id="method-capi_0946b56af6bba175"></a>
## `mp_prime_rand`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_int *` | Параметр исходного C-объявления. |
| `t` | `int` | Параметр исходного C-объявления. |
| `size` | `int` | Параметр исходного C-объявления. |
| `flags` | `int` | Параметр исходного C-объявления. |

```c
mp_err mp_prime_rand ( mp_int * a , int t , int size , int flags ) MP_WUR
```

**Native result:** `mp_err`.

**Форма вызова:**

```lm2
number\bigint\libtommath\prime_rand(a := input_a; t := input_t; size := input_size; flags := input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tommath.h:728](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L728)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0363f1f66d54e477"></a>
## `mp_prime_random_ex`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_int *` | Параметр исходного C-объявления. |
| `t` | `int` | Параметр исходного C-объявления. |
| `size` | `int` | Параметр исходного C-объявления. |
| `flags` | `int` | Параметр исходного C-объявления. |
| `cb` | `private_mp_prime_callback` | Параметр исходного C-объявления. |
| `dat` | `void *` | Параметр исходного C-объявления. |

```c
MP_DEPRECATED ( mp_prime_rand ) mp_err mp_prime_random_ex ( mp_int * a , int t , int size , int flags , private_mp_prime_callback cb , void * dat ) MP_WUR
```

создает действительно случайное простое число заданного размера (в bit),

flag следующие:

MP_PRIME_BBS — сделать простое число соответствующим 3 mod 4
MP_PRIME_SAFE     - убедиться, что (p-1)/2  также является простым числом (подразумевается, что MP_PRIME_BBS)
MP_PRIME_2MSB_ON  -  сделать второй старший bit единицей)

Вам необходимо предоставить callback, который заполняет buffer случайными byte.  "dat" — это parameter, который вы можете передать callback (например, состояние или что-то в этом роде).  Эта function сама не использует "dat", поэтому она может быть NULL.

**Native result:** `MP_DEPRECATED ( mp_prime_rand ) mp_err`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [tommath.h:713](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L713) · [tommath.h:726](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L726)


<a id="method-capi_97f5ed29ae1080d9"></a>
## `mp_prime_strong_lucas_selfridge`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mp_int *` | Параметр исходного C-объявления. |
| `result` | `mp_bool *` | Параметр исходного C-объявления. |

```c
mp_err mp_prime_strong_lucas_selfridge ( const mp_int * a , mp_bool * result ) MP_WUR
```

выполняет один сильный тест Лукаса-Селфриджа "a". Устанавливает результат 0, если составной, или 1, если вероятно простое число.

**Native result:** `mp_err`.

**Форма вызова:**

```lm2
number\bigint\libtommath\prime_strong_lucas_selfridge(a := input_a; result := input_result)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tommath.h:669](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L669) · [tommath.h:672](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L672)


<a id="method-capi_ec510dbc03221436"></a>
## `mp_radix_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mp_int *` | Параметр исходного C-объявления. |
| `radix` | `int` | Параметр исходного C-объявления. |
| `size` | `int *` | Параметр исходного C-объявления. |

```c
mp_err mp_radix_size ( const mp_int * a , int radix , int * size ) MP_WUR
```

возвращает размер представления ASCII

**Native result:** `mp_err`.

**Форма вызова:**

```lm2
number\bigint\libtommath\radix_size(a := input_a; radix := input_radix; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bn_mp_radix_size.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_radix_size.c#L6) · [tommath.h:756](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L756)


<a id="method-capi_3214e93c519f4119"></a>
## `mp_rand`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_int *` | Параметр исходного C-объявления. |
| `digits` | `int` | Параметр исходного C-объявления. |

```c
mp_err mp_rand ( mp_int * a , int digits ) MP_WUR
```

создает псевдослучайный mp_int заданного размера

**Native result:** `mp_err`.

**Форма вызова:**

```lm2
number\bigint\libtommath\rand(a := input_a; digits := input_digits)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tommath.h:425](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L425) · [tommath.h:426](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L426)


<a id="method-capi_5b82b6295ee2ce15"></a>
## `mp_rand_digit`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `r` | `mp_digit *` | Параметр исходного C-объявления. |

```c
MP_DEPRECATED ( mp_rand ) mp_err mp_rand_digit ( mp_digit * r ) MP_WUR
```

создает псевдослучайный маленький int заданного размера

**Native result:** `MP_DEPRECATED ( mp_rand ) mp_err`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [tommath.h:427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L427) · [tommath.h:428](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L428)


<a id="method-capi_12ca1caf1f2a83a0"></a>
## `mp_rand_source`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `source` | `mp_err ( * ) ( void * out , size_t size )` | Параметр исходного C-объявления. |

```c
void mp_rand_source ( mp_err ( * source ) ( void * out , size_t size ) )
```

использовать собственный источник случайных данных вместо источника, предоставленного платформой

**Native result:** `void`.

**Форма вызова:**

```lm2
number\bigint\libtommath\rand_source(source := input_source)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tommath.h:429](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L429) · [tommath.h:430](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L430)


<a id="method-capi_1d401281a99d3c40"></a>
## `mp_read_radix`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_int *` | Параметр исходного C-объявления. |
| `str` | `const char *` | Параметр исходного C-объявления. |
| `radix` | `int` | Параметр исходного C-объявления. |

```c
mp_err mp_read_radix ( mp_int * a , const char * str , int radix ) MP_WUR
```

прочитать string [ASCII] в заданном основании

**Native result:** `mp_err`.

**Форма вызова:**

```lm2
number\bigint\libtommath\read_radix(a := input_a; str := input_str; radix := input_radix)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bn_mp_read_radix.c:8](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_read_radix.c#L8) · [tommath.h:752](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L752)


<a id="method-capi_a9c9a7811d664895"></a>
## `mp_read_signed_bin`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_int *` | Параметр исходного C-объявления. |
| `b` | `const unsigned char *` | Параметр исходного C-объявления. |
| `c` | `int` | Параметр исходного C-объявления. |

```c
MP_DEPRECATED ( mp_from_sbin ) mp_err mp_read_signed_bin ( mp_int * a , const unsigned char * b , int c ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_from_sbin ) mp_err`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [tommath.h:740](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L740)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a9efc5ed0670483a"></a>
## `mp_read_unsigned_bin`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_int *` | Параметр исходного C-объявления. |
| `b` | `const unsigned char *` | Параметр исходного C-объявления. |
| `c` | `int` | Параметр исходного C-объявления. |

```c
MP_DEPRECATED ( mp_from_ubin ) mp_err mp_read_unsigned_bin ( mp_int * a , const unsigned char * b , int c ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_from_ubin ) mp_err`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [tommath.h:735](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L735)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5e685ac402914bfd"></a>
## `mp_reduce`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `mp_int *` | Параметр исходного C-объявления. |
| `m` | `const mp_int *` | Параметр исходного C-объявления. |
| `mu` | `const mp_int *` | Параметр исходного C-объявления. |

```c
mp_err mp_reduce ( mp_int * x , const mp_int * m , const mp_int * mu ) MP_WUR
```

Сокращение Барретта: вычисляет a (mod b) с заранее вычисленным значением c.

Предполагается, что 0 < x <= m*m, обратите внимание, что если 0 > x > -(m*m), то вы можете просто вычислить сокращение как -1 * mp_reduce(mp_abs(x)) [псевдокод].

уменьшает x по модулю m, предполагает 0 < x < m**2, mu предварительно вычисляется с помощью mp_reduce_setup.
Из HAC стр. 604 Алгоритм 14.42

**Native result:** `mp_err`.

**Форма вызова:**

```lm2
number\bigint\libtommath\reduce(x := input_x; m := input_m; mu := input_mu)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bn_mp_reduce.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_reduce.c#L6) · [tommath.h:590](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L590) · [tommath.h:595](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L595)


<a id="method-capi_d8f07865e7540aba"></a>
## `mp_reduce_2k`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_int *` | Параметр исходного C-объявления. |
| `n` | `const mp_int *` | Параметр исходного C-объявления. |
| `d` | `mp_digit` | Параметр исходного C-объявления. |

```c
mp_err mp_reduce_2k ( mp_int * a , const mp_int * n , mp_digit d ) MP_WUR
```

уменьшает a по модулю b, где b имеет вид 2**p - k [0 <= a]

уменьшает по модулю n, где n имеет вид 2**p - d

**Native result:** `mp_err`.

**Форма вызова:**

```lm2
number\bigint\libtommath\reduce_2k(a := input_a; n := input_n; d := input_d)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bn_mp_reduce_2k.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_reduce_2k.c#L6) · [tommath.h:623](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L623) · [tommath.h:624](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L624)


<a id="method-capi_a7c481b0834a2316"></a>
## `mp_reduce_2k_l`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_int *` | Параметр исходного C-объявления. |
| `n` | `const mp_int *` | Параметр исходного C-объявления. |
| `d` | `const mp_int *` | Параметр исходного C-объявления. |

```c
mp_err mp_reduce_2k_l ( mp_int * a , const mp_int * n , const mp_int * d ) MP_WUR
```

уменьшает a по модулю b, где b имеет вид 2**p - k [0 <= a]

уменьшает по модулю n, где n имеет вид 2**p - d. Это отличается от reduce_2k, поскольку "d" может быть больше одной цифры.

**Native result:** `mp_err`.

**Форма вызова:**

```lm2
number\bigint\libtommath\reduce_2k_l(a := input_a; n := input_n; d := input_d)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bn_mp_reduce_2k_l.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_reduce_2k_l.c#L6) · [tommath.h:632](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L632) · [tommath.h:633](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L633)


<a id="method-capi_6feb6fffda545ecc"></a>
## `mp_reduce_2k_setup`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mp_int *` | Параметр исходного C-объявления. |
| `d` | `mp_digit *` | Параметр исходного C-объявления. |

```c
mp_err mp_reduce_2k_setup ( const mp_int * a , mp_digit * d ) MP_WUR
```

определяет значение k для уменьшения на 2k

определяет значение настройки

**Native result:** `mp_err`.

**Форма вызова:**

```lm2
number\bigint\libtommath\reduce_2k_setup(a := input_a; d := input_d)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bn_mp_reduce_2k_setup.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_reduce_2k_setup.c#L6) · [tommath.h:620](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L620) · [tommath.h:621](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L621)


<a id="method-capi_2870094ed61a8b14"></a>
## `mp_reduce_2k_setup_l`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mp_int *` | Параметр исходного C-объявления. |
| `d` | `mp_int *` | Параметр исходного C-объявления. |

```c
mp_err mp_reduce_2k_setup_l ( const mp_int * a , mp_int * d ) MP_WUR
```

определяет значение k для уменьшения на 2k

определяет значение настройки

**Native result:** `mp_err`.

**Форма вызова:**

```lm2
number\bigint\libtommath\reduce_2k_setup_l(a := input_a; d := input_d)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bn_mp_reduce_2k_setup_l.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_reduce_2k_setup_l.c#L6) · [tommath.h:629](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L629) · [tommath.h:630](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L630)


<a id="method-capi_f6114f046903487d"></a>
## `mp_reduce_is_2k`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mp_int *` | Параметр исходного C-объявления. |

```c
mp_bool mp_reduce_is_2k ( const mp_int * a ) MP_WUR
```

возвращает true, если a можно уменьшить с помощью mp_reduce_2k

определяет, можно ли использовать mp_reduce_2k

**Native result:** `mp_bool`.

**Форма вызова:**

```lm2
number\bigint\libtommath\reduce_is_2k(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bn_mp_reduce_is_2k.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_reduce_is_2k.c#L6) · [tommath.h:617](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L617) · [tommath.h:618](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L618)


<a id="method-capi_ddf698368aa81c27"></a>
## `mp_reduce_is_2k_l`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mp_int *` | Параметр исходного C-объявления. |

```c
mp_bool mp_reduce_is_2k_l ( const mp_int * a ) MP_WUR
```

возвращает true, если a можно уменьшить с помощью mp_reduce_2k_l

определяет, можно ли использовать reduce_2k_l

**Native result:** `mp_bool`.

**Форма вызова:**

```lm2
number\bigint\libtommath\reduce_is_2k_l(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bn_mp_reduce_is_2k_l.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_reduce_is_2k_l.c#L6) · [tommath.h:626](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L626) · [tommath.h:627](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L627)


<a id="method-capi_cb1c0ff43043e897"></a>
## `mp_reduce_setup`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_int *` | Параметр исходного C-объявления. |
| `b` | `const mp_int *` | Параметр исходного C-объявления. |

```c
mp_err mp_reduce_setup ( mp_int * a , const mp_int * b ) MP_WUR
```

используется для настройки уменьшения Барретта для данного модуля b

предварительно рассчитать значение, необходимое для уменьшения Барретта. Для данного модуля "b" рассчитывается значение, необходимое в "a".

**Native result:** `mp_err`.

**Форма вызова:**

```lm2
number\bigint\libtommath\reduce_setup(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bn_mp_reduce_setup.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_reduce_setup.c#L6) · [tommath.h:587](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L587) · [tommath.h:588](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L588)


<a id="method-capi_30716cd3a5c41069"></a>
## `mp_root_n`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mp_int *` | Параметр исходного C-объявления. |
| `b` | `int` | Параметр исходного C-объявления. |
| `c` | `mp_int *` | Параметр исходного C-объявления. |

```c
mp_err mp_root_n ( const mp_int * a , int b , mp_int * c ) MP_WUR
```

находит один из корней b-й степени a, такой что |c|**b <= |a|

возвращает ошибку, если a < 0 и b четное

найти корень n-й степени из integer

Результат найден так, что (c)**b <= a и (c+1)**b > a

Этот алгоритм использует аппроксимацию Ньютона x[i+1] = x[i] - f(x[i])/f'(x[i]), которая находит корень за время log(N), где каждый шаг включает в себя справедливый bit.

**Native result:** `mp_err`.

**Форма вызова:**

```lm2
number\bigint\libtommath\root_n(a := input_a; b := input_b; c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bn_mp_root_n.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_root_n.c#L6) · [tommath.h:563](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L563) · [tommath.h:567](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L567)


<a id="method-capi_0b572148d32896ad"></a>
## `mp_root_u32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mp_int *` | Параметр исходного C-объявления. |
| `b` | `uint32_t` | Параметр исходного C-объявления. |
| `c` | `mp_int *` | Параметр исходного C-объявления. |

```c
MP_DEPRECATED ( mp_root_n ) mp_err mp_root_u32 ( const mp_int * a , uint32_t b , mp_int * c ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_root_n ) mp_err`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [tommath.h:568](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L568)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ec89ea52dda71902"></a>
## `mp_rshd`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_int *` | Параметр исходного C-объявления. |
| `b` | `int` | Параметр исходного C-объявления. |

```c
void mp_rshd ( mp_int * a , int b )
```

сдвиг вправо на цифры "b"

сдвиг вправо на определенное количество цифр

**Native result:** `void`.

**Форма вызова:**

```lm2
number\bigint\libtommath\rshd(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bn_mp_rshd.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_rshd.c#L6) · [tommath.h:393](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L393) · [tommath.h:394](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L394)


<a id="method-capi_64f7b3ffed7be063"></a>
## `mp_sbin_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mp_int *` | Параметр исходного C-объявления. |

```c
size_t mp_sbin_size ( const mp_int * a ) MP_WUR
```

получить размер подписанного эквивалента

**Native result:** `size_t`.

**Форма вызова:**

```lm2
number\bigint\libtommath\sbin_size(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bn_mp_sbin_size.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_sbin_size.c#L6) · [tommath.h:748](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L748)


<a id="method-capi_23260085fb192654"></a>
## `mp_set`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_int *` | Параметр исходного C-объявления. |
| `b` | `mp_digit` | Параметр исходного C-объявления. |

```c
void mp_set ( mp_int * a , mp_digit b )
```

устанавливается на одну unsigned цифру, до MP_DIGIT_MAX

установить на цифру

**Native result:** `void`.

**Форма вызова:**

```lm2
number\bigint\libtommath\set(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bn_mp_set.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_set.c#L6) · [tommath.h:350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L350) · [tommath.h:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L351)


<a id="method-capi_d97b97682247eeac"></a>
## `mp_set_double`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_int *` | Параметр исходного C-объявления. |
| `b` | `double` | Параметр исходного C-объявления. |

```c
mp_err mp_set_double ( mp_int * a , double b ) MP_WUR
```

**Native result:** `mp_err`.

**Форма вызова:**

```lm2
number\bigint\libtommath\set_double(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tommath.h:302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L302)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ba41119b5e7d809f"></a>
## `mp_set_i32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_int *` | Параметр исходного C-объявления. |
| `b` | `int32_t` | Параметр исходного C-объявления. |

```c
void mp_set_i32 ( mp_int * a , int32_t b )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\bigint\libtommath\set_i32(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tommath.h:306](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L306)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_72d23b83bfefec63"></a>
## `mp_set_i64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_int *` | Параметр исходного C-объявления. |
| `b` | `int64_t` | Параметр исходного C-объявления. |

```c
void mp_set_i64 ( mp_int * a , int64_t b )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\bigint\libtommath\set_i64(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tommath.h:316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L316)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5144b5e315e767c4"></a>
## `mp_set_int`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_int *` | Параметр исходного C-объявления. |
| `b` | `unsigned long` | Параметр исходного C-объявления. |

```c
MP_DEPRECATED ( mp_set_ul ) mp_err mp_set_int ( mp_int * a , unsigned long b )
```

**Native result:** `MP_DEPRECATED ( mp_set_ul ) mp_err`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [tommath.h:358](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L358)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4c4b5eaab6bdf421"></a>
## `mp_set_l`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_int *` | Параметр исходного C-объявления. |
| `b` | `long` | Параметр исходного C-объявления. |

```c
void mp_set_l ( mp_int * a , long b )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\bigint\libtommath\set_l(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tommath.h:332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L332)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fca3e4b3bec760a3"></a>
## `mp_set_ll`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_int *` | Параметр исходного C-объявления. |
| `b` | `long long` | Параметр исходного C-объявления. |

```c
MP_DEPRECATED ( mp_set_i64 ) void mp_set_ll ( mp_int * a , long long b )
```

**Native result:** `MP_DEPRECATED ( mp_set_i64 ) void`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [tommath.h:342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L342)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fe203695bb62caa7"></a>
## `mp_set_long`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_int *` | Параметр исходного C-объявления. |
| `b` | `unsigned long` | Параметр исходного C-объявления. |

```c
MP_DEPRECATED ( mp_set_ul ) mp_err mp_set_long ( mp_int * a , unsigned long b )
```

**Native result:** `MP_DEPRECATED ( mp_set_ul ) mp_err`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [tommath.h:359](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L359)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cfef607d4d87abd1"></a>
## `mp_set_long_long`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_int *` | Параметр исходного C-объявления. |
| `b` | `unsigned long long` | Параметр исходного C-объявления. |

```c
MP_DEPRECATED ( mp_set_ull ) mp_err mp_set_long_long ( mp_int * a , unsigned long long b )
```

**Native result:** `MP_DEPRECATED ( mp_set_ull ) mp_err`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [tommath.h:360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L360)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_29c46e11ec87e5ad"></a>
## `mp_set_u32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_int *` | Параметр исходного C-объявления. |
| `b` | `uint32_t` | Параметр исходного C-объявления. |

```c
void mp_set_u32 ( mp_int * a , uint32_t b )
```

получить integer, установить integer и инициализировать integer, ведет себя как дополнение к двум отрицательным числам (uint32_t)

**Native result:** `void`.

**Форма вызова:**

```lm2
number\bigint\libtommath\set_u32(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tommath.h:309](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L309) · [tommath.h:311](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L311)


<a id="method-capi_1cb43a1015d00d1c"></a>
## `mp_set_u64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_int *` | Параметр исходного C-объявления. |
| `b` | `uint64_t` | Параметр исходного C-объявления. |

```c
void mp_set_u64 ( mp_int * a , uint64_t b )
```

получить integer, установить integer и инициализировать integer, ведет себя как дополнение к двум отрицательным числам (uint64_t)

**Native result:** `void`.

**Форма вызова:**

```lm2
number\bigint\libtommath\set_u64(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tommath.h:319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L319) · [tommath.h:321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L321)


<a id="method-capi_a775c3d9381ff682"></a>
## `mp_set_ul`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_int *` | Параметр исходного C-объявления. |
| `b` | `unsigned long` | Параметр исходного C-объявления. |

```c
void mp_set_ul ( mp_int * a , unsigned long b )
```

получить integer, установить integer (длинное без знака)

**Native result:** `void`.

**Форма вызова:**

```lm2
number\bigint\libtommath\set_ul(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tommath.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L335) · [tommath.h:337](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L337)


<a id="method-capi_65d0c1ad7749ee64"></a>
## `mp_set_ull`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_int *` | Параметр исходного C-объявления. |
| `b` | `unsigned long long` | Параметр исходного C-объявления. |

```c
MP_DEPRECATED ( mp_set_u64 ) void mp_set_ull ( mp_int * a , unsigned long long b )
```

получить integer, установить integer (длинное без знака)

**Native result:** `MP_DEPRECATED ( mp_set_u64 ) void`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [tommath.h:345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L345) · [tommath.h:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L347)


<a id="method-capi_f818a2efc282cd70"></a>
## `mp_shrink`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_int *` | Параметр исходного C-объявления. |

```c
mp_err mp_shrink ( mp_int * a ) MP_WUR
```

для бигнума требуется термоусадочный плунжер

уменьшить величину

**Native result:** `mp_err`.

**Форма вызова:**

```lm2
number\bigint\libtommath\shrink(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bn_mp_shrink.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_shrink.c#L6) · [tommath.h:282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L282) · [tommath.h:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L283)


<a id="method-capi_4947d9db285bfb16"></a>
## `mp_signed_bin_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mp_int *` | Параметр исходного C-объявления. |

```c
MP_DEPRECATED ( mp_sbin_size ) int mp_signed_bin_size ( const mp_int * a ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_sbin_size ) int`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [tommath.h:739](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L739)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ef0347ba0b973f26"></a>
## `mp_signed_rsh`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mp_int *` | Параметр исходного C-объявления. |
| `b` | `int` | Параметр исходного C-объявления. |
| `c` | `mp_int *` | Параметр исходного C-объявления. |

```c
mp_err mp_signed_rsh ( const mp_int * a , int b , mp_int * c ) MP_WUR
```

сдвиг вправо на определенное количество bit с расширением знака

**Native result:** `mp_err`.

**Форма вызова:**

```lm2
number\bigint\libtommath\signed_rsh(a := input_a; b := input_b; c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bn_mp_signed_rsh.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_signed_rsh.c#L6) · [tommath.h:467](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L467)


<a id="method-capi_29d19bbe125cfcf4"></a>
## `mp_sqr`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mp_int *` | Параметр исходного C-объявления. |
| `b` | `mp_int *` | Параметр исходного C-объявления. |

```c
mp_err mp_sqr ( const mp_int * a , mp_int * b ) MP_WUR
```

б = а*а

вычисляет b = a*a

**Native result:** `mp_err`.

**Форма вызова:**

```lm2
number\bigint\libtommath\sqr(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bn_mp_sqr.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_sqr.c#L6) · [tommath.h:492](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L492) · [tommath.h:493](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L493)


<a id="method-capi_0f563d79693cd2c7"></a>
## `mp_sqrmod`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mp_int *` | Параметр исходного C-объявления. |
| `b` | `const mp_int *` | Параметр исходного C-объявления. |
| `c` | `mp_int *` | Параметр исходного C-объявления. |

```c
mp_err mp_sqrmod ( const mp_int * a , const mp_int * b , mp_int * c ) MP_WUR
```

с = а * а (мод b)

**Native result:** `mp_err`.

**Форма вызова:**

```lm2
number\bigint\libtommath\sqrmod(a := input_a; b := input_b; c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bn_mp_sqrmod.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_sqrmod.c#L6) · [tommath.h:538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L538) · [tommath.h:539](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L539)


<a id="method-capi_3961f3d228006c26"></a>
## `mp_sqrt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg` | `const mp_int *` | Параметр исходного C-объявления. |
| `ret` | `mp_int *` | Параметр исходного C-объявления. |

```c
mp_err mp_sqrt ( const mp_int * arg , mp_int * ret ) MP_WUR
```

специальный алгоритм sqrt

эта function менее универсальна, чем mp_n_root, проще и быстрее.

**Native result:** `mp_err`.

**Форма вызова:**

```lm2
number\bigint\libtommath\sqrt(arg := input_arg; ret := input_ret)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bn_mp_sqrt.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_sqrt.c#L6) · [tommath.h:572](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L572) · [tommath.h:573](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L573)


<a id="method-capi_20dde80af74fdca1"></a>
## `mp_sqrtmod_prime`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `n` | `const mp_int *` | Параметр исходного C-объявления. |
| `prime` | `const mp_int *` | Параметр исходного C-объявления. |
| `ret` | `mp_int *` | Параметр исходного C-объявления. |

```c
mp_err mp_sqrtmod_prime ( const mp_int * n , const mp_int * prime , mp_int * ret ) MP_WUR
```

специальный sqrt (мод прайм)

Алгоритм Тонелли-Шанкса https://en.wikipedia.org/wiki/Tonelli%E2%80%93Shanks_algorithm
https://gmplib.org/list-archives/gmp-discuss/2013-April/005300.html

**Native result:** `mp_err`.

**Форма вызова:**

```lm2
number\bigint\libtommath\sqrtmod_prime(n := input_n; prime := input_prime; ret := input_ret)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bn_mp_sqrtmod_prime.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_sqrtmod_prime.c#L6) · [tommath.h:575](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L575) · [tommath.h:576](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L576)


<a id="method-capi_bd98e352b1f932dd"></a>
## `mp_sub`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mp_int *` | Параметр исходного C-объявления. |
| `b` | `const mp_int *` | Параметр исходного C-объявления. |
| `c` | `mp_int *` | Параметр исходного C-объявления. |

```c
mp_err mp_sub ( const mp_int * a , const mp_int * b , mp_int * c ) MP_WUR
```

в = а - б

вычитание высокого уровня (обрабатывает знаки)

**Native result:** `mp_err`.

**Форма вызова:**

```lm2
number\bigint\libtommath\sub(a := input_a; b := input_b; c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bn_mp_sub.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_sub.c#L6) · [tommath.h:486](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L486) · [tommath.h:487](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L487)


<a id="method-capi_7d7b4366cdb86145"></a>
## `mp_sub_d`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mp_int *` | Параметр исходного C-объявления. |
| `b` | `mp_digit` | Параметр исходного C-объявления. |
| `c` | `mp_int *` | Параметр исходного C-объявления. |

```c
mp_err mp_sub_d ( const mp_int * a , mp_digit b , mp_int * c ) MP_WUR
```

в = а - б

вычитание одной цифры

**Native result:** `mp_err`.

**Форма вызова:**

```lm2
number\bigint\libtommath\sub_d(a := input_a; b := input_b; c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bn_mp_sub_d.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_sub_d.c#L6) · [tommath.h:515](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L515) · [tommath.h:516](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L516)


<a id="method-capi_4840fb75a07decef"></a>
## `mp_submod`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mp_int *` | Параметр исходного C-объявления. |
| `b` | `const mp_int *` | Параметр исходного C-объявления. |
| `c` | `const mp_int *` | Параметр исходного C-объявления. |
| `d` | `mp_int *` | Параметр исходного C-объявления. |

```c
mp_err mp_submod ( const mp_int * a , const mp_int * b , const mp_int * c , mp_int * d ) MP_WUR
```

d = a - b (по модулю c)

**Native result:** `mp_err`.

**Форма вызова:**

```lm2
number\bigint\libtommath\submod(a := input_a; b := input_b; c := input_c; d := input_d)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bn_mp_submod.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_submod.c#L6) · [tommath.h:532](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L532) · [tommath.h:533](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L533)


<a id="method-capi_2b330026a0a322c8"></a>
## `mp_tc_and`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mp_int *` | Параметр исходного C-объявления. |
| `b` | `const mp_int *` | Параметр исходного C-объявления. |
| `c` | `mp_int *` | Параметр исходного C-объявления. |

```c
MP_DEPRECATED ( mp_and ) mp_err mp_tc_and ( const mp_int * a , const mp_int * b , mp_int * c ) MP_WUR
```

c = a AND b (двоичное дополнение)

**Native result:** `MP_DEPRECATED ( mp_and ) mp_err`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [tommath.h:458](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L458) · [tommath.h:459](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L459)


<a id="method-capi_29a3ec7f5530c3d9"></a>
## `mp_tc_div_2d`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mp_int *` | Параметр исходного C-объявления. |
| `b` | `int` | Параметр исходного C-объявления. |
| `c` | `mp_int *` | Параметр исходного C-объявления. |

```c
MP_DEPRECATED ( mp_signed_rsh ) mp_err mp_tc_div_2d ( const mp_int * a , int b , mp_int * c ) MP_WUR
```

сдвиг вправо с расширением знака

**Native result:** `MP_DEPRECATED ( mp_signed_rsh ) mp_err`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [tommath.h:465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L465) · [tommath.h:466](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L466)


<a id="method-capi_9b41d7077a18fb99"></a>
## `mp_tc_or`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mp_int *` | Параметр исходного C-объявления. |
| `b` | `const mp_int *` | Параметр исходного C-объявления. |
| `c` | `mp_int *` | Параметр исходного C-объявления. |

```c
MP_DEPRECATED ( mp_or ) mp_err mp_tc_or ( const mp_int * a , const mp_int * b , mp_int * c ) MP_WUR
```

c = a OR b (двоичное дополнение)

**Native result:** `MP_DEPRECATED ( mp_or ) mp_err`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [tommath.h:454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L454) · [tommath.h:455](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L455)


<a id="method-capi_daec448a93946ab0"></a>
## `mp_tc_xor`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mp_int *` | Параметр исходного C-объявления. |
| `b` | `const mp_int *` | Параметр исходного C-объявления. |
| `c` | `mp_int *` | Параметр исходного C-объявления. |

```c
MP_DEPRECATED ( mp_xor ) mp_err mp_tc_xor ( const mp_int * a , const mp_int * b , mp_int * c ) MP_WUR
```

c = a XOR b (двоичное дополнение)

**Native result:** `MP_DEPRECATED ( mp_xor ) mp_err`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [tommath.h:450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L450) · [tommath.h:451](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L451)


<a id="method-capi_5692dd8af0803e2d"></a>
## `mp_to_radix`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mp_int *` | Параметр исходного C-объявления. |
| `str` | `char *` | Параметр исходного C-объявления. |
| `maxlen` | `size_t` | Параметр исходного C-объявления. |
| `written` | `size_t *` | Параметр исходного C-объявления. |
| `radix` | `int` | Параметр исходного C-объявления. |

```c
mp_err mp_to_radix ( const mp_int * a , char * str , size_t maxlen , size_t * written , int radix ) MP_WUR
```

хранит большое число в виде string ASCII в заданном основании (2..64)

Хранит до символов "size - 1" и всегда byte NULL, помещает количество записанных символов, включая '\0', в "written".

**Native result:** `mp_err`.

**Форма вызова:**

```lm2
number\bigint\libtommath\to_radix(a := input_a; str := input_str; maxlen := input_maxlen; written := input_written; radix := input_radix)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bn_mp_to_radix.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_to_radix.c#L6) · [tommath.h:755](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L755)


<a id="method-capi_2cdda95ed214c5bb"></a>
## `mp_to_sbin`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mp_int *` | Параметр исходного C-объявления. |
| `buf` | `unsigned char *` | Параметр исходного C-объявления. |
| `maxlen` | `size_t` | Параметр исходного C-объявления. |
| `written` | `size_t *` | Параметр исходного C-объявления. |

```c
mp_err mp_to_sbin ( const mp_int * a , unsigned char * buf , size_t maxlen , size_t * written ) MP_WUR
```

хранить в подписанном format [big endian]

**Native result:** `mp_err`.

**Форма вызова:**

```lm2
number\bigint\libtommath\to_sbin(a := input_a; buf := input_buf; maxlen := input_maxlen; written := input_written)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bn_mp_to_sbin.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_to_sbin.c#L6) · [tommath.h:750](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L750)


<a id="method-capi_73221b50acdfd89c"></a>
## `mp_to_signed_bin`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mp_int *` | Параметр исходного C-объявления. |
| `b` | `unsigned char *` | Параметр исходного C-объявления. |

```c
MP_DEPRECATED ( mp_to_sbin ) mp_err mp_to_signed_bin ( const mp_int * a , unsigned char * b ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_to_sbin ) mp_err`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [tommath.h:741](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L741)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_129283116da75af2"></a>
## `mp_to_signed_bin_n`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mp_int *` | Параметр исходного C-объявления. |
| `b` | `unsigned char *` | Параметр исходного C-объявления. |
| `outlen` | `unsigned long *` | Параметр исходного C-объявления. |

```c
MP_DEPRECATED ( mp_to_sbin ) mp_err mp_to_signed_bin_n ( const mp_int * a , unsigned char * b , unsigned long * outlen ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_to_sbin ) mp_err`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [tommath.h:742](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L742)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1bfed8adc91a5f78"></a>
## `mp_to_ubin`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mp_int *` | Параметр исходного C-объявления. |
| `buf` | `unsigned char *` | Параметр исходного C-объявления. |
| `maxlen` | `size_t` | Параметр исходного C-объявления. |
| `written` | `size_t *` | Параметр исходного C-объявления. |

```c
mp_err mp_to_ubin ( const mp_int * a , unsigned char * buf , size_t maxlen , size_t * written ) MP_WUR
```

хранить в unsigned format [с прямым порядком байтов]

**Native result:** `mp_err`.

**Форма вызова:**

```lm2
number\bigint\libtommath\to_ubin(a := input_a; buf := input_buf; maxlen := input_maxlen; written := input_written)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bn_mp_to_ubin.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_to_ubin.c#L6) · [tommath.h:746](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L746)


<a id="method-capi_dadc010eca5339ea"></a>
## `mp_to_unsigned_bin`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mp_int *` | Параметр исходного C-объявления. |
| `b` | `unsigned char *` | Параметр исходного C-объявления. |

```c
MP_DEPRECATED ( mp_to_ubin ) mp_err mp_to_unsigned_bin ( const mp_int * a , unsigned char * b ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_to_ubin ) mp_err`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [tommath.h:736](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L736)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0ffb1d8448bd98fb"></a>
## `mp_to_unsigned_bin_n`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mp_int *` | Параметр исходного C-объявления. |
| `b` | `unsigned char *` | Параметр исходного C-объявления. |
| `outlen` | `unsigned long *` | Параметр исходного C-объявления. |

```c
MP_DEPRECATED ( mp_to_ubin ) mp_err mp_to_unsigned_bin_n ( const mp_int * a , unsigned char * b , unsigned long * outlen ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_to_ubin ) mp_err`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [tommath.h:737](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L737)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c63dea798718a2c4"></a>
## `mp_toradix`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mp_int *` | Параметр исходного C-объявления. |
| `str` | `char *` | Параметр исходного C-объявления. |
| `radix` | `int` | Параметр исходного C-объявления. |

```c
MP_DEPRECATED ( mp_to_radix ) mp_err mp_toradix ( const mp_int * a , char * str , int radix ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_to_radix ) mp_err`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [tommath.h:753](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L753)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cae0ffc1e379c7a2"></a>
## `mp_toradix_n`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mp_int *` | Параметр исходного C-объявления. |
| `str` | `char *` | Параметр исходного C-объявления. |
| `radix` | `int` | Параметр исходного C-объявления. |
| `maxlen` | `int` | Параметр исходного C-объявления. |

```c
MP_DEPRECATED ( mp_to_radix ) mp_err mp_toradix_n ( const mp_int * a , char * str , int radix , int maxlen ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_to_radix ) mp_err`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [tommath.h:754](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L754)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_626bb659695a1e30"></a>
## `mp_ubin_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mp_int *` | Параметр исходного C-объявления. |

```c
size_t mp_ubin_size ( const mp_int * a ) MP_WUR
```

получить размер unsigned эквивалента

**Native result:** `size_t`.

**Форма вызова:**

```lm2
number\bigint\libtommath\ubin_size(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bn_mp_ubin_size.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_ubin_size.c#L6) · [tommath.h:744](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L744)


<a id="method-capi_ea42969b9745009f"></a>
## `mp_unpack`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rop` | `mp_int *` | Параметр исходного C-объявления. |
| `count` | `size_t` | Параметр исходного C-объявления. |
| `order` | `mp_order` | Параметр исходного C-объявления. |
| `size` | `size_t` | Параметр исходного C-объявления. |
| `endian` | `mp_endian` | Параметр исходного C-объявления. |
| `nails` | `size_t` | Параметр исходного C-объявления. |
| `op` | `const void *` | Параметр исходного C-объявления. |

```c
mp_err mp_unpack ( mp_int * rop , size_t count , mp_order order , size_t size , mp_endian endian , size_t nails , const void * op ) MP_WUR
```

распаковать двоичные данные

на основе GMP mpz_import.
см. http://gmplib.org/manual/Integer-Import-and-Export.html

**Native result:** `mp_err`.

**Форма вызова:**

```lm2
number\bigint\libtommath\unpack(rop := input_rop; count := input_count; order := input_order; size := input_size; endian := input_endian; nails := input_nails; op := input_op)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bn_mp_unpack.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_unpack.c#L6) · [tommath.h:382](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L382) · [tommath.h:383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L383)


<a id="method-capi_191d70292c07264e"></a>
## `mp_unsigned_bin_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mp_int *` | Параметр исходного C-объявления. |

```c
MP_DEPRECATED ( mp_ubin_size ) int mp_unsigned_bin_size ( const mp_int * a ) MP_WUR
```

**Native result:** `MP_DEPRECATED ( mp_ubin_size ) int`.

**Форма вызова:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

Источник: [tommath.h:734](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L734)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2a44efa7e77c9700"></a>
## `mp_xor`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const mp_int *` | Параметр исходного C-объявления. |
| `b` | `const mp_int *` | Параметр исходного C-объявления. |
| `c` | `mp_int *` | Параметр исходного C-объявления. |

```c
mp_err mp_xor ( const mp_int * a , const mp_int * b , mp_int * c ) MP_WUR
```

два дополнения XOR

**Native result:** `mp_err`.

**Форма вызова:**

```lm2
number\bigint\libtommath\xor(a := input_a; b := input_b; c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bn_mp_xor.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_xor.c#L6) · [tommath.h:452](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L452)


<a id="method-capi_16fed40bb227fa14"></a>
## `mp_zero`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `mp_int *` | Параметр исходного C-объявления. |

```c
void mp_zero ( mp_int * a )
```

установить на ноль

**Native result:** `void`.

**Форма вызова:**

```lm2
number\bigint\libtommath\zero(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bn_mp_zero.c:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/bn_mp_zero.c#L6) · [tommath.h:297](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L297) · [tommath.h:298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtommath/tommath.h#L298)
