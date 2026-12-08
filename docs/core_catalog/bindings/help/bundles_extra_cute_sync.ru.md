# bundles_extra:cute_sync — справка по методам

Закреплённая версия исходников: `1.02`. Лицензия: zlib (выбранный вариант; вариант с передачей в общественное достояние также сохранён).

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени аргумента, его типу и контексту функции; источники приведены у соответствующей функции.

<a id="method-capi_3b197b4c8378747a"></a>
## `cute_atomic_add`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `atomic` | `@cute_atomic_int_t` | Общая целочисленная ячейка, доступ к которой выполняется атомарно. † |
| `addend` | `int` | Знаковое приращение, атомарно добавляемое к общему целому числу. † |

**Тип результата LMX:** `int`.

```c
int cute_atomic_add ( cute_atomic_int_t * atomic , int addend )
```

Реализация атомики. Используйте реализацию SDL3, если она доступна, в противном случае compiler, подобные WIN32 и GCC, поддерживаются «из коробки».

**Нативный результат:** `int`.

**Форма вызова [`cute_atomic_add`](../os.lm2#L10811):**

```lm2
os\thread\cute_sync\cute_atomic_add(input_atomic input_addend)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке — варианты исходников:** [cute_sync.h:399](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-399) · [cute_sync.h:436](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-436) · [cute_sync.h:482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-482)

Источник: [cute_sync.h:395](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L395) · [cute_sync.h:190](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L190)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Линеаризуемость](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B0%D1%80%D0%B8%D0%B7%D1%83%D0%B5%D0%BC%D0%BE%D1%81%D1%82%D1%8C) · [Википедия: Synchronization (computer science) (англ.)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Википедия: Параллельные вычисления](https://ru.wikipedia.org/wiki/%D0%9F%D0%B0%D1%80%D0%B0%D0%BB%D0%BB%D0%B5%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Репозиторий: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_9b0f17d04a998de7"></a>
## `cute_atomic_cas`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `atomic` | `@cute_atomic_int_t` | Общая целочисленная ячейка, доступ к которой выполняется атомарно. † |
| `expected` | `int` | Ожидаемое прежнее значение, которое должно совпасть перед записью замены. † |
| `value` | `int` | Новое значение для атомарной записи. † |

**Тип результата LMX:** `int`.

```c
int cute_atomic_cas ( cute_atomic_int_t * atomic , int expected , int value )
```

atomic устанавливает `atomic` в `value`, если `expected` равен `atomic`. Возвращает 1 установленного значения, в противном случае — 0.

**Нативный результат:** `int`.

**Форма вызова [`cute_atomic_cas`](../os.lm2#L10838):**

```lm2
os\thread\cute_sync\cute_atomic_cas(input_atomic input_expected input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке — варианты исходников:** [cute_sync.h:414](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-414) · [cute_sync.h:451](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-451) · [cute_sync.h:504](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-504)

Источник: [cute_sync.h:202](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L202) · [cute_sync.h:206](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L206)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Линеаризуемость](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B0%D1%80%D0%B8%D0%B7%D1%83%D0%B5%D0%BC%D0%BE%D1%81%D1%82%D1%8C) · [Википедия: Synchronization (computer science) (англ.)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Википедия: Параллельные вычисления](https://ru.wikipedia.org/wiki/%D0%9F%D0%B0%D1%80%D0%B0%D0%BB%D0%BB%D0%B5%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Репозиторий: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_1485a27592554898"></a>
## `cute_atomic_get`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `atomic` | `@cute_atomic_int_t` | Общая целочисленная ячейка, доступ к которой выполняется атомарно. † |

**Тип результата LMX:** `int`.

```c
int cute_atomic_get ( cute_atomic_int_t * atomic )
```

atomic извлекает значение по адресу `atomic`.

**Нативный результат:** `int`.

**Форма вызова [`cute_atomic_get`](../os.lm2#L10905):**

```lm2
os\thread\cute_sync\cute_atomic_get(input_atomic)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке — варианты исходников:** [cute_sync.h:409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-409) · [cute_sync.h:446](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-446) · [cute_sync.h:499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-499)

Источник: [cute_sync.h:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L197) · [cute_sync.h:200](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L200)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Линеаризуемость](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B0%D1%80%D0%B8%D0%B7%D1%83%D0%B5%D0%BC%D0%BE%D1%81%D1%82%D1%8C) · [Википедия: Synchronization (computer science) (англ.)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Википедия: Параллельные вычисления](https://ru.wikipedia.org/wiki/%D0%9F%D0%B0%D1%80%D0%B0%D0%BB%D0%BB%D0%B5%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Репозиторий: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_9a15bfa1eda3f4fa"></a>
## `cute_atomic_ptr_cas`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `atomic` | `@@` | Адрес общей ячейки указателя, доступ к которой выполняется атомарно. † |
| `expected` | `@` | Ожидаемое прежнее значение, которое должно совпасть перед записью замены. † |
| `value` | `@` | Новое значение для атомарной записи. † |

**Тип результата LMX:** `int`.

```c
int cute_atomic_ptr_cas ( void * * atomic , void * expected , void * value )
```

atomic устанавливает `atomic` в `value`, если `expected` равен `atomic`. Возвращает 1 установленного значения, в противном случае — 0.

**Нативный результат:** `int`.

**Форма вызова [`cute_atomic_ptr_cas`](../os.lm2#L10894):**

```lm2
os\thread\cute_sync\cute_atomic_ptr_cas(input_atomic input_expected input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке — варианты исходников:** [cute_sync.h:429](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-429) · [cute_sync.h:468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-468) · [cute_sync.h:526](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-526)

Источник: [cute_sync.h:218](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L218) · [cute_sync.h:222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L222)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Линеаризуемость](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B0%D1%80%D0%B8%D0%B7%D1%83%D0%B5%D0%BC%D0%BE%D1%81%D1%82%D1%8C) · [Википедия: Synchronization (computer science) (англ.)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Википедия: Параллельные вычисления](https://ru.wikipedia.org/wiki/%D0%9F%D0%B0%D1%80%D0%B0%D0%BB%D0%BB%D0%B5%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Репозиторий: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_0e1dd35e3e87f689"></a>
## `cute_atomic_ptr_get`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `atomic` | `@@` | Адрес общей ячейки указателя, доступ к которой выполняется атомарно. † |

**Тип результата LMX:** `@`.

```c
void * cute_atomic_ptr_get ( void * * atomic )
```

atomic извлекает значение по адресу `atomic`.

**Нативный результат:** `void *`.

**Форма вызова [`cute_atomic_ptr_get`](../os.lm2#L11102):**

```lm2
os\thread\cute_sync\cute_atomic_ptr_get(input_atomic)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке — варианты исходников:** [cute_sync.h:424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-424) · [cute_sync.h:463](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-463) · [cute_sync.h:521](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-521)

Источник: [cute_sync.h:213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L213) · [cute_sync.h:216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L216)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Линеаризуемость](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B0%D1%80%D0%B8%D0%B7%D1%83%D0%B5%D0%BC%D0%BE%D1%81%D1%82%D1%8C) · [Википедия: Synchronization (computer science) (англ.)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Википедия: Параллельные вычисления](https://ru.wikipedia.org/wiki/%D0%9F%D0%B0%D1%80%D0%B0%D0%BB%D0%BB%D0%B5%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Репозиторий: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_0110f724f313e669"></a>
## `cute_atomic_ptr_set`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `atomic` | `@@` | Адрес общей ячейки указателя, доступ к которой выполняется атомарно. † |
| `value` | `@` | Новое значение для атомарной записи. † |

**Тип результата LMX:** `@`.

```c
void * cute_atomic_ptr_set ( void * * atomic , void * value )
```

atomic устанавливает `value` в `atomic` и возвращает старое значение в `atomic`.

**Нативный результат:** `void *`.

**Форма вызова [`cute_atomic_ptr_set`](../os.lm2#L10879):**

```lm2
os\thread\cute_sync\cute_atomic_ptr_set(input_atomic input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке — варианты исходников:** [cute_sync.h:419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-419) · [cute_sync.h:458](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-458) · [cute_sync.h:509](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-509)

Источник: [cute_sync.h:208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L208) · [cute_sync.h:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L211)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Линеаризуемость](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B0%D1%80%D0%B8%D0%B7%D1%83%D0%B5%D0%BC%D0%BE%D1%81%D1%82%D1%8C) · [Википедия: Synchronization (computer science) (англ.)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Википедия: Параллельные вычисления](https://ru.wikipedia.org/wiki/%D0%9F%D0%B0%D1%80%D0%B0%D0%BB%D0%BB%D0%B5%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Репозиторий: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_fb5c01c55b8ba325"></a>
## `cute_atomic_set`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `atomic` | `@cute_atomic_int_t` | Общая целочисленная ячейка, доступ к которой выполняется атомарно. † |
| `value` | `int` | Новое значение для атомарной записи. † |

**Тип результата LMX:** `int`.

```c
int cute_atomic_set ( cute_atomic_int_t * atomic , int value )
```

atomic устанавливает `value` в `atomic` и возвращает старое значение в `atomic`.

**Нативный результат:** `int`.

**Форма вызова [`cute_atomic_set`](../os.lm2#L10823):**

```lm2
os\thread\cute_sync\cute_atomic_set(input_atomic input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке — варианты исходников:** [cute_sync.h:404](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-404) · [cute_sync.h:441](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-441) · [cute_sync.h:487](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-487)

Источник: [cute_sync.h:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L192) · [cute_sync.h:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L195)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Линеаризуемость](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B0%D1%80%D0%B8%D0%B7%D1%83%D0%B5%D0%BC%D0%BE%D1%81%D1%82%D1%8C) · [Википедия: Synchronization (computer science) (англ.)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Википедия: Параллельные вычисления](https://ru.wikipedia.org/wiki/%D0%9F%D0%B0%D1%80%D0%B0%D0%BB%D0%BB%D0%B5%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Репозиторий: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_093da2395376c214"></a>
## `cute_cacheline_size`

### Аргументы

C-объявление не задаёт прототип аргументов.

**Тип результата LMX:** `int`.

```c
int cute_cacheline_size ( )
```

Возвращает размер строки cache CPU L1 в byte.

**Нативный результат:** `int`.

**Форма вызова `cute_cacheline_size`:** Объявление f() в C99 не задаёт требования к argument

**Реализация в заголовке — варианты исходников:** [cute_sync.h:670](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-670) · [cute_sync.h:831](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-831) · [cute_sync.h:1121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-1121)

Источник: [cute_sync.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L177) · [cute_sync.h:180](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L180)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Synchronization (computer science) (англ.)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Википедия: Параллельные вычисления](https://ru.wikipedia.org/wiki/%D0%9F%D0%B0%D1%80%D0%B0%D0%BB%D0%BB%D0%B5%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Репозиторий: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_1e5cf3e629de3a08"></a>
## `cute_core_count`

### Аргументы

C-объявление не задаёт прототип аргументов.

**Тип результата LMX:** `int`.

```c
int cute_core_count ( )
```

Возвращает количество ядер CPU на машине. Может быть затронута моя машинно-зависимая технология, такая как гиперпоточность Intel.

**Нативный результат:** `int`.

**Форма вызова `cute_core_count`:** Объявление f() в C99 не задаёт требования к argument

**Реализация в заголовке — варианты исходников:** [cute_sync.h:665](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-665) · [cute_sync.h:824](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-824) · [cute_sync.h:1116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-1116)

Источник: [cute_sync.h:171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L171) · [cute_sync.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L175)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Synchronization (computer science) (англ.)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Википедия: Параллельные вычисления](https://ru.wikipedia.org/wiki/%D0%9F%D0%B0%D1%80%D0%B0%D0%BB%D0%BB%D0%B5%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Репозиторий: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_4db5a852c15c5a59"></a>
## `cute_cv_create`

### Аргументы

C-объявление не задаёт прототип аргументов.

**Тип результата LMX:** `cute_cv_t`.

```c
cute_cv_t cute_cv_create ( )
```

Создает условную переменную, используемую для перевода thread в режим сна или пробуждения.

**Нативный результат:** `cute_cv_t`.

**Форма вызова `cute_cv_create`:** Объявление f() в C99 не задаёт требования к argument

**Реализация в заголовке — варианты исходников:** [cute_sync.h:567](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-567) · [cute_sync.h:713](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-713) · [cute_sync.h:896](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-896)

Источник: [cute_sync.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L99) · [cute_sync.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L102)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Synchronization (computer science) (англ.)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Википедия: Параллельные вычисления](https://ru.wikipedia.org/wiki/%D0%9F%D0%B0%D1%80%D0%B0%D0%BB%D0%BB%D0%B5%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Репозиторий: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_463fce82a5ff5123"></a>
## `cute_cv_destroy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cv` | `@cute_cv_t` | Условная переменная для ожидания потоков и их пробуждения при изменении общего состояния. † |

```c
void cute_cv_destroy ( cute_cv_t * cv )
```

**Нативный результат:** `void`.

**Форма вызова [`cute_cv_destroy`](../os.lm2#L10932):**

```lm2
os\thread\cute_sync\cute_cv_destroy(input_cv)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке — варианты исходников:** [cute_sync.h:595](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-595) · [cute_sync.h:738](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-738) · [cute_sync.h:921](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-921)

Источник: [cute_sync.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L121)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Synchronization (computer science) (англ.)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Википедия: Параллельные вычисления](https://ru.wikipedia.org/wiki/%D0%9F%D0%B0%D1%80%D0%B0%D0%BB%D0%BB%D0%B5%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Репозиторий: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_56735de19e06366b"></a>
## `cute_cv_wait`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cv` | `@cute_cv_t` | Условная переменная для ожидания потоков и их пробуждения при изменении общего состояния. † |
| `mutex` | `@cute_mutex_t` | Захваченный мьютекс, освобождаемый на время ожидания и повторно захватываемый перед возвратом. † |

**Тип результата LMX:** `int`.

```c
int cute_cv_wait ( cute_cv_t * cv , cute_mutex_t * mutex )
```

Размещает thread для ожидания условной переменной. Возвращает 1 в случае успеха, в противном случае — ноль.

**Нативный результат:** `int`.

**Форма вызова [`cute_cv_wait`](../os.lm2#L10851):**

```lm2
os\thread\cute_sync\cute_cv_wait(input_cv input_mutex)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке — варианты исходников:** [cute_sync.h:588](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-588) · [cute_sync.h:733](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-733) · [cute_sync.h:916](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-916)

Источник: [cute_sync.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L116) · [cute_sync.h:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L120)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Synchronization (computer science) (англ.)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Википедия: Параллельные вычисления](https://ru.wikipedia.org/wiki/%D0%9F%D0%B0%D1%80%D0%B0%D0%BB%D0%BB%D0%B5%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Репозиторий: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_bb4c907529177bf3"></a>
## `cute_cv_wake_all`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cv` | `@cute_cv_t` | Условная переменная для ожидания потоков и их пробуждения при изменении общего состояния. † |

**Тип результата LMX:** `int`.

```c
int cute_cv_wake_all ( cute_cv_t * cv )
```

Сигнализирует о пробуждении всем спящим thread, ожидающим условной переменной. Возвращает 1 в случае успеха, в противном случае — ноль.

**Нативный результат:** `int`.

**Форма вызова [`cute_cv_wake_all`](../os.lm2#L10917):**

```lm2
os\thread\cute_sync\cute_cv_wake_all(input_cv)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке — варианты исходников:** [cute_sync.h:574](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-574) · [cute_sync.h:721](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-721) · [cute_sync.h:904](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-904)

Источник: [cute_sync.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L104) · [cute_sync.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L108)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Synchronization (computer science) (англ.)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Википедия: Параллельные вычисления](https://ru.wikipedia.org/wiki/%D0%9F%D0%B0%D1%80%D0%B0%D0%BB%D0%BB%D0%B5%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Репозиторий: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_8e73aebd5dcff0d1"></a>
## `cute_cv_wake_one`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cv` | `@cute_cv_t` | Условная переменная для ожидания потоков и их пробуждения при изменении общего состояния. † |

**Тип результата LMX:** `int`.

```c
int cute_cv_wake_one ( cute_cv_t * cv )
```

Сигнализирует о пробуждении одному thread, ожидающему условной переменной. Возвращает 1 в случае успеха, в противном случае — ноль.

**Нативный результат:** `int`.

**Форма вызова [`cute_cv_wake_one`](../os.lm2#L10924):**

```lm2
os\thread\cute_sync\cute_cv_wake_one(input_cv)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке — варианты исходников:** [cute_sync.h:581](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-581) · [cute_sync.h:727](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-727) · [cute_sync.h:910](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-910)

Источник: [cute_sync.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L110) · [cute_sync.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L114)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Synchronization (computer science) (англ.)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Википедия: Параллельные вычисления](https://ru.wikipedia.org/wiki/%D0%9F%D0%B0%D1%80%D0%B0%D0%BB%D0%BB%D0%B5%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Репозиторий: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_5f88c2dd009e6783"></a>
## `cute_lock`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mutex` | `@cute_mutex_t` | Мьютекс, защищающий доступ к общему состоянию. † |

**Тип результата LMX:** `int`.

```c
int cute_lock ( cute_mutex_t * mutex )
```

Возвращает 1 в случае успеха, в противном случае — ноль.

**Нативный результат:** `int`.

**Форма вызова [`cute_lock`](../os.lm2#L10943):**

```lm2
os\thread\cute_sync\cute_lock(input_mutex)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке — варианты исходников:** [cute_sync.h:542](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-542) · [cute_sync.h:690](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-690) · [cute_sync.h:874](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-874)

Источник: [cute_sync.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L82) · [cute_sync.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L85)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Synchronization (computer science) (англ.)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Википедия: Параллельные вычисления](https://ru.wikipedia.org/wiki/%D0%9F%D0%B0%D1%80%D0%B0%D0%BB%D0%BB%D0%B5%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Репозиторий: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_976e1f48c0ed3e12"></a>
## `cute_mutex_create`

### Аргументы

C-объявление не задаёт прототип аргументов.

**Тип результата LMX:** `cute_mutex_t`.

```c
cute_mutex_t cute_mutex_create ( )
```

Создает разблокированный mutex.

**Нативный результат:** `cute_mutex_t`.

**Форма вызова `cute_mutex_create`:** Объявление f() в C99 не задаёт требования к argument

**Реализация в заголовке — варианты исходников:** [cute_sync.h:535](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-535) · [cute_sync.h:682](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-682) · [cute_sync.h:866](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-866)

Источник: [cute_sync.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L77) · [cute_sync.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L80)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Мьютекс](https://ru.wikipedia.org/wiki/%D0%9C%D1%8C%D1%8E%D1%82%D0%B5%D0%BA%D1%81) · [Википедия: Synchronization (computer science) (англ.)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Википедия: Параллельные вычисления](https://ru.wikipedia.org/wiki/%D0%9F%D0%B0%D1%80%D0%B0%D0%BB%D0%BB%D0%B5%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Репозиторий: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_8d9fbf7bab4062b0"></a>
## `cute_mutex_destroy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mutex` | `@cute_mutex_t` | Мьютекс, защищающий доступ к общему состоянию. † |

```c
void cute_mutex_destroy ( cute_mutex_t * mutex )
```

**Нативный результат:** `void`.

**Форма вызова [`cute_mutex_destroy`](../os.lm2#L10963):**

```lm2
os\thread\cute_sync\cute_mutex_destroy(input_mutex)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке — варианты исходников:** [cute_sync.h:562](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-562) · [cute_sync.h:708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-708) · [cute_sync.h:891](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-891)

Источник: [cute_sync.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L97)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Мьютекс](https://ru.wikipedia.org/wiki/%D0%9C%D1%8C%D1%8E%D1%82%D0%B5%D0%BA%D1%81) · [Википедия: Synchronization (computer science) (англ.)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Википедия: Параллельные вычисления](https://ru.wikipedia.org/wiki/%D0%9F%D0%B0%D1%80%D0%B0%D0%BB%D0%BB%D0%B5%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Репозиторий: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_60b26145a6d4b5f6"></a>
## `cute_ram_size`

### Аргументы

C-объявление не задаёт прототип аргументов.

**Тип результата LMX:** `int`.

```c
int cute_ram_size ( )
```

Возвращает размер RAM машины в мегабайтах.

**Нативный результат:** `int`.

**Форма вызова `cute_ram_size`:** Объявление f() в C99 не задаёт требования к argument

**Реализация в заголовке — варианты исходников:** [cute_sync.h:675](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-675) · [cute_sync.h:856](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-856) · [cute_sync.h:1133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-1133)

Источник: [cute_sync.h:182](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L182) · [cute_sync.h:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L185)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Synchronization (computer science) (англ.)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Википедия: Параллельные вычисления](https://ru.wikipedia.org/wiki/%D0%9F%D0%B0%D1%80%D0%B0%D0%BB%D0%BB%D0%B5%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Репозиторий: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_2f396e4c4b5f2d11"></a>
## `cute_read_lock`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rw` | `@cute_rw_lock_t` | Блокировка чтения и записи, допускающая нескольких читателей либо одного исключительного писателя. † |

```c
void cute_read_lock ( cute_rw_lock_t * rw )
```

lock для чтения. Допускается одновременное использование нескольких читателей.

**Нативный результат:** `void`.

**Форма вызова [`cute_read_lock`](../os.lm2#L10973):**

```lm2
os\thread\cute_sync\cute_read_lock(input_rw)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_sync.h:1155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-1155)

Источник: [cute_sync.h:239](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L239) · [cute_sync.h:242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L242)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Synchronization (computer science) (англ.)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Википедия: Параллельные вычисления](https://ru.wikipedia.org/wiki/%D0%9F%D0%B0%D1%80%D0%B0%D0%BB%D0%BB%D0%B5%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Репозиторий: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_3e88166780ee8498"></a>
## `cute_read_unlock`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rw` | `@cute_rw_lock_t` | Блокировка чтения и записи, допускающая нескольких читателей либо одного исключительного писателя. † |

```c
void cute_read_unlock ( cute_rw_lock_t * rw )
```

Отменяет одиночный вызов `cute_read_lock`.

**Нативный результат:** `void`.

**Форма вызова [`cute_read_unlock`](../os.lm2#L10979):**

```lm2
os\thread\cute_sync\cute_read_unlock(input_rw)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_sync.h:1164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-1164)

Источник: [cute_sync.h:244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L244) · [cute_sync.h:247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L247)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Synchronization (computer science) (англ.)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Википедия: Параллельные вычисления](https://ru.wikipedia.org/wiki/%D0%9F%D0%B0%D1%80%D0%B0%D0%BB%D0%BB%D0%B5%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Репозиторий: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_5c534ed27f6792c0"></a>
## `cute_rw_lock_create`

### Аргументы

C-объявление не задаёт прототип аргументов.

**Тип результата LMX:** `cute_rw_lock_t`.

```c
cute_rw_lock_t cute_rw_lock_create ( )
```

Создает разблокированную lock чтения/записи взаимного исключения. Замок `rw` может безопасно храниться в stack.

**Нативный результат:** `cute_rw_lock_t`.

**Форма вызова `cute_rw_lock_create`:** Объявление f() в C99 не задаёт требования к argument

**Реализация в заголовке:** [cute_sync.h:1144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-1144)

Источник: [cute_sync.h:233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L233) · [cute_sync.h:237](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L237)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Synchronization (computer science) (англ.)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Википедия: Параллельные вычисления](https://ru.wikipedia.org/wiki/%D0%9F%D0%B0%D1%80%D0%B0%D0%BB%D0%BB%D0%B5%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Репозиторий: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_47bd4ab7f5be3f30"></a>
## `cute_rw_lock_destroy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rw` | `@cute_rw_lock_t` | Блокировка чтения и записи, допускающая нескольких читателей либо одного исключительного писателя. † |

```c
void cute_rw_lock_destroy ( cute_rw_lock_t * rw )
```

Уничтожает внутренние semaphore и mutex.

**Нативный результат:** `void`.

**Форма вызова [`cute_rw_lock_destroy`](../os.lm2#L10985):**

```lm2
os\thread\cute_sync\cute_rw_lock_destroy(input_rw)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_sync.h:1203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-1203)

Источник: [cute_sync.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L262) · [cute_sync.h:265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L265)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Synchronization (computer science) (англ.)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Википедия: Параллельные вычисления](https://ru.wikipedia.org/wiki/%D0%9F%D0%B0%D1%80%D0%B0%D0%BB%D0%BB%D0%B5%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Репозиторий: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_152910621df72896"></a>
## `cute_semaphore_create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `initial_count` | `int` | Начальное число доступных разрешений семафора. † |

**Тип результата LMX:** `cute_semaphore_t`.

```c
cute_semaphore_t cute_semaphore_create ( int initial_count )
```

Создает semaphore с начальным внутренним значением `initial_count`. Возвращает NULL в случае сбоя.

**Нативный результат:** `cute_semaphore_t`.

**Форма вызова [`cute_semaphore_create`](../os.lm2#L10769):**

```lm2
os\thread\cute_sync\cute_semaphore_create(input_initial_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке — варианты исходников:** [cute_sync.h:600](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-600) · [cute_sync.h:744](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-744) · [cute_sync.h:928](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-928) · [cute_sync.h:977](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-977)

Источник: [cute_sync.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L123) · [cute_sync.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L127)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Семафор (программирование)](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D0%BC%D0%B0%D1%84%D0%BE%D1%80_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Википедия: Synchronization (computer science) (англ.)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Википедия: Параллельные вычисления](https://ru.wikipedia.org/wiki/%D0%9F%D0%B0%D1%80%D0%B0%D0%BB%D0%BB%D0%B5%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Репозиторий: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_68cf45f9d492a2f7"></a>
## `cute_semaphore_destroy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `semaphore` | `@cute_semaphore_t` | Счётный семафор, разрешения которого синхронизируют доступ либо уведомляют ожидающие потоки. † |

```c
void cute_semaphore_destroy ( cute_semaphore_t * semaphore )
```

**Нативный результат:** `void`.

**Форма вызова [`cute_semaphore_destroy`](../os.lm2#L11035):**

```lm2
os\thread\cute_sync\cute_semaphore_destroy(input_semaphore)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке — варианты исходников:** [cute_sync.h:633](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-633) · [cute_sync.h:787](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-787) · [cute_sync.h:959](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-959) · [cute_sync.h:1043](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-1043)

Источник: [cute_sync.h:148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L148)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Семафор (программирование)](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D0%BC%D0%B0%D1%84%D0%BE%D1%80_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Википедия: Synchronization (computer science) (англ.)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Википедия: Параллельные вычисления](https://ru.wikipedia.org/wiki/%D0%9F%D0%B0%D1%80%D0%B0%D0%BB%D0%BB%D0%B5%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Репозиторий: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_2cbf2cb43b92c277"></a>
## `cute_semaphore_post`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `semaphore` | `@cute_semaphore_t` | Счётный семафор, разрешения которого синхронизируют доступ либо уведомляют ожидающие потоки. † |

**Тип результата LMX:** `int`.

```c
int cute_semaphore_post ( cute_semaphore_t * semaphore )
```

Автоматически увеличивает значение semaphore, а затем пробуждает спящий thread. Возвращает 1 в случае успеха, в противном случае — ноль.

**Нативный результат:** `int`.

**Форма вызова [`cute_semaphore_post`](../os.lm2#L11009):**

```lm2
os\thread\cute_sync\cute_semaphore_post(input_semaphore)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке — варианты исходников:** [cute_sync.h:608](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-608) · [cute_sync.h:752](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-752) · [cute_sync.h:937](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-937) · [cute_sync.h:990](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-990)

Источник: [cute_sync.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L129) · [cute_sync.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L133)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Семафор (программирование)](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D0%BC%D0%B0%D1%84%D0%BE%D1%80_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Википедия: Synchronization (computer science) (англ.)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Википедия: Параллельные вычисления](https://ru.wikipedia.org/wiki/%D0%9F%D0%B0%D1%80%D0%B0%D0%BB%D0%BB%D0%B5%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Репозиторий: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_324231e1dc372afe"></a>
## `cute_semaphore_try`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `semaphore` | `@cute_semaphore_t` | Счётный семафор, разрешения которого синхронизируют доступ либо уведомляют ожидающие потоки. † |

**Тип результата LMX:** `int`.

```c
int cute_semaphore_try ( cute_semaphore_t * semaphore )
```

Неблокирующая версия `cute_semaphore_wait`. Возвращает 1 в случае успеха, в противном случае — ноль.

**Нативный результат:** `int`.

**Форма вызова [`cute_semaphore_try`](../os.lm2#L11015):**

```lm2
os\thread\cute_sync\cute_semaphore_try(input_semaphore)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке — варианты исходников:** [cute_sync.h:615](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-615) · [cute_sync.h:772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-772) · [cute_sync.h:942](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-942) · [cute_sync.h:1002](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-1002)

Источник: [cute_sync.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L135) · [cute_sync.h:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L139)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Семафор (программирование)](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D0%BC%D0%B0%D1%84%D0%BE%D1%80_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Википедия: Synchronization (computer science) (англ.)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Википедия: Параллельные вычисления](https://ru.wikipedia.org/wiki/%D0%9F%D0%B0%D1%80%D0%B0%D0%BB%D0%BB%D0%B5%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Репозиторий: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_03970cc22bab7d03"></a>
## `cute_semaphore_value`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `semaphore` | `@cute_semaphore_t` | Счётный семафор, разрешения которого синхронизируют доступ либо уведомляют ожидающие потоки. † |

**Тип результата LMX:** `int`.

```c
int cute_semaphore_value ( cute_semaphore_t * semaphore )
```

**Нативный результат:** `int`.

**Форма вызова [`cute_semaphore_value`](../os.lm2#L11020):**

```lm2
os\thread\cute_sync\cute_semaphore_value(input_semaphore)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке — варианты исходников:** [cute_sync.h:628](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-628) · [cute_sync.h:782](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-782) · [cute_sync.h:952](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-952) · [cute_sync.h:1033](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-1033)

Источник: [cute_sync.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L147)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Семафор (программирование)](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D0%BC%D0%B0%D1%84%D0%BE%D1%80_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Википедия: Synchronization (computer science) (англ.)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Википедия: Параллельные вычисления](https://ru.wikipedia.org/wiki/%D0%9F%D0%B0%D1%80%D0%B0%D0%BB%D0%BB%D0%B5%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Репозиторий: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_f3cbf45c69d469f5"></a>
## `cute_semaphore_wait`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `semaphore` | `@cute_semaphore_t` | Счётный семафор, разрешения которого синхронизируют доступ либо уведомляют ожидающие потоки. † |

**Тип результата LMX:** `int`.

```c
int cute_semaphore_wait ( cute_semaphore_t * semaphore )
```

Приостанавливает выполнение вызывающего thread, если значение semaphore не является положительным. После этого значение будет уменьшаться атомарно. Возвращает 1 в случае успеха, в противном случае — ноль.

**Нативный результат:** `int`.

**Форма вызова [`cute_semaphore_wait`](../os.lm2#L11027):**

```lm2
os\thread\cute_sync\cute_semaphore_wait(input_semaphore)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке — варианты исходников:** [cute_sync.h:621](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-621) · [cute_sync.h:777](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-777) · [cute_sync.h:947](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-947) · [cute_sync.h:1015](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-1015)

Источник: [cute_sync.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L141) · [cute_sync.h:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L146)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Семафор (программирование)](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D0%BC%D0%B0%D1%84%D0%BE%D1%80_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Википедия: Synchronization (computer science) (англ.)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Википедия: Параллельные вычисления](https://ru.wikipedia.org/wiki/%D0%9F%D0%B0%D1%80%D0%B0%D0%BB%D0%BB%D0%B5%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Репозиторий: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_b69fbdd447c214db"></a>
## `cute_thread_create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `func` | `cute_thread_fn` | Начальная функция нового потока, выполняемая с переданным пользовательским контекстом. † |
| `name` | `const_char_ptr` | Диагностическое имя нового потока на поддерживаемых платформах. † |
| `udata` | `@` | Контекст приложения, передаваемый начальной функции потока. † |

**Тип результата LMX:** `@cute_thread_t`.

```c
cute_thread_t * cute_thread_create ( cute_thread_fn func , const char * name , void * udata )
```

**Нативный результат:** `cute_thread_t *`.

**Форма вызова [`cute_thread_create`](../os.lm2#L10783):**

```lm2
os\thread\cute_sync\cute_thread_create(input_func input_name input_udata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке — варианты исходников:** [cute_sync.h:638](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-638) · [cute_sync.h:792](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-792) · [cute_sync.h:1074](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-1074)

Источник: [cute_sync.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L150)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Synchronization (computer science) (англ.)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Википедия: Параллельные вычисления](https://ru.wikipedia.org/wiki/%D0%9F%D0%B0%D1%80%D0%B0%D0%BB%D0%BB%D0%B5%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Репозиторий: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_d6b36eff8e33b8ad"></a>
## `cute_thread_detach`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `thread` | `@cute_thread_t` | Дескриптор выполняющегося либо завершённого потока для проверки состояния или ожидания завершения. † |

```c
void cute_thread_detach ( cute_thread_t * thread )
```

Оптимизация, означающая, что thread никогда не будет вызывать `cute_thread_wait`. Полезно для некоторых долгоживущих thread. Недопустимо вызывать `cute_thread_wait` в отдельном thread. Недопустимо вызывать `cute_thread_wait` в thread более одного раза. Более подробное описание смотрите по этой ссылке: https://wiki.libsdl.org/SDL3/SDL_DetachThread.

**Нативный результат:** `void`.

**Форма вызова [`cute_thread_detach`](../os.lm2#L11068):**

```lm2
os\thread\cute_sync\cute_thread_detach(input_thread)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке — варианты исходников:** [cute_sync.h:643](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-643) · [cute_sync.h:800](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-800) · [cute_sync.h:1093](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-1093)

Источник: [cute_sync.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L152) · [cute_sync.h:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L159)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Synchronization (computer science) (англ.)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Википедия: Параллельные вычисления](https://ru.wikipedia.org/wiki/%D0%9F%D0%B0%D1%80%D0%B0%D0%BB%D0%BB%D0%B5%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Репозиторий: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_600144cc7da8077f"></a>
## `cute_thread_get_id`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `thread` | `@cute_thread_t` | Дескриптор выполняющегося либо завершённого потока для проверки состояния или ожидания завершения. † |

**Тип результата LMX:** `cute_thread_id_t`.

```c
cute_thread_id_t cute_thread_get_id ( cute_thread_t * thread )
```

**Нативный результат:** `cute_thread_id_t`.

**Форма вызова [`cute_thread_get_id`](../os.lm2#L11045):**

```lm2
os\thread\cute_sync\cute_thread_get_id(input_thread)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке — варианты исходников:** [cute_sync.h:648](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-648) · [cute_sync.h:805](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-805) · [cute_sync.h:1098](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-1098)

Источник: [cute_sync.h:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L160)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Synchronization (computer science) (англ.)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Википедия: Параллельные вычисления](https://ru.wikipedia.org/wiki/%D0%9F%D0%B0%D1%80%D0%B0%D0%BB%D0%BB%D0%B5%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Репозиторий: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_9c76f3f12ee1686d"></a>
## `cute_thread_id`

### Аргументы

C-объявление не задаёт прототип аргументов.

**Тип результата LMX:** `cute_thread_id_t`.

```c
cute_thread_id_t cute_thread_id ( )
```

**Нативный результат:** `cute_thread_id_t`.

**Форма вызова `cute_thread_id`:** Объявление f() в C99 не задаёт требования к argument

**Реализация в заголовке — варианты исходников:** [cute_sync.h:653](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-653) · [cute_sync.h:810](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-810) · [cute_sync.h:1103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-1103)

Источник: [cute_sync.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L161)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Synchronization (computer science) (англ.)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Википедия: Параллельные вычисления](https://ru.wikipedia.org/wiki/%D0%9F%D0%B0%D1%80%D0%B0%D0%BB%D0%BB%D0%B5%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Репозиторий: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_def9e8b0c15c1ce1"></a>
## `cute_thread_wait`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `thread` | `@cute_thread_t` | Дескриптор выполняющегося либо завершённого потока для проверки состояния или ожидания завершения. † |

**Тип результата LMX:** `int`.

```c
int cute_thread_wait ( cute_thread_t * thread )
```

Ожидает завершения thread (если он еще не завершился) и возвращает код возврата thread. Если thread не был отсоединен, эту function необходимо использовать, в противном случае утечкой считается оставление thread висеть (даже если он завершил выполнение и вернулся).

**Нативный результат:** `int`.

**Форма вызова [`cute_thread_wait`](../os.lm2#L11057):**

```lm2
os\thread\cute_sync\cute_thread_wait(input_thread)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке — варианты исходников:** [cute_sync.h:658](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-658) · [cute_sync.h:815](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-815) · [cute_sync.h:1108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-1108)

Источник: [cute_sync.h:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L163) · [cute_sync.h:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L169)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Synchronization (computer science) (англ.)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Википедия: Параллельные вычисления](https://ru.wikipedia.org/wiki/%D0%9F%D0%B0%D1%80%D0%B0%D0%BB%D0%BB%D0%B5%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Репозиторий: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_5309bdba957c9aad"></a>
## `cute_threadpool_add_task`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pool` | `@cute_threadpool_t` | Пул рабочих потоков с очередью заданий и потоками, выполняющими эти задания. † |
| `func` | `cute_threadpool_add_task_func_callback` | Рабочая функция, вызываемая потоком пула с переданным параметром задания. † |
| `param` | `@` | Данные приложения, передаваемые функции поставленного в очередь задания при запуске. † |

```c
void cute_threadpool_add_task ( cute_threadpool_t * pool , void ( * func ) ( void * ) , void * param )
```

Атомарно добавляет одну задачу во внутренний stack задач (порядок FIFO). Задача представлена ​​в виде function pointer `func`, которая работает. `param` передается `func` при запуске задачи.

**Нативный результат:** `void`.

**Форма вызова [`cute_threadpool_add_task`](../os.lm2#L10866):**

```lm2
os\thread\cute_sync\cute_threadpool_add_task(input_pool input_func input_param)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_sync.h:1307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-1307)

Источник: [cute_sync.h:281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L281) · [cute_sync.h:286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L286)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Synchronization (computer science) (англ.)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Википедия: Параллельные вычисления](https://ru.wikipedia.org/wiki/%D0%9F%D0%B0%D1%80%D0%B0%D0%BB%D0%BB%D0%B5%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Репозиторий: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_0f6eb245efb585b9"></a>
## `cute_threadpool_create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `thread_count` | `int` | Число рабочих потоков, создаваемых в пуле. † |
| `mem_ctx` | `@` | Контекст выделителя приложения для динамической памяти пула; ноль означает отсутствие пользовательского контекста. † |

**Тип результата LMX:** `@cute_threadpool_t`.

```c
cute_threadpool_t * cute_threadpool_create ( int thread_count , void * mem_ctx )
```

Создает пул потоков, содержащий `thread_count`, полезный для реализации систем заданий/задач. `mem_ctx` может быть NULL и используется для целей пользовательского распределения.

Возвращает NULL в случае ошибки. Возвращает NULL, если `CUTE_SYNC_CACHELINE_SIZE` меньше фактического размера строки cache на данной машине. `CUTE_SYNC_CACHELINE_SIZE` по умолчанию равен 128 byte, и его можно переопределить, определив CUTE_SYNC_CACHELINE_SIZE перед включением cute_sync.h.

Делает скромную попытку выравнивания memory, чтобы избежать ложного разделения в качестве оптимизации.

**Нативный результат:** `cute_threadpool_t *`.

**Форма вызова [`cute_threadpool_create`](../os.lm2#L10797):**

```lm2
os\thread\cute_sync\cute_threadpool_create(input_thread_count input_mem_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_sync.h:1285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-1285)

Источник: [cute_sync.h:269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L269) · [cute_sync.h:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L279)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Synchronization (computer science) (англ.)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Википедия: Параллельные вычисления](https://ru.wikipedia.org/wiki/%D0%9F%D0%B0%D1%80%D0%B0%D0%BB%D0%BB%D0%B5%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Репозиторий: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_c826adbcc3ff62e6"></a>
## `cute_threadpool_destroy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pool` | `@cute_threadpool_t` | Пул рабочих потоков с очередью заданий и потоками, выполняющими эти задания. † |

```c
void cute_threadpool_destroy ( cute_threadpool_t * pool )
```

Очищает все ресурсы, созданные из `cute_threadpool_create`.

**Нативный результат:** `void`.

**Форма вызова [`cute_threadpool_destroy`](../os.lm2#L11078):**

```lm2
os\thread\cute_sync\cute_threadpool_destroy(input_pool)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_sync.h:1363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-1363)

Источник: [cute_sync.h:299](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L299) · [cute_sync.h:302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L302)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Synchronization (computer science) (англ.)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Википедия: Параллельные вычисления](https://ru.wikipedia.org/wiki/%D0%9F%D0%B0%D1%80%D0%B0%D0%BB%D0%BB%D0%B5%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Репозиторий: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_7ca1d6785cfa4b14"></a>
## `cute_threadpool_kick`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pool` | `@cute_threadpool_t` | Пул рабочих потоков с очередью заданий и потоками, выполняющими эти задания. † |

```c
void cute_threadpool_kick ( cute_threadpool_t * pool )
```

Пробуждает внутренние thread для выполнения задач и немедленно возвращается.

**Нативный результат:** `void`.

**Форма вызова [`cute_threadpool_kick`](../os.lm2#L11084):**

```lm2
os\thread\cute_sync\cute_threadpool_kick(input_pool)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_sync.h:1348](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-1348)

Источник: [cute_sync.h:294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L294) · [cute_sync.h:297](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L297)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Synchronization (computer science) (англ.)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Википедия: Параллельные вычисления](https://ru.wikipedia.org/wiki/%D0%9F%D0%B0%D1%80%D0%B0%D0%BB%D0%BB%D0%B5%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Репозиторий: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_892a8321564b6f4c"></a>
## `cute_threadpool_kick_and_wait`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pool` | `@cute_threadpool_t` | Пул рабочих потоков с очередью заданий и потоками, выполняющими эти задания. † |

```c
void cute_threadpool_kick_and_wait ( cute_threadpool_t * pool )
```

Пробуждает внутренние thread для выполнения задач и ожидает завершения всех задач перед возвратом. Вызывающий thread поможет выполнить доступные задачи во время ожидания.

**Нативный результат:** `void`.

**Форма вызова [`cute_threadpool_kick_and_wait`](../os.lm2#L11091):**

```lm2
os\thread\cute_sync\cute_threadpool_kick_and_wait(input_pool)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_sync.h:1328](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-1328)

Источник: [cute_sync.h:288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L288) · [cute_sync.h:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L292)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Synchronization (computer science) (англ.)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Википедия: Параллельные вычисления](https://ru.wikipedia.org/wiki/%D0%9F%D0%B0%D1%80%D0%B0%D0%BB%D0%BB%D0%B5%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Репозиторий: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_54d4465b6ed2b8a7"></a>
## `cute_trylock`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mutex` | `@cute_mutex_t` | Мьютекс, защищающий доступ к общему состоянию. † |

**Тип результата LMX:** `int`.

```c
int cute_trylock ( cute_mutex_t * mutex )
```

Пытается заблокировать mutex без lock. Возвращает единицу, если была получена lock, в противном случае возвращает ноль.

**Нативный результат:** `int`.

**Форма вызова [`cute_trylock`](../os.lm2#L10949):**

```lm2
os\thread\cute_sync\cute_trylock(input_mutex)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке — варианты исходников:** [cute_sync.h:556](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-556) · [cute_sync.h:702](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-702) · [cute_sync.h:886](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-886)

Источник: [cute_sync.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L92) · [cute_sync.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L96)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Synchronization (computer science) (англ.)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Википедия: Параллельные вычисления](https://ru.wikipedia.org/wiki/%D0%9F%D0%B0%D1%80%D0%B0%D0%BB%D0%BB%D0%B5%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Репозиторий: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_8a6f831c599e07f8"></a>
## `cute_unlock`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mutex` | `@cute_mutex_t` | Мьютекс, защищающий доступ к общему состоянию. † |

**Тип результата LMX:** `int`.

```c
int cute_unlock ( cute_mutex_t * mutex )
```

Возвращает 1 в случае успеха, в противном случае — ноль.

**Нативный результат:** `int`.

**Форма вызова [`cute_unlock`](../os.lm2#L10955):**

```lm2
os\thread\cute_sync\cute_unlock(input_mutex)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке — варианты исходников:** [cute_sync.h:549](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-549) · [cute_sync.h:696](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-696) · [cute_sync.h:880](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-880)

Источник: [cute_sync.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L87) · [cute_sync.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L90)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Synchronization (computer science) (англ.)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Википедия: Параллельные вычисления](https://ru.wikipedia.org/wiki/%D0%9F%D0%B0%D1%80%D0%B0%D0%BB%D0%BB%D0%B5%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Репозиторий: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_daaa4b874469aac3"></a>
## `cute_write_lock`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rw` | `@cute_rw_lock_t` | Блокировка чтения и записи, допускающая нескольких читателей либо одного исключительного писателя. † |

```c
void cute_write_lock ( cute_rw_lock_t * rw )
```

Замки для записи. При lock записи может присутствовать только один писатель и ни один читатель.

Будет ждать, пока активные читатели позвонят по `cute_read_unlock` или активные писатели позвонят по `cute_write_unlock`.

**Нативный результат:** `void`.

**Форма вызова [`cute_write_lock`](../os.lm2#L10991):**

```lm2
os\thread\cute_sync\cute_write_lock(input_rw)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_sync.h:1175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-1175)

Источник: [cute_sync.h:249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L249) · [cute_sync.h:255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L255)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Synchronization (computer science) (англ.)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Википедия: Параллельные вычисления](https://ru.wikipedia.org/wiki/%D0%9F%D0%B0%D1%80%D0%B0%D0%BB%D0%BB%D0%B5%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Репозиторий: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_99ea10d80d5e2f0a"></a>
## `cute_write_unlock`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rw` | `@cute_rw_lock_t` | Блокировка чтения и записи, допускающая нескольких читателей либо одного исключительного писателя. † |

```c
void cute_write_unlock ( cute_rw_lock_t * rw )
```

Отменяет одиночный вызов `cute_write_lock`.

**Нативный результат:** `void`.

**Форма вызова [`cute_write_unlock`](../os.lm2#L10997):**

```lm2
os\thread\cute_sync\cute_write_unlock(input_rw)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [cute_sync.h:1189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-1189)

Источник: [cute_sync.h:257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L257) · [cute_sync.h:260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L260)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Synchronization (computer science) (англ.)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Википедия: Параллельные вычисления](https://ru.wikipedia.org/wiki/%D0%9F%D0%B0%D1%80%D0%B0%D0%BB%D0%BB%D0%B5%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Репозиторий: cute_sync](https://github.com/RandyGaul/cute_headers)
