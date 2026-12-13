# bundles_extra:cute_sync — справка по методам

Закреплённая версия исходников: `1.02`. Лицензия: zlib (выбранный вариант; вариант с передачей в общественное достояние также сохранён).

<a id="example"></a>
## Пример на LMX · `cute_atomic_get`

В атомарном счётчике хранится число завершённых задач из 50. Пусть `cute_atomic_set` записал туда 42.

```lm2
JobsLeft:
    @os\thread\cute_sync\cute_atomic_int_t: completed
    return: int
    run:
        int: finished := os\thread\cute_sync\cute_atomic_get(completed)
        return: 50 - finished
```

В момент чтения осталось 8 задач. Следующее чтение может дать другой результат, если работу продолжает соседний поток.

[`cute_atomic_get`](#method-capi_1485a27592554898)

## Практические примеры

- [Учитывать свободные места семафором](#scenario-more_systems_cute_semaphore)

## Примеры вызовов

[`cute_cacheline_size`](#worked-capi_093da2395376c214) · [`cute_core_count`](#worked-capi_1e5cf3e629de3a08) · [`cute_ram_size`](#worked-capi_60b26145a6d4b5f6)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_3b197b4c8378747a"></a>
## `cute_atomic_add`

Реализация атомики. Используйте реализацию SDL3, если она доступна, в противном случае compiler, подобные WIN32 и GCC, поддерживаются «из коробки».

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `atomic` | `@cute_atomic_int_t` | Общая целочисленная ячейка, доступ к которой выполняется атомарно. † |
| `addend` | `int` | Знаковое приращение, атомарно добавляемое к общему целому числу. † |

**Тип результата LMX:** `int`.

```c
int cute_atomic_add ( cute_atomic_int_t * atomic , int addend )
```

**Нативный результат:** `int`.

**Форма вызова [`cute_atomic_add`](../os.lm2#L11170):**

```lm2
os\thread\cute_sync\cute_atomic_add(input_atomic input_addend)
```

**Реализация в заголовке — варианты исходников:** [cute_sync.h:399](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-399) · [Адаптер LMX: os.lm2:11161](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11161) · [cute_sync.h:436](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-436) · [Адаптер LMX: os.lm2:11161](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11161) · [cute_sync.h:482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-482) · [Адаптер LMX: os.lm2:11161](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11161)

Источник: [cute_sync.h:395](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-395) · [Адаптер LMX: os.lm2:11161](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11161) · [cute_sync.h:190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-190) · [Адаптер LMX: os.lm2:11161](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11161)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Линеаризуемость](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B0%D1%80%D0%B8%D0%B7%D1%83%D0%B5%D0%BC%D0%BE%D1%81%D1%82%D1%8C) · [Википедия: Synchronization (computer science) (англ.)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Википедия: Параллельные вычисления](https://ru.wikipedia.org/wiki/%D0%9F%D0%B0%D1%80%D0%B0%D0%BB%D0%BB%D0%B5%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Репозиторий: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_9b0f17d04a998de7"></a>
## `cute_atomic_cas`

atomic устанавливает `atomic` в `value`, если `expected` равен `atomic`. Возвращает 1 установленного значения, в противном случае — 0.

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

**Нативный результат:** `int`.

**Форма вызова [`cute_atomic_cas`](../os.lm2#L11196):**

```lm2
os\thread\cute_sync\cute_atomic_cas(input_atomic input_expected input_value)
```

**Реализация в заголовке — варианты исходников:** [cute_sync.h:414](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-414) · [Адаптер LMX: os.lm2:11187](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11187) · [cute_sync.h:451](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-451) · [Адаптер LMX: os.lm2:11187](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11187) · [cute_sync.h:504](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-504) · [Адаптер LMX: os.lm2:11187](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11187)

Источник: [cute_sync.h:202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-202) · [Адаптер LMX: os.lm2:11187](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11187) · [cute_sync.h:206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-206) · [Адаптер LMX: os.lm2:11187](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11187)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Линеаризуемость](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B0%D1%80%D0%B8%D0%B7%D1%83%D0%B5%D0%BC%D0%BE%D1%81%D1%82%D1%8C) · [Википедия: Synchronization (computer science) (англ.)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Википедия: Параллельные вычисления](https://ru.wikipedia.org/wiki/%D0%9F%D0%B0%D1%80%D0%B0%D0%BB%D0%BB%D0%B5%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Репозиторий: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_1485a27592554898"></a>
## `cute_atomic_get`

atomic извлекает значение по адресу `atomic`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `atomic` | `@cute_atomic_int_t` | Общая целочисленная ячейка, доступ к которой выполняется атомарно. † |

**Тип результата LMX:** `int`.

```c
int cute_atomic_get ( cute_atomic_int_t * atomic )
```

**Нативный результат:** `int`.

**Форма вызова [`cute_atomic_get`](../os.lm2#L11262):**

```lm2
os\thread\cute_sync\cute_atomic_get(input_atomic)
```

**Реализация в заголовке — варианты исходников:** [cute_sync.h:409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-409) · [Адаптер LMX: os.lm2:11256](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11256) · [cute_sync.h:446](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-446) · [Адаптер LMX: os.lm2:11256](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11256) · [cute_sync.h:499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-499) · [Адаптер LMX: os.lm2:11256](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11256)

Источник: [cute_sync.h:197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-197) · [Адаптер LMX: os.lm2:11256](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11256) · [cute_sync.h:200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-200) · [Адаптер LMX: os.lm2:11256](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11256)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Линеаризуемость](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B0%D1%80%D0%B8%D0%B7%D1%83%D0%B5%D0%BC%D0%BE%D1%81%D1%82%D1%8C) · [Википедия: Synchronization (computer science) (англ.)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Википедия: Параллельные вычисления](https://ru.wikipedia.org/wiki/%D0%9F%D0%B0%D1%80%D0%B0%D0%BB%D0%BB%D0%B5%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Репозиторий: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_9a15bfa1eda3f4fa"></a>
## `cute_atomic_ptr_cas`

atomic устанавливает `atomic` в `value`, если `expected` равен `atomic`. Возвращает 1 установленного значения, в противном случае — 0.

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

**Нативный результат:** `int`.

**Форма вызова [`cute_atomic_ptr_cas`](../os.lm2#L11251):**

```lm2
os\thread\cute_sync\cute_atomic_ptr_cas(input_atomic input_expected input_value)
```

**Реализация в заголовке — варианты исходников:** [cute_sync.h:429](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-429) · [Адаптер LMX: os.lm2:11242](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11242) · [cute_sync.h:468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-468) · [Адаптер LMX: os.lm2:11242](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11242) · [cute_sync.h:526](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-526) · [Адаптер LMX: os.lm2:11242](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11242)

Источник: [cute_sync.h:218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-218) · [Адаптер LMX: os.lm2:11242](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11242) · [cute_sync.h:222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-222) · [Адаптер LMX: os.lm2:11242](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11242)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Линеаризуемость](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B0%D1%80%D0%B8%D0%B7%D1%83%D0%B5%D0%BC%D0%BE%D1%81%D1%82%D1%8C) · [Википедия: Synchronization (computer science) (англ.)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Википедия: Параллельные вычисления](https://ru.wikipedia.org/wiki/%D0%9F%D0%B0%D1%80%D0%B0%D0%BB%D0%BB%D0%B5%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Репозиторий: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_0e1dd35e3e87f689"></a>
## `cute_atomic_ptr_get`

atomic извлекает значение по адресу `atomic`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `atomic` | `@@` | Адрес общей ячейки указателя, доступ к которой выполняется атомарно. † |

**Тип результата LMX:** `@`.

```c
void * cute_atomic_ptr_get ( void * * atomic )
```

**Нативный результат:** `void *`.

**Форма вызова [`cute_atomic_ptr_get`](../os.lm2#L11462):**

```lm2
os\thread\cute_sync\cute_atomic_ptr_get(input_atomic)
```

**Реализация в заголовке — варианты исходников:** [cute_sync.h:424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-424) · [Адаптер LMX: os.lm2:11456](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11456) · [cute_sync.h:463](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-463) · [Адаптер LMX: os.lm2:11456](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11456) · [cute_sync.h:521](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-521) · [Адаптер LMX: os.lm2:11456](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11456)

Источник: [cute_sync.h:213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-213) · [Адаптер LMX: os.lm2:11456](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11456) · [cute_sync.h:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-216) · [Адаптер LMX: os.lm2:11456](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11456)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Линеаризуемость](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B0%D1%80%D0%B8%D0%B7%D1%83%D0%B5%D0%BC%D0%BE%D1%81%D1%82%D1%8C) · [Википедия: Synchronization (computer science) (англ.)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Википедия: Параллельные вычисления](https://ru.wikipedia.org/wiki/%D0%9F%D0%B0%D1%80%D0%B0%D0%BB%D0%BB%D0%B5%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Репозиторий: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_0110f724f313e669"></a>
## `cute_atomic_ptr_set`

atomic устанавливает `value` в `atomic` и возвращает старое значение в `atomic`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `atomic` | `@@` | Адрес общей ячейки указателя, доступ к которой выполняется атомарно. † |
| `value` | `@` | Новое значение для атомарной записи. † |

**Тип результата LMX:** `@`.

```c
void * cute_atomic_ptr_set ( void * * atomic , void * value )
```

**Нативный результат:** `void *`.

**Форма вызова [`cute_atomic_ptr_set`](../os.lm2#L11237):**

```lm2
os\thread\cute_sync\cute_atomic_ptr_set(input_atomic input_value)
```

**Реализация в заголовке — варианты исходников:** [cute_sync.h:419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-419) · [Адаптер LMX: os.lm2:11229](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11229) · [cute_sync.h:458](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-458) · [Адаптер LMX: os.lm2:11229](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11229) · [cute_sync.h:509](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-509) · [Адаптер LMX: os.lm2:11229](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11229)

Источник: [cute_sync.h:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-208) · [Адаптер LMX: os.lm2:11229](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11229) · [cute_sync.h:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-211) · [Адаптер LMX: os.lm2:11229](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11229)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Линеаризуемость](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B0%D1%80%D0%B8%D0%B7%D1%83%D0%B5%D0%BC%D0%BE%D1%81%D1%82%D1%8C) · [Википедия: Synchronization (computer science) (англ.)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Википедия: Параллельные вычисления](https://ru.wikipedia.org/wiki/%D0%9F%D0%B0%D1%80%D0%B0%D0%BB%D0%BB%D0%B5%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Репозиторий: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_fb5c01c55b8ba325"></a>
## `cute_atomic_set`

atomic устанавливает `value` в `atomic` и возвращает старое значение в `atomic`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `atomic` | `@cute_atomic_int_t` | Общая целочисленная ячейка, доступ к которой выполняется атомарно. † |
| `value` | `int` | Новое значение для атомарной записи. † |

**Тип результата LMX:** `int`.

```c
int cute_atomic_set ( cute_atomic_int_t * atomic , int value )
```

**Нативный результат:** `int`.

**Форма вызова [`cute_atomic_set`](../os.lm2#L11182):**

```lm2
os\thread\cute_sync\cute_atomic_set(input_atomic input_value)
```

**Реализация в заголовке — варианты исходников:** [cute_sync.h:404](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-404) · [Адаптер LMX: os.lm2:11174](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11174) · [cute_sync.h:441](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-441) · [Адаптер LMX: os.lm2:11174](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11174) · [cute_sync.h:487](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-487) · [Адаптер LMX: os.lm2:11174](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11174)

Источник: [cute_sync.h:192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-192) · [Адаптер LMX: os.lm2:11174](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11174) · [cute_sync.h:195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-195) · [Адаптер LMX: os.lm2:11174](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11174)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Линеаризуемость](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B0%D1%80%D0%B8%D0%B7%D1%83%D0%B5%D0%BC%D0%BE%D1%81%D1%82%D1%8C) · [Википедия: Synchronization (computer science) (англ.)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Википедия: Параллельные вычисления](https://ru.wikipedia.org/wiki/%D0%9F%D0%B0%D1%80%D0%B0%D0%BB%D0%BB%D0%B5%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Репозиторий: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_093da2395376c214"></a>
## `cute_cacheline_size`

Возвращает длину строки кеша первого уровня в байтах.

### Аргументы

Без аргументов.

**Тип результата LMX:** `int`.

```c
cute_cacheline_size();
```

**Форма вызова [`cute_cacheline_size`](../typed/os.lm2#L141):**

```lm2
os\thread\cute_sync\cute_cacheline_size()
```

<a id="worked-capi_093da2395376c214"></a>
**Пример на LMX · `cute_cacheline_size`**

Расположим счётчики в разных строках кеша. Найдём смещение четвёртого счётчика от начала выровненного буфера.

```lm2
int:
    lineBytes := os\thread\cute_sync\cute_cacheline_size()
    offset := lineBytes > 0 ? 3 * lineBytes : 0
```

Для строки в 64 байта смещение равно 192 байтам. Нулевое смещение здесь означает, что длину строки определить не удалось.

**Реализация C** [cute_sync.h:1121 (cute_cacheline_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-1121) · [Адаптер LMX: os.lm2:137](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftyped%2Fos.lm2&lang=ru#line-137)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Synchronization (computer science) (англ.)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Википедия: Параллельные вычисления](https://ru.wikipedia.org/wiki/%D0%9F%D0%B0%D1%80%D0%B0%D0%BB%D0%BB%D0%B5%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Репозиторий: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_1e5cf3e629de3a08"></a>
## `cute_core_count`

Возвращает число логических процессоров, доступных системе.

### Аргументы

Без аргументов.

**Тип результата LMX:** `int`.

```c
cute_core_count();
```

**Форма вызова [`cute_core_count`](../typed/os.lm2#L145):**

```lm2
os\thread\cute_sync\cute_core_count()
```

<a id="worked-capi_1e5cf3e629de3a08"></a>
**Пример на LMX · `cute_core_count`**

Оставим один логический процессор для интерфейса программы, остальные выделим рабочим потокам.

```lm2
int: cores := os\thread\cute_sync\cute_core_count(), workers := cores > 1 ? cores - 1 : 1
```

При восьми процессорах получим семь рабочих потоков. Если процессор один или число неизвестно, создадим один поток.

**Реализация C** [cute_sync.h:1116 (cute_core_count)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-1116) · [Адаптер LMX: os.lm2:137](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftyped%2Fos.lm2&lang=ru#line-137)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Synchronization (computer science) (англ.)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Википедия: Параллельные вычисления](https://ru.wikipedia.org/wiki/%D0%9F%D0%B0%D1%80%D0%B0%D0%BB%D0%BB%D0%B5%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Репозиторий: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_4db5a852c15c5a59"></a>
## `cute_cv_create`

Создает условную переменную, используемую для перевода thread в режим сна или пробуждения.

### Аргументы

C-объявление не задаёт прототип аргументов.

**Тип результата LMX:** `cute_cv_t`.

```c
cute_cv_t cute_cv_create ( )
```

**Нативный результат:** `cute_cv_t`.

**Форма вызова `cute_cv_create`:** Объявление f() в C99 не задаёт требования к argument

**Реализация в заголовке — варианты исходников:** [cute_sync.h:567](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-567) · [Описание LMX: bundles_extra_cute_sync.lmx:60](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sync.lmx&lang=ru#line-60) · [cute_sync.h:713](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-713) · [Описание LMX: bundles_extra_cute_sync.lmx:60](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sync.lmx&lang=ru#line-60) · [cute_sync.h:896](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-896) · [Описание LMX: bundles_extra_cute_sync.lmx:60](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sync.lmx&lang=ru#line-60)

Источник: [cute_sync.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-99) · [Описание LMX: bundles_extra_cute_sync.lmx:60](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sync.lmx&lang=ru#line-60) · [cute_sync.h:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-102) · [Описание LMX: bundles_extra_cute_sync.lmx:60](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sync.lmx&lang=ru#line-60)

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

**Форма вызова [`cute_cv_destroy`](../os.lm2#L11289):**

```lm2
os\thread\cute_sync\cute_cv_destroy(input_cv)
```

**Реализация в заголовке — варианты исходников:** [cute_sync.h:595](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-595) · [Адаптер LMX: os.lm2:11285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11285) · [cute_sync.h:738](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-738) · [Адаптер LMX: os.lm2:11285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11285) · [cute_sync.h:921](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-921) · [Адаптер LMX: os.lm2:11285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11285)

Источник: [cute_sync.h:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-121) · [Адаптер LMX: os.lm2:11285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11285)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Synchronization (computer science) (англ.)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Википедия: Параллельные вычисления](https://ru.wikipedia.org/wiki/%D0%9F%D0%B0%D1%80%D0%B0%D0%BB%D0%BB%D0%B5%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Репозиторий: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_56735de19e06366b"></a>
## `cute_cv_wait`

Размещает thread для ожидания условной переменной. Возвращает 1 в случае успеха, в противном случае — ноль.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cv` | `@cute_cv_t` | Условная переменная для ожидания потоков и их пробуждения при изменении общего состояния. † |
| `mutex` | `@cute_mutex_t` | Захваченный мьютекс, освобождаемый на время ожидания и повторно захватываемый перед возвратом. † |

**Тип результата LMX:** `int`.

```c
int cute_cv_wait ( cute_cv_t * cv , cute_mutex_t * mutex )
```

**Нативный результат:** `int`.

**Форма вызова [`cute_cv_wait`](../os.lm2#L11209):**

```lm2
os\thread\cute_sync\cute_cv_wait(input_cv input_mutex)
```

**Реализация в заголовке — варианты исходников:** [cute_sync.h:588](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-588) · [Адаптер LMX: os.lm2:11201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11201) · [cute_sync.h:733](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-733) · [Адаптер LMX: os.lm2:11201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11201) · [cute_sync.h:916](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-916) · [Адаптер LMX: os.lm2:11201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11201)

Источник: [cute_sync.h:116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-116) · [Адаптер LMX: os.lm2:11201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11201) · [cute_sync.h:120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-120) · [Адаптер LMX: os.lm2:11201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11201)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Synchronization (computer science) (англ.)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Википедия: Параллельные вычисления](https://ru.wikipedia.org/wiki/%D0%9F%D0%B0%D1%80%D0%B0%D0%BB%D0%BB%D0%B5%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Репозиторий: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_bb4c907529177bf3"></a>
## `cute_cv_wake_all`

Сигнализирует о пробуждении всем спящим thread, ожидающим условной переменной. Возвращает 1 в случае успеха, в противном случае — ноль.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cv` | `@cute_cv_t` | Условная переменная для ожидания потоков и их пробуждения при изменении общего состояния. † |

**Тип результата LMX:** `int`.

```c
int cute_cv_wake_all ( cute_cv_t * cv )
```

**Нативный результат:** `int`.

**Форма вызова [`cute_cv_wake_all`](../os.lm2#L11274):**

```lm2
os\thread\cute_sync\cute_cv_wake_all(input_cv)
```

**Реализация в заголовке — варианты исходников:** [cute_sync.h:574](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-574) · [Адаптер LMX: os.lm2:11267](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11267) · [cute_sync.h:721](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-721) · [Адаптер LMX: os.lm2:11267](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11267) · [cute_sync.h:904](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-904) · [Адаптер LMX: os.lm2:11267](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11267)

Источник: [cute_sync.h:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-104) · [Адаптер LMX: os.lm2:11267](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11267) · [cute_sync.h:108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-108) · [Адаптер LMX: os.lm2:11267](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11267)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Synchronization (computer science) (англ.)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Википедия: Параллельные вычисления](https://ru.wikipedia.org/wiki/%D0%9F%D0%B0%D1%80%D0%B0%D0%BB%D0%BB%D0%B5%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Репозиторий: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_8e73aebd5dcff0d1"></a>
## `cute_cv_wake_one`

Сигнализирует о пробуждении одному thread, ожидающему условной переменной. Возвращает 1 в случае успеха, в противном случае — ноль.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cv` | `@cute_cv_t` | Условная переменная для ожидания потоков и их пробуждения при изменении общего состояния. † |

**Тип результата LMX:** `int`.

```c
int cute_cv_wake_one ( cute_cv_t * cv )
```

**Нативный результат:** `int`.

**Форма вызова [`cute_cv_wake_one`](../os.lm2#L11281):**

```lm2
os\thread\cute_sync\cute_cv_wake_one(input_cv)
```

**Реализация в заголовке — варианты исходников:** [cute_sync.h:581](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-581) · [Адаптер LMX: os.lm2:11267](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11267) · [cute_sync.h:727](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-727) · [Адаптер LMX: os.lm2:11267](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11267) · [cute_sync.h:910](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-910) · [Адаптер LMX: os.lm2:11267](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11267)

Источник: [cute_sync.h:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-110) · [Адаптер LMX: os.lm2:11267](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11267) · [cute_sync.h:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-114) · [Адаптер LMX: os.lm2:11267](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11267)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Synchronization (computer science) (англ.)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Википедия: Параллельные вычисления](https://ru.wikipedia.org/wiki/%D0%9F%D0%B0%D1%80%D0%B0%D0%BB%D0%BB%D0%B5%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Репозиторий: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_5f88c2dd009e6783"></a>
## `cute_lock`

Возвращает 1 в случае успеха, в противном случае — ноль.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mutex` | `@cute_mutex_t` | Мьютекс, защищающий доступ к общему состоянию. † |

**Тип результата LMX:** `int`.

```c
int cute_lock ( cute_mutex_t * mutex )
```

**Нативный результат:** `int`.

**Форма вызова [`cute_lock`](../os.lm2#L11300):**

```lm2
os\thread\cute_sync\cute_lock(input_mutex)
```

**Реализация в заголовке — варианты исходников:** [cute_sync.h:542](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-542) · [Адаптер LMX: os.lm2:11294](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11294) · [cute_sync.h:690](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-690) · [Адаптер LMX: os.lm2:11294](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11294) · [cute_sync.h:874](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-874) · [Адаптер LMX: os.lm2:11294](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11294)

Источник: [cute_sync.h:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-82) · [Адаптер LMX: os.lm2:11294](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11294) · [cute_sync.h:85](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-85) · [Адаптер LMX: os.lm2:11294](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11294)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Synchronization (computer science) (англ.)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Википедия: Параллельные вычисления](https://ru.wikipedia.org/wiki/%D0%9F%D0%B0%D1%80%D0%B0%D0%BB%D0%BB%D0%B5%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Репозиторий: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_976e1f48c0ed3e12"></a>
## `cute_mutex_create`

Создает разблокированный mutex.

### Аргументы

C-объявление не задаёт прототип аргументов.

**Тип результата LMX:** `cute_mutex_t`.

```c
cute_mutex_t cute_mutex_create ( )
```

**Нативный результат:** `cute_mutex_t`.

**Форма вызова `cute_mutex_create`:** Объявление f() в C99 не задаёт требования к argument

**Реализация в заголовке — варианты исходников:** [cute_sync.h:535](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-535) · [Описание LMX: bundles_extra_cute_sync.lmx:68](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sync.lmx&lang=ru#line-68) · [cute_sync.h:682](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-682) · [Описание LMX: bundles_extra_cute_sync.lmx:68](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sync.lmx&lang=ru#line-68) · [cute_sync.h:866](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-866) · [Описание LMX: bundles_extra_cute_sync.lmx:68](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sync.lmx&lang=ru#line-68)

Источник: [cute_sync.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-77) · [Описание LMX: bundles_extra_cute_sync.lmx:68](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sync.lmx&lang=ru#line-68) · [cute_sync.h:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-80) · [Описание LMX: bundles_extra_cute_sync.lmx:68](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sync.lmx&lang=ru#line-68)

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

**Форма вызова [`cute_mutex_destroy`](../os.lm2#L11320):**

```lm2
os\thread\cute_sync\cute_mutex_destroy(input_mutex)
```

**Реализация в заголовке — варианты исходников:** [cute_sync.h:562](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-562) · [Адаптер LMX: os.lm2:11316](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11316) · [cute_sync.h:708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-708) · [Адаптер LMX: os.lm2:11316](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11316) · [cute_sync.h:891](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-891) · [Адаптер LMX: os.lm2:11316](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11316)

Источник: [cute_sync.h:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-97) · [Адаптер LMX: os.lm2:11316](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11316)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Мьютекс](https://ru.wikipedia.org/wiki/%D0%9C%D1%8C%D1%8E%D1%82%D0%B5%D0%BA%D1%81) · [Википедия: Synchronization (computer science) (англ.)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Википедия: Параллельные вычисления](https://ru.wikipedia.org/wiki/%D0%9F%D0%B0%D1%80%D0%B0%D0%BB%D0%BB%D0%B5%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Репозиторий: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_60b26145a6d4b5f6"></a>
## `cute_ram_size`

Возвращает общий объём оперативной памяти в мегабайтах.

### Аргументы

Без аргументов.

**Тип результата LMX:** `int`.

```c
cute_ram_size();
```

**Форма вызова [`cute_ram_size`](../typed/os.lm2#L149):**

```lm2
os\thread\cute_sync\cute_ram_size()
```

<a id="worked-capi_60b26145a6d4b5f6"></a>
**Пример на LMX · `cute_ram_size`**

Ограничим размер кеша изображений одной шестнадцатой всей оперативной памяти.

```lm2
int:
    memoryMB := os\thread\cute_sync\cute_ram_size()
    cacheMB := memoryMB > 0 ? memoryMB / 16 : 0
```

Если функция вернула 8192 МБ, верхняя граница равна 512 МБ. Свободной памяти может оказаться меньше.

**Реализация C** [cute_sync.h:1133 (cute_ram_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-1133) · [Адаптер LMX: os.lm2:137](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftyped%2Fos.lm2&lang=ru#line-137)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Synchronization (computer science) (англ.)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Википедия: Параллельные вычисления](https://ru.wikipedia.org/wiki/%D0%9F%D0%B0%D1%80%D0%B0%D0%BB%D0%BB%D0%B5%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Репозиторий: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_2f396e4c4b5f2d11"></a>
## `cute_read_lock`

lock для чтения. Допускается одновременное использование нескольких читателей.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rw` | `@cute_rw_lock_t` | Блокировка чтения и записи, допускающая нескольких читателей либо одного исключительного писателя. † |

```c
void cute_read_lock ( cute_rw_lock_t * rw )
```

**Нативный результат:** `void`.

**Форма вызова [`cute_read_lock`](../os.lm2#L11330):**

```lm2
os\thread\cute_sync\cute_read_lock(input_rw)
```

**Реализация в заголовке:** [cute_sync.h:1155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-1155) · [Адаптер LMX: os.lm2:11325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11325)

Источник: [cute_sync.h:239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-239) · [Адаптер LMX: os.lm2:11325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11325) · [cute_sync.h:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-242) · [Адаптер LMX: os.lm2:11325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11325)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Synchronization (computer science) (англ.)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Википедия: Параллельные вычисления](https://ru.wikipedia.org/wiki/%D0%9F%D0%B0%D1%80%D0%B0%D0%BB%D0%BB%D0%B5%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Репозиторий: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_3e88166780ee8498"></a>
## `cute_read_unlock`

Отменяет одиночный вызов `cute_read_lock`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rw` | `@cute_rw_lock_t` | Блокировка чтения и записи, допускающая нескольких читателей либо одного исключительного писателя. † |

```c
void cute_read_unlock ( cute_rw_lock_t * rw )
```

**Нативный результат:** `void`.

**Форма вызова [`cute_read_unlock`](../os.lm2#L11336):**

```lm2
os\thread\cute_sync\cute_read_unlock(input_rw)
```

**Реализация в заголовке:** [cute_sync.h:1164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-1164) · [Адаптер LMX: os.lm2:11325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11325)

Источник: [cute_sync.h:244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-244) · [Адаптер LMX: os.lm2:11325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11325) · [cute_sync.h:247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-247) · [Адаптер LMX: os.lm2:11325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11325)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Synchronization (computer science) (англ.)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Википедия: Параллельные вычисления](https://ru.wikipedia.org/wiki/%D0%9F%D0%B0%D1%80%D0%B0%D0%BB%D0%BB%D0%B5%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Репозиторий: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_5c534ed27f6792c0"></a>
## `cute_rw_lock_create`

Создает разблокированную lock чтения/записи взаимного исключения. Замок `rw` может безопасно храниться в stack.

### Аргументы

C-объявление не задаёт прототип аргументов.

**Тип результата LMX:** `cute_rw_lock_t`.

```c
cute_rw_lock_t cute_rw_lock_create ( )
```

**Нативный результат:** `cute_rw_lock_t`.

**Форма вызова `cute_rw_lock_create`:** Объявление f() в C99 не задаёт требования к argument

**Реализация в заголовке:** [cute_sync.h:1144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-1144) · [Описание LMX: bundles_extra_cute_sync.lmx:74](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sync.lmx&lang=ru#line-74)

Источник: [cute_sync.h:233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-233) · [Описание LMX: bundles_extra_cute_sync.lmx:74](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sync.lmx&lang=ru#line-74) · [cute_sync.h:237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-237) · [Описание LMX: bundles_extra_cute_sync.lmx:74](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sync.lmx&lang=ru#line-74)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Synchronization (computer science) (англ.)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Википедия: Параллельные вычисления](https://ru.wikipedia.org/wiki/%D0%9F%D0%B0%D1%80%D0%B0%D0%BB%D0%BB%D0%B5%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Репозиторий: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_47bd4ab7f5be3f30"></a>
## `cute_rw_lock_destroy`

Уничтожает внутренние semaphore и mutex.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rw` | `@cute_rw_lock_t` | Блокировка чтения и записи, допускающая нескольких читателей либо одного исключительного писателя. † |

```c
void cute_rw_lock_destroy ( cute_rw_lock_t * rw )
```

**Нативный результат:** `void`.

**Форма вызова [`cute_rw_lock_destroy`](../os.lm2#L11342):**

```lm2
os\thread\cute_sync\cute_rw_lock_destroy(input_rw)
```

**Реализация в заголовке:** [cute_sync.h:1203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-1203) · [Адаптер LMX: os.lm2:11325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11325)

Источник: [cute_sync.h:262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-262) · [Адаптер LMX: os.lm2:11325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11325) · [cute_sync.h:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-265) · [Адаптер LMX: os.lm2:11325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11325)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Synchronization (computer science) (англ.)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Википедия: Параллельные вычисления](https://ru.wikipedia.org/wiki/%D0%9F%D0%B0%D1%80%D0%B0%D0%BB%D0%BB%D0%B5%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Репозиторий: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_152910621df72896"></a>
## `cute_semaphore_create`

Создает semaphore с начальным внутренним значением `initial_count`. Возвращает NULL в случае сбоя.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `initial_count` | `int` | Начальное число доступных разрешений семафора. † |

**Тип результата LMX:** `cute_semaphore_t`.

```c
cute_semaphore_t cute_semaphore_create ( int initial_count )
```

**Нативный результат:** `cute_semaphore_t`.

**Форма вызова [`cute_semaphore_create`](../os.lm2#L11127):**

```lm2
os\thread\cute_sync\cute_semaphore_create(input_initial_count)
```

**Реализация в заголовке — варианты исходников:** [cute_sync.h:600](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-600) · [Адаптер LMX: os.lm2:11121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11121) · [cute_sync.h:744](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-744) · [Адаптер LMX: os.lm2:11121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11121) · [cute_sync.h:928](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-928) · [Адаптер LMX: os.lm2:11121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11121) · [cute_sync.h:977](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-977) · [Адаптер LMX: os.lm2:11121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11121)

Источник: [cute_sync.h:123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-123) · [Адаптер LMX: os.lm2:11121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11121) · [cute_sync.h:127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-127) · [Адаптер LMX: os.lm2:11121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11121)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Семафор (программирование)](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D0%BC%D0%B0%D1%84%D0%BE%D1%80_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Википедия: Synchronization (computer science) (англ.)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Википедия: Параллельные вычисления](https://ru.wikipedia.org/wiki/%D0%9F%D0%B0%D1%80%D0%B0%D0%BB%D0%BB%D0%B5%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Репозиторий: cute_sync](https://github.com/RandyGaul/cute_headers)

<a id="scenario-more_systems_cute_semaphore"></a>
**Учитывать свободные места семафором**

Семафор хранит число доступных разрешений. Создадим два разрешения и будем забирать их неблокирующим вызовом try.

```lm3
include: "../bindings/os.lm2"
include: "../bindings/standard.lm2"

MoreSystemsCuteSemaphore:
    return: int
    run:
        os\thread\cute_sync\cute_semaphore_t: slots := os\thread\cute_sync\cute_semaphore_create(2)
        Standard\assert(os\thread\cute_sync\cute_semaphore_try(@slots))
        Standard\assert(os\thread\cute_sync\cute_semaphore_try(@slots))
        Standard\assert(os\thread\cute_sync\cute_semaphore_try(@slots) = 0)
        Standard\assert(os\thread\cute_sync\cute_semaphore_post(@slots))
        Standard\assert(os\thread\cute_sync\cute_semaphore_try(@slots))
        Standard\assert(os\thread\cute_sync\cute_semaphore_try(@slots) = 0)
        os\thread\cute_sync\cute_semaphore_destroy(@slots)
        Standard\puts("semaphore: 2 permits consumed, 1 returned and consumed")
        return: 0
```

Первые две попытки успешны, третья сообщает отсутствие места. Возврат одного разрешения делает следующую попытку успешной.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_cute_semaphore.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_cute_semaphore.lm3&lang=ru&ref=main#line-1)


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

**Форма вызова [`cute_semaphore_destroy`](../os.lm2#L11392):**

```lm2
os\thread\cute_sync\cute_semaphore_destroy(input_semaphore)
```

**Реализация в заголовке — варианты исходников:** [cute_sync.h:633](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-633) · [Адаптер LMX: os.lm2:11388](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11388) · [cute_sync.h:787](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-787) · [Адаптер LMX: os.lm2:11388](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11388) · [cute_sync.h:959](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-959) · [Адаптер LMX: os.lm2:11388](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11388) · [cute_sync.h:1043](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-1043) · [Адаптер LMX: os.lm2:11388](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11388)

Источник: [cute_sync.h:148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-148) · [Адаптер LMX: os.lm2:11388](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11388)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Семафор (программирование)](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D0%BC%D0%B0%D1%84%D0%BE%D1%80_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Википедия: Synchronization (computer science) (англ.)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Википедия: Параллельные вычисления](https://ru.wikipedia.org/wiki/%D0%9F%D0%B0%D1%80%D0%B0%D0%BB%D0%BB%D0%B5%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Репозиторий: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_2cbf2cb43b92c277"></a>
## `cute_semaphore_post`

Автоматически увеличивает значение semaphore, а затем пробуждает спящий thread. Возвращает 1 в случае успеха, в противном случае — ноль.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `semaphore` | `@cute_semaphore_t` | Счётный семафор, разрешения которого синхронизируют доступ либо уведомляют ожидающие потоки. † |

**Тип результата LMX:** `int`.

```c
int cute_semaphore_post ( cute_semaphore_t * semaphore )
```

**Нативный результат:** `int`.

**Форма вызова [`cute_semaphore_post`](../os.lm2#L11366):**

```lm2
os\thread\cute_sync\cute_semaphore_post(input_semaphore)
```

**Реализация в заголовке — варианты исходников:** [cute_sync.h:608](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-608) · [Адаптер LMX: os.lm2:11359](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11359) · [cute_sync.h:752](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-752) · [Адаптер LMX: os.lm2:11359](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11359) · [cute_sync.h:937](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-937) · [Адаптер LMX: os.lm2:11359](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11359) · [cute_sync.h:990](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-990) · [Адаптер LMX: os.lm2:11359](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11359)

Источник: [cute_sync.h:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-129) · [Адаптер LMX: os.lm2:11359](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11359) · [cute_sync.h:133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-133) · [Адаптер LMX: os.lm2:11359](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11359)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Семафор (программирование)](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D0%BC%D0%B0%D1%84%D0%BE%D1%80_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Википедия: Synchronization (computer science) (англ.)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Википедия: Параллельные вычисления](https://ru.wikipedia.org/wiki/%D0%9F%D0%B0%D1%80%D0%B0%D0%BB%D0%BB%D0%B5%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Репозиторий: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_324231e1dc372afe"></a>
## `cute_semaphore_try`

Неблокирующая версия `cute_semaphore_wait`. Возвращает 1 в случае успеха, в противном случае — ноль.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `semaphore` | `@cute_semaphore_t` | Счётный семафор, разрешения которого синхронизируют доступ либо уведомляют ожидающие потоки. † |

**Тип результата LMX:** `int`.

```c
int cute_semaphore_try ( cute_semaphore_t * semaphore )
```

**Нативный результат:** `int`.

**Форма вызова [`cute_semaphore_try`](../os.lm2#L11372):**

```lm2
os\thread\cute_sync\cute_semaphore_try(input_semaphore)
```

**Реализация в заголовке — варианты исходников:** [cute_sync.h:615](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-615) · [Адаптер LMX: os.lm2:11359](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11359) · [cute_sync.h:772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-772) · [Адаптер LMX: os.lm2:11359](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11359) · [cute_sync.h:942](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-942) · [Адаптер LMX: os.lm2:11359](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11359) · [cute_sync.h:1002](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-1002) · [Адаптер LMX: os.lm2:11359](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11359)

Источник: [cute_sync.h:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-135) · [Адаптер LMX: os.lm2:11359](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11359) · [cute_sync.h:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-139) · [Адаптер LMX: os.lm2:11359](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11359)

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

**Форма вызова [`cute_semaphore_value`](../os.lm2#L11377):**

```lm2
os\thread\cute_sync\cute_semaphore_value(input_semaphore)
```

**Реализация в заголовке — варианты исходников:** [cute_sync.h:628](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-628) · [Адаптер LMX: os.lm2:11359](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11359) · [cute_sync.h:782](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-782) · [Адаптер LMX: os.lm2:11359](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11359) · [cute_sync.h:952](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-952) · [Адаптер LMX: os.lm2:11359](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11359) · [cute_sync.h:1033](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-1033) · [Адаптер LMX: os.lm2:11359](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11359)

Источник: [cute_sync.h:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-147) · [Адаптер LMX: os.lm2:11359](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11359)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Семафор (программирование)](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D0%BC%D0%B0%D1%84%D0%BE%D1%80_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Википедия: Synchronization (computer science) (англ.)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Википедия: Параллельные вычисления](https://ru.wikipedia.org/wiki/%D0%9F%D0%B0%D1%80%D0%B0%D0%BB%D0%BB%D0%B5%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Репозиторий: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_f3cbf45c69d469f5"></a>
## `cute_semaphore_wait`

Приостанавливает выполнение вызывающего thread, если значение semaphore не является положительным. После этого значение будет уменьшаться атомарно. Возвращает 1 в случае успеха, в противном случае — ноль.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `semaphore` | `@cute_semaphore_t` | Счётный семафор, разрешения которого синхронизируют доступ либо уведомляют ожидающие потоки. † |

**Тип результата LMX:** `int`.

```c
int cute_semaphore_wait ( cute_semaphore_t * semaphore )
```

**Нативный результат:** `int`.

**Форма вызова [`cute_semaphore_wait`](../os.lm2#L11384):**

```lm2
os\thread\cute_sync\cute_semaphore_wait(input_semaphore)
```

**Реализация в заголовке — варианты исходников:** [cute_sync.h:621](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-621) · [Адаптер LMX: os.lm2:11359](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11359) · [cute_sync.h:777](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-777) · [Адаптер LMX: os.lm2:11359](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11359) · [cute_sync.h:947](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-947) · [Адаптер LMX: os.lm2:11359](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11359) · [cute_sync.h:1015](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-1015) · [Адаптер LMX: os.lm2:11359](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11359)

Источник: [cute_sync.h:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-141) · [Адаптер LMX: os.lm2:11359](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11359) · [cute_sync.h:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-146) · [Адаптер LMX: os.lm2:11359](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11359)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Семафор (программирование)](https://ru.wikipedia.org/wiki/%D0%A1%D0%B5%D0%BC%D0%B0%D1%84%D0%BE%D1%80_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5%29) · [Википедия: Synchronization (computer science) (англ.)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Википедия: Параллельные вычисления](https://ru.wikipedia.org/wiki/%D0%9F%D0%B0%D1%80%D0%B0%D0%BB%D0%BB%D0%B5%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Репозиторий: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_b69fbdd447c214db"></a>
## `cute_thread_create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `func` | `cute_thread_fn` | Начальная функция нового потока, выполняемая с переданным пользовательским контекстом. † |
| `name` | `const: @char` | Диагностическое имя нового потока на поддерживаемых платформах. † |
| `udata` | `@` | Контекст приложения, передаваемый начальной функции потока. † |

**Тип результата LMX:** `@cute_thread_t`.

```c
cute_thread_t * cute_thread_create ( cute_thread_fn func , const char * name , void * udata )
```

**Нативный результат:** `cute_thread_t *`.

**Форма вызова [`cute_thread_create`](../os.lm2#L11141):**

```lm2
os\thread\cute_sync\cute_thread_create(input_func input_name input_udata)
```

**Реализация в заголовке — варианты исходников:** [cute_sync.h:638](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-638) · [Адаптер LMX: os.lm2:11132](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11132) · [cute_sync.h:792](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-792) · [Адаптер LMX: os.lm2:11132](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11132) · [cute_sync.h:1074](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-1074) · [Адаптер LMX: os.lm2:11132](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11132)

Источник: [cute_sync.h:150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-150) · [Адаптер LMX: os.lm2:11132](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11132)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Synchronization (computer science) (англ.)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Википедия: Параллельные вычисления](https://ru.wikipedia.org/wiki/%D0%9F%D0%B0%D1%80%D0%B0%D0%BB%D0%BB%D0%B5%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Репозиторий: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_d6b36eff8e33b8ad"></a>
## `cute_thread_detach`

Оптимизация, означающая, что thread никогда не будет вызывать `cute_thread_wait`. Полезно для некоторых долгоживущих thread. Недопустимо вызывать `cute_thread_wait` в отдельном thread. Недопустимо вызывать `cute_thread_wait` в thread более одного раза. Более подробное описание смотрите по этой ссылке: https://wiki.libsdl.org/SDL3/SDL_DetachThread.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `thread` | `@cute_thread_t` | Дескриптор выполняющегося либо завершённого потока для проверки состояния или ожидания завершения. † |

```c
void cute_thread_detach ( cute_thread_t * thread )
```

**Нативный результат:** `void`.

**Форма вызова [`cute_thread_detach`](../os.lm2#L11428):**

```lm2
os\thread\cute_sync\cute_thread_detach(input_thread)
```

**Реализация в заголовке — варианты исходников:** [cute_sync.h:643](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-643) · [Адаптер LMX: os.lm2:11420](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11420) · [cute_sync.h:800](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-800) · [Адаптер LMX: os.lm2:11420](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11420) · [cute_sync.h:1093](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-1093) · [Адаптер LMX: os.lm2:11420](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11420)

Источник: [cute_sync.h:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-152) · [Адаптер LMX: os.lm2:11420](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11420) · [cute_sync.h:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-159) · [Адаптер LMX: os.lm2:11420](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11420)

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

**Форма вызова [`cute_thread_get_id`](../os.lm2#L11403):**

```lm2
os\thread\cute_sync\cute_thread_get_id(input_thread)
```

**Реализация в заголовке — варианты исходников:** [cute_sync.h:648](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-648) · [Адаптер LMX: os.lm2:11397](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11397) · [cute_sync.h:805](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-805) · [Адаптер LMX: os.lm2:11397](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11397) · [cute_sync.h:1098](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-1098) · [Адаптер LMX: os.lm2:11397](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11397)

Источник: [cute_sync.h:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-160) · [Адаптер LMX: os.lm2:11397](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11397)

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

**Реализация в заголовке — варианты исходников:** [cute_sync.h:653](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-653) · [Описание LMX: bundles_extra_cute_sync.lmx:86](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sync.lmx&lang=ru#line-86) · [cute_sync.h:810](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-810) · [Описание LMX: bundles_extra_cute_sync.lmx:86](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sync.lmx&lang=ru#line-86) · [cute_sync.h:1103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-1103) · [Описание LMX: bundles_extra_cute_sync.lmx:86](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sync.lmx&lang=ru#line-86)

Источник: [cute_sync.h:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-161) · [Описание LMX: bundles_extra_cute_sync.lmx:86](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_cute_sync.lmx&lang=ru#line-86)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Synchronization (computer science) (англ.)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Википедия: Параллельные вычисления](https://ru.wikipedia.org/wiki/%D0%9F%D0%B0%D1%80%D0%B0%D0%BB%D0%BB%D0%B5%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Репозиторий: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_def9e8b0c15c1ce1"></a>
## `cute_thread_wait`

Ожидает завершения thread (если он еще не завершился) и возвращает код возврата thread. Если thread не был отсоединен, эту function необходимо использовать, в противном случае утечкой считается оставление thread висеть (даже если он завершил выполнение и вернулся).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `thread` | `@cute_thread_t` | Дескриптор выполняющегося либо завершённого потока для проверки состояния или ожидания завершения. † |

**Тип результата LMX:** `int`.

```c
int cute_thread_wait ( cute_thread_t * thread )
```

**Нативный результат:** `int`.

**Форма вызова [`cute_thread_wait`](../os.lm2#L11416):**

```lm2
os\thread\cute_sync\cute_thread_wait(input_thread)
```

**Реализация в заголовке — варианты исходников:** [cute_sync.h:658](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-658) · [Адаптер LMX: os.lm2:11407](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11407) · [cute_sync.h:815](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-815) · [Адаптер LMX: os.lm2:11407](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11407) · [cute_sync.h:1108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-1108) · [Адаптер LMX: os.lm2:11407](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11407)

Источник: [cute_sync.h:163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-163) · [Адаптер LMX: os.lm2:11407](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11407) · [cute_sync.h:169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-169) · [Адаптер LMX: os.lm2:11407](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11407)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Synchronization (computer science) (англ.)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Википедия: Параллельные вычисления](https://ru.wikipedia.org/wiki/%D0%9F%D0%B0%D1%80%D0%B0%D0%BB%D0%BB%D0%B5%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Репозиторий: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_5309bdba957c9aad"></a>
## `cute_threadpool_add_task`

Атомарно добавляет одну задачу во внутренний stack задач (порядок FIFO). Задача представлена ​​в виде function pointer `func`, которая работает. `param` передается `func` при запуске задачи.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pool` | `@cute_threadpool_t` | Пул рабочих потоков с очередью заданий и потоками, выполняющими эти задания. † |
| `func` | `cute_threadpool_add_task_func_callback` | Рабочая функция, вызываемая потоком пула с переданным параметром задания. † |
| `param` | `@` | Данные приложения, передаваемые функции поставленного в очередь задания при запуске. † |

```c
void cute_threadpool_add_task ( cute_threadpool_t * pool , void ( * func ) ( void * ) , void * param )
```

**Нативный результат:** `void`.

**Форма вызова [`cute_threadpool_add_task`](../os.lm2#L11224):**

```lm2
os\thread\cute_sync\cute_threadpool_add_task(input_pool input_func input_param)
```

**Реализация в заголовке:** [cute_sync.h:1307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-1307) · [Адаптер LMX: os.lm2:11214](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11214)

Источник: [cute_sync.h:281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-281) · [Адаптер LMX: os.lm2:11214](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11214) · [cute_sync.h:286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-286) · [Адаптер LMX: os.lm2:11214](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11214)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Synchronization (computer science) (англ.)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Википедия: Параллельные вычисления](https://ru.wikipedia.org/wiki/%D0%9F%D0%B0%D1%80%D0%B0%D0%BB%D0%BB%D0%B5%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Репозиторий: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_0f6eb245efb585b9"></a>
## `cute_threadpool_create`

Создает пул потоков, содержащий `thread_count`, полезный для реализации систем заданий/задач. `mem_ctx` может быть NULL и используется для целей пользовательского распределения.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `thread_count` | `int` | Число рабочих потоков, создаваемых в пуле. † |
| `mem_ctx` | `@` | Контекст выделителя приложения для динамической памяти пула; ноль означает отсутствие пользовательского контекста. † |

**Тип результата LMX:** `@cute_threadpool_t`.

```c
cute_threadpool_t * cute_threadpool_create ( int thread_count , void * mem_ctx )
```

**Нативный результат:** `cute_threadpool_t *`.

**Форма вызова [`cute_threadpool_create`](../os.lm2#L11156):**

```lm2
os\thread\cute_sync\cute_threadpool_create(input_thread_count input_mem_ctx)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Возвращает NULL в случае ошибки. Возвращает NULL, если `CUTE_SYNC_CACHELINE_SIZE` меньше фактического размера строки cache на данной машине. `CUTE_SYNC_CACHELINE_SIZE` по умолчанию равен 128 byte, и его можно переопределить, определив CUTE_SYNC_CACHELINE_SIZE перед включением cute_sync.h.

Делает скромную попытку выравнивания memory, чтобы избежать ложного разделения в качестве оптимизации.

</details>

**Реализация в заголовке:** [cute_sync.h:1285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-1285) · [Адаптер LMX: os.lm2:11146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11146)

Источник: [cute_sync.h:269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-269) · [Адаптер LMX: os.lm2:11146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11146) · [cute_sync.h:279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-279) · [Адаптер LMX: os.lm2:11146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11146)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Synchronization (computer science) (англ.)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Википедия: Параллельные вычисления](https://ru.wikipedia.org/wiki/%D0%9F%D0%B0%D1%80%D0%B0%D0%BB%D0%BB%D0%B5%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Репозиторий: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_c826adbcc3ff62e6"></a>
## `cute_threadpool_destroy`

Очищает все ресурсы, созданные из `cute_threadpool_create`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pool` | `@cute_threadpool_t` | Пул рабочих потоков с очередью заданий и потоками, выполняющими эти задания. † |

```c
void cute_threadpool_destroy ( cute_threadpool_t * pool )
```

**Нативный результат:** `void`.

**Форма вызова [`cute_threadpool_destroy`](../os.lm2#L11438):**

```lm2
os\thread\cute_sync\cute_threadpool_destroy(input_pool)
```

**Реализация в заголовке:** [cute_sync.h:1363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-1363) · [Адаптер LMX: os.lm2:11433](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11433)

Источник: [cute_sync.h:299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-299) · [Адаптер LMX: os.lm2:11433](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11433) · [cute_sync.h:302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-302) · [Адаптер LMX: os.lm2:11433](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11433)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Synchronization (computer science) (англ.)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Википедия: Параллельные вычисления](https://ru.wikipedia.org/wiki/%D0%9F%D0%B0%D1%80%D0%B0%D0%BB%D0%BB%D0%B5%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Репозиторий: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_7ca1d6785cfa4b14"></a>
## `cute_threadpool_kick`

Пробуждает внутренние thread для выполнения задач и немедленно возвращается.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pool` | `@cute_threadpool_t` | Пул рабочих потоков с очередью заданий и потоками, выполняющими эти задания. † |

```c
void cute_threadpool_kick ( cute_threadpool_t * pool )
```

**Нативный результат:** `void`.

**Форма вызова [`cute_threadpool_kick`](../os.lm2#L11444):**

```lm2
os\thread\cute_sync\cute_threadpool_kick(input_pool)
```

**Реализация в заголовке:** [cute_sync.h:1348](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-1348) · [Адаптер LMX: os.lm2:11433](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11433)

Источник: [cute_sync.h:294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-294) · [Адаптер LMX: os.lm2:11433](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11433) · [cute_sync.h:297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-297) · [Адаптер LMX: os.lm2:11433](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11433)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Synchronization (computer science) (англ.)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Википедия: Параллельные вычисления](https://ru.wikipedia.org/wiki/%D0%9F%D0%B0%D1%80%D0%B0%D0%BB%D0%BB%D0%B5%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Репозиторий: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_892a8321564b6f4c"></a>
## `cute_threadpool_kick_and_wait`

Пробуждает внутренние thread для выполнения задач и ожидает завершения всех задач перед возвратом. Вызывающий thread поможет выполнить доступные задачи во время ожидания.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pool` | `@cute_threadpool_t` | Пул рабочих потоков с очередью заданий и потоками, выполняющими эти задания. † |

```c
void cute_threadpool_kick_and_wait ( cute_threadpool_t * pool )
```

**Нативный результат:** `void`.

**Форма вызова [`cute_threadpool_kick_and_wait`](../os.lm2#L11451):**

```lm2
os\thread\cute_sync\cute_threadpool_kick_and_wait(input_pool)
```

**Реализация в заголовке:** [cute_sync.h:1328](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-1328) · [Адаптер LMX: os.lm2:11433](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11433)

Источник: [cute_sync.h:288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-288) · [Адаптер LMX: os.lm2:11433](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11433) · [cute_sync.h:292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-292) · [Адаптер LMX: os.lm2:11433](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11433)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: Synchronization (computer science) (англ.)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Википедия: Параллельные вычисления](https://ru.wikipedia.org/wiki/%D0%9F%D0%B0%D1%80%D0%B0%D0%BB%D0%BB%D0%B5%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Репозиторий: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_54d4465b6ed2b8a7"></a>
## `cute_trylock`

Пытается заблокировать mutex без lock. Возвращает единицу, если была получена lock, в противном случае возвращает ноль.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mutex` | `@cute_mutex_t` | Мьютекс, защищающий доступ к общему состоянию. † |

**Тип результата LMX:** `int`.

```c
int cute_trylock ( cute_mutex_t * mutex )
```

**Нативный результат:** `int`.

**Форма вызова [`cute_trylock`](../os.lm2#L11306):**

```lm2
os\thread\cute_sync\cute_trylock(input_mutex)
```

**Реализация в заголовке — варианты исходников:** [cute_sync.h:556](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-556) · [Адаптер LMX: os.lm2:11294](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11294) · [cute_sync.h:702](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-702) · [Адаптер LMX: os.lm2:11294](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11294) · [cute_sync.h:886](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-886) · [Адаптер LMX: os.lm2:11294](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11294)

Источник: [cute_sync.h:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-92) · [Адаптер LMX: os.lm2:11294](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11294) · [cute_sync.h:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-96) · [Адаптер LMX: os.lm2:11294](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11294)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Synchronization (computer science) (англ.)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Википедия: Параллельные вычисления](https://ru.wikipedia.org/wiki/%D0%9F%D0%B0%D1%80%D0%B0%D0%BB%D0%BB%D0%B5%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Репозиторий: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_8a6f831c599e07f8"></a>
## `cute_unlock`

Возвращает 1 в случае успеха, в противном случае — ноль.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mutex` | `@cute_mutex_t` | Мьютекс, защищающий доступ к общему состоянию. † |

**Тип результата LMX:** `int`.

```c
int cute_unlock ( cute_mutex_t * mutex )
```

**Нативный результат:** `int`.

**Форма вызова [`cute_unlock`](../os.lm2#L11312):**

```lm2
os\thread\cute_sync\cute_unlock(input_mutex)
```

**Реализация в заголовке — варианты исходников:** [cute_sync.h:549](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-549) · [Адаптер LMX: os.lm2:11294](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11294) · [cute_sync.h:696](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-696) · [Адаптер LMX: os.lm2:11294](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11294) · [cute_sync.h:880](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-880) · [Адаптер LMX: os.lm2:11294](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11294)

Источник: [cute_sync.h:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-87) · [Адаптер LMX: os.lm2:11294](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11294) · [cute_sync.h:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-90) · [Адаптер LMX: os.lm2:11294](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11294)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Synchronization (computer science) (англ.)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Википедия: Параллельные вычисления](https://ru.wikipedia.org/wiki/%D0%9F%D0%B0%D1%80%D0%B0%D0%BB%D0%BB%D0%B5%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Репозиторий: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_daaa4b874469aac3"></a>
## `cute_write_lock`

Замки для записи. При lock записи может присутствовать только один писатель и ни один читатель.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rw` | `@cute_rw_lock_t` | Блокировка чтения и записи, допускающая нескольких читателей либо одного исключительного писателя. † |

```c
void cute_write_lock ( cute_rw_lock_t * rw )
```

**Нативный результат:** `void`.

**Форма вызова [`cute_write_lock`](../os.lm2#L11348):**

```lm2
os\thread\cute_sync\cute_write_lock(input_rw)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Будет ждать, пока активные читатели позвонят по `cute_read_unlock` или активные писатели позвонят по `cute_write_unlock`.

</details>

**Реализация в заголовке:** [cute_sync.h:1175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-1175) · [Адаптер LMX: os.lm2:11325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11325)

Источник: [cute_sync.h:249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-249) · [Адаптер LMX: os.lm2:11325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11325) · [cute_sync.h:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-255) · [Адаптер LMX: os.lm2:11325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11325)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Synchronization (computer science) (англ.)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Википедия: Параллельные вычисления](https://ru.wikipedia.org/wiki/%D0%9F%D0%B0%D1%80%D0%B0%D0%BB%D0%BB%D0%B5%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Репозиторий: cute_sync](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_99ea10d80d5e2f0a"></a>
## `cute_write_unlock`

Отменяет одиночный вызов `cute_write_lock`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rw` | `@cute_rw_lock_t` | Блокировка чтения и записи, допускающая нескольких читателей либо одного исключительного писателя. † |

```c
void cute_write_unlock ( cute_rw_lock_t * rw )
```

**Нативный результат:** `void`.

**Форма вызова [`cute_write_unlock`](../os.lm2#L11354):**

```lm2
os\thread\cute_sync\cute_write_unlock(input_rw)
```

**Реализация в заголовке:** [cute_sync.h:1189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-1189) · [Адаптер LMX: os.lm2:11325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11325)

Источник: [cute_sync.h:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-257) · [Адаптер LMX: os.lm2:11325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11325) · [cute_sync.h:260](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_sync.h&lang=ru#line-260) · [Адаптер LMX: os.lm2:11325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-11325)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Synchronization (computer science) (англ.)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Википедия: Параллельные вычисления](https://ru.wikipedia.org/wiki/%D0%9F%D0%B0%D1%80%D0%B0%D0%BB%D0%BB%D0%B5%D0%BB%D1%8C%D0%BD%D1%8B%D0%B5_%D0%B2%D1%8B%D1%87%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F) · [Репозиторий: cute_sync](https://github.com/RandyGaul/cute_headers)
