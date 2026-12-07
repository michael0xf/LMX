# science_extra:liblsoda — справка по методам

Закреплённая версия исходников: `master snapshot retrieved 2026-11-25`. Лицензия: MIT.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

<a id="method-capi_beaed5e4b0c57a46"></a>
## `lsoda`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `c.lmx_science_extra_liblsoda_struct_lsoda_context_t_d74bb6c87b` | — |
| `y` | `@double` | — |
| `t` | `@double` | — |
| `tout` | `double` | — |

```c
int lsoda ( struct lsoda_context_t * ctx , double * y , double * t , double tout )
```

интегрировать от t к tout в context ctx.

**Native result:** `int`.

**Форма вызова [`lsoda`](../math.lm2#L34932):**

```lm2
math\ode\liblsoda\lsoda(input_ctx input_y input_t input_tout)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lsoda.c:490](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/liblsoda/src/lsoda.c#L490) · [lsoda.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/liblsoda/src/lsoda.h#L39)


<a id="method-capi_186995b9895bbc05"></a>
## `lsoda_create_ctx`

### Аргументы

C-объявление не задаёт прототип аргументов.

```c
struct lsoda_context_t * lsoda_create_ctx ( )
```

**Native result:** `struct lsoda_context_t *`.

**Форма вызова `lsoda_create_ctx`:** Объявление f() в C99 не задаёт требования к argument

Источник: [lsoda.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/liblsoda/src/lsoda.h#L43)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_989a0dc62724e5e0"></a>
## `lsoda_create_opt`

### Аргументы

C-объявление не задаёт прототип аргументов.

```c
struct lsoda_opt_t * lsoda_create_opt ( )
```

**Native result:** `struct lsoda_opt_t *`.

**Форма вызова `lsoda_create_opt`:** Объявление f() в C99 не задаёт требования к argument

Источник: [lsoda.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/liblsoda/src/lsoda.h#L44)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fce998da4c5b1e9d"></a>
## `lsoda_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `c.lmx_science_extra_liblsoda_struct_lsoda_context_t_d74bb6c87b` | — |

```c
void lsoda_free ( struct lsoda_context_t * ctx )
```

Уничтожьте context, обратите внимание, что memory, содержащая context, не освобождается, поскольку это может быть автоматическая переменная в stack вызывающего объекта.

**Native result:** `void`.

**Форма вызова [`lsoda_free`](../math.lm2#L34900):**

```lm2
math\ode\liblsoda\lsoda_free(input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lsoda.c:463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/liblsoda/src/lsoda.c#L463) · [lsoda.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/liblsoda/src/lsoda.h#L40)


<a id="method-capi_8a5ab182ea4a8ad6"></a>
## `lsoda_free_opt`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `opt` | `c.lmx_science_extra_liblsoda_struct_lsoda_opt_t_8f30ed7455` | — |

```c
void lsoda_free_opt ( struct lsoda_opt_t * opt )
```

**Native result:** `void`.

**Форма вызова [`lsoda_free_opt`](../math.lm2#L34915):**

```lm2
math\ode\liblsoda\lsoda_free_opt(input_opt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lsoda.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/liblsoda/src/lsoda.h#L41)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a540549d3eed5b8a"></a>
## `lsoda_prepare`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `c.lmx_science_extra_liblsoda_struct_lsoda_context_t_d74bb6c87b` | — |
| `opt` | `c.lmx_science_extra_liblsoda_struct_lsoda_opt_t_8f30ed7455` | — |

```c
int lsoda_prepare ( struct lsoda_context_t * ctx , struct lsoda_opt_t * opt )
```

готовит lsoda_context_t с опциями. используйте lsoda_free в context после того, как context больше не используется.

обратите внимание, что context можно повторно использовать для решения различных проблем, в этом случае вызовите lsoda_reset, прежде чем начинать решать новую проблему с помощью lsoda.

**Native result:** `int`.

**Форма вызова [`lsoda_prepare`](../math.lm2#L34945):**

```lm2
math\ode\liblsoda\lsoda_prepare(input_ctx input_opt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lsoda.c:427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/liblsoda/src/lsoda.c#L427) · [lsoda.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/liblsoda/src/lsoda.h#L37)


<a id="method-capi_d9932705793db47b"></a>
## `lsoda_reset`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `c.lmx_science_extra_liblsoda_struct_lsoda_context_t_d74bb6c87b` | — |

```c
void lsoda_reset ( struct lsoda_context_t * ctx )
```

Чтобы повторно использовать context для другой проблемы (не продолжая текущую проблему!), вызовите lsoda_reset.

Все параметры сохраняются, новое memory allocation не производится.
эта function просто сбрасывает все внутренние переменные к значениям по умолчанию.

**Native result:** `void`.

**Форма вызова [`lsoda_reset`](../math.lm2#L34906):**

```lm2
math\ode\liblsoda\lsoda_reset(input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [lsoda.c:450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/liblsoda/src/lsoda.c#L450) · [lsoda.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/liblsoda/src/lsoda.h#L38)
