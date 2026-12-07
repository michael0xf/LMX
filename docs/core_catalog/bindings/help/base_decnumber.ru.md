# base:decnumber — справка по методам

Закреплённая версия исходников: `3.68`. Лицензия: Лицензия ICU (ICU 1.8.1 и более поздние версии).

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

<a id="method-capi_e168a2c7676bcdcf"></a>
## `decContextClearStatus`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decContext *` | Параметр исходного C-объявления. |
| `arg2` | `uint32_t` | Параметр исходного C-объявления. |

```c
extern decContext * decContextClearStatus ( decContext * , uint32_t )
```

decContext подпрограммы

**Native result:** `decContext *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decContextClearStatus(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decContext.h:236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.h#L236) · [decContext.h:237](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.h#L237)


<a id="method-capi_b25d302a4f4d2d32"></a>
## `decContextDefault`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decContext *` | Параметр исходного C-объявления. |
| `arg2` | `int32_t` | Параметр исходного C-объявления. |

```c
extern decContext * decContextDefault ( decContext * , int32_t )
```

**Native result:** `decContext *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decContextDefault(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decContext.h:238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.h#L238)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d5e2cb9251bf7022"></a>
## `decContextGetRounding`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decContext *` | Параметр исходного C-объявления. |

```c
extern enum rounding decContextGetRounding ( decContext * )
```

**Native result:** `enum rounding`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decContextGetRounding(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decContext.h:239](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.h#L239)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_674e4e21cf941e37"></a>
## `decContextGetStatus`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decContext *` | Параметр исходного C-объявления. |

```c
extern uint32_t decContextGetStatus ( decContext * )
```

**Native result:** `uint32_t`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decContextGetStatus(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decContext.h:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.h#L240)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_59fc33ed9502cdf6"></a>
## `decContextRestoreStatus`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decContext *` | Параметр исходного C-объявления. |
| `arg2` | `uint32_t` | Параметр исходного C-объявления. |
| `arg3` | `uint32_t` | Параметр исходного C-объявления. |

```c
extern decContext * decContextRestoreStatus ( decContext * , uint32_t , uint32_t )
```

**Native result:** `decContext *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decContextRestoreStatus(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decContext.h:241](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.h#L241)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_064ff5fc33edb5ac"></a>
## `decContextSaveStatus`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decContext *` | Параметр исходного C-объявления. |
| `arg2` | `uint32_t` | Параметр исходного C-объявления. |

```c
extern uint32_t decContextSaveStatus ( decContext * , uint32_t )
```

**Native result:** `uint32_t`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decContextSaveStatus(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decContext.h:242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.h#L242)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6fe45db96b355dd1"></a>
## `decContextSetRounding`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decContext *` | Параметр исходного C-объявления. |
| `arg2` | `enum rounding` | Параметр исходного C-объявления. |

```c
extern decContext * decContextSetRounding ( decContext * , enum rounding )
```

**Native result:** `decContext *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decContextSetRounding(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decContext.h:243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.h#L243)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_91c6a5d7ad010199"></a>
## `decContextSetStatus`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decContext *` | Параметр исходного C-объявления. |
| `arg2` | `uint32_t` | Параметр исходного C-объявления. |

```c
extern decContext * decContextSetStatus ( decContext * , uint32_t )
```

**Native result:** `decContext *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decContextSetStatus(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decContext.h:244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.h#L244)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a5387950c4e0e44a"></a>
## `decContextSetStatusFromString`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decContext *` | Параметр исходного C-объявления. |
| `arg2` | `const char *` | Параметр исходного C-объявления. |

```c
extern decContext * decContextSetStatusFromString ( decContext * , const char * )
```

**Native result:** `decContext *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decContextSetStatusFromString(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decContext.h:245](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.h#L245)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d2bb62770d6c37c6"></a>
## `decContextSetStatusFromStringQuiet`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decContext *` | Параметр исходного C-объявления. |
| `arg2` | `const char *` | Параметр исходного C-объявления. |

```c
extern decContext * decContextSetStatusFromStringQuiet ( decContext * , const char * )
```

**Native result:** `decContext *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decContextSetStatusFromStringQuiet(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decContext.h:246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.h#L246)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1a94f002b7163f6e"></a>
## `decContextSetStatusQuiet`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decContext *` | Параметр исходного C-объявления. |
| `arg2` | `uint32_t` | Параметр исходного C-объявления. |

```c
extern decContext * decContextSetStatusQuiet ( decContext * , uint32_t )
```

**Native result:** `decContext *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decContextSetStatusQuiet(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decContext.h:247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.h#L247)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c71bc50fc8d7dca2"></a>
## `decContextStatusToString`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const decContext *` | Параметр исходного C-объявления. |

```c
extern const char * decContextStatusToString ( const decContext * )
```

**Native result:** `const char *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decContextStatusToString(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decContext.h:248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.h#L248)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ccd6f7c45cce979e"></a>
## `decContextTestEndian`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `uint8_t` | Параметр исходного C-объявления. |

```c
extern int32_t decContextTestEndian ( uint8_t )
```

**Native result:** `int32_t`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decContextTestEndian(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decContext.h:249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.h#L249)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_29b390a260c00729"></a>
## `decContextTestSavedStatus`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `uint32_t` | Параметр исходного C-объявления. |
| `arg2` | `uint32_t` | Параметр исходного C-объявления. |

```c
extern uint32_t decContextTestSavedStatus ( uint32_t , uint32_t )
```

**Native result:** `uint32_t`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decContextTestSavedStatus(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decContext.h:250](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.h#L250)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fe75137035c1e9cb"></a>
## `decContextTestStatus`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decContext *` | Параметр исходного C-объявления. |
| `arg2` | `uint32_t` | Параметр исходного C-объявления. |

```c
extern uint32_t decContextTestStatus ( decContext * , uint32_t )
```

**Native result:** `uint32_t`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decContextTestStatus(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decContext.h:251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.h#L251)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8f521121c6d065f1"></a>
## `decContextZeroStatus`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decContext *` | Параметр исходного C-объявления. |

```c
extern decContext * decContextZeroStatus ( decContext * )
```

**Native result:** `decContext *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decContextZeroStatus(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decContext.h:252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decContext.h#L252)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_884790423f84e797"></a>
## `decDoubleAbs`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decDouble *` | Параметр исходного C-объявления. |
| `arg2` | `const decDouble *` | Параметр исходного C-объявления. |
| `arg3` | `decContext *` | Параметр исходного C-объявления. |

```c
extern decDouble * decDoubleAbs ( decDouble * , const decDouble * , decContext * )
```

Вычислительный (результат — decDouble)

**Native result:** `decDouble *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decDoubleAbs(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decDouble.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L82) · [decDouble.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L83)


<a id="method-capi_36a4f31cea9c97bd"></a>
## `decDoubleAdd`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decDouble *` | Параметр исходного C-объявления. |
| `arg2` | `const decDouble *` | Параметр исходного C-объявления. |
| `arg3` | `const decDouble *` | Параметр исходного C-объявления. |
| `arg4` | `decContext *` | Параметр исходного C-объявления. |

```c
extern decDouble * decDoubleAdd ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decDoubleAdd(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decDouble.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L84)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_357b00c9585bd4e7"></a>
## `decDoubleAnd`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decDouble *` | Параметр исходного C-объявления. |
| `arg2` | `const decDouble *` | Параметр исходного C-объявления. |
| `arg3` | `const decDouble *` | Параметр исходного C-объявления. |
| `arg4` | `decContext *` | Параметр исходного C-объявления. |

```c
extern decDouble * decDoubleAnd ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decDoubleAnd(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decDouble.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L85)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2eca16938b6c5ecc"></a>
## `decDoubleCanonical`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decDouble *` | Параметр исходного C-объявления. |
| `arg2` | `const decDouble *` | Параметр исходного C-объявления. |

```c
extern decDouble * decDoubleCanonical ( decDouble * , const decDouble * )
```

Копии

**Native result:** `decDouble *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decDoubleCanonical(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decDouble.h:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L120) · [decDouble.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L121)


<a id="method-capi_ac31d07fe619328e"></a>
## `decDoubleClass`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const decDouble *` | Параметр исходного C-объявления. |

```c
extern enum decClass decDoubleClass ( const decDouble * )
```

Невычислительный

**Native result:** `enum decClass`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decDoubleClass(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decDouble.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L127) · [decDouble.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L128)


<a id="method-capi_58a8fdece990688d"></a>
## `decDoubleClassString`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const decDouble *` | Параметр исходного C-объявления. |

```c
extern const char * decDoubleClassString ( const decDouble * )
```

**Native result:** `const char *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decDoubleClassString(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decDouble.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L129)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e80856618a2dc53b"></a>
## `decDoubleCompare`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decDouble *` | Параметр исходного C-объявления. |
| `arg2` | `const decDouble *` | Параметр исходного C-объявления. |
| `arg3` | `const decDouble *` | Параметр исходного C-объявления. |
| `arg4` | `decContext *` | Параметр исходного C-объявления. |

```c
extern decDouble * decDoubleCompare ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

Сравнения

**Native result:** `decDouble *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decDoubleCompare(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decDouble.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L114) · [decDouble.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L115)


<a id="method-capi_e4a024fb58323a1a"></a>
## `decDoubleCompareSignal`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decDouble *` | Параметр исходного C-объявления. |
| `arg2` | `const decDouble *` | Параметр исходного C-объявления. |
| `arg3` | `const decDouble *` | Параметр исходного C-объявления. |
| `arg4` | `decContext *` | Параметр исходного C-объявления. |

```c
extern decDouble * decDoubleCompareSignal ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decDoubleCompareSignal(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decDouble.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L116)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_df373fc79bf7b89b"></a>
## `decDoubleCompareTotal`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decDouble *` | Параметр исходного C-объявления. |
| `arg2` | `const decDouble *` | Параметр исходного C-объявления. |
| `arg3` | `const decDouble *` | Параметр исходного C-объявления. |

```c
extern decDouble * decDoubleCompareTotal ( decDouble * , const decDouble * , const decDouble * )
```

**Native result:** `decDouble *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decDoubleCompareTotal(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decDouble.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L117)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_43585de139fb4697"></a>
## `decDoubleCompareTotalMag`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decDouble *` | Параметр исходного C-объявления. |
| `arg2` | `const decDouble *` | Параметр исходного C-объявления. |
| `arg3` | `const decDouble *` | Параметр исходного C-объявления. |

```c
extern decDouble * decDoubleCompareTotalMag ( decDouble * , const decDouble * , const decDouble * )
```

**Native result:** `decDouble *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decDoubleCompareTotalMag(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decDouble.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L118)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_62b186fcc3abcae4"></a>
## `decDoubleCopy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decDouble *` | Параметр исходного C-объявления. |
| `arg2` | `const decDouble *` | Параметр исходного C-объявления. |

```c
extern decDouble * decDoubleCopy ( decDouble * , const decDouble * )
```

**Native result:** `decDouble *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decDoubleCopy(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decDouble.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L122)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_29bc7fb87f8142ad"></a>
## `decDoubleCopyAbs`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decDouble *` | Параметр исходного C-объявления. |
| `arg2` | `const decDouble *` | Параметр исходного C-объявления. |

```c
extern decDouble * decDoubleCopyAbs ( decDouble * , const decDouble * )
```

**Native result:** `decDouble *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decDoubleCopyAbs(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decDouble.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L123)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7bf8ed02a46de527"></a>
## `decDoubleCopyNegate`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decDouble *` | Параметр исходного C-объявления. |
| `arg2` | `const decDouble *` | Параметр исходного C-объявления. |

```c
extern decDouble * decDoubleCopyNegate ( decDouble * , const decDouble * )
```

**Native result:** `decDouble *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decDoubleCopyNegate(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decDouble.h:124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L124)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0506323f97833766"></a>
## `decDoubleCopySign`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decDouble *` | Параметр исходного C-объявления. |
| `arg2` | `const decDouble *` | Параметр исходного C-объявления. |
| `arg3` | `const decDouble *` | Параметр исходного C-объявления. |

```c
extern decDouble * decDoubleCopySign ( decDouble * , const decDouble * , const decDouble * )
```

**Native result:** `decDouble *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decDoubleCopySign(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decDouble.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L125)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7d69e9d849e87b9c"></a>
## `decDoubleDigits`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const decDouble *` | Параметр исходного C-объявления. |

```c
extern uint32_t decDoubleDigits ( const decDouble * )
```

**Native result:** `uint32_t`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decDoubleDigits(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decDouble.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L130)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0f4ddd7d78ce7947"></a>
## `decDoubleDivide`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decDouble *` | Параметр исходного C-объявления. |
| `arg2` | `const decDouble *` | Параметр исходного C-объявления. |
| `arg3` | `const decDouble *` | Параметр исходного C-объявления. |
| `arg4` | `decContext *` | Параметр исходного C-объявления. |

```c
extern decDouble * decDoubleDivide ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decDoubleDivide(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decDouble.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L86)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5db588c0dbc6f3d9"></a>
## `decDoubleDivideInteger`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decDouble *` | Параметр исходного C-объявления. |
| `arg2` | `const decDouble *` | Параметр исходного C-объявления. |
| `arg3` | `const decDouble *` | Параметр исходного C-объявления. |
| `arg4` | `decContext *` | Параметр исходного C-объявления. |

```c
extern decDouble * decDoubleDivideInteger ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decDoubleDivideInteger(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decDouble.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L87)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_12b474623e05e9f9"></a>
## `decDoubleFMA`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decDouble *` | Параметр исходного C-объявления. |
| `arg2` | `const decDouble *` | Параметр исходного C-объявления. |
| `arg3` | `const decDouble *` | Параметр исходного C-объявления. |
| `arg4` | `const decDouble *` | Параметр исходного C-объявления. |
| `arg5` | `decContext *` | Параметр исходного C-объявления. |

```c
extern decDouble * decDoubleFMA ( decDouble * , const decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decDoubleFMA(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4; arg5 := input_arg5)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decDouble.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L88)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_524743201b16b06f"></a>
## `decDoubleFromBCD`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decDouble *` | Параметр исходного C-объявления. |
| `arg2` | `int32_t` | Параметр исходного C-объявления. |
| `arg3` | `const uint8_t *` | Параметр исходного C-объявления. |
| `arg4` | `int32_t` | Параметр исходного C-объявления. |

```c
extern decDouble * decDoubleFromBCD ( decDouble * , int32_t , const uint8_t * , int32_t )
```

Утилиты и конвертации, экстракторы и т.д.)

**Native result:** `decDouble *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decDoubleFromBCD(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decDouble.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L58) · [decDouble.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L59)


<a id="method-capi_36cf41fa25818e0f"></a>
## `decDoubleFromInt32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decDouble *` | Параметр исходного C-объявления. |
| `arg2` | `int32_t` | Параметр исходного C-объявления. |

```c
extern decDouble * decDoubleFromInt32 ( decDouble * , int32_t )
```

**Native result:** `decDouble *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decDoubleFromInt32(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decDouble.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L60)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_af51c4a249ca3684"></a>
## `decDoubleFromPacked`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decDouble *` | Параметр исходного C-объявления. |
| `arg2` | `int32_t` | Параметр исходного C-объявления. |
| `arg3` | `const uint8_t *` | Параметр исходного C-объявления. |

```c
extern decDouble * decDoubleFromPacked ( decDouble * , int32_t , const uint8_t * )
```

**Native result:** `decDouble *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decDoubleFromPacked(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decDouble.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L61)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_26f5079771c4c267"></a>
## `decDoubleFromPackedChecked`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decDouble *` | Параметр исходного C-объявления. |
| `arg2` | `int32_t` | Параметр исходного C-объявления. |
| `arg3` | `const uint8_t *` | Параметр исходного C-объявления. |

```c
extern decDouble * decDoubleFromPackedChecked ( decDouble * , int32_t , const uint8_t * )
```

**Native result:** `decDouble *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decDoubleFromPackedChecked(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decDouble.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L62)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d435912bf867284d"></a>
## `decDoubleFromString`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decDouble *` | Параметр исходного C-объявления. |
| `arg2` | `const char *` | Параметр исходного C-объявления. |
| `arg3` | `decContext *` | Параметр исходного C-объявления. |

```c
extern decDouble * decDoubleFromString ( decDouble * , const char * , decContext * )
```

**Native result:** `decDouble *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decDoubleFromString(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decDouble.h:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L63)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5119b9490698e524"></a>
## `decDoubleFromUInt32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decDouble *` | Параметр исходного C-объявления. |
| `arg2` | `uint32_t` | Параметр исходного C-объявления. |

```c
extern decDouble * decDoubleFromUInt32 ( decDouble * , uint32_t )
```

**Native result:** `decDouble *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decDoubleFromUInt32(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decDouble.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L64)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3616e30f80687432"></a>
## `decDoubleFromWider`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decDouble *` | Параметр исходного C-объявления. |
| `arg2` | `const decQuad *` | Параметр исходного C-объявления. |
| `arg3` | `decContext *` | Параметр исходного C-объявления. |

```c
extern decDouble * decDoubleFromWider ( decDouble * , const decQuad * , decContext * )
```

**Native result:** `decDouble *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decDoubleFromWider(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decDouble.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L65)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8cc4a09f027a89d9"></a>
## `decDoubleGetCoefficient`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const decDouble *` | Параметр исходного C-объявления. |
| `arg2` | `uint8_t *` | Параметр исходного C-объявления. |

```c
extern int32_t decDoubleGetCoefficient ( const decDouble * , uint8_t * )
```

**Native result:** `int32_t`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decDoubleGetCoefficient(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decDouble.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L66)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4e3e66e0357ed90f"></a>
## `decDoubleGetExponent`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const decDouble *` | Параметр исходного C-объявления. |

```c
extern int32_t decDoubleGetExponent ( const decDouble * )
```

**Native result:** `int32_t`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decDoubleGetExponent(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decDouble.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L67)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_89b6ac35ada267f0"></a>
## `decDoubleInvert`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decDouble *` | Параметр исходного C-объявления. |
| `arg2` | `const decDouble *` | Параметр исходного C-объявления. |
| `arg3` | `decContext *` | Параметр исходного C-объявления. |

```c
extern decDouble * decDoubleInvert ( decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decDoubleInvert(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decDouble.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L89)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4a7f56397e24ee6d"></a>
## `decDoubleIsCanonical`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const decDouble *` | Параметр исходного C-объявления. |

```c
extern uint32_t decDoubleIsCanonical ( const decDouble * )
```

**Native result:** `uint32_t`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decDoubleIsCanonical(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decDouble.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L131)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_398a2b6688534158"></a>
## `decDoubleIsFinite`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const decDouble *` | Параметр исходного C-объявления. |

```c
extern uint32_t decDoubleIsFinite ( const decDouble * )
```

**Native result:** `uint32_t`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decDoubleIsFinite(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decDouble.h:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L132)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1ca5b3ed73203a21"></a>
## `decDoubleIsInfinite`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const decDouble *` | Параметр исходного C-объявления. |

```c
extern uint32_t decDoubleIsInfinite ( const decDouble * )
```

**Native result:** `uint32_t`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decDoubleIsInfinite(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decDouble.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L133)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5cc161ad10837f8b"></a>
## `decDoubleIsInteger`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const decDouble *` | Параметр исходного C-объявления. |

```c
extern uint32_t decDoubleIsInteger ( const decDouble * )
```

**Native result:** `uint32_t`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decDoubleIsInteger(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decDouble.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L134)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_12a28dbd936a32bc"></a>
## `decDoubleIsLogical`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const decDouble *` | Параметр исходного C-объявления. |

```c
extern uint32_t decDoubleIsLogical ( const decDouble * )
```

**Native result:** `uint32_t`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decDoubleIsLogical(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decDouble.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L135)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_44a72f80968ce10c"></a>
## `decDoubleIsNaN`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const decDouble *` | Параметр исходного C-объявления. |

```c
extern uint32_t decDoubleIsNaN ( const decDouble * )
```

**Native result:** `uint32_t`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decDoubleIsNaN(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decDouble.h:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L136)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_daa6dc5e7999144d"></a>
## `decDoubleIsNegative`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const decDouble *` | Параметр исходного C-объявления. |

```c
extern uint32_t decDoubleIsNegative ( const decDouble * )
```

**Native result:** `uint32_t`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decDoubleIsNegative(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decDouble.h:137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L137)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cc33c931d917a987"></a>
## `decDoubleIsNormal`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const decDouble *` | Параметр исходного C-объявления. |

```c
extern uint32_t decDoubleIsNormal ( const decDouble * )
```

**Native result:** `uint32_t`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decDoubleIsNormal(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decDouble.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L138)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5a56cc3076209d46"></a>
## `decDoubleIsPositive`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const decDouble *` | Параметр исходного C-объявления. |

```c
extern uint32_t decDoubleIsPositive ( const decDouble * )
```

**Native result:** `uint32_t`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decDoubleIsPositive(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decDouble.h:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L139)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8eaa789ff815b49e"></a>
## `decDoubleIsSignaling`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const decDouble *` | Параметр исходного C-объявления. |

```c
extern uint32_t decDoubleIsSignaling ( const decDouble * )
```

**Native result:** `uint32_t`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decDoubleIsSignaling(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decDouble.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L140)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bc4730646dcaa3da"></a>
## `decDoubleIsSignalling`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const decDouble *` | Параметр исходного C-объявления. |

```c
extern uint32_t decDoubleIsSignalling ( const decDouble * )
```

**Native result:** `uint32_t`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decDoubleIsSignalling(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decDouble.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L141)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_df97131449046316"></a>
## `decDoubleIsSigned`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const decDouble *` | Параметр исходного C-объявления. |

```c
extern uint32_t decDoubleIsSigned ( const decDouble * )
```

**Native result:** `uint32_t`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decDoubleIsSigned(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decDouble.h:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L142)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7d1b531edc0266d5"></a>
## `decDoubleIsSubnormal`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const decDouble *` | Параметр исходного C-объявления. |

```c
extern uint32_t decDoubleIsSubnormal ( const decDouble * )
```

**Native result:** `uint32_t`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decDoubleIsSubnormal(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decDouble.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L143)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7546796e9f90586a"></a>
## `decDoubleIsZero`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const decDouble *` | Параметр исходного C-объявления. |

```c
extern uint32_t decDoubleIsZero ( const decDouble * )
```

**Native result:** `uint32_t`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decDoubleIsZero(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decDouble.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L144)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_73e65a55969413d8"></a>
## `decDoubleLogB`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decDouble *` | Параметр исходного C-объявления. |
| `arg2` | `const decDouble *` | Параметр исходного C-объявления. |
| `arg3` | `decContext *` | Параметр исходного C-объявления. |

```c
extern decDouble * decDoubleLogB ( decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decDoubleLogB(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decDouble.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L90)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2ce065a21db61d3a"></a>
## `decDoubleMax`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decDouble *` | Параметр исходного C-объявления. |
| `arg2` | `const decDouble *` | Параметр исходного C-объявления. |
| `arg3` | `const decDouble *` | Параметр исходного C-объявления. |
| `arg4` | `decContext *` | Параметр исходного C-объявления. |

```c
extern decDouble * decDoubleMax ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decDoubleMax(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decDouble.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L91)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fa1213c6f40e529e"></a>
## `decDoubleMaxMag`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decDouble *` | Параметр исходного C-объявления. |
| `arg2` | `const decDouble *` | Параметр исходного C-объявления. |
| `arg3` | `const decDouble *` | Параметр исходного C-объявления. |
| `arg4` | `decContext *` | Параметр исходного C-объявления. |

```c
extern decDouble * decDoubleMaxMag ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decDoubleMaxMag(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decDouble.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L92)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_10439ad64401696e"></a>
## `decDoubleMin`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decDouble *` | Параметр исходного C-объявления. |
| `arg2` | `const decDouble *` | Параметр исходного C-объявления. |
| `arg3` | `const decDouble *` | Параметр исходного C-объявления. |
| `arg4` | `decContext *` | Параметр исходного C-объявления. |

```c
extern decDouble * decDoubleMin ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decDoubleMin(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decDouble.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L93)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6b6bfe87e5664498"></a>
## `decDoubleMinMag`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decDouble *` | Параметр исходного C-объявления. |
| `arg2` | `const decDouble *` | Параметр исходного C-объявления. |
| `arg3` | `const decDouble *` | Параметр исходного C-объявления. |
| `arg4` | `decContext *` | Параметр исходного C-объявления. |

```c
extern decDouble * decDoubleMinMag ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decDoubleMinMag(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decDouble.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L94)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b6b96432816e3d0a"></a>
## `decDoubleMinus`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decDouble *` | Параметр исходного C-объявления. |
| `arg2` | `const decDouble *` | Параметр исходного C-объявления. |
| `arg3` | `decContext *` | Параметр исходного C-объявления. |

```c
extern decDouble * decDoubleMinus ( decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decDoubleMinus(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decDouble.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L95)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6a4ee95e031186d8"></a>
## `decDoubleMultiply`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decDouble *` | Параметр исходного C-объявления. |
| `arg2` | `const decDouble *` | Параметр исходного C-объявления. |
| `arg3` | `const decDouble *` | Параметр исходного C-объявления. |
| `arg4` | `decContext *` | Параметр исходного C-объявления. |

```c
extern decDouble * decDoubleMultiply ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decDoubleMultiply(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decDouble.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L96)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6824f6a902c4f1c3"></a>
## `decDoubleNextMinus`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decDouble *` | Параметр исходного C-объявления. |
| `arg2` | `const decDouble *` | Параметр исходного C-объявления. |
| `arg3` | `decContext *` | Параметр исходного C-объявления. |

```c
extern decDouble * decDoubleNextMinus ( decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decDoubleNextMinus(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decDouble.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L97)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1e0dd0d195ca26cc"></a>
## `decDoubleNextPlus`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decDouble *` | Параметр исходного C-объявления. |
| `arg2` | `const decDouble *` | Параметр исходного C-объявления. |
| `arg3` | `decContext *` | Параметр исходного C-объявления. |

```c
extern decDouble * decDoubleNextPlus ( decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decDoubleNextPlus(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decDouble.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L98)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d9fbfde0fb537516"></a>
## `decDoubleNextToward`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decDouble *` | Параметр исходного C-объявления. |
| `arg2` | `const decDouble *` | Параметр исходного C-объявления. |
| `arg3` | `const decDouble *` | Параметр исходного C-объявления. |
| `arg4` | `decContext *` | Параметр исходного C-объявления. |

```c
extern decDouble * decDoubleNextToward ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decDoubleNextToward(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decDouble.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L99)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_be3fc3537f6277f1"></a>
## `decDoubleOr`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decDouble *` | Параметр исходного C-объявления. |
| `arg2` | `const decDouble *` | Параметр исходного C-объявления. |
| `arg3` | `const decDouble *` | Параметр исходного C-объявления. |
| `arg4` | `decContext *` | Параметр исходного C-объявления. |

```c
extern decDouble * decDoubleOr ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decDoubleOr(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decDouble.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L100)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_738b98cc0c1c4be7"></a>
## `decDoublePlus`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decDouble *` | Параметр исходного C-объявления. |
| `arg2` | `const decDouble *` | Параметр исходного C-объявления. |
| `arg3` | `decContext *` | Параметр исходного C-объявления. |

```c
extern decDouble * decDoublePlus ( decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decDoublePlus(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decDouble.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L101)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_22f2977754e1214a"></a>
## `decDoubleQuantize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decDouble *` | Параметр исходного C-объявления. |
| `arg2` | `const decDouble *` | Параметр исходного C-объявления. |
| `arg3` | `const decDouble *` | Параметр исходного C-объявления. |
| `arg4` | `decContext *` | Параметр исходного C-объявления. |

```c
extern decDouble * decDoubleQuantize ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decDoubleQuantize(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decDouble.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L102)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_20fbfc867f74baea"></a>
## `decDoubleRadix`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const decDouble *` | Параметр исходного C-объявления. |

```c
extern uint32_t decDoubleRadix ( const decDouble * )
```

**Native result:** `uint32_t`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decDoubleRadix(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decDouble.h:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L145)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5a934efc247633d3"></a>
## `decDoubleReduce`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decDouble *` | Параметр исходного C-объявления. |
| `arg2` | `const decDouble *` | Параметр исходного C-объявления. |
| `arg3` | `decContext *` | Параметр исходного C-объявления. |

```c
extern decDouble * decDoubleReduce ( decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decDoubleReduce(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decDouble.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L103)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_378253727df59869"></a>
## `decDoubleRemainder`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decDouble *` | Параметр исходного C-объявления. |
| `arg2` | `const decDouble *` | Параметр исходного C-объявления. |
| `arg3` | `const decDouble *` | Параметр исходного C-объявления. |
| `arg4` | `decContext *` | Параметр исходного C-объявления. |

```c
extern decDouble * decDoubleRemainder ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decDoubleRemainder(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decDouble.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L104)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e086ad74fbd2ba29"></a>
## `decDoubleRemainderNear`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decDouble *` | Параметр исходного C-объявления. |
| `arg2` | `const decDouble *` | Параметр исходного C-объявления. |
| `arg3` | `const decDouble *` | Параметр исходного C-объявления. |
| `arg4` | `decContext *` | Параметр исходного C-объявления. |

```c
extern decDouble * decDoubleRemainderNear ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decDoubleRemainderNear(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decDouble.h:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L105)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_09d907b2cee53d4b"></a>
## `decDoubleRotate`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decDouble *` | Параметр исходного C-объявления. |
| `arg2` | `const decDouble *` | Параметр исходного C-объявления. |
| `arg3` | `const decDouble *` | Параметр исходного C-объявления. |
| `arg4` | `decContext *` | Параметр исходного C-объявления. |

```c
extern decDouble * decDoubleRotate ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decDoubleRotate(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decDouble.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L106)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_de9c8b8a5f57a236"></a>
## `decDoubleSameQuantum`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const decDouble *` | Параметр исходного C-объявления. |
| `arg2` | `const decDouble *` | Параметр исходного C-объявления. |

```c
extern uint32_t decDoubleSameQuantum ( const decDouble * , const decDouble * )
```

**Native result:** `uint32_t`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decDoubleSameQuantum(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decDouble.h:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L146)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_df6405f224787ee0"></a>
## `decDoubleScaleB`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decDouble *` | Параметр исходного C-объявления. |
| `arg2` | `const decDouble *` | Параметр исходного C-объявления. |
| `arg3` | `const decDouble *` | Параметр исходного C-объявления. |
| `arg4` | `decContext *` | Параметр исходного C-объявления. |

```c
extern decDouble * decDoubleScaleB ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decDoubleScaleB(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decDouble.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L107)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_021b94c1761dfde4"></a>
## `decDoubleSetCoefficient`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decDouble *` | Параметр исходного C-объявления. |
| `arg2` | `const uint8_t *` | Параметр исходного C-объявления. |
| `arg3` | `int32_t` | Параметр исходного C-объявления. |

```c
extern decDouble * decDoubleSetCoefficient ( decDouble * , const uint8_t * , int32_t )
```

**Native result:** `decDouble *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decDoubleSetCoefficient(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decDouble.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L68)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e40b02f1737c3cf6"></a>
## `decDoubleSetExponent`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decDouble *` | Параметр исходного C-объявления. |
| `arg2` | `decContext *` | Параметр исходного C-объявления. |
| `arg3` | `int32_t` | Параметр исходного C-объявления. |

```c
extern decDouble * decDoubleSetExponent ( decDouble * , decContext * , int32_t )
```

**Native result:** `decDouble *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decDoubleSetExponent(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decDouble.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L69)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cf71b2fc203e3324"></a>
## `decDoubleShift`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decDouble *` | Параметр исходного C-объявления. |
| `arg2` | `const decDouble *` | Параметр исходного C-объявления. |
| `arg3` | `const decDouble *` | Параметр исходного C-объявления. |
| `arg4` | `decContext *` | Параметр исходного C-объявления. |

```c
extern decDouble * decDoubleShift ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decDoubleShift(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decDouble.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L108)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_109c66eb999af4c4"></a>
## `decDoubleShow`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const decDouble *` | Параметр исходного C-объявления. |
| `arg2` | `const char *` | Параметр исходного C-объявления. |

```c
extern void decDoubleShow ( const decDouble * , const char * )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decDoubleShow(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decDouble.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L70)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f2a555bf957fcad1"></a>
## `decDoubleSubtract`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decDouble *` | Параметр исходного C-объявления. |
| `arg2` | `const decDouble *` | Параметр исходного C-объявления. |
| `arg3` | `const decDouble *` | Параметр исходного C-объявления. |
| `arg4` | `decContext *` | Параметр исходного C-объявления. |

```c
extern decDouble * decDoubleSubtract ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decDoubleSubtract(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decDouble.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L109)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_290e0a6c1e585755"></a>
## `decDoubleToBCD`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const decDouble *` | Параметр исходного C-объявления. |
| `arg2` | `int32_t *` | Параметр исходного C-объявления. |
| `arg3` | `uint8_t *` | Параметр исходного C-объявления. |

```c
extern int32_t decDoubleToBCD ( const decDouble * , int32_t * , uint8_t * )
```

**Native result:** `int32_t`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decDoubleToBCD(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decDouble.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L71)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6a82adc9ec62aa01"></a>
## `decDoubleToEngString`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const decDouble *` | Параметр исходного C-объявления. |
| `arg2` | `char *` | Параметр исходного C-объявления. |

```c
extern char * decDoubleToEngString ( const decDouble * , char * )
```

**Native result:** `char *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decDoubleToEngString(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decDouble.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L72)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2fb30dd9fa691868"></a>
## `decDoubleToInt32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const decDouble *` | Параметр исходного C-объявления. |
| `arg2` | `decContext *` | Параметр исходного C-объявления. |
| `arg3` | `enum rounding` | Параметр исходного C-объявления. |

```c
extern int32_t decDoubleToInt32 ( const decDouble * , decContext * , enum rounding )
```

**Native result:** `int32_t`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decDoubleToInt32(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decDouble.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L73)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cde5c427736c1c1b"></a>
## `decDoubleToInt32Exact`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const decDouble *` | Параметр исходного C-объявления. |
| `arg2` | `decContext *` | Параметр исходного C-объявления. |
| `arg3` | `enum rounding` | Параметр исходного C-объявления. |

```c
extern int32_t decDoubleToInt32Exact ( const decDouble * , decContext * , enum rounding )
```

**Native result:** `int32_t`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decDoubleToInt32Exact(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decDouble.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L74)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cfc16077f99843a7"></a>
## `decDoubleToIntegralExact`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decDouble *` | Параметр исходного C-объявления. |
| `arg2` | `const decDouble *` | Параметр исходного C-объявления. |
| `arg3` | `decContext *` | Параметр исходного C-объявления. |

```c
extern decDouble * decDoubleToIntegralExact ( decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decDoubleToIntegralExact(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decDouble.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L111)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_233eabadce4a6f8e"></a>
## `decDoubleToIntegralValue`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decDouble *` | Параметр исходного C-объявления. |
| `arg2` | `const decDouble *` | Параметр исходного C-объявления. |
| `arg3` | `decContext *` | Параметр исходного C-объявления. |
| `arg4` | `enum rounding` | Параметр исходного C-объявления. |

```c
extern decDouble * decDoubleToIntegralValue ( decDouble * , const decDouble * , decContext * , enum rounding )
```

**Native result:** `decDouble *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decDoubleToIntegralValue(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decDouble.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L110)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_61af29be22baee9a"></a>
## `decDoubleToPacked`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const decDouble *` | Параметр исходного C-объявления. |
| `arg2` | `int32_t *` | Параметр исходного C-объявления. |
| `arg3` | `uint8_t *` | Параметр исходного C-объявления. |

```c
extern int32_t decDoubleToPacked ( const decDouble * , int32_t * , uint8_t * )
```

**Native result:** `int32_t`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decDoubleToPacked(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decDouble.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L75)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4e935c1108fb259f"></a>
## `decDoubleToString`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const decDouble *` | Параметр исходного C-объявления. |
| `arg2` | `char *` | Параметр исходного C-объявления. |

```c
extern char * decDoubleToString ( const decDouble * , char * )
```

**Native result:** `char *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decDoubleToString(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decDouble.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L76)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b4240de2602d6544"></a>
## `decDoubleToUInt32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const decDouble *` | Параметр исходного C-объявления. |
| `arg2` | `decContext *` | Параметр исходного C-объявления. |
| `arg3` | `enum rounding` | Параметр исходного C-объявления. |

```c
extern uint32_t decDoubleToUInt32 ( const decDouble * , decContext * , enum rounding )
```

**Native result:** `uint32_t`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decDoubleToUInt32(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decDouble.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L77)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c92702c116dc820c"></a>
## `decDoubleToUInt32Exact`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const decDouble *` | Параметр исходного C-объявления. |
| `arg2` | `decContext *` | Параметр исходного C-объявления. |
| `arg3` | `enum rounding` | Параметр исходного C-объявления. |

```c
extern uint32_t decDoubleToUInt32Exact ( const decDouble * , decContext * , enum rounding )
```

**Native result:** `uint32_t`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decDoubleToUInt32Exact(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decDouble.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L78)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_91b2d0614845c9f9"></a>
## `decDoubleToWider`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const decDouble *` | Параметр исходного C-объявления. |
| `arg2` | `decQuad *` | Параметр исходного C-объявления. |

```c
extern decQuad * decDoubleToWider ( const decDouble * , decQuad * )
```

**Native result:** `decQuad *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decDoubleToWider(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decDouble.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L79)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4f60a11ef1901a7d"></a>
## `decDoubleVersion`

### Аргументы

Без аргументов.

```c
extern const char * decDoubleVersion ( void )
```

**Native result:** `const char *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decDoubleVersion()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [decDouble.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L147)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_999abc65b468d894"></a>
## `decDoubleXor`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decDouble *` | Параметр исходного C-объявления. |
| `arg2` | `const decDouble *` | Параметр исходного C-объявления. |
| `arg3` | `const decDouble *` | Параметр исходного C-объявления. |
| `arg4` | `decContext *` | Параметр исходного C-объявления. |

```c
extern decDouble * decDoubleXor ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decDoubleXor(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decDouble.h:112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L112)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c75196c69b78055a"></a>
## `decDoubleZero`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decDouble *` | Параметр исходного C-объявления. |

```c
extern decDouble * decDoubleZero ( decDouble * )
```

**Native result:** `decDouble *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decDoubleZero(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decDouble.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decDouble.h#L80)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e79e3cdf0f5aa609"></a>
## `decNumberAbs`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decNumber *` | Параметр исходного C-объявления. |
| `arg2` | `const decNumber *` | Параметр исходного C-объявления. |
| `arg3` | `decContext *` | Параметр исходного C-объявления. |

```c
decNumber * decNumberAbs ( decNumber * , const decNumber * , decContext * )
```

operator и элементарные function

**Native result:** `decNumber *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decNumberAbs(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decNumber.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L109) · [decNumber.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L110)


<a id="method-capi_2e1fc3233e6498ba"></a>
## `decNumberAdd`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decNumber *` | Параметр исходного C-объявления. |
| `arg2` | `const decNumber *` | Параметр исходного C-объявления. |
| `arg3` | `const decNumber *` | Параметр исходного C-объявления. |
| `arg4` | `decContext *` | Параметр исходного C-объявления. |

```c
decNumber * decNumberAdd ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

Это просто вызывает процедуру, общую с Subtract.

**Native result:** `decNumber *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decNumberAdd(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decNumber.c:758](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L758) · [decNumber.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L111)


<a id="method-capi_2e6cb7f0575570e1"></a>
## `decNumberAnd`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decNumber *` | Параметр исходного C-объявления. |
| `arg2` | `const decNumber *` | Параметр исходного C-объявления. |
| `arg3` | `const decNumber *` | Параметр исходного C-объявления. |
| `arg4` | `decContext *` | Параметр исходного C-объявления. |

```c
decNumber * decNumberAnd ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decNumberAnd(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decNumber.h:112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L112)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_975d5892d3a7c2ba"></a>
## `decNumberClass`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const decNumber *` | Параметр исходного C-объявления. |
| `arg2` | `decContext *` | Параметр исходного C-объявления. |

```c
enum decClass decNumberClass ( const decNumber * , decContext * )
```

Утилиты

**Native result:** `enum decClass`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decNumberClass(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decNumber.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L150) · [decNumber.h:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L151)


<a id="method-capi_2bd038f274daf88e"></a>
## `decNumberClassToString`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `enum decClass` | Параметр исходного C-объявления. |

```c
const char * decNumberClassToString ( enum decClass )
```

**Native result:** `const char *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decNumberClassToString(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decNumber.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L152)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_48a8fb30259da612"></a>
## `decNumberCompare`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decNumber *` | Параметр исходного C-объявления. |
| `arg2` | `const decNumber *` | Параметр исходного C-объявления. |
| `arg3` | `const decNumber *` | Параметр исходного C-объявления. |
| `arg4` | `decContext *` | Параметр исходного C-объявления. |

```c
decNumber * decNumberCompare ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decNumberCompare(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decNumber.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L113)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_dcc5568685397e91"></a>
## `decNumberCompareSignal`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decNumber *` | Параметр исходного C-объявления. |
| `arg2` | `const decNumber *` | Параметр исходного C-объявления. |
| `arg3` | `const decNumber *` | Параметр исходного C-объявления. |
| `arg4` | `decContext *` | Параметр исходного C-объявления. |

```c
decNumber * decNumberCompareSignal ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decNumberCompareSignal(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decNumber.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L114)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9d9d1561aa80c83d"></a>
## `decNumberCompareTotal`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decNumber *` | Параметр исходного C-объявления. |
| `arg2` | `const decNumber *` | Параметр исходного C-объявления. |
| `arg3` | `const decNumber *` | Параметр исходного C-объявления. |
| `arg4` | `decContext *` | Параметр исходного C-объявления. |

```c
decNumber * decNumberCompareTotal ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decNumberCompareTotal(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decNumber.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L115)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_295b071c8af3b68f"></a>
## `decNumberCompareTotalMag`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decNumber *` | Параметр исходного C-объявления. |
| `arg2` | `const decNumber *` | Параметр исходного C-объявления. |
| `arg3` | `const decNumber *` | Параметр исходного C-объявления. |
| `arg4` | `decContext *` | Параметр исходного C-объявления. |

```c
decNumber * decNumberCompareTotalMag ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decNumberCompareTotalMag(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decNumber.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L116)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_567ad1de010d57de"></a>
## `decNumberCopy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decNumber *` | Параметр исходного C-объявления. |
| `arg2` | `const decNumber *` | Параметр исходного C-объявления. |

```c
decNumber * decNumberCopy ( decNumber * , const decNumber * )
```

**Native result:** `decNumber *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decNumberCopy(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decNumber.h:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L153)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5a86896751c0e88c"></a>
## `decNumberCopyAbs`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decNumber *` | Параметр исходного C-объявления. |
| `arg2` | `const decNumber *` | Параметр исходного C-объявления. |

```c
decNumber * decNumberCopyAbs ( decNumber * , const decNumber * )
```

**Native result:** `decNumber *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decNumberCopyAbs(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decNumber.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L154)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3b45f7cde7459643"></a>
## `decNumberCopyNegate`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decNumber *` | Параметр исходного C-объявления. |
| `arg2` | `const decNumber *` | Параметр исходного C-объявления. |

```c
decNumber * decNumberCopyNegate ( decNumber * , const decNumber * )
```

**Native result:** `decNumber *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decNumberCopyNegate(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decNumber.h:155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L155)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_240244022eaff9d4"></a>
## `decNumberCopySign`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decNumber *` | Параметр исходного C-объявления. |
| `arg2` | `const decNumber *` | Параметр исходного C-объявления. |
| `arg3` | `const decNumber *` | Параметр исходного C-объявления. |

```c
decNumber * decNumberCopySign ( decNumber * , const decNumber * , const decNumber * )
```

**Native result:** `decNumber *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decNumberCopySign(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decNumber.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L156)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0f48797d23663d75"></a>
## `decNumberDivide`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decNumber *` | Параметр исходного C-объявления. |
| `arg2` | `const decNumber *` | Параметр исходного C-объявления. |
| `arg3` | `const decNumber *` | Параметр исходного C-объявления. |
| `arg4` | `decContext *` | Параметр исходного C-объявления. |

```c
decNumber * decNumberDivide ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decNumberDivide(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decNumber.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L117)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_52429a8c0d43bf1f"></a>
## `decNumberDivideInteger`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decNumber *` | Параметр исходного C-объявления. |
| `arg2` | `const decNumber *` | Параметр исходного C-объявления. |
| `arg3` | `const decNumber *` | Параметр исходного C-объявления. |
| `arg4` | `decContext *` | Параметр исходного C-объявления. |

```c
decNumber * decNumberDivideInteger ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decNumberDivideInteger(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decNumber.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L118)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_05d2a931888bce6a"></a>
## `decNumberExp`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decNumber *` | Параметр исходного C-объявления. |
| `arg2` | `const decNumber *` | Параметр исходного C-объявления. |
| `arg3` | `decContext *` | Параметр исходного C-объявления. |

```c
decNumber * decNumberExp ( decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decNumberExp(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decNumber.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L119)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a640bd3db377046c"></a>
## `decNumberFMA`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decNumber *` | Параметр исходного C-объявления. |
| `arg2` | `const decNumber *` | Параметр исходного C-объявления. |
| `arg3` | `const decNumber *` | Параметр исходного C-объявления. |
| `arg4` | `const decNumber *` | Параметр исходного C-объявления. |
| `arg5` | `decContext *` | Параметр исходного C-объявления. |

```c
decNumber * decNumberFMA ( decNumber * , const decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decNumberFMA(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4; arg5 := input_arg5)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decNumber.h:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L120)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a11de71ff6110661"></a>
## `decNumberFromInt32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decNumber *` | Параметр исходного C-объявления. |
| `arg2` | `int32_t` | Параметр исходного C-объявления. |

```c
decNumber * decNumberFromInt32 ( decNumber * , int32_t )
```

Конверсии

**Native result:** `decNumber *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decNumberFromInt32(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decNumber.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L98) · [decNumber.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L99)


<a id="method-capi_cd925b4b9fb536c1"></a>
## `decNumberFromString`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decNumber *` | Параметр исходного C-объявления. |
| `arg2` | `const char *` | Параметр исходного C-объявления. |
| `arg3` | `decContext *` | Параметр исходного C-объявления. |

```c
decNumber * decNumberFromString ( decNumber * , const char * , decContext * )
```

**Native result:** `decNumber *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decNumberFromString(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decNumber.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L101)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_085f6cd256db992e"></a>
## `decNumberFromUInt32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decNumber *` | Параметр исходного C-объявления. |
| `arg2` | `uint32_t` | Параметр исходного C-объявления. |

```c
decNumber * decNumberFromUInt32 ( decNumber * , uint32_t )
```

**Native result:** `decNumber *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decNumberFromUInt32(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decNumber.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L100)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_59ebd4d203e4d590"></a>
## `decNumberGetBCD`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const decNumber *` | Параметр исходного C-объявления. |
| `arg2` | `uint8_t *` | Параметр исходного C-объявления. |

```c
uint8_t * decNumberGetBCD ( const decNumber * , uint8_t * )
```

**Native result:** `uint8_t *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decNumberGetBCD(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decNumber.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L106)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6326a713faa602d5"></a>
## `decNumberInvert`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decNumber *` | Параметр исходного C-объявления. |
| `arg2` | `const decNumber *` | Параметр исходного C-объявления. |
| `arg3` | `decContext *` | Параметр исходного C-объявления. |

```c
decNumber * decNumberInvert ( decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decNumberInvert(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decNumber.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L121)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_406b3dd40005bc77"></a>
## `decNumberIsNormal`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const decNumber *` | Параметр исходного C-объявления. |
| `arg2` | `decContext *` | Параметр исходного C-объявления. |

```c
int32_t decNumberIsNormal ( const decNumber * , decContext * )
```

function для тестирования decNumbers (нормальность зависит от context)

**Native result:** `int32_t`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decNumberIsNormal(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decNumber.h:164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L164) · [decNumber.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L165)


<a id="method-capi_64b5c74b6749fbcd"></a>
## `decNumberIsSubnormal`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const decNumber *` | Параметр исходного C-объявления. |
| `arg2` | `decContext *` | Параметр исходного C-объявления. |

```c
int32_t decNumberIsSubnormal ( const decNumber * , decContext * )
```

**Native result:** `int32_t`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decNumberIsSubnormal(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decNumber.h:166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L166)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_60bfa78e4ccbcbfe"></a>
## `decNumberLn`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decNumber *` | Параметр исходного C-объявления. |
| `arg2` | `const decNumber *` | Параметр исходного C-объявления. |
| `arg3` | `decContext *` | Параметр исходного C-объявления. |

```c
decNumber * decNumberLn ( decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decNumberLn(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decNumber.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L122)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_97204599a58ce902"></a>
## `decNumberLog10`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decNumber *` | Параметр исходного C-объявления. |
| `arg2` | `const decNumber *` | Параметр исходного C-объявления. |
| `arg3` | `decContext *` | Параметр исходного C-объявления. |

```c
decNumber * decNumberLog10 ( decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decNumberLog10(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decNumber.h:124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L124)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_35f30280f8353aee"></a>
## `decNumberLogB`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decNumber *` | Параметр исходного C-объявления. |
| `arg2` | `const decNumber *` | Параметр исходного C-объявления. |
| `arg3` | `decContext *` | Параметр исходного C-объявления. |

```c
decNumber * decNumberLogB ( decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decNumberLogB(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decNumber.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L123)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_99f1effb978a4964"></a>
## `decNumberMax`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decNumber *` | Параметр исходного C-объявления. |
| `arg2` | `const decNumber *` | Параметр исходного C-объявления. |
| `arg3` | `const decNumber *` | Параметр исходного C-объявления. |
| `arg4` | `decContext *` | Параметр исходного C-объявления. |

```c
decNumber * decNumberMax ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decNumberMax(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decNumber.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L125)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f3d8c1a3fb1c5518"></a>
## `decNumberMaxMag`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decNumber *` | Параметр исходного C-объявления. |
| `arg2` | `const decNumber *` | Параметр исходного C-объявления. |
| `arg3` | `const decNumber *` | Параметр исходного C-объявления. |
| `arg4` | `decContext *` | Параметр исходного C-объявления. |

```c
decNumber * decNumberMaxMag ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decNumberMaxMag(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decNumber.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L126)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_064f0f7cdf65754d"></a>
## `decNumberMin`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decNumber *` | Параметр исходного C-объявления. |
| `arg2` | `const decNumber *` | Параметр исходного C-объявления. |
| `arg3` | `const decNumber *` | Параметр исходного C-объявления. |
| `arg4` | `decContext *` | Параметр исходного C-объявления. |

```c
decNumber * decNumberMin ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decNumberMin(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decNumber.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L127)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6b36e0c0f89b2ffe"></a>
## `decNumberMinMag`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decNumber *` | Параметр исходного C-объявления. |
| `arg2` | `const decNumber *` | Параметр исходного C-объявления. |
| `arg3` | `const decNumber *` | Параметр исходного C-объявления. |
| `arg4` | `decContext *` | Параметр исходного C-объявления. |

```c
decNumber * decNumberMinMag ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decNumberMinMag(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decNumber.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L128)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e1df28337a7e007f"></a>
## `decNumberMinus`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decNumber *` | Параметр исходного C-объявления. |
| `arg2` | `const decNumber *` | Параметр исходного C-объявления. |
| `arg3` | `decContext *` | Параметр исходного C-объявления. |

```c
decNumber * decNumberMinus ( decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decNumberMinus(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decNumber.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L129)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3a8588dcde5585a0"></a>
## `decNumberMultiply`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decNumber *` | Параметр исходного C-объявления. |
| `arg2` | `const decNumber *` | Параметр исходного C-объявления. |
| `arg3` | `const decNumber *` | Параметр исходного C-объявления. |
| `arg4` | `decContext *` | Параметр исходного C-объявления. |

```c
decNumber * decNumberMultiply ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decNumberMultiply(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decNumber.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L130)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_082948a9eee0edb2"></a>
## `decNumberNextMinus`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decNumber *` | Параметр исходного C-объявления. |
| `arg2` | `const decNumber *` | Параметр исходного C-объявления. |
| `arg3` | `decContext *` | Параметр исходного C-объявления. |

```c
decNumber * decNumberNextMinus ( decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decNumberNextMinus(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decNumber.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L157)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c1ee9b1ddce4b60e"></a>
## `decNumberNextPlus`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decNumber *` | Параметр исходного C-объявления. |
| `arg2` | `const decNumber *` | Параметр исходного C-объявления. |
| `arg3` | `decContext *` | Параметр исходного C-объявления. |

```c
decNumber * decNumberNextPlus ( decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decNumberNextPlus(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decNumber.h:158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L158)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1ba5712361e6082b"></a>
## `decNumberNextToward`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decNumber *` | Параметр исходного C-объявления. |
| `arg2` | `const decNumber *` | Параметр исходного C-объявления. |
| `arg3` | `const decNumber *` | Параметр исходного C-объявления. |
| `arg4` | `decContext *` | Параметр исходного C-объявления. |

```c
decNumber * decNumberNextToward ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decNumberNextToward(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decNumber.h:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L159)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_54acd2e1c82beea8"></a>
## `decNumberNormalize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decNumber *` | Параметр исходного C-объявления. |
| `arg2` | `const decNumber *` | Параметр исходного C-объявления. |
| `arg3` | `decContext *` | Параметр исходного C-объявления. |

```c
decNumber * decNumberNormalize ( decNumber * , const decNumber * , decContext * )
```

Ранее известный как Нормализовать

**Native result:** `decNumber *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decNumberNormalize(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decNumber.c:2301](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L2301) · [decNumber.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L131)


<a id="method-capi_2bfb4210f117dca8"></a>
## `decNumberOr`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decNumber *` | Параметр исходного C-объявления. |
| `arg2` | `const decNumber *` | Параметр исходного C-объявления. |
| `arg3` | `const decNumber *` | Параметр исходного C-объявления. |
| `arg4` | `decContext *` | Параметр исходного C-объявления. |

```c
decNumber * decNumberOr ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decNumberOr(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decNumber.h:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L132)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9f7849a6b5e5aafa"></a>
## `decNumberPlus`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decNumber *` | Параметр исходного C-объявления. |
| `arg2` | `const decNumber *` | Параметр исходного C-объявления. |
| `arg3` | `decContext *` | Параметр исходного C-объявления. |

```c
decNumber * decNumberPlus ( decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decNumberPlus(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decNumber.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L133)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_22b499bf6aa46b1b"></a>
## `decNumberPower`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decNumber *` | Параметр исходного C-объявления. |
| `arg2` | `const decNumber *` | Параметр исходного C-объявления. |
| `arg3` | `const decNumber *` | Параметр исходного C-объявления. |
| `arg4` | `decContext *` | Параметр исходного C-объявления. |

```c
decNumber * decNumberPower ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decNumberPower(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decNumber.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L134)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2cbc4fecf54d0ce8"></a>
## `decNumberQuantize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decNumber *` | Параметр исходного C-объявления. |
| `arg2` | `const decNumber *` | Параметр исходного C-объявления. |
| `arg3` | `const decNumber *` | Параметр исходного C-объявления. |
| `arg4` | `decContext *` | Параметр исходного C-объявления. |

```c
decNumber * decNumberQuantize ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decNumberQuantize(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decNumber.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L135)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_15cb34d884e11f88"></a>
## `decNumberReduce`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decNumber *` | Параметр исходного C-объявления. |
| `arg2` | `const decNumber *` | Параметр исходного C-объявления. |
| `arg3` | `decContext *` | Параметр исходного C-объявления. |

```c
decNumber * decNumberReduce ( decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decNumberReduce(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decNumber.h:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L136)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3a84f88b7919600b"></a>
## `decNumberRemainder`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decNumber *` | Параметр исходного C-объявления. |
| `arg2` | `const decNumber *` | Параметр исходного C-объявления. |
| `arg3` | `const decNumber *` | Параметр исходного C-объявления. |
| `arg4` | `decContext *` | Параметр исходного C-объявления. |

```c
decNumber * decNumberRemainder ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decNumberRemainder(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decNumber.h:137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L137)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e94fca15ee372726"></a>
## `decNumberRemainderNear`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decNumber *` | Параметр исходного C-объявления. |
| `arg2` | `const decNumber *` | Параметр исходного C-объявления. |
| `arg3` | `const decNumber *` | Параметр исходного C-объявления. |
| `arg4` | `decContext *` | Параметр исходного C-объявления. |

```c
decNumber * decNumberRemainderNear ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decNumberRemainderNear(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decNumber.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L138)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_676b03d3dc53c651"></a>
## `decNumberRescale`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decNumber *` | Параметр исходного C-объявления. |
| `arg2` | `const decNumber *` | Параметр исходного C-объявления. |
| `arg3` | `const decNumber *` | Параметр исходного C-объявления. |
| `arg4` | `decContext *` | Параметр исходного C-объявления. |

```c
decNumber * decNumberRescale ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decNumberRescale(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decNumber.h:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L139)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cc5de99d11fa0720"></a>
## `decNumberRotate`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decNumber *` | Параметр исходного C-объявления. |
| `arg2` | `const decNumber *` | Параметр исходного C-объявления. |
| `arg3` | `const decNumber *` | Параметр исходного C-объявления. |
| `arg4` | `decContext *` | Параметр исходного C-объявления. |

```c
decNumber * decNumberRotate ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decNumberRotate(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decNumber.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L140)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e19b2e669755bdc0"></a>
## `decNumberSameQuantum`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decNumber *` | Параметр исходного C-объявления. |
| `arg2` | `const decNumber *` | Параметр исходного C-объявления. |
| `arg3` | `const decNumber *` | Параметр исходного C-объявления. |

```c
decNumber * decNumberSameQuantum ( decNumber * , const decNumber * , const decNumber * )
```

**Native result:** `decNumber *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decNumberSameQuantum(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decNumber.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L141)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3243e96508d10282"></a>
## `decNumberScaleB`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decNumber *` | Параметр исходного C-объявления. |
| `arg2` | `const decNumber *` | Параметр исходного C-объявления. |
| `arg3` | `const decNumber *` | Параметр исходного C-объявления. |
| `arg4` | `decContext *` | Параметр исходного C-объявления. |

```c
decNumber * decNumberScaleB ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decNumberScaleB(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decNumber.h:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L142)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7618bd67b05fd75a"></a>
## `decNumberSetBCD`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decNumber *` | Параметр исходного C-объявления. |
| `arg2` | `const uint8_t *` | Параметр исходного C-объявления. |
| `arg3` | `uint32_t` | Параметр исходного C-объявления. |

```c
decNumber * decNumberSetBCD ( decNumber * , const uint8_t * , uint32_t )
```

**Native result:** `decNumber *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decNumberSetBCD(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decNumber.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L107)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_739abe9e8a50b74a"></a>
## `decNumberShift`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decNumber *` | Параметр исходного C-объявления. |
| `arg2` | `const decNumber *` | Параметр исходного C-объявления. |
| `arg3` | `const decNumber *` | Параметр исходного C-объявления. |
| `arg4` | `decContext *` | Параметр исходного C-объявления. |

```c
decNumber * decNumberShift ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decNumberShift(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decNumber.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L143)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_82e239f1c8b7471b"></a>
## `decNumberSquareRoot`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decNumber *` | Параметр исходного C-объявления. |
| `arg2` | `const decNumber *` | Параметр исходного C-объявления. |
| `arg3` | `decContext *` | Параметр исходного C-объявления. |

```c
decNumber * decNumberSquareRoot ( decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decNumberSquareRoot(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decNumber.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L144)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_174a33509817b343"></a>
## `decNumberSubtract`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decNumber *` | Параметр исходного C-объявления. |
| `arg2` | `const decNumber *` | Параметр исходного C-объявления. |
| `arg3` | `const decNumber *` | Параметр исходного C-объявления. |
| `arg4` | `decContext *` | Параметр исходного C-объявления. |

```c
decNumber * decNumberSubtract ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decNumberSubtract(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decNumber.h:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L145)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_808fa7a4ed45747b"></a>
## `decNumberToEngString`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const decNumber *` | Параметр исходного C-объявления. |
| `arg2` | `char *` | Параметр исходного C-объявления. |

```c
char * decNumberToEngString ( const decNumber * , char * )
```

**Native result:** `char *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decNumberToEngString(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decNumber.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L103)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_950d09c9247538d6"></a>
## `decNumberToInt32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const decNumber *` | Параметр исходного C-объявления. |
| `arg2` | `decContext *` | Параметр исходного C-объявления. |

```c
int32_t decNumberToInt32 ( const decNumber * , decContext * )
```

**Native result:** `int32_t`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decNumberToInt32(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decNumber.h:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L105)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7b2f0ce86c8ecfa2"></a>
## `decNumberToIntegralExact`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decNumber *` | Параметр исходного C-объявления. |
| `arg2` | `const decNumber *` | Параметр исходного C-объявления. |
| `arg3` | `decContext *` | Параметр исходного C-объявления. |

```c
decNumber * decNumberToIntegralExact ( decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decNumberToIntegralExact(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decNumber.h:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L146)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7baff53195532044"></a>
## `decNumberToIntegralValue`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decNumber *` | Параметр исходного C-объявления. |
| `arg2` | `const decNumber *` | Параметр исходного C-объявления. |
| `arg3` | `decContext *` | Параметр исходного C-объявления. |

```c
decNumber * decNumberToIntegralValue ( decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decNumberToIntegralValue(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decNumber.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L147)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e6d2118bf042bb2e"></a>
## `decNumberToString`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const decNumber *` | Параметр исходного C-объявления. |
| `arg2` | `char *` | Параметр исходного C-объявления. |

```c
char * decNumberToString ( const decNumber * , char * )
```

**Native result:** `char *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decNumberToString(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decNumber.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L102)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b25980f4583e47c0"></a>
## `decNumberToUInt32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const decNumber *` | Параметр исходного C-объявления. |
| `arg2` | `decContext *` | Параметр исходного C-объявления. |

```c
uint32_t decNumberToUInt32 ( const decNumber * , decContext * )
```

**Native result:** `uint32_t`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decNumberToUInt32(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decNumber.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L104)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b489eb12714725c3"></a>
## `decNumberTrim`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decNumber *` | Параметр исходного C-объявления. |

```c
decNumber * decNumberTrim ( decNumber * )
```

**Native result:** `decNumber *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decNumberTrim(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decNumber.h:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L160)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3ce24317240c3f25"></a>
## `decNumberVersion`

### Аргументы

Без аргументов.

```c
const char * decNumberVersion ( void )
```

**Native result:** `const char *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decNumberVersion()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [decNumber.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L161)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_acf919a920a6d31c"></a>
## `decNumberXor`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decNumber *` | Параметр исходного C-объявления. |
| `arg2` | `const decNumber *` | Параметр исходного C-объявления. |
| `arg3` | `const decNumber *` | Параметр исходного C-объявления. |
| `arg4` | `decContext *` | Параметр исходного C-объявления. |

```c
decNumber * decNumberXor ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decNumberXor(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decNumber.h:148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L148)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_77e9bdf974669374"></a>
## `decNumberZero`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decNumber *` | Параметр исходного C-объявления. |

```c
decNumber * decNumberZero ( decNumber * )
```

Memset не используется, поскольку в некоторых средах он работает намного медленнее.

**Native result:** `decNumber *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decNumberZero(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decNumber.c:3585](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.c#L3585) · [decNumber.h:162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumber.h#L162)


<a id="method-capi_695c0b8d0368871a"></a>
## `decPackedFromNumber`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `uint8_t *` | Параметр исходного C-объявления. |
| `arg2` | `int32_t` | Параметр исходного C-объявления. |
| `arg3` | `int32_t *` | Параметр исходного C-объявления. |
| `arg4` | `const decNumber *` | Параметр исходного C-объявления. |

```c
uint8_t * decPackedFromNumber ( uint8_t * , int32_t , int32_t * , const decNumber * )
```

Конверсии

**Native result:** `uint8_t *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decPackedFromNumber(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decPacked.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decPacked.h#L46) · [decPacked.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decPacked.h#L47)


<a id="method-capi_f60686a060749105"></a>
## `decPackedToNumber`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const uint8_t *` | Параметр исходного C-объявления. |
| `arg2` | `int32_t` | Параметр исходного C-объявления. |
| `arg3` | `const int32_t *` | Параметр исходного C-объявления. |
| `arg4` | `decNumber *` | Параметр исходного C-объявления. |

```c
decNumber * decPackedToNumber ( const uint8_t * , int32_t , const int32_t * , decNumber * )
```

**Native result:** `decNumber *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decPackedToNumber(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decPacked.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decPacked.h#L49)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5262ae8b8c671a1c"></a>
## `decQuadAbs`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decQuad *` | Параметр исходного C-объявления. |
| `arg2` | `const decQuad *` | Параметр исходного C-объявления. |
| `arg3` | `decContext *` | Параметр исходного C-объявления. |

```c
extern decQuad * decQuadAbs ( decQuad * , const decQuad * , decContext * )
```

Вычислительный (результат — decQuad)

**Native result:** `decQuad *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decQuadAbs(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decQuad.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L104) · [decQuad.h:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L105)


<a id="method-capi_379eb11a7e629a62"></a>
## `decQuadAdd`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decQuad *` | Параметр исходного C-объявления. |
| `arg2` | `const decQuad *` | Параметр исходного C-объявления. |
| `arg3` | `const decQuad *` | Параметр исходного C-объявления. |
| `arg4` | `decContext *` | Параметр исходного C-объявления. |

```c
extern decQuad * decQuadAdd ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decQuadAdd(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decQuad.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L106)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fa5d03c11c12a315"></a>
## `decQuadAnd`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decQuad *` | Параметр исходного C-объявления. |
| `arg2` | `const decQuad *` | Параметр исходного C-объявления. |
| `arg3` | `const decQuad *` | Параметр исходного C-объявления. |
| `arg4` | `decContext *` | Параметр исходного C-объявления. |

```c
extern decQuad * decQuadAnd ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decQuadAnd(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decQuad.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L107)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_15e59e89f85bcd92"></a>
## `decQuadCanonical`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decQuad *` | Параметр исходного C-объявления. |
| `arg2` | `const decQuad *` | Параметр исходного C-объявления. |

```c
extern decQuad * decQuadCanonical ( decQuad * , const decQuad * )
```

Копии

**Native result:** `decQuad *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decQuadCanonical(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decQuad.h:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L142) · [decQuad.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L143)


<a id="method-capi_7c6b18ee2f4851bf"></a>
## `decQuadClass`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const decQuad *` | Параметр исходного C-объявления. |

```c
extern enum decClass decQuadClass ( const decQuad * )
```

Невычислительный

**Native result:** `enum decClass`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decQuadClass(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decQuad.h:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L149) · [decQuad.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L150)


<a id="method-capi_922396eebd770d02"></a>
## `decQuadClassString`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const decQuad *` | Параметр исходного C-объявления. |

```c
extern const char * decQuadClassString ( const decQuad * )
```

**Native result:** `const char *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decQuadClassString(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decQuad.h:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L151)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bfa83fae26e60a31"></a>
## `decQuadCompare`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decQuad *` | Параметр исходного C-объявления. |
| `arg2` | `const decQuad *` | Параметр исходного C-объявления. |
| `arg3` | `const decQuad *` | Параметр исходного C-объявления. |
| `arg4` | `decContext *` | Параметр исходного C-объявления. |

```c
extern decQuad * decQuadCompare ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

Сравнения

**Native result:** `decQuad *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decQuadCompare(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decQuad.h:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L136) · [decQuad.h:137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L137)


<a id="method-capi_6a6707d8706aa3ac"></a>
## `decQuadCompareSignal`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decQuad *` | Параметр исходного C-объявления. |
| `arg2` | `const decQuad *` | Параметр исходного C-объявления. |
| `arg3` | `const decQuad *` | Параметр исходного C-объявления. |
| `arg4` | `decContext *` | Параметр исходного C-объявления. |

```c
extern decQuad * decQuadCompareSignal ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decQuadCompareSignal(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decQuad.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L138)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_53fcd9b15eaddb46"></a>
## `decQuadCompareTotal`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decQuad *` | Параметр исходного C-объявления. |
| `arg2` | `const decQuad *` | Параметр исходного C-объявления. |
| `arg3` | `const decQuad *` | Параметр исходного C-объявления. |

```c
extern decQuad * decQuadCompareTotal ( decQuad * , const decQuad * , const decQuad * )
```

**Native result:** `decQuad *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decQuadCompareTotal(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decQuad.h:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L139)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5171d1b1856921dc"></a>
## `decQuadCompareTotalMag`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decQuad *` | Параметр исходного C-объявления. |
| `arg2` | `const decQuad *` | Параметр исходного C-объявления. |
| `arg3` | `const decQuad *` | Параметр исходного C-объявления. |

```c
extern decQuad * decQuadCompareTotalMag ( decQuad * , const decQuad * , const decQuad * )
```

**Native result:** `decQuad *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decQuadCompareTotalMag(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decQuad.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L140)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_311a1f9e2d2060e7"></a>
## `decQuadCopy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decQuad *` | Параметр исходного C-объявления. |
| `arg2` | `const decQuad *` | Параметр исходного C-объявления. |

```c
extern decQuad * decQuadCopy ( decQuad * , const decQuad * )
```

**Native result:** `decQuad *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decQuadCopy(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decQuad.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L144)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_43990465891fc55e"></a>
## `decQuadCopyAbs`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decQuad *` | Параметр исходного C-объявления. |
| `arg2` | `const decQuad *` | Параметр исходного C-объявления. |

```c
extern decQuad * decQuadCopyAbs ( decQuad * , const decQuad * )
```

**Native result:** `decQuad *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decQuadCopyAbs(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decQuad.h:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L145)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c4d90fb21ebffe82"></a>
## `decQuadCopyNegate`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decQuad *` | Параметр исходного C-объявления. |
| `arg2` | `const decQuad *` | Параметр исходного C-объявления. |

```c
extern decQuad * decQuadCopyNegate ( decQuad * , const decQuad * )
```

**Native result:** `decQuad *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decQuadCopyNegate(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decQuad.h:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L146)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_15f94310d8d06b44"></a>
## `decQuadCopySign`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decQuad *` | Параметр исходного C-объявления. |
| `arg2` | `const decQuad *` | Параметр исходного C-объявления. |
| `arg3` | `const decQuad *` | Параметр исходного C-объявления. |

```c
extern decQuad * decQuadCopySign ( decQuad * , const decQuad * , const decQuad * )
```

**Native result:** `decQuad *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decQuadCopySign(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decQuad.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L147)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1614b84cbfc18272"></a>
## `decQuadDigits`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const decQuad *` | Параметр исходного C-объявления. |

```c
extern uint32_t decQuadDigits ( const decQuad * )
```

**Native result:** `uint32_t`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decQuadDigits(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decQuad.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L152)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_16bd22f7721edda2"></a>
## `decQuadDivide`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decQuad *` | Параметр исходного C-объявления. |
| `arg2` | `const decQuad *` | Параметр исходного C-объявления. |
| `arg3` | `const decQuad *` | Параметр исходного C-объявления. |
| `arg4` | `decContext *` | Параметр исходного C-объявления. |

```c
extern decQuad * decQuadDivide ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decQuadDivide(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decQuad.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L108)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_dd0e1c78b59106cb"></a>
## `decQuadDivideInteger`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decQuad *` | Параметр исходного C-объявления. |
| `arg2` | `const decQuad *` | Параметр исходного C-объявления. |
| `arg3` | `const decQuad *` | Параметр исходного C-объявления. |
| `arg4` | `decContext *` | Параметр исходного C-объявления. |

```c
extern decQuad * decQuadDivideInteger ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decQuadDivideInteger(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decQuad.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L109)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c15c8f260089248b"></a>
## `decQuadFMA`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decQuad *` | Параметр исходного C-объявления. |
| `arg2` | `const decQuad *` | Параметр исходного C-объявления. |
| `arg3` | `const decQuad *` | Параметр исходного C-объявления. |
| `arg4` | `const decQuad *` | Параметр исходного C-объявления. |
| `arg5` | `decContext *` | Параметр исходного C-объявления. |

```c
extern decQuad * decQuadFMA ( decQuad * , const decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decQuadFMA(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4; arg5 := input_arg5)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decQuad.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L110)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_72816b36f55f256d"></a>
## `decQuadFromBCD`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decQuad *` | Параметр исходного C-объявления. |
| `arg2` | `int32_t` | Параметр исходного C-объявления. |
| `arg3` | `const uint8_t *` | Параметр исходного C-объявления. |
| `arg4` | `int32_t` | Параметр исходного C-объявления. |

```c
extern decQuad * decQuadFromBCD ( decQuad * , int32_t , const uint8_t * , int32_t )
```

Утилиты и конвертации, экстракторы и т.д.)

**Native result:** `decQuad *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decQuadFromBCD(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decQuad.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L82) · [decQuad.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L83)


<a id="method-capi_d384c570acc8ebe3"></a>
## `decQuadFromInt32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decQuad *` | Параметр исходного C-объявления. |
| `arg2` | `int32_t` | Параметр исходного C-объявления. |

```c
extern decQuad * decQuadFromInt32 ( decQuad * , int32_t )
```

**Native result:** `decQuad *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decQuadFromInt32(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decQuad.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L84)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_dc732c1322a4da4c"></a>
## `decQuadFromPacked`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decQuad *` | Параметр исходного C-объявления. |
| `arg2` | `int32_t` | Параметр исходного C-объявления. |
| `arg3` | `const uint8_t *` | Параметр исходного C-объявления. |

```c
extern decQuad * decQuadFromPacked ( decQuad * , int32_t , const uint8_t * )
```

**Native result:** `decQuad *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decQuadFromPacked(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decQuad.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L85)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_49daef7eacc123c6"></a>
## `decQuadFromPackedChecked`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decQuad *` | Параметр исходного C-объявления. |
| `arg2` | `int32_t` | Параметр исходного C-объявления. |
| `arg3` | `const uint8_t *` | Параметр исходного C-объявления. |

```c
extern decQuad * decQuadFromPackedChecked ( decQuad * , int32_t , const uint8_t * )
```

**Native result:** `decQuad *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decQuadFromPackedChecked(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decQuad.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L86)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_05207857cfaa479e"></a>
## `decQuadFromString`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decQuad *` | Параметр исходного C-объявления. |
| `arg2` | `const char *` | Параметр исходного C-объявления. |
| `arg3` | `decContext *` | Параметр исходного C-объявления. |

```c
extern decQuad * decQuadFromString ( decQuad * , const char * , decContext * )
```

**Native result:** `decQuad *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decQuadFromString(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decQuad.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L87)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a1c7d2bb66cd75c5"></a>
## `decQuadFromUInt32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decQuad *` | Параметр исходного C-объявления. |
| `arg2` | `uint32_t` | Параметр исходного C-объявления. |

```c
extern decQuad * decQuadFromUInt32 ( decQuad * , uint32_t )
```

**Native result:** `decQuad *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decQuadFromUInt32(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decQuad.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L88)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6832a3cedc6ae7c0"></a>
## `decQuadGetCoefficient`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const decQuad *` | Параметр исходного C-объявления. |
| `arg2` | `uint8_t *` | Параметр исходного C-объявления. |

```c
extern int32_t decQuadGetCoefficient ( const decQuad * , uint8_t * )
```

**Native result:** `int32_t`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decQuadGetCoefficient(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decQuad.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L89)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3d485108e85aacfe"></a>
## `decQuadGetExponent`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const decQuad *` | Параметр исходного C-объявления. |

```c
extern int32_t decQuadGetExponent ( const decQuad * )
```

**Native result:** `int32_t`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decQuadGetExponent(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decQuad.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L90)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a57cd15b133a59f5"></a>
## `decQuadInvert`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decQuad *` | Параметр исходного C-объявления. |
| `arg2` | `const decQuad *` | Параметр исходного C-объявления. |
| `arg3` | `decContext *` | Параметр исходного C-объявления. |

```c
extern decQuad * decQuadInvert ( decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decQuadInvert(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decQuad.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L111)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_19c15d4329b203dc"></a>
## `decQuadIsCanonical`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const decQuad *` | Параметр исходного C-объявления. |

```c
extern uint32_t decQuadIsCanonical ( const decQuad * )
```

**Native result:** `uint32_t`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decQuadIsCanonical(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decQuad.h:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L153)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9b6a6db9be4c643b"></a>
## `decQuadIsFinite`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const decQuad *` | Параметр исходного C-объявления. |

```c
extern uint32_t decQuadIsFinite ( const decQuad * )
```

**Native result:** `uint32_t`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decQuadIsFinite(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decQuad.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L154)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_374ed0348890e16a"></a>
## `decQuadIsInfinite`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const decQuad *` | Параметр исходного C-объявления. |

```c
extern uint32_t decQuadIsInfinite ( const decQuad * )
```

**Native result:** `uint32_t`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decQuadIsInfinite(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decQuad.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L157)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2b75e21bd76bca36"></a>
## `decQuadIsInteger`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const decQuad *` | Параметр исходного C-объявления. |

```c
extern uint32_t decQuadIsInteger ( const decQuad * )
```

**Native result:** `uint32_t`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decQuadIsInteger(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decQuad.h:155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L155)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9aa9d19ac65da2bd"></a>
## `decQuadIsLogical`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const decQuad *` | Параметр исходного C-объявления. |

```c
extern uint32_t decQuadIsLogical ( const decQuad * )
```

**Native result:** `uint32_t`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decQuadIsLogical(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decQuad.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L156)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0a5680cbcf8b3601"></a>
## `decQuadIsNaN`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const decQuad *` | Параметр исходного C-объявления. |

```c
extern uint32_t decQuadIsNaN ( const decQuad * )
```

**Native result:** `uint32_t`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decQuadIsNaN(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decQuad.h:158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L158)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c0cd1e990ad4996c"></a>
## `decQuadIsNegative`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const decQuad *` | Параметр исходного C-объявления. |

```c
extern uint32_t decQuadIsNegative ( const decQuad * )
```

**Native result:** `uint32_t`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decQuadIsNegative(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decQuad.h:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L159)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_545ff471fdaa6145"></a>
## `decQuadIsNormal`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const decQuad *` | Параметр исходного C-объявления. |

```c
extern uint32_t decQuadIsNormal ( const decQuad * )
```

**Native result:** `uint32_t`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decQuadIsNormal(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decQuad.h:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L160)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e619483da43eae93"></a>
## `decQuadIsPositive`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const decQuad *` | Параметр исходного C-объявления. |

```c
extern uint32_t decQuadIsPositive ( const decQuad * )
```

**Native result:** `uint32_t`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decQuadIsPositive(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decQuad.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L161)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7f62b4e285bd603f"></a>
## `decQuadIsSignaling`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const decQuad *` | Параметр исходного C-объявления. |

```c
extern uint32_t decQuadIsSignaling ( const decQuad * )
```

**Native result:** `uint32_t`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decQuadIsSignaling(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decQuad.h:162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L162)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b2e8103fca5dfb4a"></a>
## `decQuadIsSignalling`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const decQuad *` | Параметр исходного C-объявления. |

```c
extern uint32_t decQuadIsSignalling ( const decQuad * )
```

**Native result:** `uint32_t`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decQuadIsSignalling(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decQuad.h:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L163)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_478e792455e47f00"></a>
## `decQuadIsSigned`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const decQuad *` | Параметр исходного C-объявления. |

```c
extern uint32_t decQuadIsSigned ( const decQuad * )
```

**Native result:** `uint32_t`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decQuadIsSigned(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decQuad.h:164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L164)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_46b4d449801064a2"></a>
## `decQuadIsSubnormal`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const decQuad *` | Параметр исходного C-объявления. |

```c
extern uint32_t decQuadIsSubnormal ( const decQuad * )
```

**Native result:** `uint32_t`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decQuadIsSubnormal(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decQuad.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L165)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_482b7ae5b6eb98b4"></a>
## `decQuadIsZero`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const decQuad *` | Параметр исходного C-объявления. |

```c
extern uint32_t decQuadIsZero ( const decQuad * )
```

**Native result:** `uint32_t`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decQuadIsZero(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decQuad.h:166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L166)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3fcdfeb0e19a5415"></a>
## `decQuadLogB`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decQuad *` | Параметр исходного C-объявления. |
| `arg2` | `const decQuad *` | Параметр исходного C-объявления. |
| `arg3` | `decContext *` | Параметр исходного C-объявления. |

```c
extern decQuad * decQuadLogB ( decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decQuadLogB(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decQuad.h:112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L112)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d9f1bf633cf763ce"></a>
## `decQuadMax`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decQuad *` | Параметр исходного C-объявления. |
| `arg2` | `const decQuad *` | Параметр исходного C-объявления. |
| `arg3` | `const decQuad *` | Параметр исходного C-объявления. |
| `arg4` | `decContext *` | Параметр исходного C-объявления. |

```c
extern decQuad * decQuadMax ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decQuadMax(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decQuad.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L113)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f87f10d2dd7114db"></a>
## `decQuadMaxMag`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decQuad *` | Параметр исходного C-объявления. |
| `arg2` | `const decQuad *` | Параметр исходного C-объявления. |
| `arg3` | `const decQuad *` | Параметр исходного C-объявления. |
| `arg4` | `decContext *` | Параметр исходного C-объявления. |

```c
extern decQuad * decQuadMaxMag ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decQuadMaxMag(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decQuad.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L114)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_06fe49c682046e35"></a>
## `decQuadMin`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decQuad *` | Параметр исходного C-объявления. |
| `arg2` | `const decQuad *` | Параметр исходного C-объявления. |
| `arg3` | `const decQuad *` | Параметр исходного C-объявления. |
| `arg4` | `decContext *` | Параметр исходного C-объявления. |

```c
extern decQuad * decQuadMin ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decQuadMin(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decQuad.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L115)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4da224abc3359f56"></a>
## `decQuadMinMag`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decQuad *` | Параметр исходного C-объявления. |
| `arg2` | `const decQuad *` | Параметр исходного C-объявления. |
| `arg3` | `const decQuad *` | Параметр исходного C-объявления. |
| `arg4` | `decContext *` | Параметр исходного C-объявления. |

```c
extern decQuad * decQuadMinMag ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decQuadMinMag(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decQuad.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L116)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_18fe58ef3ee48548"></a>
## `decQuadMinus`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decQuad *` | Параметр исходного C-объявления. |
| `arg2` | `const decQuad *` | Параметр исходного C-объявления. |
| `arg3` | `decContext *` | Параметр исходного C-объявления. |

```c
extern decQuad * decQuadMinus ( decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decQuadMinus(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decQuad.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L117)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ff474e1d2976eccc"></a>
## `decQuadMultiply`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decQuad *` | Параметр исходного C-объявления. |
| `arg2` | `const decQuad *` | Параметр исходного C-объявления. |
| `arg3` | `const decQuad *` | Параметр исходного C-объявления. |
| `arg4` | `decContext *` | Параметр исходного C-объявления. |

```c
extern decQuad * decQuadMultiply ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decQuadMultiply(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decQuad.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L118)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a7f79c395216d5bf"></a>
## `decQuadNextMinus`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decQuad *` | Параметр исходного C-объявления. |
| `arg2` | `const decQuad *` | Параметр исходного C-объявления. |
| `arg3` | `decContext *` | Параметр исходного C-объявления. |

```c
extern decQuad * decQuadNextMinus ( decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decQuadNextMinus(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decQuad.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L119)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4187075ba1cd819e"></a>
## `decQuadNextPlus`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decQuad *` | Параметр исходного C-объявления. |
| `arg2` | `const decQuad *` | Параметр исходного C-объявления. |
| `arg3` | `decContext *` | Параметр исходного C-объявления. |

```c
extern decQuad * decQuadNextPlus ( decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decQuadNextPlus(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decQuad.h:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L120)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6b2ff677e0805733"></a>
## `decQuadNextToward`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decQuad *` | Параметр исходного C-объявления. |
| `arg2` | `const decQuad *` | Параметр исходного C-объявления. |
| `arg3` | `const decQuad *` | Параметр исходного C-объявления. |
| `arg4` | `decContext *` | Параметр исходного C-объявления. |

```c
extern decQuad * decQuadNextToward ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decQuadNextToward(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decQuad.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L121)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6c0bc4e5740f232e"></a>
## `decQuadOr`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decQuad *` | Параметр исходного C-объявления. |
| `arg2` | `const decQuad *` | Параметр исходного C-объявления. |
| `arg3` | `const decQuad *` | Параметр исходного C-объявления. |
| `arg4` | `decContext *` | Параметр исходного C-объявления. |

```c
extern decQuad * decQuadOr ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decQuadOr(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decQuad.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L122)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_11128a84c094657f"></a>
## `decQuadPlus`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decQuad *` | Параметр исходного C-объявления. |
| `arg2` | `const decQuad *` | Параметр исходного C-объявления. |
| `arg3` | `decContext *` | Параметр исходного C-объявления. |

```c
extern decQuad * decQuadPlus ( decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decQuadPlus(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decQuad.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L123)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a844711870e55c8d"></a>
## `decQuadQuantize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decQuad *` | Параметр исходного C-объявления. |
| `arg2` | `const decQuad *` | Параметр исходного C-объявления. |
| `arg3` | `const decQuad *` | Параметр исходного C-объявления. |
| `arg4` | `decContext *` | Параметр исходного C-объявления. |

```c
extern decQuad * decQuadQuantize ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decQuadQuantize(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decQuad.h:124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L124)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_588137a24a5c4945"></a>
## `decQuadRadix`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const decQuad *` | Параметр исходного C-объявления. |

```c
extern uint32_t decQuadRadix ( const decQuad * )
```

**Native result:** `uint32_t`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decQuadRadix(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decQuad.h:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L167)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_78bfe599f8e24bd5"></a>
## `decQuadReduce`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decQuad *` | Параметр исходного C-объявления. |
| `arg2` | `const decQuad *` | Параметр исходного C-объявления. |
| `arg3` | `decContext *` | Параметр исходного C-объявления. |

```c
extern decQuad * decQuadReduce ( decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decQuadReduce(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decQuad.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L125)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_41aed78c9356a4bf"></a>
## `decQuadRemainder`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decQuad *` | Параметр исходного C-объявления. |
| `arg2` | `const decQuad *` | Параметр исходного C-объявления. |
| `arg3` | `const decQuad *` | Параметр исходного C-объявления. |
| `arg4` | `decContext *` | Параметр исходного C-объявления. |

```c
extern decQuad * decQuadRemainder ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decQuadRemainder(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decQuad.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L126)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_38902307f5ef3adf"></a>
## `decQuadRemainderNear`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decQuad *` | Параметр исходного C-объявления. |
| `arg2` | `const decQuad *` | Параметр исходного C-объявления. |
| `arg3` | `const decQuad *` | Параметр исходного C-объявления. |
| `arg4` | `decContext *` | Параметр исходного C-объявления. |

```c
extern decQuad * decQuadRemainderNear ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decQuadRemainderNear(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decQuad.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L127)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_37b0235df8bc1f0f"></a>
## `decQuadRotate`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decQuad *` | Параметр исходного C-объявления. |
| `arg2` | `const decQuad *` | Параметр исходного C-объявления. |
| `arg3` | `const decQuad *` | Параметр исходного C-объявления. |
| `arg4` | `decContext *` | Параметр исходного C-объявления. |

```c
extern decQuad * decQuadRotate ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decQuadRotate(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decQuad.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L128)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7cb9e2645af1a6b7"></a>
## `decQuadSameQuantum`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const decQuad *` | Параметр исходного C-объявления. |
| `arg2` | `const decQuad *` | Параметр исходного C-объявления. |

```c
extern uint32_t decQuadSameQuantum ( const decQuad * , const decQuad * )
```

**Native result:** `uint32_t`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decQuadSameQuantum(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decQuad.h:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L168)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_acf6f8a4e3440f72"></a>
## `decQuadScaleB`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decQuad *` | Параметр исходного C-объявления. |
| `arg2` | `const decQuad *` | Параметр исходного C-объявления. |
| `arg3` | `const decQuad *` | Параметр исходного C-объявления. |
| `arg4` | `decContext *` | Параметр исходного C-объявления. |

```c
extern decQuad * decQuadScaleB ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decQuadScaleB(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decQuad.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L129)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e873aac6e620efdd"></a>
## `decQuadSetCoefficient`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decQuad *` | Параметр исходного C-объявления. |
| `arg2` | `const uint8_t *` | Параметр исходного C-объявления. |
| `arg3` | `int32_t` | Параметр исходного C-объявления. |

```c
extern decQuad * decQuadSetCoefficient ( decQuad * , const uint8_t * , int32_t )
```

**Native result:** `decQuad *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decQuadSetCoefficient(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decQuad.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L91)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4d4ee9961f2b3304"></a>
## `decQuadSetExponent`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decQuad *` | Параметр исходного C-объявления. |
| `arg2` | `decContext *` | Параметр исходного C-объявления. |
| `arg3` | `int32_t` | Параметр исходного C-объявления. |

```c
extern decQuad * decQuadSetExponent ( decQuad * , decContext * , int32_t )
```

**Native result:** `decQuad *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decQuadSetExponent(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decQuad.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L92)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ae02991fab6799dc"></a>
## `decQuadShift`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decQuad *` | Параметр исходного C-объявления. |
| `arg2` | `const decQuad *` | Параметр исходного C-объявления. |
| `arg3` | `const decQuad *` | Параметр исходного C-объявления. |
| `arg4` | `decContext *` | Параметр исходного C-объявления. |

```c
extern decQuad * decQuadShift ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decQuadShift(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decQuad.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L130)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_33473a4a5ecaf158"></a>
## `decQuadShow`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const decQuad *` | Параметр исходного C-объявления. |
| `arg2` | `const char *` | Параметр исходного C-объявления. |

```c
extern void decQuadShow ( const decQuad * , const char * )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decQuadShow(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decQuad.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L93)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8ce9940bce1ae040"></a>
## `decQuadSubtract`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decQuad *` | Параметр исходного C-объявления. |
| `arg2` | `const decQuad *` | Параметр исходного C-объявления. |
| `arg3` | `const decQuad *` | Параметр исходного C-объявления. |
| `arg4` | `decContext *` | Параметр исходного C-объявления. |

```c
extern decQuad * decQuadSubtract ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decQuadSubtract(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decQuad.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L131)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d4aabec026564d22"></a>
## `decQuadToBCD`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const decQuad *` | Параметр исходного C-объявления. |
| `arg2` | `int32_t *` | Параметр исходного C-объявления. |
| `arg3` | `uint8_t *` | Параметр исходного C-объявления. |

```c
extern int32_t decQuadToBCD ( const decQuad * , int32_t * , uint8_t * )
```

**Native result:** `int32_t`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decQuadToBCD(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decQuad.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L94)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_37dde2db560afc79"></a>
## `decQuadToEngString`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const decQuad *` | Параметр исходного C-объявления. |
| `arg2` | `char *` | Параметр исходного C-объявления. |

```c
extern char * decQuadToEngString ( const decQuad * , char * )
```

**Native result:** `char *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decQuadToEngString(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decQuad.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L95)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7b5dc7f8c8dc8a87"></a>
## `decQuadToInt32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const decQuad *` | Параметр исходного C-объявления. |
| `arg2` | `decContext *` | Параметр исходного C-объявления. |
| `arg3` | `enum rounding` | Параметр исходного C-объявления. |

```c
extern int32_t decQuadToInt32 ( const decQuad * , decContext * , enum rounding )
```

**Native result:** `int32_t`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decQuadToInt32(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decQuad.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L96)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ac8274b712698ae7"></a>
## `decQuadToInt32Exact`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const decQuad *` | Параметр исходного C-объявления. |
| `arg2` | `decContext *` | Параметр исходного C-объявления. |
| `arg3` | `enum rounding` | Параметр исходного C-объявления. |

```c
extern int32_t decQuadToInt32Exact ( const decQuad * , decContext * , enum rounding )
```

**Native result:** `int32_t`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decQuadToInt32Exact(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decQuad.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L97)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bba5e66210bf5b1c"></a>
## `decQuadToIntegralExact`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decQuad *` | Параметр исходного C-объявления. |
| `arg2` | `const decQuad *` | Параметр исходного C-объявления. |
| `arg3` | `decContext *` | Параметр исходного C-объявления. |

```c
extern decQuad * decQuadToIntegralExact ( decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decQuadToIntegralExact(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decQuad.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L133)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7a3af058ae375a9d"></a>
## `decQuadToIntegralValue`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decQuad *` | Параметр исходного C-объявления. |
| `arg2` | `const decQuad *` | Параметр исходного C-объявления. |
| `arg3` | `decContext *` | Параметр исходного C-объявления. |
| `arg4` | `enum rounding` | Параметр исходного C-объявления. |

```c
extern decQuad * decQuadToIntegralValue ( decQuad * , const decQuad * , decContext * , enum rounding )
```

**Native result:** `decQuad *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decQuadToIntegralValue(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decQuad.h:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L132)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_575d78feb4daf59f"></a>
## `decQuadToPacked`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const decQuad *` | Параметр исходного C-объявления. |
| `arg2` | `int32_t *` | Параметр исходного C-объявления. |
| `arg3` | `uint8_t *` | Параметр исходного C-объявления. |

```c
extern int32_t decQuadToPacked ( const decQuad * , int32_t * , uint8_t * )
```

**Native result:** `int32_t`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decQuadToPacked(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decQuad.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L98)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_418ecba25574ac32"></a>
## `decQuadToString`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const decQuad *` | Параметр исходного C-объявления. |
| `arg2` | `char *` | Параметр исходного C-объявления. |

```c
extern char * decQuadToString ( const decQuad * , char * )
```

**Native result:** `char *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decQuadToString(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decQuad.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L99)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_82b8da62336bfa72"></a>
## `decQuadToUInt32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const decQuad *` | Параметр исходного C-объявления. |
| `arg2` | `decContext *` | Параметр исходного C-объявления. |
| `arg3` | `enum rounding` | Параметр исходного C-объявления. |

```c
extern uint32_t decQuadToUInt32 ( const decQuad * , decContext * , enum rounding )
```

**Native result:** `uint32_t`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decQuadToUInt32(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decQuad.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L100)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b7a12e2de3a5afd1"></a>
## `decQuadToUInt32Exact`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const decQuad *` | Параметр исходного C-объявления. |
| `arg2` | `decContext *` | Параметр исходного C-объявления. |
| `arg3` | `enum rounding` | Параметр исходного C-объявления. |

```c
extern uint32_t decQuadToUInt32Exact ( const decQuad * , decContext * , enum rounding )
```

**Native result:** `uint32_t`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decQuadToUInt32Exact(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decQuad.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L101)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_711a0c6df7239916"></a>
## `decQuadVersion`

### Аргументы

Без аргументов.

```c
extern const char * decQuadVersion ( void )
```

**Native result:** `const char *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decQuadVersion()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [decQuad.h:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L169)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_461056df52e78387"></a>
## `decQuadXor`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decQuad *` | Параметр исходного C-объявления. |
| `arg2` | `const decQuad *` | Параметр исходного C-объявления. |
| `arg3` | `const decQuad *` | Параметр исходного C-объявления. |
| `arg4` | `decContext *` | Параметр исходного C-объявления. |

```c
extern decQuad * decQuadXor ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decQuadXor(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decQuad.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L134)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_eff61ca56b0e4818"></a>
## `decQuadZero`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decQuad *` | Параметр исходного C-объявления. |

```c
extern decQuad * decQuadZero ( decQuad * )
```

**Native result:** `decQuad *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decQuadZero(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decQuad.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decQuad.h#L102)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_39c38906bbbe35dd"></a>
## `decShowNum`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const bcdnum *` | Параметр исходного C-объявления. |
| `arg2` | `const char *` | Параметр исходного C-объявления. |

```c
extern void decShowNum ( const bcdnum * , const char * )
```

Частная универсальная (служебная) процедура

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decShowNum(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decNumberLocal.h:352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L352) · [decNumberLocal.h:354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decNumberLocal.h#L354)


<a id="method-capi_cf976dca26a472ef"></a>
## `decSingleFromBCD`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decSingle *` | Параметр исходного C-объявления. |
| `arg2` | `int32_t` | Параметр исходного C-объявления. |
| `arg3` | `const uint8_t *` | Параметр исходного C-объявления. |
| `arg4` | `int32_t` | Параметр исходного C-объявления. |

```c
extern decSingle * decSingleFromBCD ( decSingle * , int32_t , const uint8_t * , int32_t )
```

Утилиты (двоичные argument или результат, экстракторы и т. д.)

**Native result:** `decSingle *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decSingleFromBCD(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decSingle.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L56) · [decSingle.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L57)


<a id="method-capi_2bcdf1cfccd7c656"></a>
## `decSingleFromPacked`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decSingle *` | Параметр исходного C-объявления. |
| `arg2` | `int32_t` | Параметр исходного C-объявления. |
| `arg3` | `const uint8_t *` | Параметр исходного C-объявления. |

```c
extern decSingle * decSingleFromPacked ( decSingle * , int32_t , const uint8_t * )
```

**Native result:** `decSingle *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decSingleFromPacked(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decSingle.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L58)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_602b65b8b50cf3a9"></a>
## `decSingleFromPackedChecked`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decSingle *` | Параметр исходного C-объявления. |
| `arg2` | `int32_t` | Параметр исходного C-объявления. |
| `arg3` | `const uint8_t *` | Параметр исходного C-объявления. |

```c
extern decSingle * decSingleFromPackedChecked ( decSingle * , int32_t , const uint8_t * )
```

**Native result:** `decSingle *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decSingleFromPackedChecked(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decSingle.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L59)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ad0fd95341f5dd91"></a>
## `decSingleFromString`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decSingle *` | Параметр исходного C-объявления. |
| `arg2` | `const char *` | Параметр исходного C-объявления. |
| `arg3` | `decContext *` | Параметр исходного C-объявления. |

```c
extern decSingle * decSingleFromString ( decSingle * , const char * , decContext * )
```

**Native result:** `decSingle *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decSingleFromString(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decSingle.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L60)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_03a60060eb3b26b2"></a>
## `decSingleFromWider`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decSingle *` | Параметр исходного C-объявления. |
| `arg2` | `const decDouble *` | Параметр исходного C-объявления. |
| `arg3` | `decContext *` | Параметр исходного C-объявления. |

```c
extern decSingle * decSingleFromWider ( decSingle * , const decDouble * , decContext * )
```

**Native result:** `decSingle *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decSingleFromWider(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decSingle.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L61)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f93ff981eb41c900"></a>
## `decSingleGetCoefficient`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const decSingle *` | Параметр исходного C-объявления. |
| `arg2` | `uint8_t *` | Параметр исходного C-объявления. |

```c
extern int32_t decSingleGetCoefficient ( const decSingle * , uint8_t * )
```

**Native result:** `int32_t`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decSingleGetCoefficient(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decSingle.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L62)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8520f675cf5f8b55"></a>
## `decSingleGetExponent`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const decSingle *` | Параметр исходного C-объявления. |

```c
extern int32_t decSingleGetExponent ( const decSingle * )
```

**Native result:** `int32_t`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decSingleGetExponent(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decSingle.h:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L63)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_795af580c465a8b8"></a>
## `decSingleRadix`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const decSingle *` | Параметр исходного C-объявления. |

```c
extern uint32_t decSingleRadix ( const decSingle * )
```

Невычислительный

**Native result:** `uint32_t`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decSingleRadix(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decSingle.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L76) · [decSingle.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L77)


<a id="method-capi_bc20bf1a11dcc32e"></a>
## `decSingleSetCoefficient`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decSingle *` | Параметр исходного C-объявления. |
| `arg2` | `const uint8_t *` | Параметр исходного C-объявления. |
| `arg3` | `int32_t` | Параметр исходного C-объявления. |

```c
extern decSingle * decSingleSetCoefficient ( decSingle * , const uint8_t * , int32_t )
```

**Native result:** `decSingle *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decSingleSetCoefficient(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decSingle.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L64)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_19b6ab2c1f7a875d"></a>
## `decSingleSetExponent`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decSingle *` | Параметр исходного C-объявления. |
| `arg2` | `decContext *` | Параметр исходного C-объявления. |
| `arg3` | `int32_t` | Параметр исходного C-объявления. |

```c
extern decSingle * decSingleSetExponent ( decSingle * , decContext * , int32_t )
```

**Native result:** `decSingle *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decSingleSetExponent(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decSingle.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L65)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0eb08595f8565dbe"></a>
## `decSingleShow`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const decSingle *` | Параметр исходного C-объявления. |
| `arg2` | `const char *` | Параметр исходного C-объявления. |

```c
extern void decSingleShow ( const decSingle * , const char * )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decSingleShow(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decSingle.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L66)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0113dadab6370ce3"></a>
## `decSingleToBCD`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const decSingle *` | Параметр исходного C-объявления. |
| `arg2` | `int32_t *` | Параметр исходного C-объявления. |
| `arg3` | `uint8_t *` | Параметр исходного C-объявления. |

```c
extern int32_t decSingleToBCD ( const decSingle * , int32_t * , uint8_t * )
```

**Native result:** `int32_t`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decSingleToBCD(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decSingle.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L67)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9559c02dfa211e84"></a>
## `decSingleToEngString`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const decSingle *` | Параметр исходного C-объявления. |
| `arg2` | `char *` | Параметр исходного C-объявления. |

```c
extern char * decSingleToEngString ( const decSingle * , char * )
```

**Native result:** `char *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decSingleToEngString(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decSingle.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L68)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_079be26c5df97cb1"></a>
## `decSingleToPacked`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const decSingle *` | Параметр исходного C-объявления. |
| `arg2` | `int32_t *` | Параметр исходного C-объявления. |
| `arg3` | `uint8_t *` | Параметр исходного C-объявления. |

```c
extern int32_t decSingleToPacked ( const decSingle * , int32_t * , uint8_t * )
```

**Native result:** `int32_t`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decSingleToPacked(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decSingle.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L69)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2263f3ddd7255a59"></a>
## `decSingleToString`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const decSingle *` | Параметр исходного C-объявления. |
| `arg2` | `char *` | Параметр исходного C-объявления. |

```c
extern char * decSingleToString ( const decSingle * , char * )
```

**Native result:** `char *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decSingleToString(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decSingle.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L70)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a112334e94791ebc"></a>
## `decSingleToWider`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const decSingle *` | Параметр исходного C-объявления. |
| `arg2` | `decDouble *` | Параметр исходного C-объявления. |

```c
extern decDouble * decSingleToWider ( const decSingle * , decDouble * )
```

**Native result:** `decDouble *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decSingleToWider(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decSingle.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L71)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d3220ab9fa421e28"></a>
## `decSingleVersion`

### Аргументы

Без аргументов.

```c
extern const char * decSingleVersion ( void )
```

**Native result:** `const char *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decSingleVersion()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [decSingle.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L78)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_db5a651b988da88e"></a>
## `decSingleZero`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decSingle *` | Параметр исходного C-объявления. |

```c
extern decSingle * decSingleZero ( decSingle * )
```

**Native result:** `decSingle *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decSingleZero(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decSingle.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decSingle.h#L72)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9b334bb507d58e49"></a>
## `decimal128Canonical`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decimal128 *` | Параметр исходного C-объявления. |
| `arg2` | `const decimal128 *` | Параметр исходного C-объявления. |

```c
decimal128 * decimal128Canonical ( decimal128 * , const decimal128 * )
```

**Native result:** `decimal128 *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decimal128Canonical(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decimal128.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal128.h#L79)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_95431fe9de508da7"></a>
## `decimal128FromNumber`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decimal128 *` | Параметр исходного C-объявления. |
| `arg2` | `const decNumber *` | Параметр исходного C-объявления. |
| `arg3` | `decContext *` | Параметр исходного C-объявления. |

```c
decimal128 * decimal128FromNumber ( decimal128 * , const decNumber * , decContext * )
```

Преобразования decNumber

**Native result:** `decimal128 *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decimal128FromNumber(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decimal128.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal128.h#L72) · [decimal128.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal128.h#L73)


<a id="method-capi_c38a5d3b10539a7b"></a>
## `decimal128FromString`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decimal128 *` | Параметр исходного C-объявления. |
| `arg2` | `const char *` | Параметр исходного C-объявления. |
| `arg3` | `decContext *` | Параметр исходного C-объявления. |

```c
decimal128 * decimal128FromString ( decimal128 * , const char * , decContext * )
```

Преобразования string

**Native result:** `decimal128 *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decimal128FromString(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decimal128.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal128.h#L67) · [decimal128.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal128.h#L68)


<a id="method-capi_adc44cfb9b739ddd"></a>
## `decimal128IsCanonical`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const decimal128 *` | Параметр исходного C-объявления. |

```c
uint32_t decimal128IsCanonical ( const decimal128 * )
```

Утилиты, зависящие от format

**Native result:** `uint32_t`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decimal128IsCanonical(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decimal128.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal128.h#L77) · [decimal128.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal128.h#L78)


<a id="method-capi_b9586f949d78839a"></a>
## `decimal128ToEngString`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const decimal128 *` | Параметр исходного C-объявления. |
| `arg2` | `char *` | Параметр исходного C-объявления. |

```c
char * decimal128ToEngString ( const decimal128 * , char * )
```

**Native result:** `char *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decimal128ToEngString(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decimal128.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal128.h#L70)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_91a0d1217b142049"></a>
## `decimal128ToNumber`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const decimal128 *` | Параметр исходного C-объявления. |
| `arg2` | `decNumber *` | Параметр исходного C-объявления. |

```c
decNumber * decimal128ToNumber ( const decimal128 * , decNumber * )
```

**Native result:** `decNumber *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decimal128ToNumber(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decimal128.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal128.h#L75)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e2f2e264928b8e15"></a>
## `decimal128ToString`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const decimal128 *` | Параметр исходного C-объявления. |
| `arg2` | `char *` | Параметр исходного C-объявления. |

```c
char * decimal128ToString ( const decimal128 * , char * )
```

**Native result:** `char *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decimal128ToString(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decimal128.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal128.h#L69)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_541414a139afa667"></a>
## `decimal32Canonical`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decimal32 *` | Параметр исходного C-объявления. |
| `arg2` | `const decimal32 *` | Параметр исходного C-объявления. |

```c
decimal32 * decimal32Canonical ( decimal32 * , const decimal32 * )
```

**Native result:** `decimal32 *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decimal32Canonical(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decimal32.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal32.h#L79)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0efa4c72367f9cdb"></a>
## `decimal32FromNumber`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decimal32 *` | Параметр исходного C-объявления. |
| `arg2` | `const decNumber *` | Параметр исходного C-объявления. |
| `arg3` | `decContext *` | Параметр исходного C-объявления. |

```c
decimal32 * decimal32FromNumber ( decimal32 * , const decNumber * , decContext * )
```

Преобразования decNumber

**Native result:** `decimal32 *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decimal32FromNumber(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decimal32.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal32.h#L72) · [decimal32.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal32.h#L73)


<a id="method-capi_d5a7e94343a976f3"></a>
## `decimal32FromString`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decimal32 *` | Параметр исходного C-объявления. |
| `arg2` | `const char *` | Параметр исходного C-объявления. |
| `arg3` | `decContext *` | Параметр исходного C-объявления. |

```c
decimal32 * decimal32FromString ( decimal32 * , const char * , decContext * )
```

Преобразования string

**Native result:** `decimal32 *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decimal32FromString(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decimal32.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal32.h#L67) · [decimal32.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal32.h#L68)


<a id="method-capi_6a5b88abb3794986"></a>
## `decimal32IsCanonical`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const decimal32 *` | Параметр исходного C-объявления. |

```c
uint32_t decimal32IsCanonical ( const decimal32 * )
```

Утилиты, зависящие от format

**Native result:** `uint32_t`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decimal32IsCanonical(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decimal32.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal32.h#L77) · [decimal32.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal32.h#L78)


<a id="method-capi_1a14a53fe85953cb"></a>
## `decimal32ToEngString`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const decimal32 *` | Параметр исходного C-объявления. |
| `arg2` | `char *` | Параметр исходного C-объявления. |

```c
char * decimal32ToEngString ( const decimal32 * , char * )
```

**Native result:** `char *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decimal32ToEngString(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decimal32.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal32.h#L70)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8efa091a8ee2e453"></a>
## `decimal32ToNumber`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const decimal32 *` | Параметр исходного C-объявления. |
| `arg2` | `decNumber *` | Параметр исходного C-объявления. |

```c
decNumber * decimal32ToNumber ( const decimal32 * , decNumber * )
```

**Native result:** `decNumber *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decimal32ToNumber(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decimal32.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal32.h#L75)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c2831c7d932e9b11"></a>
## `decimal32ToString`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const decimal32 *` | Параметр исходного C-объявления. |
| `arg2` | `char *` | Параметр исходного C-объявления. |

```c
char * decimal32ToString ( const decimal32 * , char * )
```

**Native result:** `char *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decimal32ToString(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decimal32.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal32.h#L69)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f744584c0028e24c"></a>
## `decimal64Canonical`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decimal64 *` | Параметр исходного C-объявления. |
| `arg2` | `const decimal64 *` | Параметр исходного C-объявления. |

```c
decimal64 * decimal64Canonical ( decimal64 * , const decimal64 * )
```

**Native result:** `decimal64 *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decimal64Canonical(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decimal64.h:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal64.h#L81)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4aafd1953b532f3b"></a>
## `decimal64FromNumber`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decimal64 *` | Параметр исходного C-объявления. |
| `arg2` | `const decNumber *` | Параметр исходного C-объявления. |
| `arg3` | `decContext *` | Параметр исходного C-объявления. |

```c
decimal64 * decimal64FromNumber ( decimal64 * , const decNumber * , decContext * )
```

Преобразования decNumber

**Native result:** `decimal64 *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decimal64FromNumber(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decimal64.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal64.h#L74) · [decimal64.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal64.h#L75)


<a id="method-capi_9dbe4699655c028c"></a>
## `decimal64FromString`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `decimal64 *` | Параметр исходного C-объявления. |
| `arg2` | `const char *` | Параметр исходного C-объявления. |
| `arg3` | `decContext *` | Параметр исходного C-объявления. |

```c
decimal64 * decimal64FromString ( decimal64 * , const char * , decContext * )
```

Преобразования string

**Native result:** `decimal64 *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decimal64FromString(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decimal64.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal64.h#L69) · [decimal64.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal64.h#L70)


<a id="method-capi_9c772766a00cc46f"></a>
## `decimal64IsCanonical`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const decimal64 *` | Параметр исходного C-объявления. |

```c
uint32_t decimal64IsCanonical ( const decimal64 * )
```

Утилиты, зависящие от format

**Native result:** `uint32_t`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decimal64IsCanonical(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decimal64.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal64.h#L79) · [decimal64.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal64.h#L80)


<a id="method-capi_bcceacd8f4e689f9"></a>
## `decimal64ToEngString`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const decimal64 *` | Параметр исходного C-объявления. |
| `arg2` | `char *` | Параметр исходного C-объявления. |

```c
char * decimal64ToEngString ( const decimal64 * , char * )
```

**Native result:** `char *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decimal64ToEngString(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decimal64.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal64.h#L72)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2a15a16da9f5038a"></a>
## `decimal64ToNumber`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const decimal64 *` | Параметр исходного C-объявления. |
| `arg2` | `decNumber *` | Параметр исходного C-объявления. |

```c
decNumber * decimal64ToNumber ( const decimal64 * , decNumber * )
```

**Native result:** `decNumber *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decimal64ToNumber(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decimal64.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal64.h#L77)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f18520962ce3fbbc"></a>
## `decimal64ToString`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const decimal64 *` | Параметр исходного C-объявления. |
| `arg2` | `char *` | Параметр исходного C-объявления. |

```c
char * decimal64ToString ( const decimal64 * , char * )
```

**Native result:** `char *`.

**Форма вызова:**

```lm2
number\decimal\decnumber\decimal64ToString(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [decimal64.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/decnumber/decimal64.h#L71)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.
