# systems:tinycthread — справка по методам

Закреплённая версия исходников: `v1.1`. Лицензия: Zlib.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени аргумента, его типу и контексту функции; источники приведены у соответствующей функции.

<a id="method-capi_29328a620c741055"></a>
## `cnd_broadcast`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cond` | `@cnd_t` | object условной переменной. |

**Тип результата LMX:** `int`.

```c
int cnd_broadcast ( cnd_t * cond )
```

Передача условной переменной. Разблокирует все thread, заблокированные для данной условной переменной во время вызова. Если во время вызова ни один thread не заблокирован для условной переменной, function ничего не делает и возвращает успех.

**Результат:** `thrd_success` в случае успеха или `thrd_error`, если запрос не может быть выполнен.

**Форма вызова [`cnd_broadcast`](../os.lm2#L13214):**

```lm2
os\thread\tinycthread\cnd_broadcast(input_cond)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinycthread.c:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=ru#line-205)

Источник: [tinycthread.h:271](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L271) · [tinycthread.h:279](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L279)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Монитор (синхронизация)](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%BD%D0%B8%D1%82%D0%BE%D1%80_%28%D1%81%D0%B8%D0%BD%D1%85%D1%80%D0%BE%D0%BD%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F%29) · [Википедия: C11](https://ru.wikipedia.org/wiki/C11) · [Репозиторий: tinycthread: cnd_broadcast](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L279)


<a id="method-capi_d840eefd9d5ec224"></a>
## `cnd_destroy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cond` | `@cnd_t` | object условной переменной. |

```c
void cnd_destroy ( cnd_t * cond )
```

Освободите все ресурсы, используемые данной условной переменной.

**Нативный результат:** `void`.

**Форма вызова [`cnd_destroy`](../os.lm2#L13239):**

```lm2
os\thread\tinycthread\cnd_destroy(input_cond)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinycthread.c:163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=ru#line-163)

Источник: [tinycthread.h:256](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L256) · [tinycthread.h:259](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L259)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Монитор (синхронизация)](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%BD%D0%B8%D1%82%D0%BE%D1%80_%28%D1%81%D0%B8%D0%BD%D1%85%D1%80%D0%BE%D0%BD%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F%29) · [Википедия: C11](https://ru.wikipedia.org/wiki/C11) · [Репозиторий: tinycthread: cnd_destroy](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L259)


<a id="method-capi_2276719ae21a476a"></a>
## `cnd_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cond` | `@cnd_t` | object условной переменной. |

**Тип результата LMX:** `int`.

```c
int cnd_init ( cnd_t * cond )
```

Создайте object переменной условия.

**Результат:** `thrd_success` в случае успеха или `thrd_error`, если запрос не может быть выполнен.

**Форма вызова [`cnd_init`](../os.lm2#L13221):**

```lm2
os\thread\tinycthread\cnd_init(input_cond)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinycthread.c:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=ru#line-134)

Источник: [tinycthread.h:249](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L249) · [tinycthread.h:254](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L254)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Монитор (синхронизация)](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%BD%D0%B8%D1%82%D0%BE%D1%80_%28%D1%81%D0%B8%D0%BD%D1%85%D1%80%D0%BE%D0%BD%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F%29) · [Википедия: C11](https://ru.wikipedia.org/wiki/C11) · [Репозиторий: tinycthread: cnd_init](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L254)


<a id="method-capi_f98b5b27791c87b1"></a>
## `cnd_signal`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cond` | `@cnd_t` | object условной переменной. |

**Тип результата LMX:** `int`.

```c
int cnd_signal ( cnd_t * cond )
```

Подайте сигнал об условной переменной. Разблокирует один из thread, заблокированных для данной условной переменной во время вызова. Если во время вызова ни один thread не заблокирован для условной переменной, function ничего не делает и возвращает успех.

**Результат:** `thrd_success` в случае успеха или `thrd_error`, если запрос не может быть выполнен.

**Форма вызова [`cnd_signal`](../os.lm2#L13230):**

```lm2
os\thread\tinycthread\cnd_signal(input_cond)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinycthread.c:180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=ru#line-180)

Источник: [tinycthread.h:261](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L261) · [tinycthread.h:269](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L269)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Монитор (синхронизация)](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%BD%D0%B8%D1%82%D0%BE%D1%80_%28%D1%81%D0%B8%D0%BD%D1%85%D1%80%D0%BE%D0%BD%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F%29) · [Википедия: C11](https://ru.wikipedia.org/wiki/C11) · [Репозиторий: tinycthread: cnd_signal](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L269)


<a id="method-capi_6cd86149e05ecfa6"></a>
## `cnd_timedwait`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cond` | `@cnd_t` | object условной переменной. |
| `mtx` | `@mtx_t` | object-mutex. |
| `ts` | `@const_struct_timespec` | Абсолютный срок ожидания по UTC, выраженный в секундах и наносекундах. † |

**Тип результата LMX:** `int`.

```c
int cnd_timedwait ( cnd_t * cond , mtx_t * mtx , const struct timespec * ts )
```

Подождите, пока условная переменная не станет сигнализированной. function атомарно разблокирует данный mutex и пытается заблокировать его до тех пор, пока данная условная переменная не будет сигнализирована вызовом cnd_signal или cnd_broadcast, или до истечения указанного времени. Когда вызывающий thread разблокируется, он блокирует mutex перед возвратом. thrd_error, если запрос не может быть удовлетворен.

**Результат:** `thrd_success` в случае успеха или `thrd_timeout`, если время, указанное в вызове, было достигнуто без получения запрошенного ресурса, или

**Форма вызова [`cnd_timedwait`](../os.lm2#L13064):**

```lm2
os\thread\tinycthread\cnd_timedwait(input_cond input_mtx input_ts)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinycthread.c:288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=ru#line-288)

Источник: [tinycthread.h:293](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L293) · [tinycthread.h:305](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L305)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Монитор (синхронизация)](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%BD%D0%B8%D1%82%D0%BE%D1%80_%28%D1%81%D0%B8%D0%BD%D1%85%D1%80%D0%BE%D0%BD%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F%29) · [Википедия: C11](https://ru.wikipedia.org/wiki/C11) · [Репозиторий: tinycthread: cnd_timedwait](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L305)


<a id="method-capi_7940997da910fc59"></a>
## `cnd_wait`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cond` | `@cnd_t` | object условной переменной. |
| `mtx` | `@mtx_t` | object-mutex. |

**Тип результата LMX:** `int`.

```c
int cnd_wait ( cnd_t * cond , mtx_t * mtx )
```

Подождите, пока условная переменная не станет сигнализированной. function атомарно разблокирует данный mutex и пытается заблокировать его до тех пор, пока данная условная переменная не будет сигнализирована вызовом cnd_signal или cnd_broadcast. Когда вызывающий thread разблокируется, он блокирует mutex перед возвратом.

**Результат:** `thrd_success` в случае успеха или `thrd_error`, если запрос не может быть выполнен.

**Форма вызова [`cnd_wait`](../os.lm2#L13045):**

```lm2
os\thread\tinycthread\cnd_wait(input_cond input_mtx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinycthread.c:279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=ru#line-279)

Источник: [tinycthread.h:281](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L281) · [tinycthread.h:291](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L291)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Монитор (синхронизация)](https://ru.wikipedia.org/wiki/%D0%9C%D0%BE%D0%BD%D0%B8%D1%82%D0%BE%D1%80_%28%D1%81%D0%B8%D0%BD%D1%85%D1%80%D0%BE%D0%BD%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F%29) · [Википедия: C11](https://ru.wikipedia.org/wiki/C11) · [Репозиторий: tinycthread: cnd_wait](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L291)


<a id="method-capi_119d50abe17cb7d6"></a>
## `mtx_destroy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mtx` | `@mtx_t` | object-mutex. |

```c
void mtx_destroy ( mtx_t * mtx )
```

Освободите все ресурсы, используемые данным mutex.

**Нативный результат:** `void`.

**Форма вызова [`mtx_destroy`](../os.lm2#L13277):**

```lm2
os\thread\tinycthread\mtx_destroy(input_mtx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinycthread.c:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=ru#line-71)

Источник: [tinycthread.h:202](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L202) · [tinycthread.h:205](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L205)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Мьютекс](https://ru.wikipedia.org/wiki/%D0%9C%D1%8C%D1%8E%D1%82%D0%B5%D0%BA%D1%81) · [Википедия: C11](https://ru.wikipedia.org/wiki/C11) · [Репозиторий: tinycthread: mtx_destroy](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L205)


<a id="method-capi_c9ec46b33ddf0e4d"></a>
## `mtx_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mtx` | `@mtx_t` | object-mutex. |
| `type` | `int` | bitmask, которая должна иметь одно из следующих шести значений: |

**Тип результата LMX:** `int`.

```c
int mtx_init ( mtx_t * mtx , int type )
```

Создайте object-mutex. `mtx_plain` для простого нерекурсивного mutex `mtx_timed` для нерекурсивного mutex, поддерживающего timeout `mtx_try` для нерекурсивного mutex, поддерживающего проверку и возврат `mtx_plain` | `mtx_recursive` ( (то же, что `mtx_plain`, но рекурсивно) `mtx_timed` | `mtx_recursive` (то же, что `mtx_timed`, но рекурсивно) `mtx_try` | `mtx_recursive` ( то же, что `mtx_try`, но рекурсивно)

Стандартные, полезные определения

**Результат:** `thrd_success` в случае успеха или `thrd_error`, если запрос не может быть выполнен.

**Форма вызова [`mtx_init`](../os.lm2#L13096):**

```lm2
os\thread\tinycthread\mtx_init(input_mtx input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinycthread.c:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=ru#line-50)

Источник: [tinycthread.c:39](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.c#L39) · [tinycthread.h:188](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L188) · [tinycthread.h:200](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L200)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Мьютекс](https://ru.wikipedia.org/wiki/%D0%9C%D1%8C%D1%8E%D1%82%D0%B5%D0%BA%D1%81) · [Википедия: C11](https://ru.wikipedia.org/wiki/C11) · [Репозиторий: tinycthread: mtx_init](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L200)


<a id="method-capi_f53e11efe3b3d51e"></a>
## `mtx_lock`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mtx` | `@mtx_t` | object-mutex. |

**Тип результата LMX:** `int`.

```c
int mtx_lock ( mtx_t * mtx )
```

Заблокируйте данный mutex. Блокируется до тех пор, пока данный mutex не будет заблокирован. Если mutex нерекурсивный и вызывающий thread уже заблокировал mutex, этот вызов будет заблокирован навсегда.

**Результат:** `thrd_success` в случае успеха или `thrd_error`, если запрос не может быть выполнен.

**Форма вызова [`mtx_lock`](../os.lm2#L13252):**

```lm2
os\thread\tinycthread\mtx_lock(input_mtx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinycthread.c:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=ru#line-80)

Источник: [tinycthread.h:207](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L207) · [tinycthread.h:215](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L215)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Мьютекс](https://ru.wikipedia.org/wiki/%D0%9C%D1%8C%D1%8E%D1%82%D0%B5%D0%BA%D1%81) · [Википедия: C11](https://ru.wikipedia.org/wiki/C11) · [Репозиторий: tinycthread: mtx_lock](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L215)


<a id="method-capi_f2a12ebae9124e1f"></a>
## `mtx_timedlock`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mtx` | `@mtx_t` | Мьютекс для захвата до указанного абсолютного срока. † |
| `ts` | `@const_struct_timespec` | Абсолютный срок ожидания по UTC, выраженный в секундах и наносекундах. † |

**Тип результата LMX:** `int`.

```c
int mtx_timedlock ( mtx_t * mtx , const struct timespec * ts )
```

не YET IMPLEMENTED.

**Нативный результат:** `int`.

**Форма вызова [`mtx_timedlock`](../os.lm2#L13109):**

```lm2
os\thread\tinycthread\mtx_timedlock(input_mtx input_ts)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinycthread.c:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=ru#line-95)

Источник: [tinycthread.h:217](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L217) · [tinycthread.h:219](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L219)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Мьютекс](https://ru.wikipedia.org/wiki/%D0%9C%D1%8C%D1%8E%D1%82%D0%B5%D0%BA%D1%81) · [Википедия: C11](https://ru.wikipedia.org/wiki/C11) · [Репозиторий: tinycthread: mtx_timedlock](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L219)


<a id="method-capi_da17b18e1ba435d7"></a>
## `mtx_trylock`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mtx` | `@mtx_t` | object-mutex. |

**Тип результата LMX:** `int`.

```c
int mtx_trylock ( mtx_t * mtx )
```

Попробуйте заблокировать данный mutex. Указанный mutex должен поддерживать проверку и возврат или timeout. Если mutex уже заблокирован, function возвращается без lock.

**Результат:** `thrd_success` в случае успеха или `thrd_busy`, если запрошенный ресурс уже используется, или `thrd_error`, если запрос не может быть обработан.

**Форма вызова [`mtx_trylock`](../os.lm2#L13261):**

```lm2
os\thread\tinycthread\mtx_trylock(input_mtx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinycthread.c:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=ru#line-103)

Источник: [tinycthread.h:221](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L221) · [tinycthread.h:229](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L229)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Мьютекс](https://ru.wikipedia.org/wiki/%D0%9C%D1%8C%D1%8E%D1%82%D0%B5%D0%BA%D1%81) · [Википедия: C11](https://ru.wikipedia.org/wiki/C11) · [Репозиторий: tinycthread: mtx_trylock](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L229)


<a id="method-capi_c4e904628b6bb302"></a>
## `mtx_unlock`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mtx` | `@mtx_t` | object-mutex. |

**Тип результата LMX:** `int`.

```c
int mtx_unlock ( mtx_t * mtx )
```

Разблокируйте данный mutex.

**Результат:** `thrd_success` в случае успеха или `thrd_error`, если запрос не может быть выполнен.

**Форма вызова [`mtx_unlock`](../os.lm2#L13268):**

```lm2
os\thread\tinycthread\mtx_unlock(input_mtx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinycthread.c:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=ru#line-118)

Источник: [tinycthread.h:231](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L231) · [tinycthread.h:236](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L236)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Мьютекс](https://ru.wikipedia.org/wiki/%D0%9C%D1%8C%D1%8E%D1%82%D0%B5%D0%BA%D1%81) · [Википедия: C11](https://ru.wikipedia.org/wiki/C11) · [Репозиторий: tinycthread: mtx_unlock](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L236)


<a id="method-capi_2c3107e411f68857"></a>
## `thrd_create`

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

Создайте новую тему.

**Результат:** `thrd_success` в случае успеха или `thrd_nomem`, если для запрошенного thread не удалось выделить memory, или `thrd_error`, если запрос не удалось выполнить.

Примечание. Идентификатор thread может быть повторно использован для другого thread после того, как исходный thread завершился и был отсоединен или присоединен к другому thread.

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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Zlib. Пример не запускался (NOT_RUN).

**Форма вызова [`thrd_create`](../os.lm2#L13126):**

```lm2
os\thread\tinycthread\thrd_create(input_thr input_func input_arg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinycthread.c:355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=ru#line-355)

Источник: [tinycthread.h:324](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L324) · [tinycthread.h:336](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L336) · [hello.c:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tinycthread/test/hello.c#L39)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: C11](https://ru.wikipedia.org/wiki/C11) · [Репозиторий: tinycthread: thrd_create](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L336)


<a id="method-capi_0fb1f069aa7ff255"></a>
## `thrd_current`

### Аргументы

Без аргументов.

**Тип результата LMX:** `thrd_t`.

```c
thrd_t thrd_current ( void )
```

Определите вызывающий thread.

**Результат:** Идентификатор вызывающего thread.

**Форма вызова [`thrd_current`](../os.lm2#L13191):**

```lm2
os\thread\tinycthread\thrd_current()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [tinycthread.c:387](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=ru#line-387)

Источник: [tinycthread.h:338](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L338) · [tinycthread.h:341](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L341)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: C11](https://ru.wikipedia.org/wiki/C11) · [Репозиторий: tinycthread: thrd_current](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L341)


<a id="method-capi_55d276627c6d821b"></a>
## `thrd_detach`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `thr` | `thrd_t` | Идентификатор потока, ресурсы которого должны автоматически освобождаться при его завершении. † |

**Тип результата LMX:** `int`.

```c
int thrd_detach ( thrd_t thr )
```

не YET IMPLEMENTED.

**Нативный результат:** `int`.

**Форма вызова [`thrd_detach`](../os.lm2#L13321):**

```lm2
os\thread\tinycthread\thrd_detach(input_thr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinycthread.c:396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=ru#line-396)

Источник: [tinycthread.h:343](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L343) · [tinycthread.h:345](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L345)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: C11](https://ru.wikipedia.org/wiki/C11) · [Репозиторий: tinycthread: thrd_detach](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L345)


<a id="method-capi_dd46ba538bf8ad27"></a>
## `thrd_equal`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `thr0` | `thrd_t` | Один из двух идентификаторов потоков, сравниваемых на принадлежность одному потоку. † |
| `thr1` | `thrd_t` | Один из двух идентификаторов потоков, сравниваемых на принадлежность одному потоку. † |

**Тип результата LMX:** `int`.

```c
int thrd_equal ( thrd_t thr0 , thrd_t thr1 )
```

Сравните два идентификатора thread. function определяет, относятся ли два идентификатора thread к одному и тому же thread.

**Результат:** Ноль, если два идентификатора thread относятся к разным thread.
В противном случае возвращается ненулевое значение.

**Форма вызова [`thrd_equal`](../os.lm2#L13311):**

```lm2
os\thread\tinycthread\thrd_equal(input_thr0 input_thr1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinycthread.c:403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=ru#line-403)

Источник: [tinycthread.h:347](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L347) · [tinycthread.h:352](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L352)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: C11](https://ru.wikipedia.org/wiki/C11) · [Репозиторий: tinycthread: thrd_equal](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L352)


<a id="method-capi_04aa9365a56af247"></a>
## `thrd_exit`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `res` | `int` | Код результата вызывающего thread. |

```c
void thrd_exit ( int res )
```

Завершить выполнение вызывающего thread.

**Нативный результат:** `void`.

**Форма вызова [`thrd_exit`](../os.lm2#L13029):**

```lm2
os\thread\tinycthread\thrd_exit(input_res)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinycthread.c:412](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=ru#line-412)

Источник: [tinycthread.h:354](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L354) · [tinycthread.h:357](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L357)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: C11](https://ru.wikipedia.org/wiki/C11) · [Репозиторий: tinycthread: thrd_exit](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L357)


<a id="method-capi_2f84f25e3140cbce"></a>
## `thrd_join`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `thr` | `thrd_t` | Тема, к которой можно присоединиться. |
| `res` | `@int` | Если этот pointer не NULL, function сохранит код результата данного thread в integer, на которое указывает `res.`. |

**Тип результата LMX:** `int`.

```c
int thrd_join ( thrd_t thr , int * res )
```

Подождите, пока thread завершится. function объединяет данный thread с текущим thread, блокируя его до тех пор, пока другой thread не завершится.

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

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: Zlib. Пример не запускался (NOT_RUN).

**Форма вызова [`thrd_join`](../os.lm2#L13156):**

```lm2
os\thread\tinycthread\thrd_join(input_thr input_res)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinycthread.c:426](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=ru#line-426)

Источник: [tinycthread.h:359](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L359) · [tinycthread.h:368](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L368) · [hello.c:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tinycthread/test/hello.c#L42)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: C11](https://ru.wikipedia.org/wiki/C11) · [Репозиторий: tinycthread: thrd_join](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L368)


<a id="method-capi_eda223a0470adaa0"></a>
## `thrd_sleep`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `time_point` | `@const_struct_timespec` | Момент времени, в который thread возобновит работу (абсолютное время). |
| `remaining` | `@timespec` | Если значение не NULL, этот parameter будет хранить оставшееся время до time_point после возврата. Обычно это значение равно нулю, но если thread был разбужен сигналом, который не был проигнорирован до достижения time_point, `remaining` будет содержать положительное время. |

**Тип результата LMX:** `int`.

```c
int thrd_sleep ( const struct timespec * time_point , struct timespec * remaining )
```

Усыпите вызывающий thread. Приостановить выполнение вызывающего thread.

**Результат:** 0 (ноль) при успешном переходе в режим сна или -1, если произошло прерывание.

**Форма вызова [`thrd_sleep`](../os.lm2#L13080):**

```lm2
os\thread\tinycthread\thrd_sleep(input_time_point input_remaining)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinycthread.c:459](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=ru#line-459)

Источник: [tinycthread.h:370](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L370) · [tinycthread.h:380](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L380)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: C11](https://ru.wikipedia.org/wiki/C11) · [Репозиторий: tinycthread: thrd_sleep](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L380)


<a id="method-capi_79b424762d76bcdc"></a>
## `thrd_yield`

### Аргументы

Без аргументов.

```c
void thrd_yield ( void )
```

Передать выполнение другому thread. Разрешить запуск других thread, даже если текущий thread обычно продолжает работать.

**Нативный результат:** `void`.

**Форма вызова [`thrd_yield`](../os.lm2#L13200):**

```lm2
os\thread\tinycthread\thrd_yield()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [tinycthread.c:506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=ru#line-506)

Источник: [tinycthread.h:382](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L382) · [tinycthread.h:386](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L386)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Поток выполнения](https://ru.wikipedia.org/wiki/%D0%9F%D0%BE%D1%82%D0%BE%D0%BA_%D0%B2%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%B8%D1%8F) · [Википедия: C11](https://ru.wikipedia.org/wiki/C11) · [Репозиторий: tinycthread: thrd_yield](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L386)


<a id="method-capi_f5f067a9a75ec3c2"></a>
## `tss_create`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `key` | `@tss_t` | Уникальный идентификатор ключа, который будет установлен в случае успешного выполнения function. |
| `dtor` | `tss_dtor_t` | function деструктора. Это может быть NULL. |

**Тип результата LMX:** `int`.

```c
int tss_create ( tss_t * key , tss_dtor_t dtor )
```

Создайте storage для конкретного thread.

**Результат:** `thrd_success` в случае успеха или `thrd_error`, если запрос не может быть выполнен.

Примечание. function деструктора не поддерживается в Windows. Если `dtor` не является NULL при вызове этой function в Windows, function завершится ошибкой и вернет `thrd_error`.

**Форма вызова [`tss_create`](../os.lm2#L13140):**

```lm2
os\thread\tinycthread\tss_create(input_key input_dtor)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinycthread.c:515](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=ru#line-515)

Источник: [tinycthread.h:400](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L400) · [tinycthread.h:410](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L410)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: C11](https://ru.wikipedia.org/wiki/C11) · [Репозиторий: tinycthread: tss_create](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L410)


<a id="method-capi_3dc0631076aa5509"></a>
## `tss_delete`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `key` | `tss_t` | Ключ, который будет удален. |

```c
void tss_delete ( tss_t key )
```

Удалить storage, специфичное для thread. function освобождает любые ресурсы, используемые данным storage для конкретного thread.

**Нативный результат:** `void`.

**Форма вызова [`tss_delete`](../os.lm2#L13362):**

```lm2
os\thread\tinycthread\tss_delete(input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinycthread.c:537](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=ru#line-537)

Источник: [tinycthread.h:412](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L412) · [tinycthread.h:417](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L417)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: C11](https://ru.wikipedia.org/wiki/C11) · [Репозиторий: tinycthread: tss_delete](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L417)


<a id="method-capi_93e89d85a219885b"></a>
## `tss_get`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `key` | `tss_t` | Идентификатор storage, специфичный для thread. |

**Тип результата LMX:** `@`.

```c
void * tss_get ( tss_t key )
```

Получите значение для storage, специфичного для thread.

**Результат:** Значение текущего thread, хранящееся в заданном storage thread.

**Форма вызова [`tss_get`](../os.lm2#L13353):**

```lm2
os\thread\tinycthread\tss_get(input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinycthread.c:546](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=ru#line-546)

Источник: [tinycthread.h:419](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L419) · [tinycthread.h:424](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L424)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: C11](https://ru.wikipedia.org/wiki/C11) · [Репозиторий: tinycthread: tss_get](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L424)


<a id="method-capi_1647d13164c4813b"></a>
## `tss_set`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `key` | `tss_t` | Идентификатор storage, специфичный для thread. |
| `val` | `@` | Значение storage для конкретного thread, которое необходимо установить для текущего thread. |

**Тип результата LMX:** `int`.

```c
int tss_set ( tss_t key , void * val )
```

Установите значение для storage, специфичного для thread.

**Результат:** `thrd_success` в случае успеха или `thrd_error`, если запрос не может быть выполнен.

**Форма вызова [`tss_set`](../os.lm2#L13170):**

```lm2
os\thread\tinycthread\tss_set(input_key input_val)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinycthread.c:555](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinycthread%2Fsource%2Ftinycthread.c&lang=ru#line-555)

Источник: [tinycthread.h:426](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L426) · [tinycthread.h:433](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L433)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: C11](https://ru.wikipedia.org/wiki/C11) · [Репозиторий: tinycthread: tss_set](https://github.com/tinycthread/tinycthread/blob/8d1608be0e9b47d7d80c1ce28efa5608da5fd1b5/source/tinycthread.h#L433)
