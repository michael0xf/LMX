# tensors:utensil — справка по методам

Закреплённая версия исходников: `pinned upstream snapshot 2026-07-13`. Лицензия: Apache-2.0.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

<a id="method-capi_e871f22b6286960e"></a>
## `ew_add`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `out` | `float *` | Параметр исходного C-объявления. |
| `a` | `const float *` | Параметр исходного C-объявления. |
| `b` | `const float *` | Параметр исходного C-объявления. |
| `n` | `int` | Параметр исходного C-объявления. |

```c
static void ew_add ( float * out , const float * a , const float * b , int n )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Native result:** `void`.

**Форма вызова:**

```lm2
tensor\utensil\ew_add(out := input_out; a := input_a; b := input_b; n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:1155](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1155) · [utensil.h:1155](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1155)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_085c65e734954d94"></a>
## `ew_binary`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `ut_tensor *` | Параметр исходного C-объявления. |
| `b` | `ut_tensor *` | Параметр исходного C-объявления. |
| `kern` | `const char *` | Параметр исходного C-объявления. |
| `fn` | `void ( * ) ( float * , const float * , const float * , int )` | Параметр исходного C-объявления. |

```c
static ut_tensor * ew_binary ( ut_tensor * a , ut_tensor * b , const char * kern , void ( * fn ) ( float * , const float * , const float * , int ) )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Native result:** `ut_tensor *`.

**Форма вызова:**

```lm2
tensor\utensil\ew_binary(a := input_a; b := input_b; kern := input_kern; fn := input_fn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:1182](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1182) · [utensil.h:1182](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1182)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4fd522c4c1c363b1"></a>
## `ew_div`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `out` | `float *` | Параметр исходного C-объявления. |
| `a` | `const float *` | Параметр исходного C-объявления. |
| `b` | `const float *` | Параметр исходного C-объявления. |
| `n` | `int` | Параметр исходного C-объявления. |

```c
static void ew_div ( float * out , const float * a , const float * b , int n )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Native result:** `void`.

**Форма вызова:**

```lm2
tensor\utensil\ew_div(out := input_out; a := input_a; b := input_b; n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:1164](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1164) · [utensil.h:1164](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1164)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6dd67b0735212499"></a>
## `ew_exp`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `out` | `float *` | Параметр исходного C-объявления. |
| `a` | `const float *` | Параметр исходного C-объявления. |
| `n` | `int` | Параметр исходного C-объявления. |

```c
static void ew_exp ( float * out , const float * a , int n )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Native result:** `void`.

**Форма вызова:**

```lm2
tensor\utensil\ew_exp(out := input_out; a := input_a; n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:1134](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1134) · [utensil.h:1134](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1134)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_865df414a4cd29bf"></a>
## `ew_hardsigmoid`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `out` | `float *` | Параметр исходного C-объявления. |
| `a` | `const float *` | Параметр исходного C-объявления. |
| `n` | `int` | Параметр исходного C-объявления. |

```c
static void ew_hardsigmoid ( float * out , const float * a , int n )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Native result:** `void`.

**Форма вызова:**

```lm2
tensor\utensil\ew_hardsigmoid(out := input_out; a := input_a; n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:1149](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1149) · [utensil.h:1149](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1149)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2d6ff3fb9a1a2678"></a>
## `ew_hardswish`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `out` | `float *` | Параметр исходного C-объявления. |
| `a` | `const float *` | Параметр исходного C-объявления. |
| `n` | `int` | Параметр исходного C-объявления. |

```c
static void ew_hardswish ( float * out , const float * a , int n )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Native result:** `void`.

**Форма вызова:**

```lm2
tensor\utensil\ew_hardswish(out := input_out; a := input_a; n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:1152](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1152) · [utensil.h:1152](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1152)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_02ce32afc8026286"></a>
## `ew_mul`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `out` | `float *` | Параметр исходного C-объявления. |
| `a` | `const float *` | Параметр исходного C-объявления. |
| `b` | `const float *` | Параметр исходного C-объявления. |
| `n` | `int` | Параметр исходного C-объявления. |

```c
static void ew_mul ( float * out , const float * a , const float * b , int n )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Native result:** `void`.

**Форма вызова:**

```lm2
tensor\utensil\ew_mul(out := input_out; a := input_a; b := input_b; n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:1161](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1161) · [utensil.h:1161](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1161)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_267b0ee571ca14e8"></a>
## `ew_neg`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `out` | `float *` | Параметр исходного C-объявления. |
| `a` | `const float *` | Параметр исходного C-объявления. |
| `n` | `int` | Параметр исходного C-объявления. |

```c
static void ew_neg ( float * out , const float * a , int n )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Native result:** `void`.

**Форма вызова:**

```lm2
tensor\utensil\ew_neg(out := input_out; a := input_a; n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:1131](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1131) · [utensil.h:1131](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1131)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cc68fae88512fecc"></a>
## `ew_relu`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `out` | `float *` | Параметр исходного C-объявления. |
| `a` | `const float *` | Параметр исходного C-объявления. |
| `n` | `int` | Параметр исходного C-объявления. |

```c
static void ew_relu ( float * out , const float * a , int n )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Native result:** `void`.

**Форма вызова:**

```lm2
tensor\utensil\ew_relu(out := input_out; a := input_a; n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:1143](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1143) · [utensil.h:1143](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1143)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0ad7f5b083f9a609"></a>
## `ew_relu6`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `out` | `float *` | Параметр исходного C-объявления. |
| `a` | `const float *` | Параметр исходного C-объявления. |
| `n` | `int` | Параметр исходного C-объявления. |

```c
static void ew_relu6 ( float * out , const float * a , int n )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Native result:** `void`.

**Форма вызова:**

```lm2
tensor\utensil\ew_relu6(out := input_out; a := input_a; n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:1146](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1146) · [utensil.h:1146](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1146)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0c60b894c8c18922"></a>
## `ew_sigmoid`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `out` | `float *` | Параметр исходного C-объявления. |
| `a` | `const float *` | Параметр исходного C-объявления. |
| `n` | `int` | Параметр исходного C-объявления. |

```c
static void ew_sigmoid ( float * out , const float * a , int n )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Native result:** `void`.

**Форма вызова:**

```lm2
tensor\utensil\ew_sigmoid(out := input_out; a := input_a; n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:1137](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1137) · [utensil.h:1137](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1137)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6f1f2850407cd481"></a>
## `ew_sub`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `out` | `float *` | Параметр исходного C-объявления. |
| `a` | `const float *` | Параметр исходного C-объявления. |
| `b` | `const float *` | Параметр исходного C-объявления. |
| `n` | `int` | Параметр исходного C-объявления. |

```c
static void ew_sub ( float * out , const float * a , const float * b , int n )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Native result:** `void`.

**Форма вызова:**

```lm2
tensor\utensil\ew_sub(out := input_out; a := input_a; b := input_b; n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:1158](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1158) · [utensil.h:1158](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1158)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c105a1a0a4fdc4f8"></a>
## `ew_tanh`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `out` | `float *` | Параметр исходного C-объявления. |
| `a` | `const float *` | Параметр исходного C-объявления. |
| `n` | `int` | Параметр исходного C-объявления. |

```c
static void ew_tanh ( float * out , const float * a , int n )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Native result:** `void`.

**Форма вызова:**

```lm2
tensor\utensil\ew_tanh(out := input_out; a := input_a; n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:1140](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1140) · [utensil.h:1140](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1140)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2b46ff4a774d494d"></a>
## `ew_unary`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `ut_tensor *` | Параметр исходного C-объявления. |
| `kern` | `const char *` | Параметр исходного C-объявления. |
| `fn` | `void ( * ) ( float * , const float * , int )` | Параметр исходного C-объявления. |

```c
static ut_tensor * ew_unary ( ut_tensor * a , const char * kern , void ( * fn ) ( float * , const float * , int ) )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Native result:** `ut_tensor *`.

**Форма вызова:**

```lm2
tensor\utensil\ew_unary(a := input_a; kern := input_kern; fn := input_fn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:1167](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1167) · [utensil.h:1167](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1167)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0b91f3608b77d01b"></a>
## `gemm`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `const float *` | Параметр исходного C-объявления. |
| `b` | `const float *` | Параметр исходного C-объявления. |
| `c` | `float *` | Параметр исходного C-объявления. |
| `m` | `int` | Параметр исходного C-объявления. |
| `n` | `int` | Параметр исходного C-объявления. |
| `k` | `int` | Параметр исходного C-объявления. |
| `ta` | `bool` | Параметр исходного C-объявления. |
| `tb` | `bool` | Параметр исходного C-объявления. |

```c
static void gemm ( const float * a , const float * b , float * c , int m , int n , int k , bool ta , bool tb )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Native result:** `void`.

**Форма вызова:**

```lm2
tensor\utensil\gemm(a := input_a; b := input_b; c := input_c; m := input_m; n := input_n; k := input_k; ta := input_ta; tb := input_tb)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:1235](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1235) · [utensil.h:1235](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1235)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e73600adbdf136ec"></a>
## `ut_adam_alloc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `params` | `ut_tensor * *` | Параметр исходного C-объявления. |
| `n` | `int` | Параметр исходного C-объявления. |
| `lr` | `float` | Параметр исходного C-объявления. |
| `beta1` | `float` | Параметр исходного C-объявления. |
| `beta2` | `float` | Параметр исходного C-объявления. |
| `eps` | `float` | Параметр исходного C-объявления. |
| `wd` | `float` | Параметр исходного C-объявления. |

```c
ut_adam ut_adam_alloc ( ut_tensor * * params , int n , float lr , float beta1 , float beta2 , float eps , float wd )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Native result:** `ut_adam`.

**Форма вызова:**

```lm2
tensor\utensil\ut_adam_alloc(params := input_params; n := input_n; lr := input_lr; beta1 := input_beta1; beta2 := input_beta2; eps := input_eps; wd := input_wd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:2879](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2879) · [utensil.h:2879](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2879)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_aa9ef598a469c5a3"></a>
## `ut_adam_free`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `o` | `ut_adam *` | Параметр исходного C-объявления. |

```c
void ut_adam_free ( ut_adam * o )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Native result:** `void`.

**Форма вызова:**

```lm2
tensor\utensil\ut_adam_free(o := input_o)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:2924](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2924) · [utensil.h:2924](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2924)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9e39a0f2c0dd62a4"></a>
## `ut_adam_step`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `o` | `ut_adam *` | Параметр исходного C-объявления. |
| `clip` | `float` | Параметр исходного C-объявления. |

```c
void ut_adam_step ( ut_adam * o , float clip )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Native result:** `void`.

**Форма вызова:**

```lm2
tensor\utensil\ut_adam_step(o := input_o; clip := input_clip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:2898](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2898) · [utensil.h:2898](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2898)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_52be36968b5e4ae4"></a>
## `ut_add`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `ut_tensor *` | Параметр исходного C-объявления. |
| `b` | `ut_tensor *` | Параметр исходного C-объявления. |

```c
ut_tensor * ut_add ( ut_tensor * a , ut_tensor * b )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Native result:** `ut_tensor *`.

**Форма вызова:**

```lm2
tensor\utensil\ut_add(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:1209](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1209) · [utensil.h:1209](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1209)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_59c8723362d40f5e"></a>
## `ut_alloc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ndim` | `int` | Параметр исходного C-объявления. |
| `dim` | `const int *` | Параметр исходного C-объявления. |
| `dev` | `ut_dev` | Параметр исходного C-объявления. |

```c
ut_tensor * ut_alloc ( int ndim , const int * dim , ut_dev dev )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Native result:** `ut_tensor *`.

**Форма вызова:**

```lm2
tensor\utensil\ut_alloc(ndim := input_ndim; dim := input_dim; dev := input_dev)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:993](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L993) · [utensil.h:993](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L993)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_34f7cef6fb928adb"></a>
## `ut_avgpool2d`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `ut_tensor *` | [N,C,H,W] -> [N,C,Ho,Wo], среднее значение для каждого окна kh x kw на канал |
| `kh` | `int` | Параметр исходного C-объявления. |
| `kw` | `int` | Параметр исходного C-объявления. |
| `stride` | `int` | Параметр исходного C-объявления. |
| `pad` | `int` | Параметр исходного C-объявления. |

```c
ut_tensor * ut_avgpool2d ( ut_tensor * x , int kh , int kw , int stride , int pad )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

(заполнение считается нулевым, что соответствует count_include_pad = True по умолчанию PyTorch)

**Native result:** `ut_tensor *`.

**Форма вызова:**

```lm2
tensor\utensil\ut_avgpool2d(x := input_x; kh := input_kh; kw := input_kw; stride := input_stride; pad := input_pad)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:2689](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2689) · [utensil.h:2691](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2691) · [utensil.h:2691](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2691)


<a id="method-capi_4da17210055bc61b"></a>
## `ut_avgpool2d_backward`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `grad_out` | `ut_tensor *` | Параметр исходного C-объявления. |
| `N` | `int` | Параметр исходного C-объявления. |
| `C` | `int` | Параметр исходного C-объявления. |
| `H` | `int` | Параметр исходного C-объявления. |
| `W` | `int` | Параметр исходного C-объявления. |
| `kh` | `int` | Параметр исходного C-объявления. |
| `kw` | `int` | Параметр исходного C-объявления. |
| `stride` | `int` | Параметр исходного C-объявления. |
| `pad` | `int` | Параметр исходного C-объявления. |

```c
ut_tensor * ut_avgpool2d_backward ( ut_tensor * grad_out , int N , int C , int H , int W , int kh , int kw , int stride , int pad )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Native result:** `ut_tensor *`.

**Форма вызова:**

```lm2
tensor\utensil\ut_avgpool2d_backward(grad_out := input_grad_out; N := input_N; C := input_C; H := input_H; W := input_W; kh := input_kh; kw := input_kw; stride := input_stride; pad := input_pad)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:2713](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2713) · [utensil.h:2713](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2713)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9455cd4b18870b14"></a>
## `ut_batchnorm2d_alloc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `int` | Параметр исходного C-объявления. |
| `dev` | `ut_dev` | Параметр исходного C-объявления. |

```c
ut_batchnorm2d ut_batchnorm2d_alloc ( int c , ut_dev dev )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Native result:** `ut_batchnorm2d`.

**Форма вызова:**

```lm2
tensor\utensil\ut_batchnorm2d_alloc(c := input_c; dev := input_dev)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:2373](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2373) · [utensil.h:2373](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2373)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_95f7ded0bddf847a"></a>
## `ut_batchnorm2d_backward`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `l` | `ut_batchnorm2d *` | Параметр исходного C-объявления. |
| `cache` | `ut_batchnorm2d_cache *` | Параметр исходного C-объявления. |
| `grad_out` | `ut_tensor *` | Параметр исходного C-объявления. |
| `dW` | `ut_tensor *` | Параметр исходного C-объявления. |
| `db` | `ut_tensor *` | Параметр исходного C-объявления. |

```c
ut_tensor * ut_batchnorm2d_backward ( ut_batchnorm2d * l , ut_batchnorm2d_cache * cache , ut_tensor * grad_out , ut_tensor * dW , ut_tensor * db )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Native result:** `ut_tensor *`.

**Форма вызова:**

```lm2
tensor\utensil\ut_batchnorm2d_backward(l := input_l; cache := input_cache; grad_out := input_grad_out; dW := input_dW; db := input_db)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:2497](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2497) · [utensil.h:2497](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2497)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9e0f2c10238c9127"></a>
## `ut_batchnorm2d_cache_free`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `ut_batchnorm2d_cache *` | Параметр исходного C-объявления. |

```c
void ut_batchnorm2d_cache_free ( ut_batchnorm2d_cache * c )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Native result:** `void`.

**Форма вызова:**

```lm2
tensor\utensil\ut_batchnorm2d_cache_free(c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:2573](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2573) · [utensil.h:2573](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2573)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1b32303707fde3df"></a>
## `ut_batchnorm2d_forward`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `l` | `ut_batchnorm2d *` | Параметр исходного C-объявления. |
| `x` | `ut_tensor *` | [N,C,H,W] — нормализует каждый канал по N,H,W. Training=true использует пакетный режим |
| `training` | `bool` | Параметр исходного C-объявления. |
| `cache` | `ut_batchnorm2d_cache *` | Параметр исходного C-объявления. |

```c
ut_tensor * ut_batchnorm2d_forward ( ut_batchnorm2d * l , ut_tensor * x , bool training , ut_batchnorm2d_cache * cache )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

stats and update running_mean/running_var (EMA); training=false вместо этого нормализуется с текущей статистикой (оценка/вывод), что соответствует nn.BatchNorm2d.

**Native result:** `ut_tensor *`.

**Форма вызова:**

```lm2
tensor\utensil\ut_batchnorm2d_forward(l := input_l; x := input_x; training := input_training; cache := input_cache)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:2389](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2389) · [utensil.h:2392](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2392) · [utensil.h:2392](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2392)


<a id="method-capi_92d0513e387a6138"></a>
## `ut_batchnorm2d_free`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `l` | `ut_batchnorm2d *` | Параметр исходного C-объявления. |

```c
void ut_batchnorm2d_free ( ut_batchnorm2d * l )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Native result:** `void`.

**Форма вызова:**

```lm2
tensor\utensil\ut_batchnorm2d_free(l := input_l)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:2577](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2577) · [utensil.h:2577](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2577)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8dbff3b9f9b59fd7"></a>
## `ut_clone`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `t` | `ut_tensor *` | Параметр исходного C-объявления. |

```c
ut_tensor * ut_clone ( ut_tensor * t )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Native result:** `ut_tensor *`.

**Форма вызова:**

```lm2
tensor\utensil\ut_clone(t := input_t)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:1027](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1027) · [utensil.h:1027](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1027)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ee8ebacd9ad53d8f"></a>
## `ut_col2im`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `col` | `ut_tensor *` | Параметр исходного C-объявления. |
| `N` | `int` | Параметр исходного C-объявления. |
| `C` | `int` | Параметр исходного C-объявления. |
| `H` | `int` | Параметр исходного C-объявления. |
| `W` | `int` | Параметр исходного C-объявления. |
| `kh` | `int` | Параметр исходного C-объявления. |
| `kw` | `int` | Параметр исходного C-объявления. |
| `stride` | `int` | Параметр исходного C-объявления. |
| `pad` | `int` | Параметр исходного C-объявления. |

```c
ut_tensor * ut_col2im ( ut_tensor * col , int N , int C , int H , int W , int kh , int kw , int stride , int pad )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Native result:** `ut_tensor *`.

**Форма вызова:**

```lm2
tensor\utensil\ut_col2im(col := input_col; N := input_N; C := input_C; H := input_H; W := input_W; kh := input_kh; kw := input_kw; stride := input_stride; pad := input_pad)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:1636](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1636) · [utensil.h:1636](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1636)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_557e3be547b1ed3f"></a>
## `ut_conv1d_alloc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `in_c` | `int` | Параметр исходного C-объявления. |
| `out_c` | `int` | Параметр исходного C-объявления. |
| `kw` | `int` | Параметр исходного C-объявления. |
| `stride` | `int` | Параметр исходного C-объявления. |
| `pad` | `int` | Параметр исходного C-объявления. |
| `bias` | `bool` | Параметр исходного C-объявления. |
| `dev` | `ut_dev` | Параметр исходного C-объявления. |

```c
ut_conv1d ut_conv1d_alloc ( int in_c , int out_c , int kw , int stride , int pad , bool bias , ut_dev dev )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Native result:** `ut_conv1d`.

**Форма вызова:**

```lm2
tensor\utensil\ut_conv1d_alloc(in_c := input_in_c; out_c := input_out_c; kw := input_kw; stride := input_stride; pad := input_pad; bias := input_bias; dev := input_dev)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:1676](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1676) · [utensil.h:1676](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1676)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8b44ac173c4d995f"></a>
## `ut_conv1d_backward`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `l` | `ut_conv1d *` | Параметр исходного C-объявления. |
| `cache` | `ut_conv1d_cache *` | Параметр исходного C-объявления. |
| `grad_out` | `ut_tensor *` | Параметр исходного C-объявления. |
| `dW` | `ut_tensor *` | Параметр исходного C-объявления. |
| `db` | `ut_tensor *` | Параметр исходного C-объявления. |

```c
ut_tensor * ut_conv1d_backward ( ut_conv1d * l , ut_conv1d_cache * cache , ut_tensor * grad_out , ut_tensor * dW , ut_tensor * db )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Native result:** `ut_tensor *`.

**Форма вызова:**

```lm2
tensor\utensil\ut_conv1d_backward(l := input_l; cache := input_cache; grad_out := input_grad_out; dW := input_dW; db := input_db)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:1723](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1723) · [utensil.h:1723](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1723)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0d8abb8b15a44573"></a>
## `ut_conv1d_cache_free`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `ut_conv1d_cache *` | Параметр исходного C-объявления. |

```c
void ut_conv1d_cache_free ( ut_conv1d_cache * c )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Native result:** `void`.

**Форма вызова:**

```lm2
tensor\utensil\ut_conv1d_cache_free(c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:1768](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1768) · [utensil.h:1768](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1768)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3eddd40cbd8da0e2"></a>
## `ut_conv1d_forward`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `l` | `ut_conv1d *` | Параметр исходного C-объявления. |
| `x` | `ut_tensor *` | [N, C, L] — рассматривать как [N, C, 1, L] для conv2d im2col |
| `cache` | `ut_conv1d_cache *` | Параметр исходного C-объявления. |

```c
ut_tensor * ut_conv1d_forward ( ut_conv1d * l , ut_tensor * x , ut_conv1d_cache * cache )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Native result:** `ut_tensor *`.

**Форма вызова:**

```lm2
tensor\utensil\ut_conv1d_forward(l := input_l; x := input_x; cache := input_cache)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:1684](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1684) · [utensil.h:1685](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1685) · [utensil.h:1685](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1685)


<a id="method-capi_47ec9aefa7976e52"></a>
## `ut_conv1d_free`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `l` | `ut_conv1d *` | Параметр исходного C-объявления. |

```c
void ut_conv1d_free ( ut_conv1d * l )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Native result:** `void`.

**Форма вызова:**

```lm2
tensor\utensil\ut_conv1d_free(l := input_l)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:1772](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1772) · [utensil.h:1772](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1772)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fe64cd1b5f868859"></a>
## `ut_conv2d_alloc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `in_c` | `int` | Параметр исходного C-объявления. |
| `out_c` | `int` | Параметр исходного C-объявления. |
| `kh` | `int` | Параметр исходного C-объявления. |
| `kw` | `int` | Параметр исходного C-объявления. |
| `stride` | `int` | Параметр исходного C-объявления. |
| `pad` | `int` | Параметр исходного C-объявления. |
| `bias` | `bool` | Параметр исходного C-объявления. |
| `dev` | `ut_dev` | Параметр исходного C-объявления. |

```c
ut_conv2d ut_conv2d_alloc ( int in_c , int out_c , int kh , int kw , int stride , int pad , bool bias , ut_dev dev )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Native result:** `ut_conv2d`.

**Форма вызова:**

```lm2
tensor\utensil\ut_conv2d_alloc(in_c := input_in_c; out_c := input_out_c; kh := input_kh; kw := input_kw; stride := input_stride; pad := input_pad; bias := input_bias; dev := input_dev)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:2023](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2023) · [utensil.h:2023](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2023)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_502e0fcc8455fd43"></a>
## `ut_conv2d_backward`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `l` | `ut_conv2d *` | Параметр исходного C-объявления. |
| `cache` | `ut_conv2d_cache *` | Параметр исходного C-объявления. |
| `grad_out` | `ut_tensor *` | Параметр исходного C-объявления. |
| `dW` | `ut_tensor *` | Параметр исходного C-объявления. |
| `db` | `ut_tensor *` | Параметр исходного C-объявления. |

```c
ut_tensor * ut_conv2d_backward ( ut_conv2d * l , ut_conv2d_cache * cache , ut_tensor * grad_out , ut_tensor * dW , ut_tensor * db )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Native result:** `ut_tensor *`.

**Форма вызова:**

```lm2
tensor\utensil\ut_conv2d_backward(l := input_l; cache := input_cache; grad_out := input_grad_out; dW := input_dW; db := input_db)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:2110](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2110) · [utensil.h:2110](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2110)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_420418002bd240ae"></a>
## `ut_conv2d_cache_free`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `ut_conv2d_cache *` | Параметр исходного C-объявления. |

```c
void ut_conv2d_cache_free ( ut_conv2d_cache * c )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Native result:** `void`.

**Форма вызова:**

```lm2
tensor\utensil\ut_conv2d_cache_free(c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:2196](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2196) · [utensil.h:2196](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2196)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b77568783e1ab562"></a>
## `ut_conv2d_forward`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `l` | `ut_conv2d *` | Параметр исходного C-объявления. |
| `x` | `ut_tensor *` | [Н, in_c, Ч, Ш] |
| `cache` | `ut_conv2d_cache *` | Параметр исходного C-объявления. |

```c
ut_tensor * ut_conv2d_forward ( ut_conv2d * l , ut_tensor * x , ut_conv2d_cache * cache )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Native result:** `ut_tensor *`.

**Форма вызова:**

```lm2
tensor\utensil\ut_conv2d_forward(l := input_l; x := input_x; cache := input_cache)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:2032](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2032) · [utensil.h:2033](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2033) · [utensil.h:2033](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2033)


<a id="method-capi_7ec4c9b337a87d2c"></a>
## `ut_conv2d_free`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `l` | `ut_conv2d *` | Параметр исходного C-объявления. |

```c
void ut_conv2d_free ( ut_conv2d * l )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Native result:** `void`.

**Форма вызова:**

```lm2
tensor\utensil\ut_conv2d_free(l := input_l)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:2201](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2201) · [utensil.h:2201](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2201)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_856e80e7a2f7330e"></a>
## `ut_cross_entropy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `logits` | `ut_tensor *` | Параметр исходного C-объявления. |
| `labels` | `const int *` | Параметр исходного C-объявления. |
| `grad_in` | `ut_tensor *` | Параметр исходного C-объявления. |

```c
float ut_cross_entropy ( ut_tensor * logits , const int * labels , ut_tensor * grad_in )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Native result:** `float`.

**Форма вызова:**

```lm2
tensor\utensil\ut_cross_entropy(logits := input_logits; labels := input_labels; grad_in := input_grad_in)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:2784](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2784) · [utensil.h:2784](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2784)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_45efe6caa18951e8"></a>
## `ut_div`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `ut_tensor *` | Параметр исходного C-объявления. |
| `b` | `ut_tensor *` | Параметр исходного C-объявления. |

```c
ut_tensor * ut_div ( ut_tensor * a , ut_tensor * b )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Native result:** `ut_tensor *`.

**Форма вызова:**

```lm2
tensor\utensil\ut_div(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:1212](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1212) · [utensil.h:1212](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1212)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_118ec78122f0629f"></a>
## `ut_dwconv2d_alloc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `int` | Параметр исходного C-объявления. |
| `kh` | `int` | Параметр исходного C-объявления. |
| `kw` | `int` | Параметр исходного C-объявления. |
| `stride` | `int` | Параметр исходного C-объявления. |
| `pad` | `int` | Параметр исходного C-объявления. |
| `bias` | `bool` | Параметр исходного C-объявления. |
| `dev` | `ut_dev` | Параметр исходного C-объявления. |

```c
ut_dwconv2d ut_dwconv2d_alloc ( int c , int kh , int kw , int stride , int pad , bool bias , ut_dev dev )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Native result:** `ut_dwconv2d`.

**Форма вызова:**

```lm2
tensor\utensil\ut_dwconv2d_alloc(c := input_c; kh := input_kh; kw := input_kw; stride := input_stride; pad := input_pad; bias := input_bias; dev := input_dev)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:2213](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2213) · [utensil.h:2213](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2213)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4d4dbabf530717a9"></a>
## `ut_dwconv2d_backward`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `l` | `ut_dwconv2d *` | Параметр исходного C-объявления. |
| `cache` | `ut_dwconv2d_cache *` | Параметр исходного C-объявления. |
| `grad_out` | `ut_tensor *` | Параметр исходного C-объявления. |
| `dW` | `ut_tensor *` | Параметр исходного C-объявления. |
| `db` | `ut_tensor *` | Параметр исходного C-объявления. |

```c
ut_tensor * ut_dwconv2d_backward ( ut_dwconv2d * l , ut_dwconv2d_cache * cache , ut_tensor * grad_out , ut_tensor * dW , ut_tensor * db )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Native result:** `ut_tensor *`.

**Форма вызова:**

```lm2
tensor\utensil\ut_dwconv2d_backward(l := input_l; cache := input_cache; grad_out := input_grad_out; dW := input_dW; db := input_db)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:2283](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2283) · [utensil.h:2283](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2283)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cfc95059a5a34f0b"></a>
## `ut_dwconv2d_cache_free`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `ut_dwconv2d_cache *` | Параметр исходного C-объявления. |

```c
void ut_dwconv2d_cache_free ( ut_dwconv2d_cache * c )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Native result:** `void`.

**Форма вызова:**

```lm2
tensor\utensil\ut_dwconv2d_cache_free(c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:2361](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2361) · [utensil.h:2361](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2361)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fcf75e38df77fecc"></a>
## `ut_dwconv2d_forward`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `l` | `ut_dwconv2d *` | Параметр исходного C-объявления. |
| `x` | `ut_tensor *` | [N,C,H,W] -> [N,C,Ho,Wo], каждый канал свернут со своим собственным kh x kw |
| `cache` | `ut_dwconv2d_cache *` | Параметр исходного C-объявления. |

```c
ut_tensor * ut_dwconv2d_forward ( ut_dwconv2d * l , ut_tensor * x , ut_dwconv2d_cache * cache )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

фильтр (без межканального смешивания) — половина по глубине разделяемого по глубине преобразования; затем введите 1x1 ut_conv2d для поточечной половины.

**Native result:** `ut_tensor *`.

**Форма вызова:**

```lm2
tensor\utensil\ut_dwconv2d_forward(l := input_l; x := input_x; cache := input_cache)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:2221](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2221) · [utensil.h:2224](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2224) · [utensil.h:2224](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2224)


<a id="method-capi_e9fd67eabb07f27e"></a>
## `ut_dwconv2d_free`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `l` | `ut_dwconv2d *` | Параметр исходного C-объявления. |

```c
void ut_dwconv2d_free ( ut_dwconv2d * l )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Native result:** `void`.

**Форма вызова:**

```lm2
tensor\utensil\ut_dwconv2d_free(l := input_l)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:2365](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2365) · [utensil.h:2365](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2365)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f00218bf6cf6b71e"></a>
## `ut_exp`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `ut_tensor *` | Параметр исходного C-объявления. |

```c
ut_tensor * ut_exp ( ut_tensor * a )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Native result:** `ut_tensor *`.

**Форма вызова:**

```lm2
tensor\utensil\ut_exp(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:1202](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1202) · [utensil.h:1202](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1202)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_14e57780f153cdb9"></a>
## `ut_free`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `t` | `ut_tensor *` | Параметр исходного C-объявления. |

```c
void ut_free ( ut_tensor * t )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Native result:** `void`.

**Форма вызова:**

```lm2
tensor\utensil\ut_free(t := input_t)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:1035](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1035) · [utensil.h:1035](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1035)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9c43ada477b4cb96"></a>
## `ut_from_data`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ndim` | `int` | Параметр исходного C-объявления. |
| `dim` | `const int *` | Параметр исходного C-объявления. |
| `data` | `const float *` | Параметр исходного C-объявления. |
| `dev` | `ut_dev` | Параметр исходного C-объявления. |

```c
ut_tensor * ut_from_data ( int ndim , const int * dim , const float * data , ut_dev dev )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Native result:** `ut_tensor *`.

**Форма вызова:**

```lm2
tensor\utensil\ut_from_data(ndim := input_ndim; dim := input_dim; data := input_data; dev := input_dev)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:1020](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1020) · [utensil.h:1020](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1020)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5c1951294be48454"></a>
## `ut_global_avgpool2d`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `ut_tensor *` | [N,C,H,W] -> [N,C], усредняя каждый канал по H,W. Нет cache: назад |

```c
ut_tensor * ut_global_avgpool2d ( ut_tensor * x )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

===================================================== Пулинг ====================================================

нужны только H,W, которые у вызывающего объекта уже есть из собственной формы x.

**Native result:** `ut_tensor *`.

**Форма вызова:**

```lm2
tensor\utensil\ut_global_avgpool2d(x := input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:2582](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2582) · [utensil.h:2588](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2588) · [utensil.h:2588](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2588)


<a id="method-capi_9c242de238dfd36b"></a>
## `ut_global_avgpool2d_backward`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `grad_out` | `ut_tensor *` | Параметр исходного C-объявления. |
| `H` | `int` | Параметр исходного C-объявления. |
| `W` | `int` | Параметр исходного C-объявления. |

```c
ut_tensor * ut_global_avgpool2d_backward ( ut_tensor * grad_out , int H , int W )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Native result:** `ut_tensor *`.

**Форма вызова:**

```lm2
tensor\utensil\ut_global_avgpool2d_backward(grad_out := input_grad_out; H := input_H; W := input_W)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:2615](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2615) · [utensil.h:2615](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2615)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ba790c753ff5b3f2"></a>
## `ut_hardsigmoid`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `ut_tensor *` | Параметр исходного C-объявления. |

```c
ut_tensor * ut_hardsigmoid ( ut_tensor * a )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Native result:** `ut_tensor *`.

**Форма вызова:**

```lm2
tensor\utensil\ut_hardsigmoid(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:1207](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1207) · [utensil.h:1207](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1207)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e65bfe2bdcff6716"></a>
## `ut_hardswish`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `ut_tensor *` | Параметр исходного C-объявления. |

```c
ut_tensor * ut_hardswish ( ut_tensor * a )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Native result:** `ut_tensor *`.

**Форма вызова:**

```lm2
tensor\utensil\ut_hardswish(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:1208](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1208) · [utensil.h:1208](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1208)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_671ce4019116b561"></a>
## `ut_im2col`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `ut_tensor *` | Параметр исходного C-объявления. |
| `kh` | `int` | Параметр исходного C-объявления. |
| `kw` | `int` | Параметр исходного C-объявления. |
| `stride` | `int` | Параметр исходного C-объявления. |
| `pad` | `int` | Параметр исходного C-объявления. |

```c
ut_tensor * ut_im2col ( ut_tensor * x , int kh , int kw , int stride , int pad )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Native result:** `ut_tensor *`.

**Форма вызова:**

```lm2
tensor\utensil\ut_im2col(x := input_x; kh := input_kh; kw := input_kw; stride := input_stride; pad := input_pad)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:1598](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1598) · [utensil.h:1598](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1598)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_14388960473b2af6"></a>
## `ut_index`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `ut_shape` | Параметр исходного C-объявления. |
| `idx` | `const int *` | Параметр исходного C-объявления. |

```c
int ut_index ( ut_shape s , const int * idx )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Native result:** `int`.

**Форма вызова:**

```lm2
tensor\utensil\ut_index(s := input_s; idx := input_idx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:938](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L938) · [utensil.h:938](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L938)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8149f5151d020171"></a>
## `ut_layernorm_alloc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `d` | `int` | Параметр исходного C-объявления. |
| `dev` | `ut_dev` | Параметр исходного C-объявления. |

```c
ut_layernorm ut_layernorm_alloc ( int d , ut_dev dev )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Native result:** `ut_layernorm`.

**Форма вызова:**

```lm2
tensor\utensil\ut_layernorm_alloc(d := input_d; dev := input_dev)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:1430](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1430) · [utensil.h:1430](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1430)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2c490674af9c2e3a"></a>
## `ut_layernorm_backward`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `l` | `ut_layernorm *` | Параметр исходного C-объявления. |
| `cache` | `ut_layernorm_cache *` | Параметр исходного C-объявления. |
| `grad_out` | `ut_tensor *` | Параметр исходного C-объявления. |
| `dW` | `ut_tensor *` | Параметр исходного C-объявления. |
| `db` | `ut_tensor *` | Параметр исходного C-объявления. |

```c
ut_tensor * ut_layernorm_backward ( ut_layernorm * l , ut_layernorm_cache * cache , ut_tensor * grad_out , ut_tensor * dW , ut_tensor * db )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Native result:** `ut_tensor *`.

**Форма вызова:**

```lm2
tensor\utensil\ut_layernorm_backward(l := input_l; cache := input_cache; grad_out := input_grad_out; dW := input_dW; db := input_db)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:1526](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1526) · [utensil.h:1526](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1526)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_458ae397d6beaa55"></a>
## `ut_layernorm_cache_free`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `ut_layernorm_cache *` | Параметр исходного C-объявления. |

```c
void ut_layernorm_cache_free ( ut_layernorm_cache * c )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Native result:** `void`.

**Форма вызова:**

```lm2
tensor\utensil\ut_layernorm_cache_free(c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:1585](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1585) · [utensil.h:1585](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1585)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2fb3e217e8d528e9"></a>
## `ut_layernorm_forward`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `l` | `ut_layernorm *` | Параметр исходного C-объявления. |
| `x` | `ut_tensor *` | [..., d] — нормализует последнее измерение |
| `cache` | `ut_layernorm_cache *` | Параметр исходного C-объявления. |

```c
ut_tensor * ut_layernorm_forward ( ut_layernorm * l , ut_tensor * x , ut_layernorm_cache * cache )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Native result:** `ut_tensor *`.

**Форма вызова:**

```lm2
tensor\utensil\ut_layernorm_forward(l := input_l; x := input_x; cache := input_cache)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:1445](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1445) · [utensil.h:1446](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1446) · [utensil.h:1446](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1446)


<a id="method-capi_57c2ad3a41a5a528"></a>
## `ut_layernorm_free`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `l` | `ut_layernorm *` | Параметр исходного C-объявления. |

```c
void ut_layernorm_free ( ut_layernorm * l )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Native result:** `void`.

**Форма вызова:**

```lm2
tensor\utensil\ut_layernorm_free(l := input_l)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:1589](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1589) · [utensil.h:1589](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1589)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c3b73b76ae911add"></a>
## `ut_linear_alloc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `in` | `int` | Параметр исходного C-объявления. |
| `out` | `int` | Параметр исходного C-объявления. |
| `bias` | `bool` | Параметр исходного C-объявления. |
| `dev` | `ut_dev` | Параметр исходного C-объявления. |

```c
ut_linear ut_linear_alloc ( int in , int out , bool bias , ut_dev dev )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Native result:** `ut_linear`.

**Форма вызова:**

```lm2
tensor\utensil\ut_linear_alloc(in := input_in; out := input_out; bias := input_bias; dev := input_dev)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:1330](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1330) · [utensil.h:1330](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1330)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6eb76c8d41b7d9f8"></a>
## `ut_linear_backward`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `l` | `ut_linear *` | Параметр исходного C-объявления. |
| `x` | `ut_tensor *` | Параметр исходного C-объявления. |
| `grad_out` | `ut_tensor *` | Параметр исходного C-объявления. |
| `dW` | `ut_tensor *` | Параметр исходного C-объявления. |
| `db` | `ut_tensor *` | Параметр исходного C-объявления. |

```c
ut_tensor * ut_linear_backward ( ut_linear * l , ut_tensor * x , ut_tensor * grad_out , ut_tensor * dW , ut_tensor * db )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Native result:** `ut_tensor *`.

**Форма вызова:**

```lm2
tensor\utensil\ut_linear_backward(l := input_l; x := input_x; grad_out := input_grad_out; dW := input_dW; db := input_db)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:1362](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1362) · [utensil.h:1362](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1362)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8f9847aea7bbb0c2"></a>
## `ut_linear_forward`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `l` | `ut_linear *` | Параметр исходного C-объявления. |
| `x` | `ut_tensor *` | [B,вход], W:[in,out] → выход:[B,выход] |

```c
ut_tensor * ut_linear_forward ( ut_linear * l , ut_tensor * x )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

выход = x@W + смещение

**Native result:** `ut_tensor *`.

**Форма вызова:**

```lm2
tensor\utensil\ut_linear_forward(l := input_l; x := input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:1337](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1337) · [utensil.h:1339](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1339) · [utensil.h:1339](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1339)


<a id="method-capi_11f1a742d3eaf85c"></a>
## `ut_linear_free`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `l` | `ut_linear *` | Параметр исходного C-объявления. |

```c
void ut_linear_free ( ut_linear * l )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Native result:** `void`.

**Форма вызова:**

```lm2
tensor\utensil\ut_linear_free(l := input_l)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:1385](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1385) · [utensil.h:1385](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1385)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_59216c3c357f44e1"></a>
## `ut_lstm_alloc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `in` | `int` | Параметр исходного C-объявления. |
| `hidden` | `int` | Параметр исходного C-объявления. |
| `dev` | `ut_dev` | Параметр исходного C-объявления. |

```c
ut_lstm ut_lstm_alloc ( int in , int hidden , ut_dev dev )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

===================================================== LSTM ===================================================== Ванильный однослойный LSTM. Два больших matmuls на каждый шаг (x@W_ih, h@W_hh) проходят через ut_matmul, поэтому они выполняются на любом устройстве, на котором указаны веса/входы; Нелинейность стробирования и обновление состояния представляют собой простой цикл CPU, точно так же, как conv1d/conv2d завершают добавление смещения, а Layernorm/batchnorm2d вычисляют свою статистику. Укладка слоев или двунаправленная работа остается на усмотрение вызывающей стороны — соедините два instance ut_lstm вместе.

**Native result:** `ut_lstm`.

**Форма вызова:**

```lm2
tensor\utensil\ut_lstm_alloc(in := input_in; hidden := input_hidden; dev := input_dev)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:1777](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1777) · [utensil.h:1787](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1787) · [utensil.h:1787](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1787)


<a id="method-capi_86807652916e09e0"></a>
## `ut_lstm_backward`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `l` | `ut_lstm *` | Параметр исходного C-объявления. |
| `c` | `ut_lstm_cache *` | Параметр исходного C-объявления. |
| `dh` | `ut_tensor *` | градиент относительно h этого шага (рекуррентный + любой прямой потребитель). |
| `dc` | `ut_tensor *` | градиент относительно c этого шага вытекает из следующего шага (передайте |
| `dW_ih` | `ut_tensor *` | Параметр исходного C-объявления. |
| `dW_hh` | `ut_tensor *` | Параметр исходного C-объявления. |
| `db` | `ut_tensor *` | Параметр исходного C-объявления. |
| `dx` | `ut_tensor * *` | Параметр исходного C-объявления. |
| `dh_prev` | `ut_tensor * *` | Параметр исходного C-объявления. |
| `dc_prev` | `ut_tensor * *` | Параметр исходного C-объявления. |

```c
void ut_lstm_backward ( ut_lstm * l , ut_lstm_cache * c , ut_tensor * dh , ut_tensor * dc , ut_tensor * dW_ih , ut_tensor * dW_hh , ut_tensor * db , ut_tensor * * dx , ut_tensor * * dh_prev , ut_tensor * * dc_prev )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

обнуленный [B,hidden] тензор на последнем шаге последовательности). Накапливается в dW_ih/dW_hh/db (аккумуляторы, принадлежащие вызывающему абоненту, как и любой другой _backward в этом файле); пишет свежее *dx/*dh_prev/*dc_prev.

**Native result:** `void`.

**Форма вызова:**

```lm2
tensor\utensil\ut_lstm_backward(l := input_l; c := input_c; dh := input_dh; dc := input_dc; dW_ih := input_dW_ih; dW_hh := input_dW_hh; db := input_db; dx := input_dx; dh_prev := input_dh_prev; dc_prev := input_dc_prev)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:1859](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1859) · [utensil.h:1864](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1864) · [utensil.h:1864](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1864)


<a id="method-capi_a6c1bf189d0b1acc"></a>
## `ut_lstm_backward_seq`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `l` | `ut_lstm *` | Параметр исходного C-объявления. |
| `cache` | `ut_lstm_seq_cache *` | Параметр исходного C-объявления. |
| `grad_h_seq` | `ut_tensor *` | [T,B,hidden], вклад внешнего градиента в h в каждом |
| `dW_ih` | `ut_tensor *` | Параметр исходного C-объявления. |
| `dW_hh` | `ut_tensor *` | Параметр исходного C-объявления. |
| `db` | `ut_tensor *` | Параметр исходного C-объявления. |

```c
ut_tensor * ut_lstm_backward_seq ( ut_lstm * l , ut_lstm_seq_cache * cache , ut_tensor * grad_h_seq , ut_tensor * dW_ih , ut_tensor * dW_hh , ut_tensor * db )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

временной шаг (ноль везде, кроме тех случаев, где фактически используется h_t — например, заполняется только последний срез для классификатора «многие к одному», который читает h_n). Накапливается в dW_ih/dW_hh/db; возвращает dx_seq [T,B,in].

**Native result:** `ut_tensor *`.

**Форма вызова:**

```lm2
tensor\utensil\ut_lstm_backward_seq(l := input_l; cache := input_cache; grad_h_seq := input_grad_h_seq; dW_ih := input_dW_ih; dW_hh := input_dW_hh; db := input_db)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:1981](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1981) · [utensil.h:1985](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1985) · [utensil.h:1985](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1985)


<a id="method-capi_7bc12295fea6f554"></a>
## `ut_lstm_cache_free`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `ut_lstm_cache *` | Параметр исходного C-объявления. |

```c
void ut_lstm_cache_free ( ut_lstm_cache * c )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Native result:** `void`.

**Форма вызова:**

```lm2
tensor\utensil\ut_lstm_cache_free(c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:1931](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1931) · [utensil.h:1931](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1931)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a4d096f293fd92fe"></a>
## `ut_lstm_forward_seq`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `l` | `ut_lstm *` | Параметр исходного C-объявления. |
| `x_seq` | `ut_tensor *` | [Т, Б, ин]. h0/c0: [B,скрытый] или NULL для нулевого начального состояния. |
| `h0` | `ut_tensor *` | Параметр исходного C-объявления. |
| `c0` | `ut_tensor *` | Параметр исходного C-объявления. |
| `cache` | `ut_lstm_seq_cache *` | Параметр исходного C-объявления. |
| `h_n` | `ut_tensor * *` | Параметр исходного C-объявления. |
| `c_n` | `ut_tensor * *` | Параметр исходного C-объявления. |

```c
ut_tensor * ut_lstm_forward_seq ( ut_lstm * l , ut_tensor * x_seq , ut_tensor * h0 , ut_tensor * c0 , ut_lstm_seq_cache * cache , ut_tensor * * h_n , ut_tensor * * c_n )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

cache может быть NULL для прохода только для вывода (состояние шлюза для каждого шага не сохраняется, так же, как и передача NULL в _forward любого другого уровня в этом файле). Возвращает h_seq [T,B,скрытый]; записывает конечное состояние в *h_n/*c_n , если задано (оба новых тензора, которые вызывающий абонент должен освободить).

**Native result:** `ut_tensor *`.

**Форма вызова:**

```lm2
tensor\utensil\ut_lstm_forward_seq(l := input_l; x_seq := input_x_seq; h0 := input_h0; c0 := input_c0; cache := input_cache; h_n := input_h_n; c_n := input_c_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:1941](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1941) · [utensil.h:1946](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1946) · [utensil.h:1946](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1946)


<a id="method-capi_92ec5eff87bb8ad3"></a>
## `ut_lstm_free`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `l` | `ut_lstm *` | Параметр исходного C-объявления. |

```c
void ut_lstm_free ( ut_lstm * l )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Native result:** `void`.

**Форма вызова:**

```lm2
tensor\utensil\ut_lstm_free(l := input_l)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:1936](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1936) · [utensil.h:1936](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1936)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9825136145cf75b9"></a>
## `ut_lstm_seq_cache_free`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `ut_lstm_seq_cache *` | Параметр исходного C-объявления. |

```c
void ut_lstm_seq_cache_free ( ut_lstm_seq_cache * c )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Native result:** `void`.

**Форма вызова:**

```lm2
tensor\utensil\ut_lstm_seq_cache_free(c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:2013](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2013) · [utensil.h:2013](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2013)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8122b140bc2822c5"></a>
## `ut_lstm_step`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `l` | `ut_lstm *` | Параметр исходного C-объявления. |
| `x` | `ut_tensor *` | [B,in], h_prev/c_prev:[B,hidden] -> возвращает h:[B,hidden], записывает новую ячейку |
| `h_prev` | `ut_tensor *` | Параметр исходного C-объявления. |
| `c_prev` | `ut_tensor *` | Параметр исходного C-объявления. |
| `c_out` | `ut_tensor * *` | Параметр исходного C-объявления. |
| `cache` | `ut_lstm_cache *` | Параметр исходного C-объявления. |

```c
ut_tensor * ut_lstm_step ( ut_lstm * l , ut_tensor * x , ut_tensor * h_prev , ut_tensor * c_prev , ut_tensor * * c_out , ut_lstm_cache * cache )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

состояние в *c_out:[B,hidden] (обязательно; вызывающая сторона владеет возвращенным тензором и обычно передает его обратно как c_prev на следующем шаге).

**Native result:** `ut_tensor *`.

**Форма вызова:**

```lm2
tensor\utensil\ut_lstm_step(l := input_l; x := input_x; h_prev := input_h_prev; c_prev := input_c_prev; c_out := input_c_out; cache := input_cache)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:1801](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1801) · [utensil.h:1804](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1804) · [utensil.h:1804](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1804)


<a id="method-capi_e277d14a04d4b4e4"></a>
## `ut_matmul`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `ut_tensor *` | Параметр исходного C-объявления. |
| `b` | `ut_tensor *` | Параметр исходного C-объявления. |

```c
ut_tensor * ut_matmul ( ut_tensor * a , ut_tensor * b )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Native result:** `ut_tensor *`.

**Форма вызова:**

```lm2
tensor\utensil\ut_matmul(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:1250](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1250) · [utensil.h:1250](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1250)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_adbce6f8dc6ef61d"></a>
## `ut_matmul_t`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `ut_tensor *` | Параметр исходного C-объявления. |
| `b` | `ut_tensor *` | Параметр исходного C-объявления. |
| `ta` | `bool` | Параметр исходного C-объявления. |
| `tb` | `bool` | Параметр исходного C-объявления. |

```c
static ut_tensor * ut_matmul_t ( ut_tensor * a , ut_tensor * b , bool ta , bool tb )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Native result:** `ut_tensor *`.

**Форма вызова:**

```lm2
tensor\utensil\ut_matmul_t(a := input_a; b := input_b; ta := input_ta; tb := input_tb)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:1301](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1301) · [utensil.h:1301](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1301)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e8dccb2903cea976"></a>
## `ut_maxpool2d`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `ut_tensor *` | [N,C,H,W] -> [N,C,Ho,Wo], максимум в каждом окне kh x kw на канал |
| `kh` | `int` | Параметр исходного C-объявления. |
| `kw` | `int` | Параметр исходного C-объявления. |
| `stride` | `int` | Параметр исходного C-объявления. |
| `pad` | `int` | Параметр исходного C-объявления. |
| `cache` | `ut_maxpool2d_cache *` | Параметр исходного C-объявления. |

```c
ut_tensor * ut_maxpool2d ( ut_tensor * x , int kh , int kw , int stride , int pad , ut_maxpool2d_cache * cache )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Native result:** `ut_tensor *`.

**Форма вызова:**

```lm2
tensor\utensil\ut_maxpool2d(x := input_x; kh := input_kh; kw := input_kw; stride := input_stride; pad := input_pad; cache := input_cache)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:2642](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2642) · [utensil.h:2643](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2643) · [utensil.h:2643](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2643)


<a id="method-capi_ba29f2833046dda4"></a>
## `ut_maxpool2d_backward`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cache` | `ut_maxpool2d_cache *` | Параметр исходного C-объявления. |
| `grad_out` | `ut_tensor *` | Параметр исходного C-объявления. |

```c
ut_tensor * ut_maxpool2d_backward ( ut_maxpool2d_cache * cache , ut_tensor * grad_out )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Native result:** `ut_tensor *`.

**Форма вызова:**

```lm2
tensor\utensil\ut_maxpool2d_backward(cache := input_cache; grad_out := input_grad_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:2675](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2675) · [utensil.h:2675](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2675)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2da7a865648580f4"></a>
## `ut_maxpool2d_cache_free`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `ut_maxpool2d_cache *` | Параметр исходного C-объявления. |

```c
void ut_maxpool2d_cache_free ( ut_maxpool2d_cache * c )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Native result:** `void`.

**Форма вызова:**

```lm2
tensor\utensil\ut_maxpool2d_cache_free(c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:2684](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2684) · [utensil.h:2684](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2684)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_91e37f5c9f132766"></a>
## `ut_metal_ctx`

### Аргументы

Без аргументов.

```c
void * ut_metal_ctx ( void )
```

**Native result:** `void *`.

**Форма вызова:**

```lm2
tensor\utensil\ut_metal_ctx()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [utensil.h:887](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L887)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_39f1c95ba963d9cb"></a>
## `ut_mse`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pred` | `ut_tensor *` | Параметр исходного C-объявления. |
| `target` | `ut_tensor *` | Параметр исходного C-объявления. |
| `grad_in` | `ut_tensor *` | Параметр исходного C-объявления. |

```c
float ut_mse ( ut_tensor * pred , ut_tensor * target , ut_tensor * grad_in )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Native result:** `float`.

**Форма вызова:**

```lm2
tensor\utensil\ut_mse(pred := input_pred; target := input_target; grad_in := input_grad_in)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:2808](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2808) · [utensil.h:2808](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2808)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c7ddaab11bb2a9e5"></a>
## `ut_mul`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `ut_tensor *` | Параметр исходного C-объявления. |
| `b` | `ut_tensor *` | Параметр исходного C-объявления. |

```c
ut_tensor * ut_mul ( ut_tensor * a , ut_tensor * b )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Native result:** `ut_tensor *`.

**Форма вызова:**

```lm2
tensor\utensil\ut_mul(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:1211](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1211) · [utensil.h:1211](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1211)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_09ef332fb7fb77ea"></a>
## `ut_neg`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `ut_tensor *` | Параметр исходного C-объявления. |

```c
ut_tensor * ut_neg ( ut_tensor * a )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Native result:** `ut_tensor *`.

**Форма вызова:**

```lm2
tensor\utensil\ut_neg(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:1201](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1201) · [utensil.h:1201](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1201)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b6beaacb0d6c64bb"></a>
## `ut_randn`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ndim` | `int` | Параметр исходного C-объявления. |
| `dim` | `int *` | Параметр исходного C-объявления. |
| `mean` | `float` | Параметр исходного C-объявления. |
| `stddev` | `float` | Параметр исходного C-объявления. |
| `dev` | `ut_dev` | Параметр исходного C-объявления. |

```c
ut_tensor * ut_randn ( int ndim , int * dim , float mean , float stddev , ut_dev dev )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Native result:** `ut_tensor *`.

**Форма вызова:**

```lm2
tensor\utensil\ut_randn(ndim := input_ndim; dim := input_dim; mean := input_mean; stddev := input_stddev; dev := input_dev)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:1007](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1007) · [utensil.h:1007](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1007)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0311d7424c879691"></a>
## `ut_relu`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `ut_tensor *` | Параметр исходного C-объявления. |

```c
ut_tensor * ut_relu ( ut_tensor * a )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Native result:** `ut_tensor *`.

**Форма вызова:**

```lm2
tensor\utensil\ut_relu(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:1205](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1205) · [utensil.h:1205](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1205)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1b06f42dcac6781d"></a>
## `ut_relu6`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `ut_tensor *` | Параметр исходного C-объявления. |

```c
ut_tensor * ut_relu6 ( ut_tensor * a )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Native result:** `ut_tensor *`.

**Форма вызова:**

```lm2
tensor\utensil\ut_relu6(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:1206](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1206) · [utensil.h:1206](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1206)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7415e2194fd7b8de"></a>
## `ut_relu6_backward`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `grad_out` | `ut_tensor *` | Параметр исходного C-объявления. |
| `fwd_input` | `ut_tensor *` | Параметр исходного C-объявления. |

```c
ut_tensor * ut_relu6_backward ( ut_tensor * grad_out , ut_tensor * fwd_input )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Native result:** `ut_tensor *`.

**Форма вызова:**

```lm2
tensor\utensil\ut_relu6_backward(grad_out := input_grad_out; fwd_input := input_fwd_input)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:1409](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1409) · [utensil.h:1409](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1409)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_971eb252d9239dbf"></a>
## `ut_relu_backward`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `grad_out` | `ut_tensor *` | Параметр исходного C-объявления. |
| `fwd_input` | `ut_tensor *` | Параметр исходного C-объявления. |

```c
ut_tensor * ut_relu_backward ( ut_tensor * grad_out , ut_tensor * fwd_input )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Native result:** `ut_tensor *`.

**Форма вызова:**

```lm2
tensor\utensil\ut_relu_backward(grad_out := input_grad_out; fwd_input := input_fwd_input)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:1390](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1390) · [utensil.h:1390](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1390)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_37b2071d37fb5f49"></a>
## `ut_reshape`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `t` | `ut_tensor *` | Параметр исходного C-объявления. |
| `ndim` | `int` | Параметр исходного C-объявления. |
| `dims` | `const int *` | Параметр исходного C-объявления. |

```c
void ut_reshape ( ut_tensor * t , int ndim , const int * dims )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Native result:** `void`.

**Форма вызова:**

```lm2
tensor\utensil\ut_reshape(t := input_t; ndim := input_ndim; dims := input_dims)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:1067](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1067) · [utensil.h:1067](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1067)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e856da260d74f016"></a>
## `ut_retain`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `t` | `ut_tensor *` | Параметр исходного C-объявления. |

```c
ut_tensor * ut_retain ( ut_tensor * t )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Native result:** `ut_tensor *`.

**Форма вызова:**

```lm2
tensor\utensil\ut_retain(t := input_t)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:1052](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1052) · [utensil.h:1052](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1052)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_baa56d9d476e3853"></a>
## `ut_scale`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `ut_tensor *` | Параметр исходного C-объявления. |
| `s` | `float` | Параметр исходного C-объявления. |

```c
ut_tensor * ut_scale ( ut_tensor * a , float s )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Native result:** `ut_tensor *`.

**Форма вызова:**

```lm2
tensor\utensil\ut_scale(a := input_a; s := input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:1213](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1213) · [utensil.h:1213](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1213)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5512d57b6417827d"></a>
## `ut_sgd_alloc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `params` | `ut_tensor * *` | Параметр исходного C-объявления. |
| `n` | `int` | Параметр исходного C-объявления. |
| `lr` | `float` | Параметр исходного C-объявления. |
| `mom` | `float` | Параметр исходного C-объявления. |

```c
ut_sgd ut_sgd_alloc ( ut_tensor * * params , int n , float lr , float mom )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Native result:** `ut_sgd`.

**Форма вызова:**

```lm2
tensor\utensil\ut_sgd_alloc(params := input_params; n := input_n; lr := input_lr; mom := input_mom)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:2826](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2826) · [utensil.h:2826](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2826)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3272f0466d3f1099"></a>
## `ut_sgd_free`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `o` | `ut_sgd *` | Параметр исходного C-объявления. |

```c
void ut_sgd_free ( ut_sgd * o )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Native result:** `void`.

**Форма вызова:**

```lm2
tensor\utensil\ut_sgd_free(o := input_o)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:2869](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2869) · [utensil.h:2869](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2869)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c74cadd544333d6f"></a>
## `ut_sgd_step`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `o` | `ut_sgd *` | Параметр исходного C-объявления. |
| `clip` | `float` | Параметр исходного C-объявления. |

```c
void ut_sgd_step ( ut_sgd * o , float clip )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Native result:** `void`.

**Форма вызова:**

```lm2
tensor\utensil\ut_sgd_step(o := input_o; clip := input_clip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:2849](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2849) · [utensil.h:2849](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2849)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c623ee54b426341b"></a>
## `ut_sgd_zero`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `o` | `ut_sgd *` | Параметр исходного C-объявления. |

```c
void ut_sgd_zero ( ut_sgd * o )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Native result:** `void`.

**Форма вызова:**

```lm2
tensor\utensil\ut_sgd_zero(o := input_o)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:2844](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2844) · [utensil.h:2844](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2844)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_dcdb4f3d7d3283e1"></a>
## `ut_shape_new`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ndim` | `int` | Параметр исходного C-объявления. |
| `dim` | `const int *` | Параметр исходного C-объявления. |

```c
ut_shape ut_shape_new ( int ndim , const int * dim )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Native result:** `ut_shape`.

**Форма вызова:**

```lm2
tensor\utensil\ut_shape_new(ndim := input_ndim; dim := input_dim)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:932](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L932) · [utensil.h:932](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L932)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ca8baa0b3489ccb5"></a>
## `ut_sigmoid`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `ut_tensor *` | Параметр исходного C-объявления. |

```c
ut_tensor * ut_sigmoid ( ut_tensor * a )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Native result:** `ut_tensor *`.

**Форма вызова:**

```lm2
tensor\utensil\ut_sigmoid(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:1203](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1203) · [utensil.h:1203](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1203)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6b31a9e74566d319"></a>
## `ut_softmax`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `t` | `ut_tensor *` | Параметр исходного C-объявления. |
| `dim` | `int` | Параметр исходного C-объявления. |

```c
ut_tensor * ut_softmax ( ut_tensor * t , int dim )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Native result:** `ut_tensor *`.

**Форма вызова:**

```lm2
tensor\utensil\ut_softmax(t := input_t; dim := input_dim)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:2739](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2739) · [utensil.h:2739](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L2739)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cc64f09763cab961"></a>
## `ut_sub`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `ut_tensor *` | Параметр исходного C-объявления. |
| `b` | `ut_tensor *` | Параметр исходного C-объявления. |

```c
ut_tensor * ut_sub ( ut_tensor * a , ut_tensor * b )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Native result:** `ut_tensor *`.

**Форма вызова:**

```lm2
tensor\utensil\ut_sub(a := input_a; b := input_b)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:1210](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1210) · [utensil.h:1210](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1210)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_16a0c5871a4194d9"></a>
## `ut_sync_cpu`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `t` | `ut_tensor *` | Параметр исходного C-объявления. |

```c
void ut_sync_cpu ( ut_tensor * t )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Native result:** `void`.

**Форма вызова:**

```lm2
tensor\utensil\ut_sync_cpu(t := input_t)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:944](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L944) · [utensil.h:944](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L944)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f86d061c889c1f2e"></a>
## `ut_sync_gpu`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `t` | `ut_tensor *` | Параметр исходного C-объявления. |

```c
void ut_sync_gpu ( ut_tensor * t )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Native result:** `void`.

**Форма вызова:**

```lm2
tensor\utensil\ut_sync_gpu(t := input_t)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:959](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L959) · [utensil.h:959](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L959)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_702e99d31a2cff30"></a>
## `ut_tanh`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `a` | `ut_tensor *` | Параметр исходного C-объявления. |

```c
ut_tensor * ut_tanh ( ut_tensor * a )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Native result:** `ut_tensor *`.

**Форма вызова:**

```lm2
tensor\utensil\ut_tanh(a := input_a)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:1204](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1204) · [utensil.h:1204](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1204)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_67a6f7bf3b9345ba"></a>
## `ut_to_device`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `t` | `ut_tensor *` | Параметр исходного C-объявления. |
| `dev` | `ut_dev` | Параметр исходного C-объявления. |

```c
void ut_to_device ( ut_tensor * t , ut_dev dev )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Native result:** `void`.

**Форма вызова:**

```lm2
tensor\utensil\ut_to_device(t := input_t; dev := input_dev)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:965](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L965) · [utensil.h:965](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L965)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9f400dfdb6cb70cf"></a>
## `ut_transpose`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `t` | `ut_tensor *` | Параметр исходного C-объявления. |
| `dim0` | `int` | Параметр исходного C-объявления. |
| `dim1` | `int` | Параметр исходного C-объявления. |

```c
ut_tensor * ut_transpose ( ut_tensor * t , int dim0 , int dim1 )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Native result:** `ut_tensor *`.

**Форма вызова:**

```lm2
tensor\utensil\ut_transpose(t := input_t; dim0 := input_dim0; dim1 := input_dim1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:1073](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1073) · [utensil.h:1073](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1073)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_28e70ff3070ea79c"></a>
## `ut_view`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `t` | `ut_tensor *` | Параметр исходного C-объявления. |
| `ndim` | `int` | Параметр исходного C-объявления. |
| `dim` | `const int *` | Параметр исходного C-объявления. |

```c
ut_tensor * ut_view ( ut_tensor * t , int ndim , const int * dim )
```

**Native build profile:**

- Используйте проверенную сгенерированную версию utensil.h из LMX::utensil с LMX_UTENSIL_CPU_ONLY=1.
- Заголовок содержит определения function с внешним связыванием: подключите реализацию ровно в одной native единице трансляции или используйте совместимый набор объявлений без реализаций. LMX::utensil — цель INTERFACE, а не скомпилированная библиотека.

**Native result:** `ut_tensor *`.

**Форма вызова:**

```lm2
tensor\utensil\ut_view(t := input_t; ndim := input_ndim; dim := input_dim)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [utensil.h:1054](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1054) · [utensil.h:1054](https://github.com/zserge/utensil/blob/e6e77dd4eef2c5e9df336c2aa629096dc3ffa143/utensil.h#L1054)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.
