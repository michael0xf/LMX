# systems:tinycthread — справка по методам

Закреплённая версия исходников: `v1.1`. Лицензия: Zlib.

<a id="example"></a>
## Пример на LMX · `thrd_equal`

Сравним обозначения двух действующих потоков, основного и созданного им рабочего. Для этого у TinyCThread есть специальная операция.

```lm2
SameThread:
    os\thread\tinycthread\thrd_t: owner
    os\thread\tinycthread\thrd_t: worker
    return: int
    run:
        return: os\thread\tinycthread\thrd_equal(owner worker)
```

Результат 0 подтверждает, что это разные потоки. Сравнение не зависит от способа хранения их идентификаторов.

[`thrd_equal`](#method-capi_dd46ba538bf8ad27)

## Практические примеры

- [Хранить контекст в локальном слоте потока](#scenario-more_systems_thread_local_slot)

## Примеры вызовов

[`thrd_sleep`](#worked-capi_eda223a0470adaa0)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_29328a620c741055"></a>
## `cnd_broadcast`

Передача условной переменной. Разблокирует все thread, заблокированные для данной условной переменной во время вызова. Если во время вызова ни один thread не заблокирован для условной переменной, function ничего не делает и возвращает успех.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cond` | `@cnd_t` | object условной переменной. |

**Тип результата LMX:** `int`.

```c
int cnd_broadcast ( cnd_t * cond )
```

**Результат:** `thrd_success` в случае успеха или `thrd_error`, если запрос не может быть выполнен.

**Форма вызова [`cnd_broadcast`](../os.lm2#L13649):**

```lm2
os\thread\tinycthread\cnd_broadcast(input_cond)
```

**Реализация C:** [tinycthread.c:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=ru#line-205)

Источник: [tinycthread.h:271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-271) · [Адаптер LMX: os.lm2:13640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13640) · [tinycthread.h:279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-279) · [Адаптер LMX: os.lm2:13640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13640)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Монитор (синхронизация)](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%BD%D0%B8%D1%82%D0%BE%D1%80_%28%D1%81%D0%B8%D0%BD%D1%85%D1%80%D0%BE%D0%BD%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F%29) · [Википедия: C11](https://ru.wikipedia.org/wiki/C11) · [Исходник C: tinycthread.h:279 (tinycthread: cnd_broadcast)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-279) · [Адаптер LMX: os.lm2:13640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13640)


<a id="method-capi_d840eefd9d5ec224"></a>
## `cnd_destroy`

Освободите все ресурсы, используемые данной условной переменной.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cond` | `@cnd_t` | object условной переменной. |

```c
void cnd_destroy ( cnd_t * cond )
```

**Нативный результат:** `void`.

**Форма вызова [`cnd_destroy`](../os.lm2#L13674):**

```lm2
os\thread\tinycthread\cnd_destroy(input_cond)
```

**Реализация C:** [tinycthread.c:163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=ru#line-163)

Источник: [tinycthread.h:256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-256) · [Адаптер LMX: os.lm2:13669](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13669) · [tinycthread.h:259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-259) · [Адаптер LMX: os.lm2:13669](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13669)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Монитор (синхронизация)](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%BD%D0%B8%D1%82%D0%BE%D1%80_%28%D1%81%D0%B8%D0%BD%D1%85%D1%80%D0%BE%D0%BD%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F%29) · [Википедия: C11](https://ru.wikipedia.org/wiki/C11) · [Исходник C: tinycthread.h:259 (tinycthread: cnd_destroy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-259) · [Адаптер LMX: os.lm2:13669](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13669)


<a id="method-capi_2276719ae21a476a"></a>
## `cnd_init`

Создайте object переменной условия.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cond` | `@cnd_t` | object условной переменной. |

**Тип результата LMX:** `int`.

```c
int cnd_init ( cnd_t * cond )
```

**Результат:** `thrd_success` в случае успеха или `thrd_error`, если запрос не может быть выполнен.

**Форма вызова [`cnd_init`](../os.lm2#L13656):**

```lm2
os\thread\tinycthread\cnd_init(input_cond)
```

**Реализация C:** [tinycthread.c:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=ru#line-134)

Источник: [tinycthread.h:249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-249) · [Адаптер LMX: os.lm2:13640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13640) · [tinycthread.h:254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-254) · [Адаптер LMX: os.lm2:13640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13640)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Монитор (синхронизация)](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%BD%D0%B8%D1%82%D0%BE%D1%80_%28%D1%81%D0%B8%D0%BD%D1%85%D1%80%D0%BE%D0%BD%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F%29) · [Википедия: C11](https://ru.wikipedia.org/wiki/C11) · [Исходник C: tinycthread.h:254 (tinycthread: cnd_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-254) · [Адаптер LMX: os.lm2:13640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13640)


<a id="method-capi_f98b5b27791c87b1"></a>
## `cnd_signal`

Подайте сигнал об условной переменной. Разблокирует один из thread, заблокированных для данной условной переменной во время вызова. Если во время вызова ни один thread не заблокирован для условной переменной, function ничего не делает и возвращает успех.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cond` | `@cnd_t` | object условной переменной. |

**Тип результата LMX:** `int`.

```c
int cnd_signal ( cnd_t * cond )
```

**Результат:** `thrd_success` в случае успеха или `thrd_error`, если запрос не может быть выполнен.

**Форма вызова [`cnd_signal`](../os.lm2#L13665):**

```lm2
os\thread\tinycthread\cnd_signal(input_cond)
```

**Реализация C:** [tinycthread.c:180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=ru#line-180)

Источник: [tinycthread.h:261](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-261) · [Адаптер LMX: os.lm2:13640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13640) · [tinycthread.h:269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-269) · [Адаптер LMX: os.lm2:13640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13640)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Монитор (синхронизация)](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%BD%D0%B8%D1%82%D0%BE%D1%80_%28%D1%81%D0%B8%D0%BD%D1%85%D1%80%D0%BE%D0%BD%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F%29) · [Википедия: C11](https://ru.wikipedia.org/wiki/C11) · [Исходник C: tinycthread.h:269 (tinycthread: cnd_signal)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-269) · [Адаптер LMX: os.lm2:13640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13640)


<a id="method-capi_6cd86149e05ecfa6"></a>
## `cnd_timedwait`

Подождите, пока условная переменная не станет сигнализированной. function атомарно разблокирует данный mutex и пытается заблокировать его до тех пор, пока данная условная переменная не будет сигнализирована вызовом cnd_signal или cnd_broadcast, или до истечения указанного времени. Когда вызывающий thread разблокируется, он блокирует mutex перед возвратом. thrd_error, если запрос не может быть удовлетворен.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cond` | `@cnd_t` | object условной переменной. |
| `mtx` | `@mtx_t` | object-mutex. |
| `ts` | `const: @timespec` | Абсолютный срок ожидания по UTC, выраженный в секундах и наносекундах. † |

**Тип результата LMX:** `int`.

```c
int cnd_timedwait ( cnd_t * cond , mtx_t * mtx , const struct timespec * ts )
```

**Результат:** `thrd_success` в случае успеха или `thrd_timeout`, если время, указанное в вызове, было достигнуто без получения запрошенного ресурса, или

**Форма вызова [`cnd_timedwait`](../os.lm2#L13497):**

```lm2
os\thread\tinycthread\cnd_timedwait(input_cond input_mtx input_ts)
```

**Реализация C:** [tinycthread.c:288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=ru#line-288)

Источник: [tinycthread.h:293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-293) · [Адаптер LMX: os.lm2:13483](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13483) · [tinycthread.h:305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-305) · [Адаптер LMX: os.lm2:13483](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13483)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Монитор (синхронизация)](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%BD%D0%B8%D1%82%D0%BE%D1%80_%28%D1%81%D0%B8%D0%BD%D1%85%D1%80%D0%BE%D0%BD%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F%29) · [Википедия: C11](https://ru.wikipedia.org/wiki/C11) · [Исходник C: tinycthread.h:305 (tinycthread: cnd_timedwait)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-305) · [Адаптер LMX: os.lm2:13483](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13483)


<a id="method-capi_7940997da910fc59"></a>
## `cnd_wait`

Подождите, пока условная переменная не станет сигнализированной. function атомарно разблокирует данный mutex и пытается заблокировать его до тех пор, пока данная условная переменная не будет сигнализирована вызовом cnd_signal или cnd_broadcast. Когда вызывающий thread разблокируется, он блокирует mutex перед возвратом.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cond` | `@cnd_t` | object условной переменной. |
| `mtx` | `@mtx_t` | object-mutex. |

**Тип результата LMX:** `int`.

```c
int cnd_wait ( cnd_t * cond , mtx_t * mtx )
```

**Результат:** `thrd_success` в случае успеха или `thrd_error`, если запрос не может быть выполнен.

**Форма вызова [`cnd_wait`](../os.lm2#L13478):**

```lm2
os\thread\tinycthread\cnd_wait(input_cond input_mtx)
```

**Реализация C:** [tinycthread.c:279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=ru#line-279)

Источник: [tinycthread.h:281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-281) · [Адаптер LMX: os.lm2:13467](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13467) · [tinycthread.h:291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-291) · [Адаптер LMX: os.lm2:13467](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13467)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Монитор (синхронизация)](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%BD%D0%B8%D1%82%D0%BE%D1%80_%28%D1%81%D0%B8%D0%BD%D1%85%D1%80%D0%BE%D0%BD%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F%29) · [Википедия: C11](https://ru.wikipedia.org/wiki/C11) · [Исходник C: tinycthread.h:291 (tinycthread: cnd_wait)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-291) · [Адаптер LMX: os.lm2:13467](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13467)


<a id="method-capi_119d50abe17cb7d6"></a>
## `mtx_destroy`

Освободите все ресурсы, используемые данным mutex.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mtx` | `@mtx_t` | object-mutex. |

```c
void mtx_destroy ( mtx_t * mtx )
```

**Нативный результат:** `void`.

**Форма вызова [`mtx_destroy`](../os.lm2#L13712):**

```lm2
os\thread\tinycthread\mtx_destroy(input_mtx)
```

**Реализация C:** [tinycthread.c:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=ru#line-71)

Источник: [tinycthread.h:202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-202) · [Адаптер LMX: os.lm2:13707](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13707) · [tinycthread.h:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-205) · [Адаптер LMX: os.lm2:13707](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13707)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Мьютекс](https://ru.wikipedia.org/wiki/%D0%9C%D1%8C%D1%8E%D1%82%D0%B5%D0%BA%D1%81) · [Википедия: C11](https://ru.wikipedia.org/wiki/C11) · [Исходник C: tinycthread.h:205 (tinycthread: mtx_destroy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-205) · [Адаптер LMX: os.lm2:13707](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13707)


<a id="method-capi_c9ec46b33ddf0e4d"></a>
## `mtx_init`

Создайте object-mutex. `mtx_plain` для простого нерекурсивного mutex `mtx_timed` для нерекурсивного mutex, поддерживающего timeout `mtx_try` для нерекурсивного mutex, поддерживающего проверку и возврат `mtx_plain` | `mtx_recursive` ( (то же, что `mtx_plain`, но рекурсивно) `mtx_timed` | `mtx_recursive` (то же, что `mtx_timed`, но рекурсивно) `mtx_try` | `mtx_recursive` ( то же, что `mtx_try`, но рекурсивно)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mtx` | `@mtx_t` | object-mutex. |
| `type` | `int` | bitmask, которая должна иметь одно из следующих шести значений: |

**Тип результата LMX:** `int`.

```c
int mtx_init ( mtx_t * mtx , int type )
```

**Результат:** `thrd_success` в случае успеха или `thrd_error`, если запрос не может быть выполнен.

**Форма вызова [`mtx_init`](../os.lm2#L13529):**

```lm2
os\thread\tinycthread\mtx_init(input_mtx input_type)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Стандартные, полезные определения

</details>

**Реализация C:** [tinycthread.c:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=ru#line-50)

Источник: [tinycthread.c:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=ru#line-39) · [tinycthread.h:188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-188) · [Адаптер LMX: os.lm2:13518](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13518) · [tinycthread.h:200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-200) · [Адаптер LMX: os.lm2:13518](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13518)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Мьютекс](https://ru.wikipedia.org/wiki/%D0%9C%D1%8C%D1%8E%D1%82%D0%B5%D0%BA%D1%81) · [Википедия: C11](https://ru.wikipedia.org/wiki/C11) · [Исходник C: tinycthread.h:200 (tinycthread: mtx_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-200) · [Адаптер LMX: os.lm2:13518](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13518)


<a id="method-capi_f53e11efe3b3d51e"></a>
## `mtx_lock`

Заблокируйте данный mutex. Блокируется до тех пор, пока данный mutex не будет заблокирован. Если mutex нерекурсивный и вызывающий thread уже заблокировал mutex, этот вызов будет заблокирован навсегда.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mtx` | `@mtx_t` | object-mutex. |

**Тип результата LMX:** `int`.

```c
int mtx_lock ( mtx_t * mtx )
```

**Результат:** `thrd_success` в случае успеха или `thrd_error`, если запрос не может быть выполнен.

**Форма вызова [`mtx_lock`](../os.lm2#L13687):**

```lm2
os\thread\tinycthread\mtx_lock(input_mtx)
```

**Реализация C:** [tinycthread.c:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=ru#line-80)

Источник: [tinycthread.h:207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-207) · [Адаптер LMX: os.lm2:13679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13679) · [tinycthread.h:215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-215) · [Адаптер LMX: os.lm2:13679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13679)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Мьютекс](https://ru.wikipedia.org/wiki/%D0%9C%D1%8C%D1%8E%D1%82%D0%B5%D0%BA%D1%81) · [Википедия: C11](https://ru.wikipedia.org/wiki/C11) · [Исходник C: tinycthread.h:215 (tinycthread: mtx_lock)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-215) · [Адаптер LMX: os.lm2:13679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13679)


<a id="method-capi_f2a12ebae9124e1f"></a>
## `mtx_timedlock`

не YET IMPLEMENTED.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mtx` | `@mtx_t` | Мьютекс для захвата до указанного абсолютного срока. † |
| `ts` | `const: @timespec` | Абсолютный срок ожидания по UTC, выраженный в секундах и наносекундах. † |

**Тип результата LMX:** `int`.

```c
int mtx_timedlock ( mtx_t * mtx , const struct timespec * ts )
```

**Нативный результат:** `int`.

**Форма вызова [`mtx_timedlock`](../os.lm2#L13542):**

```lm2
os\thread\tinycthread\mtx_timedlock(input_mtx input_ts)
```

**Реализация C:** [tinycthread.c:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=ru#line-95)

Источник: [tinycthread.h:217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-217) · [Адаптер LMX: os.lm2:13534](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13534) · [tinycthread.h:219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-219) · [Адаптер LMX: os.lm2:13534](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13534)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Мьютекс](https://ru.wikipedia.org/wiki/%D0%9C%D1%8C%D1%8E%D1%82%D0%B5%D0%BA%D1%81) · [Википедия: C11](https://ru.wikipedia.org/wiki/C11) · [Исходник C: tinycthread.h:219 (tinycthread: mtx_timedlock)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-219) · [Адаптер LMX: os.lm2:13534](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13534)


<a id="method-capi_da17b18e1ba435d7"></a>
## `mtx_trylock`

Попробуйте заблокировать данный mutex. Указанный mutex должен поддерживать проверку и возврат или timeout. Если mutex уже заблокирован, function возвращается без lock.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mtx` | `@mtx_t` | object-mutex. |

**Тип результата LMX:** `int`.

```c
int mtx_trylock ( mtx_t * mtx )
```

**Результат:** `thrd_success` в случае успеха или `thrd_busy`, если запрошенный ресурс уже используется, или `thrd_error`, если запрос не может быть обработан.

**Форма вызова [`mtx_trylock`](../os.lm2#L13696):**

```lm2
os\thread\tinycthread\mtx_trylock(input_mtx)
```

**Реализация C:** [tinycthread.c:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=ru#line-103)

Источник: [tinycthread.h:221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-221) · [Адаптер LMX: os.lm2:13679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13679) · [tinycthread.h:229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-229) · [Адаптер LMX: os.lm2:13679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13679)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Мьютекс](https://ru.wikipedia.org/wiki/%D0%9C%D1%8C%D1%8E%D1%82%D0%B5%D0%BA%D1%81) · [Википедия: C11](https://ru.wikipedia.org/wiki/C11) · [Исходник C: tinycthread.h:229 (tinycthread: mtx_trylock)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-229) · [Адаптер LMX: os.lm2:13679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13679)


<a id="method-capi_c4e904628b6bb302"></a>
## `mtx_unlock`

Разблокируйте данный mutex.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mtx` | `@mtx_t` | object-mutex. |

**Тип результата LMX:** `int`.

```c
int mtx_unlock ( mtx_t * mtx )
```

**Результат:** `thrd_success` в случае успеха или `thrd_error`, если запрос не может быть выполнен.

**Форма вызова [`mtx_unlock`](../os.lm2#L13703):**

```lm2
os\thread\tinycthread\mtx_unlock(input_mtx)
```

**Реализация C:** [tinycthread.c:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=ru#line-118)

Источник: [tinycthread.h:231](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-231) · [Адаптер LMX: os.lm2:13679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13679) · [tinycthread.h:236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-236) · [Адаптер LMX: os.lm2:13679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13679)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Мьютекс](https://ru.wikipedia.org/wiki/%D0%9C%D1%8C%D1%8E%D1%82%D0%B5%D0%BA%D1%81) · [Википедия: C11](https://ru.wikipedia.org/wiki/C11) · [Исходник C: tinycthread.h:236 (tinycthread: mtx_unlock)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-236) · [Адаптер LMX: os.lm2:13679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13679)


<a id="method-capi_2c3107e411f68857"></a>
## `thrd_create`

Создайте новую тему.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `thr` | `@thrd_t` | Идентификатор вновь созданного thread. |
| `func` | `thrd_start_t` | pointer function на function, которая будет выполняться в новом thread. |
| `arg` | `@` | argument function thread. |

**Тип результата LMX:** `int`.

```c
int thrd_create ( thrd_t * thr , thrd_start_t func , void * arg )
```

**Результат:** `thrd_success` в случае успеха или `thrd_nomem`, если для запрошенного thread не удалось выделить memory, или `thrd_error`, если запрос не удалось выполнить.

**Фрагмент исходного примера:**

```c
/* This is the main program (i.e. the main thread) */
int main()
{
  /* Start the child thread */
  thrd_t t;
  if (thrd_create(&t, HelloThread, (void*)0) == thrd_success)
  {
    /* Wait for the thread to finish */
    thrd_join(t, NULL);
  }

  return 0;
}
```

Лицензия примера — Zlib.

**Форма вызова [`thrd_create`](../os.lm2#L13559):**

```lm2
os\thread\tinycthread\thrd_create(input_thr input_func input_arg)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Примечание. Идентификатор thread может быть повторно использован для другого thread после того, как исходный thread завершился и был отсоединен или присоединен к другому thread.

</details>

**Реализация C:** [tinycthread.c:355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=ru#line-355)

Источник: [tinycthread.h:324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-324) · [Адаптер LMX: os.lm2:13547](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13547) · [tinycthread.h:336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-336) · [Адаптер LMX: os.lm2:13547](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13547) · [hello.c:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftinycthread%2Ftest%2Fhello.c&lang=ru#line-39)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: C11](https://ru.wikipedia.org/wiki/C11) · [Исходник C: tinycthread.h:336 (tinycthread: thrd_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-336) · [Адаптер LMX: os.lm2:13547](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13547)


<a id="method-capi_0fb1f069aa7ff255"></a>
## `thrd_current`

Определите вызывающий thread.

### Аргументы

Без аргументов.

**Тип результата LMX:** `thrd_t`.

```c
thrd_t thrd_current ( void )
```

**Результат:** Идентификатор вызывающего thread.

**Форма вызова [`thrd_current`](../os.lm2#L13626):**

```lm2
os\thread\tinycthread\thrd_current()
```

**Реализация C:** [tinycthread.c:387](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=ru#line-387)

Источник: [tinycthread.h:338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-338) · [Адаптер LMX: os.lm2:13619](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13619) · [tinycthread.h:341](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-341) · [Адаптер LMX: os.lm2:13619](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13619)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: C11](https://ru.wikipedia.org/wiki/C11) · [Исходник C: tinycthread.h:341 (tinycthread: thrd_current)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-341) · [Адаптер LMX: os.lm2:13619](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13619)


<a id="method-capi_55d276627c6d821b"></a>
## `thrd_detach`

не YET IMPLEMENTED.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `thr` | `thrd_t` | Идентификатор потока, ресурсы которого должны автоматически освобождаться при его завершении. † |

**Тип результата LMX:** `int`.

```c
int thrd_detach ( thrd_t thr )
```

**Нативный результат:** `int`.

**Форма вызова [`thrd_detach`](../os.lm2#L13759):**

```lm2
os\thread\tinycthread\thrd_detach(input_thr)
```

**Реализация C:** [tinycthread.c:396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=ru#line-396)

Источник: [tinycthread.h:343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-343) · [Адаптер LMX: os.lm2:13753](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13753) · [tinycthread.h:345](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-345) · [Адаптер LMX: os.lm2:13753](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13753)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: C11](https://ru.wikipedia.org/wiki/C11) · [Исходник C: tinycthread.h:345 (tinycthread: thrd_detach)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-345) · [Адаптер LMX: os.lm2:13753](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13753)


<a id="method-capi_dd46ba538bf8ad27"></a>
## `thrd_equal`

Сравните два идентификатора thread. function определяет, относятся ли два идентификатора thread к одному и тому же thread.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `thr0` | `thrd_t` | Один из двух идентификаторов потоков, сравниваемых на принадлежность одному потоку. † |
| `thr1` | `thrd_t` | Один из двух идентификаторов потоков, сравниваемых на принадлежность одному потоку. † |

**Тип результата LMX:** `int`.

```c
int thrd_equal ( thrd_t thr0 , thrd_t thr1 )
```

**Результат:** Ноль, если два идентификатора thread относятся к разным thread.
В противном случае возвращается ненулевое значение.

**Форма вызова [`thrd_equal`](../os.lm2#L13749):**

```lm2
os\thread\tinycthread\thrd_equal(input_thr0 input_thr1)
```

**Реализация C:** [tinycthread.c:403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=ru#line-403)

Источник: [tinycthread.h:347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-347) · [Адаптер LMX: os.lm2:13741](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13741) · [tinycthread.h:352](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-352) · [Адаптер LMX: os.lm2:13741](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13741)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: C11](https://ru.wikipedia.org/wiki/C11) · [Исходник C: tinycthread.h:352 (tinycthread: thrd_equal)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-352) · [Адаптер LMX: os.lm2:13741](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13741)


<a id="method-capi_04aa9365a56af247"></a>
## `thrd_exit`

Завершить выполнение вызывающего thread.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `res` | `int` | Код результата вызывающего thread. |

```c
void thrd_exit ( int res )
```

**Нативный результат:** `void`.

**Форма вызова [`thrd_exit`](../os.lm2#L13462):**

```lm2
os\thread\tinycthread\thrd_exit(input_res)
```

**Реализация C:** [tinycthread.c:412](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=ru#line-412)

Источник: [tinycthread.h:354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-354) · [Адаптер LMX: os.lm2:13457](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13457) · [tinycthread.h:357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-357) · [Адаптер LMX: os.lm2:13457](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13457)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: C11](https://ru.wikipedia.org/wiki/C11) · [Исходник C: tinycthread.h:357 (tinycthread: thrd_exit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-357) · [Адаптер LMX: os.lm2:13457](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13457)


<a id="method-capi_2f84f25e3140cbce"></a>
## `thrd_join`

Подождите, пока thread завершится. function объединяет данный thread с текущим thread, блокируя его до тех пор, пока другой thread не завершится.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `thr` | `thrd_t` | Тема, к которой можно присоединиться. |
| `res` | `@int` | Если этот pointer не NULL, function сохранит код результата данного thread в integer, на которое указывает `res.`. |

**Тип результата LMX:** `int`.

```c
int thrd_join ( thrd_t thr , int * res )
```

**Результат:** `thrd_success` в случае успеха или `thrd_error`, если запрос не может быть выполнен.

**Фрагмент исходного примера:**

```c
  /* Start the child thread */
  thrd_t t;
  if (thrd_create(&t, HelloThread, (void*)0) == thrd_success)
  {
    /* Wait for the thread to finish */
    thrd_join(t, NULL);
  }

  return 0;
}
```

Лицензия примера — Zlib.

**Форма вызова [`thrd_join`](../os.lm2#L13589):**

```lm2
os\thread\tinycthread\thrd_join(input_thr input_res)
```

**Реализация C:** [tinycthread.c:426](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=ru#line-426)

Источник: [tinycthread.h:359](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-359) · [Адаптер LMX: os.lm2:13578](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13578) · [tinycthread.h:368](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-368) · [Адаптер LMX: os.lm2:13578](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13578) · [hello.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftinycthread%2Ftest%2Fhello.c&lang=ru#line-42)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: C11](https://ru.wikipedia.org/wiki/C11) · [Исходник C: tinycthread.h:368 (tinycthread: thrd_join)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-368) · [Адаптер LMX: os.lm2:13578](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13578)


<a id="method-capi_eda223a0470adaa0"></a>
## `thrd_sleep`

Усыпите вызывающий thread. Приостановить выполнение вызывающего thread.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `time_point` | `const: @timespec` | Момент времени, в который thread возобновит работу (абсолютное время). |
| `remaining` | `@timespec` | Если значение не NULL, этот parameter будет хранить оставшееся время до time_point после возврата. Обычно это значение равно нулю, но если thread был разбужен сигналом, который не был проигнорирован до достижения time_point, `remaining` будет содержать положительное время. |

**Тип результата LMX:** `int`.

```c
int thrd_sleep ( const struct timespec * time_point , struct timespec * remaining )
```

**Результат:** 0 (ноль) при успешном переходе в режим сна или -1, если произошло прерывание.

**Форма вызова [`thrd_sleep`](../os.lm2#L13513):**

```lm2
os\thread\tinycthread\thrd_sleep(input_time_point input_remaining)
```

<a id="worked-capi_eda223a0470adaa0"></a>
**Пример на LMX · `thrd_sleep`**

Сверим ответ `thrd_sleep` с контрольным значением `expected` того же типа.

```lm2
int:
    observed := os\thread\tinycthread\thrd_sleep(time_point remaining)
    matches := observed = expected
```

Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

**Реализация C:** [tinycthread.c:459](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=ru#line-459)

Источник: [tinycthread.h:370](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-370) · [Адаптер LMX: os.lm2:13502](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13502) · [tinycthread.h:380](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-380) · [Адаптер LMX: os.lm2:13502](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13502)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: C11](https://ru.wikipedia.org/wiki/C11) · [Исходник C: tinycthread.h:380 (tinycthread: thrd_sleep)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-380) · [Адаптер LMX: os.lm2:13502](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13502)


<a id="method-capi_79b424762d76bcdc"></a>
## `thrd_yield`

Передать выполнение другому thread. Разрешить запуск других thread, даже если текущий thread обычно продолжает работать.

### Аргументы

Без аргументов.

```c
void thrd_yield ( void )
```

**Нативный результат:** `void`.

**Форма вызова [`thrd_yield`](../os.lm2#L13635):**

```lm2
os\thread\tinycthread\thrd_yield()
```

**Реализация C:** [tinycthread.c:506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=ru#line-506)

Источник: [tinycthread.h:382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-382) · [Адаптер LMX: os.lm2:13629](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13629) · [tinycthread.h:386](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-386) · [Адаптер LMX: os.lm2:13629](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13629)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: C11](https://ru.wikipedia.org/wiki/C11) · [Исходник C: tinycthread.h:386 (tinycthread: thrd_yield)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-386) · [Адаптер LMX: os.lm2:13629](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13629)


<a id="method-capi_f5f067a9a75ec3c2"></a>
## `tss_create`

Создайте storage для конкретного thread.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `key` | `@tss_t` | Уникальный идентификатор ключа, который будет установлен в случае успешного выполнения function. |
| `dtor` | `tss_dtor_t` | function деструктора. Это может быть NULL. |

**Тип результата LMX:** `int`.

```c
int tss_create ( tss_t * key , tss_dtor_t dtor )
```

**Результат:** `thrd_success` в случае успеха или `thrd_error`, если запрос не может быть выполнен.

**Форма вызова [`tss_create`](../os.lm2#L13573):**

```lm2
os\thread\tinycthread\tss_create(input_key input_dtor)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Примечание. function деструктора не поддерживается в Windows. Если `dtor` не является NULL при вызове этой function в Windows, function завершится ошибкой и вернет `thrd_error`.

</details>

**Реализация C:** [tinycthread.c:515](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=ru#line-515)

Источник: [tinycthread.h:400](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-400) · [Адаптер LMX: os.lm2:13564](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13564) · [tinycthread.h:410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-410) · [Адаптер LMX: os.lm2:13564](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13564)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: C11](https://ru.wikipedia.org/wiki/C11) · [Исходник C: tinycthread.h:410 (tinycthread: tss_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-410) · [Адаптер LMX: os.lm2:13564](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13564)

<a id="scenario-more_systems_thread_local_slot"></a>
**Хранить контекст в локальном слоте потока**

Создадим ключ локального хранилища потока и привяжем к нему адрес счётчика. Такой слот позволяет вспомогательному коду найти контекст текущего потока.

```lm3
include: "../bindings/os.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/systems_tinycthread.lm2"

MoreSystemsThreadLocalSlot:
    return: int
    run:
        os\thread\tinycthread\tss_t: key
        int: counter := 42
        Standard\assert(os\thread\tinycthread\tss_create(@key 0) = TinycthreadNative\thrd_success())
        Standard\assert(os\thread\tinycthread\tss_get(key) = 0)
        Standard\assert(os\thread\tinycthread\tss_set(key @counter) = TinycthreadNative\thrd_success())
        @int: saved := os\thread\tinycthread\tss_get(key)
        Standard\assert(saved = @counter && saved[0] = 42)
        Standard\assert(os\thread\tinycthread\tss_set(key 0) = TinycthreadNative\thrd_success())
        Standard\assert(os\thread\tinycthread\tss_get(key) = 0)
        os\thread\tinycthread\tss_delete(key)
        Standard\puts("thread-local slot: 42, then empty")
        return: 0
```

Повторное чтение возвращает тот же адрес и значение 42. После очистки слот пуст; ключ освобождается отдельно от самого счётчика.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_thread_local_slot.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_thread_local_slot.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_3dc0631076aa5509"></a>
## `tss_delete`

Удалить storage, специфичное для thread. function освобождает любые ресурсы, используемые данным storage для конкретного thread.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `key` | `tss_t` | Ключ, который будет удален. |

```c
void tss_delete ( tss_t key )
```

**Нативный результат:** `void`.

**Форма вызова [`tss_delete`](../os.lm2#L13804):**

```lm2
os\thread\tinycthread\tss_delete(input_key)
```

**Реализация C:** [tinycthread.c:537](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=ru#line-537)

Источник: [tinycthread.h:412](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-412) · [Адаптер LMX: os.lm2:13799](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13799) · [tinycthread.h:417](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-417) · [Адаптер LMX: os.lm2:13799](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13799)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: C11](https://ru.wikipedia.org/wiki/C11) · [Исходник C: tinycthread.h:417 (tinycthread: tss_delete)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-417) · [Адаптер LMX: os.lm2:13799](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13799)


<a id="method-capi_93e89d85a219885b"></a>
## `tss_get`

Получите значение для storage, специфичного для thread.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `key` | `tss_t` | Идентификатор storage, специфичный для thread. |

**Тип результата LMX:** `@`.

```c
void * tss_get ( tss_t key )
```

**Результат:** Значение текущего thread, хранящееся в заданном storage thread.

**Форма вызова [`tss_get`](../os.lm2#L13795):**

```lm2
os\thread\tinycthread\tss_get(input_key)
```

**Реализация C:** [tinycthread.c:546](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=ru#line-546)

Источник: [tinycthread.h:419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-419) · [Адаптер LMX: os.lm2:13788](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13788) · [tinycthread.h:424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-424) · [Адаптер LMX: os.lm2:13788](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13788)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: C11](https://ru.wikipedia.org/wiki/C11) · [Исходник C: tinycthread.h:424 (tinycthread: tss_get)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-424) · [Адаптер LMX: os.lm2:13788](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13788)


<a id="method-capi_1647d13164c4813b"></a>
## `tss_set`

Установите значение для storage, специфичного для thread.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `key` | `tss_t` | Идентификатор storage, специфичный для thread. |
| `val` | `@` | Значение storage для конкретного thread, которое необходимо установить для текущего thread. |

**Тип результата LMX:** `int`.

```c
int tss_set ( tss_t key , void * val )
```

**Результат:** `thrd_success` в случае успеха или `thrd_error`, если запрос не может быть выполнен.

**Форма вызова [`tss_set`](../os.lm2#L13603):**

```lm2
os\thread\tinycthread\tss_set(input_key input_val)
```

**Реализация C:** [tinycthread.c:555](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=ru#line-555)

Источник: [tinycthread.h:426](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-426) · [Адаптер LMX: os.lm2:13594](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13594) · [tinycthread.h:433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-433) · [Адаптер LMX: os.lm2:13594](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13594)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: C11](https://ru.wikipedia.org/wiki/C11) · [Исходник C: tinycthread.h:433 (tinycthread: tss_set)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.h&lang=ru#line-433) · [Адаптер LMX: os.lm2:13594](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=ru#line-13594)
