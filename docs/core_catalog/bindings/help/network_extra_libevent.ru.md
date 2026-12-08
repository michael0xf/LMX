# network_extra:libevent — справка по методам

Закреплённая версия исходников: `2.1.13-stable`. Лицензия: BSD-3-Clause и сохранённые уведомления ISC/BSD отдельных файлов.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени аргумента, его типу и контексту функции; источники приведены у соответствующей функции.

<a id="method-capi_4df48167934c523d"></a>
## `bufferevent_add_to_rate_limit_group`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bev` | `@struct_bufferevent` | Соединение с буферизованным вводом-выводом, буферами чтения и записи и обработчиками. † |
| `g` | `@struct_bufferevent_rate_limit_group` | Общая группа пропускной способности с бюджетами токенов чтения и записи и суммарными счётчиками буферизованных соединений. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int bufferevent_add_to_rate_limit_group ( struct bufferevent * bev , struct bufferevent_rate_limit_group * g )
```

Добавьте 'bev' в список буферных событий, совокупное чтение и запись которых ограничено 'g'. Если 'g' — это NULL, удалите 'bev' из текущей группы.

Буферное событие может одновременно принадлежать не более чем к одной группе ограничения скорости.
Если 'bev' уже является member группы, он будет удален из старой группы перед добавлением в 'g'.

Возвращайте 0 в случае успеха и -1 в случае неудачи.

**Нативный результат:** `int`.

**Форма вызова [`bufferevent_add_to_rate_limit_group`](../net.lm2#L12066):**

```lm2
net\event\libevent\bufferevent_add_to_rate_limit_group(input_bev input_g)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [bufferevent_ratelim.c:735](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=ru#line-735)

Источник: [bufferevent.h:869](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L869) · [bufferevent.h:880](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L880)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_63079a6cc73f92cf"></a>
## `bufferevent_base_set`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `base` | `@struct_event_base` | event_base, возвращаемый event_init() |
| `bufev` | `@struct_bufferevent` | структура bufferevent, возвращаемая bufferevent_new() или bufferevent_socket_new() |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int bufferevent_base_set ( struct event_base * base , struct bufferevent * bufev )
```

Назначьте событие буфера конкретному event_base.

обратите внимание, что эту function поддерживают только события буфера socket.

XXXX Должны ли это поддерживать события, не относящиеся к socket буфера?

**Результат:** 0 в случае успеха или -1 в случае ошибки.

см.: bufferevent_new()

**Форма вызова [`bufferevent_base_set`](../net.lm2#L13814):**

```lm2
net\event\libevent\bufferevent_base_set(input_base input_bufev)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [bufferevent_sock.c:678](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_sock.c&lang=ru#line-678)

Источник: [bufferevent_sock.c:676](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/bufferevent_sock.c#L676) · [bufferevent.h:256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L256) · [bufferevent.h:268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L268)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_231dd8c497b2bede"></a>
## `bufferevent_decref`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bufev` | `@struct_bufferevent` | буферное событие для уменьшения счетчика ссылок |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int bufferevent_decref ( struct bufferevent * bufev )
```

Открытый интерфейс для ручного уменьшения reference count буферного события.

Предупреждение: убедитесь, что вы знаете, что делаете. В основном используется вместе с bufferevent_incref(). Это освободит все данные, связанные с событием буфера, если reference count достигнет 0.

**Результат:** 1, если событие буфера было освобождено, в противном случае 0 (ссылка все еще присутствует)

**Форма вызова [`bufferevent_decref`](../net.lm2#L15769):**

```lm2
net\event\libevent\bufferevent_decref(input_bufev)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [bufferevent.c:799](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=ru#line-799)

Источник: [bufferevent.h:580](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L580) · [bufferevent.h:592](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L592)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_e0a4b18718b9785b"></a>
## `bufferevent_decrement_read_limit`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bev` | `@struct_bufferevent` | Соединение с буферизованным вводом-выводом, буферами чтения и записи и обработчиками. † |
| `decr` | `ev_ssize_t` | Число байтов, вычитаемых из выбранного бюджета токенов чтения или записи. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int bufferevent_decrement_read_limit ( struct bufferevent * bev , ev_ssize_t decr )
```

**Нативный результат:** `int`.

**Форма вызова [`bufferevent_decrement_read_limit`](../net.lm2#L11867):**

```lm2
net\event\libevent\bufferevent_decrement_read_limit(input_bev input_decr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [bufferevent_ratelim.c:969](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=ru#line-969)

Источник: [bufferevent.h:957](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L957) · [bufferevent.h:972](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L972)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_d4cf0fa02e4a793e"></a>
## `bufferevent_decrement_write_limit`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bev` | `@struct_bufferevent` | Соединение с буферизованным вводом-выводом, буферами чтения и записи и обработчиками. † |
| `decr` | `ev_ssize_t` | Число байтов, вычитаемых из выбранного бюджета токенов чтения или записи. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int bufferevent_decrement_write_limit ( struct bufferevent * bev , ev_ssize_t decr )
```

**Нативный результат:** `int`.

**Форма вызова [`bufferevent_decrement_write_limit`](../net.lm2#L11873):**

```lm2
net\event\libevent\bufferevent_decrement_write_limit(input_bev input_decr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [bufferevent_ratelim.c:996](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=ru#line-996)

Источник: [bufferevent.h:974](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L974)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_eb21bc36692ce9ad"></a>
## `bufferevent_disable`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bufev` | `@struct_bufferevent` | буферное событие, которое нужно отключить |
| `event` | `short` | любая комбинация EV_READ \| EV_WRITE. |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int bufferevent_disable ( struct bufferevent * bufev , short event )
```

Отключите буферное событие.

**Результат:** 0 в случае успеха или -1 в случае ошибки.

см.: bufferevent_enable()

**Форма вызова [`bufferevent_disable`](../net.lm2#L12138):**

```lm2
net\event\libevent\bufferevent_disable(input_bufev input_event)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [bufferevent.c:573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=ru#line-573)

Источник: [bufferevent.h:465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L465) · [bufferevent.h:474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L474)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_5235980c9a2d842b"></a>
## `bufferevent_enable`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bufev` | `@struct_bufferevent` | буферное событие, которое нужно включить |
| `event` | `short` | любая комбинация EV_READ \| EV_WRITE. |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int bufferevent_enable ( struct bufferevent * bufev , short event )
```

Включите буферное событие.

**Результат:** 0 в случае успеха или -1 в случае ошибки.

см.: bufferevent_disable()

**Форма вызова [`bufferevent_enable`](../net.lm2#L12146):**

```lm2
net\event\libevent\bufferevent_enable(input_bufev input_event)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [bufferevent.c:482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=ru#line-482)

Источник: [bufferevent.h:454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L454) · [bufferevent.h:463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L463)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_9bead9ae0eb671e6"></a>
## `bufferevent_filter_new`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `underlying` | `@struct_bufferevent` | базовое буферное событие. |
| `input_filter` | `bufferevent_filter_cb` | Фильтр, применяемый к данным, которые мы читаем из базового буферного события. |
| `output_filter` | `bufferevent_filter_cb` | Фильтр, применяемый к данным, которые мы записываем в базовое буферное событие. |
| `options` | `int` | Битовое поле опций буферного события. |
| `free_context` | `bufferevent_filter_new_free_context_callback` | function, используемая для освобождения context фильтра при освобождении этого буферного события. |
| `ctx` | `@` | pointer context для передачи function фильтра. |

**Тип результата LMX:** `@struct_bufferevent`.

```c
EVENT2_EXPORT_SYMBOL struct bufferevent * bufferevent_filter_new ( struct bufferevent * underlying , bufferevent_filter_cb input_filter , bufferevent_filter_cb output_filter , int options , void ( * free_context ) ( void * ) , void * ctx )
```

Выделите новое буферное событие фильтрации поверх существующего буферного события.

**Нативный результат:** `struct bufferevent *`.

**Форма вызова [`bufferevent_filter_new`](../net.lm2#L11839):**

```lm2
net\event\libevent\bufferevent_filter_new(input_underlying input_input_filter input_output_filter input_options input_free_context input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [bufferevent_filter.c:170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_filter.c&lang=ru#line-170)

Источник: [bufferevent.h:707](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L707) · [bufferevent.h:722](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L722)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_d603913774b76fe3"></a>
## `bufferevent_flush`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bufev` | `@struct_bufferevent` | object буферного события |
| `iotype` | `short` | либо EV_READ, либо EV_WRITE, либо оба. |
| `mode` | `enum_bufferevent_flush_mode` | либо BEV_NORMAL, либо BEV_FLUSH, либо BEV_FINISHED |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int bufferevent_flush ( struct bufferevent * bufev , short iotype , enum bufferevent_flush_mode mode )
```

Запускает событие буфера для создания большего количества данных, если это возможно.

**Результат:** -1 в случае сбоя, 0, если данные не были созданы, 1, если данные были созданы

**Форма вызова [`bufferevent_flush`](../net.lm2#L12162):**

```lm2
net\event\libevent\bufferevent_flush(input_bufev input_iotype input_mode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [bufferevent.c:667](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=ru#line-667)

Источник: [bufferevent.h:609](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L609) · [bufferevent.h:618](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L618)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_c775bc31b21defff"></a>
## `bufferevent_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bufev` | `@struct_bufferevent` | structure буфера событий, которую необходимо освободить. |

```c
EVENT2_EXPORT_SYMBOL void bufferevent_free ( struct bufferevent * bufev )
```

Освободите память, связанную со structure bufferevent.

Если в буфере события есть ожидающие записи данные, они, вероятно, не будут сброшены до освобождения буферного события.

**Нативный результат:** `void`.

**Форма вызова [`bufferevent_free`](../net.lm2#L15817):**

```lm2
net\event\libevent\bufferevent_free(input_bufev)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [bufferevent.c:806](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=ru#line-806)

Источник: [bufferevent.h:296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L296) · [bufferevent.h:305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L305)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_b0b92b2fa37a2319"></a>
## `bufferevent_get_base`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bev` | `@struct_bufferevent` | Соединение с буферизованным вводом-выводом, буферами чтения и записи и обработчиками. † |

**Тип результата LMX:** `@struct_event_base`.

```c
EVENT2_EXPORT_SYMBOL struct event_base * bufferevent_get_base ( struct bufferevent * bev )
```

Вернуть event_base, используемый буферным событием.

**Нативный результат:** `struct event_base *`.

**Форма вызова [`bufferevent_get_base`](../net.lm2#L15726):**

```lm2
net\event\libevent\bufferevent_get_base(input_bev)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [bufferevent.c:436](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=ru#line-436)

Источник: [bufferevent.h:270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L270) · [bufferevent.h:274](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L274)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_09ca7f1d93ba06fa"></a>
## `bufferevent_get_enabled`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bufev` | `@struct_bufferevent` | буферное событие для проверки |

**Тип результата LMX:** `short`.

```c
EVENT2_EXPORT_SYMBOL short bufferevent_get_enabled ( struct bufferevent * bufev )
```

Возвращает события, которые включены в данном буферном событии.

**Результат:** Комбинация EV_READ | EV_WRITE

**Форма вызова [`bufferevent_get_enabled`](../net.lm2#L15808):**

```lm2
net\event\libevent\bufferevent_get_enabled(input_bufev)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [bufferevent.c:919](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=ru#line-919)

Источник: [bufferevent.h:476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L476) · [bufferevent.h:483](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L483)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_145f0c07779ef50b"></a>
## `bufferevent_get_input`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bufev` | `@struct_bufferevent` | буферное событие, из которого можно получить evbuffer |

**Тип результата LMX:** `@struct_evbuffer`.

```c
EVENT2_EXPORT_SYMBOL struct evbuffer * bufferevent_get_input ( struct bufferevent * bufev )
```

Возвращает input buffer.

Пользователь не должен устанавливать callback для этого buffer.

**Результат:** object evbuffer для input buffer

**Форма вызова [`bufferevent_get_input`](../net.lm2#L15780):**

```lm2
net\event\libevent\bufferevent_get_input(input_bufev)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [bufferevent.c:424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=ru#line-424)

Источник: [bufferevent.h:427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L427) · [bufferevent.h:437](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L437)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_9ad3412f6cb97319"></a>
## `bufferevent_get_max_single_read`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bev` | `@struct_bufferevent` | Соединение с буферизованным вводом-выводом, буферами чтения и записи и обработчиками. † |

**Тип результата LMX:** `ev_ssize_t`.

```c
EVENT2_EXPORT_SYMBOL ev_ssize_t bufferevent_get_max_single_read ( struct bufferevent * bev )
```

Получите текущий предел размера для одной операции чтения.

**Нативный результат:** `ev_ssize_t`.

**Форма вызова [`bufferevent_get_max_single_read`](../net.lm2#L15657):**

```lm2
net\event\libevent\bufferevent_get_max_single_read(input_bev)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [bufferevent_ratelim.c:883](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=ru#line-883)

Источник: [bufferevent.h:907](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L907) · [bufferevent.h:909](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L909)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_cc42169eb1ca6d58"></a>
## `bufferevent_get_max_single_write`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bev` | `@struct_bufferevent` | Соединение с буферизованным вводом-выводом, буферами чтения и записи и обработчиками. † |

**Тип результата LMX:** `ev_ssize_t`.

```c
EVENT2_EXPORT_SYMBOL ev_ssize_t bufferevent_get_max_single_write ( struct bufferevent * bev )
```

Получите текущий предел размера для одной операции записи.

**Нативный результат:** `ev_ssize_t`.

**Форма вызова [`bufferevent_get_max_single_write`](../net.lm2#L15663):**

```lm2
net\event\libevent\bufferevent_get_max_single_write(input_bev)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [bufferevent_ratelim.c:894](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=ru#line-894)

Источник: [bufferevent.h:911](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L911) · [bufferevent.h:913](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L913)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_288c3718784a0513"></a>
## `bufferevent_get_max_to_read`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bev` | `@struct_bufferevent` | Соединение с буферизованным вводом-выводом, буферами чтения и записи и обработчиками. † |

**Тип результата LMX:** `ev_ssize_t`.

```c
EVENT2_EXPORT_SYMBOL ev_ssize_t bufferevent_get_max_to_read ( struct bufferevent * bev )
```

**Нативный результат:** `ev_ssize_t`.

**Форма вызова [`bufferevent_get_max_to_read`](../net.lm2#L15668):**

```lm2
net\event\libevent\bufferevent_get_max_to_read(input_bev)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [bufferevent_ratelim.c:905](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=ru#line-905)

Источник: [bufferevent.h:933](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L933)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_2cc847475b14e168"></a>
## `bufferevent_get_max_to_write`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bev` | `@struct_bufferevent` | Соединение с буферизованным вводом-выводом, буферами чтения и записи и обработчиками. † |

**Тип результата LMX:** `ev_ssize_t`.

```c
EVENT2_EXPORT_SYMBOL ev_ssize_t bufferevent_get_max_to_write ( struct bufferevent * bev )
```

**Нативный результат:** `ev_ssize_t`.

**Форма вызова [`bufferevent_get_max_to_write`](../net.lm2#L15673):**

```lm2
net\event\libevent\bufferevent_get_max_to_write(input_bev)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [bufferevent_ratelim.c:915](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=ru#line-915)

Источник: [bufferevent.h:935](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L935)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_6e5f080e43b1b99a"></a>
## `bufferevent_get_openssl_error`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bev` | `@struct_bufferevent` | Соединение с буферизованным вводом-выводом, буферами чтения и записи и обработчиками. † |

**Тип результата LMX:** `ulong`.

```c
EVENT2_EXPORT_SYMBOL unsigned long bufferevent_get_openssl_error ( struct bufferevent * bev )
```

Возвращает самую последнюю ошибку OpenSSL, зарегистрированную в событии буфера SSL.

**Нативный результат:** `unsigned long`.

**Форма вызова [`bufferevent_get_openssl_error`](../net.lm2#L15736):**

```lm2
net\event\libevent\bufferevent_get_openssl_error(input_bev)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bufferevent_ssl.h:124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent_ssl.h#L124) · [bufferevent_ssl.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent_ssl.h#L126)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_c8f682a6417e9807"></a>
## `bufferevent_get_output`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bufev` | `@struct_bufferevent` | буферное событие, из которого можно получить evbuffer |

**Тип результата LMX:** `@struct_evbuffer`.

```c
EVENT2_EXPORT_SYMBOL struct evbuffer * bufferevent_get_output ( struct bufferevent * bufev )
```

Возвращает output buffer.

Пользователь не должен устанавливать callback для этого buffer.

При использовании фильтров их необходимо запускать вручную, если были манипуляции с output buffer.

**Результат:** object evbuffer для output buffer

**Форма вызова [`bufferevent_get_output`](../net.lm2#L15787):**

```lm2
net\event\libevent\bufferevent_get_output(input_bufev)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [bufferevent.c:430](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=ru#line-430)

Источник: [bufferevent.h:439](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L439) · [bufferevent.h:452](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L452)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_938ebc88556700c2"></a>
## `bufferevent_get_priority`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bufev` | `@const_struct_bufferevent` | Соединение с буферизованным вводом-выводом, буферами чтения и записи и обработчиками. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int bufferevent_get_priority ( const struct bufferevent * bufev )
```

Возвращает приоритет буферного события.

Поддерживается только для событий буфера socket.

**Нативный результат:** `int`.

**Форма вызова [`bufferevent_get_priority`](../net.lm2#L15378):**

```lm2
net\event\libevent\bufferevent_get_priority(input_bufev)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [bufferevent.c:442](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=ru#line-442)

Источник: [bufferevent.h:288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L288) · [bufferevent.h:294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L294)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_9dfc9d9b9482b5f5"></a>
## `bufferevent_get_read_limit`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bev` | `@struct_bufferevent` | Соединение с буферизованным вводом-выводом, буферами чтения и записи и обработчиками. † |

**Тип результата LMX:** `ev_ssize_t`.

```c
EVENT2_EXPORT_SYMBOL ev_ssize_t bufferevent_get_read_limit ( struct bufferevent * bev )
```

В большинстве случаев вы не захотите использовать эту function изнутри libevent; bufferevent_get_read_max_() скорее всего то, что вам нужно.

**Нативный результат:** `ev_ssize_t`.

**Форма вызова [`bufferevent_get_read_limit`](../net.lm2#L15680):**

```lm2
net\event\libevent\bufferevent_get_read_limit(input_bev)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [bufferevent_ratelim.c:819](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=ru#line-819)

Источник: [bufferevent_ratelim.c:816](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/bufferevent_ratelim.c#L816) · [bufferevent.h:915](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L915) · [bufferevent.h:927](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L927)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_18aef42f2e592723"></a>
## `bufferevent_get_token_bucket_cfg`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bev` | `@const_struct_bufferevent` | Соединение с буферизованным вводом-выводом, буферами чтения и записи и обработчиками. † |

**Тип результата LMX:** `@const_struct_ev_token_bucket_cfg`.

```c
EVENT2_EXPORT_SYMBOL const struct ev_token_bucket_cfg * bufferevent_get_token_bucket_cfg ( const struct bufferevent * bev )
```

**Нативный результат:** `const struct ev_token_bucket_cfg *`.

**Форма вызова [`bufferevent_get_token_bucket_cfg`](../net.lm2#L15368):**

```lm2
net\event\libevent\bufferevent_get_token_bucket_cfg(input_bev)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [bufferevent_ratelim.c:925](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=ru#line-925)

Источник: [bufferevent.h:938](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L938)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_8c88fb34c150bcf1"></a>
## `bufferevent_get_underlying`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bufev` | `@struct_bufferevent` | Соединение с буферизованным вводом-выводом, буферами чтения и записи и обработчиками. † |

**Тип результата LMX:** `@struct_bufferevent`.

```c
EVENT2_EXPORT_SYMBOL struct bufferevent * bufferevent_get_underlying ( struct bufferevent * bufev )
```

Возвращает базовое событие буфера, связанное с событием буфера (если событие буфера является оболочкой), или NULL, если базовое событие буфера отсутствует.

**Нативный результат:** `struct bufferevent *`.

**Форма вызова [`bufferevent_get_underlying`](../net.lm2#L15747):**

```lm2
net\event\libevent\bufferevent_get_underlying(input_bufev)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [bufferevent.c:929](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=ru#line-929)

Источник: [bufferevent.h:365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L365) · [bufferevent.h:370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L370)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_f8bf0b727d8709ac"></a>
## `bufferevent_get_write_limit`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bev` | `@struct_bufferevent` | Соединение с буферизованным вводом-выводом, буферами чтения и записи и обработчиками. † |

**Тип результата LMX:** `ev_ssize_t`.

```c
EVENT2_EXPORT_SYMBOL ev_ssize_t bufferevent_get_write_limit ( struct bufferevent * bev )
```

Чаще всего вы не захотите использовать эту function изнутри libevent; bufferevent_get_write_max_() скорее всего то, что вам нужно.

**Нативный результат:** `ev_ssize_t`.

**Форма вызова [`bufferevent_get_write_limit`](../net.lm2#L15687):**

```lm2
net\event\libevent\bufferevent_get_write_limit(input_bev)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [bufferevent_ratelim.c:838](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=ru#line-838)

Источник: [bufferevent_ratelim.c:835](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/bufferevent_ratelim.c#L835) · [bufferevent.h:929](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L929)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_ffccff559e52d5d3"></a>
## `bufferevent_getcb`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bufev` | `@struct_bufferevent` | буферное событие для проверки. |
| `readcb_ptr` | `@bufferevent_data_cb` | если readcb_ptr не имеет значения NULL, *readcb_ptr устанавливается в текущий callback чтения для события буфера. |
| `writecb_ptr` | `@bufferevent_data_cb` | если writecb_ptr не имеет значения NULL, *writecb_ptr устанавливается в текущий callback записи для события буфера. |
| `eventcb_ptr` | `@bufferevent_event_cb` | если eventcb_ptr не имеет значения NULL, *eventcb_ptr устанавливается на callback текущего события для буферного события. |
| `cbarg_ptr` | `@@` | если cbarg_ptr не имеет значения NULL, *cbarg_ptr устанавливается в текущий argument callback для буферного события. |

```c
EVENT2_EXPORT_SYMBOL void bufferevent_getcb ( struct bufferevent * bufev , bufferevent_data_cb * readcb_ptr , bufferevent_data_cb * writecb_ptr , bufferevent_event_cb * eventcb_ptr , void * * cbarg_ptr )
```

Получает callback для буферного события.

**Нативный результат:** `void`.

см.: buffervent_setcb()

**Форма вызова [`bufferevent_getcb`](../net.lm2#L12021):**

```lm2
net\event\libevent\bufferevent_getcb(input_bufev input_readcb_ptr input_writecb_ptr input_eventcb_ptr input_cbarg_ptr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [bufferevent.c:404](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=ru#line-404)

Источник: [bufferevent.h:327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L327) · [bufferevent.h:342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L342)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_3f7450a88cd6114f"></a>
## `bufferevent_getfd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bufev` | `@struct_bufferevent` | Соединение с буферизованным вводом-выводом, буферами чтения и записи и обработчиками. † |

**Тип результата LMX:** `evutil_socket_t`.

```c
EVENT2_EXPORT_SYMBOL evutil_socket_t bufferevent_getfd ( struct bufferevent * bufev )
```

Возвращает file descriptor, связанный с событием буфера, или -1, если с событием буфера не связан ни один file descriptor.

**Нативный результат:** `evutil_socket_t`.

**Форма вызова [`bufferevent_getfd`](../net.lm2#L15758):**

```lm2
net\event\libevent\bufferevent_getfd(input_bufev)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [bufferevent.c:880](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=ru#line-880)

Источник: [bufferevent.h:358](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L358) · [bufferevent.h:363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L363)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_abf062d82d39df6d"></a>
## `bufferevent_getwatermark`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bufev` | `@struct_bufferevent` | буферное событие, которое нужно проверить |
| `events` | `short` | EV_READ или EV_WRITE |
| `lowmark` | `@size_t` | получает нижний водяной знак, если не NULL |
| `highmark` | `@size_t` | получает верхний водяной знак, если не NULL |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int bufferevent_getwatermark ( struct bufferevent * bufev , short events , size_t * lowmark , size_t * highmark )
```

Извлекает водяные знаки для событий чтения или записи. Возвращает ненулевое значение, если события содержат не только EV_READ или EV_WRITE. Возвращает ноль, если события равны EV_READ или EV_WRITE.

**Нативный результат:** `int`.

**Форма вызова [`bufferevent_getwatermark`](../net.lm2#L12207):**

```lm2
net\event\libevent\bufferevent_getwatermark(input_bufev input_events input_lowmark input_highmark)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [bufferevent.c:641](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=ru#line-641)

Источник: [bufferevent.h:540](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L540) · [bufferevent.h:551](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L551)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_c0ec99ec19cb6454"></a>
## `bufferevent_incref`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bufev` | `@struct_bufferevent` | буферное событие для увеличения счетчика ссылок |

```c
EVENT2_EXPORT_SYMBOL void bufferevent_incref ( struct bufferevent * bufev )
```

Открытый интерфейс для ручного увеличения reference count буферного события. Это полезно в ситуациях, когда пользователь может ссылаться на буферное событие где-то еще (неизвестно libevent).

**Нативный результат:** `void`.

**Форма вызова [`bufferevent_incref`](../net.lm2#L15824):**

```lm2
net\event\libevent\bufferevent_incref(input_bufev)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [bufferevent.c:815](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=ru#line-815)

Источник: [bufferevent.h:569](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L569) · [bufferevent.h:578](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L578)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_f2aca39eb986df91"></a>
## `bufferevent_lock`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bufev` | `@struct_bufferevent` | Соединение с буферизованным вводом-выводом, буферами чтения и записи и обработчиками. † |

```c
EVENT2_EXPORT_SYMBOL void bufferevent_lock ( struct bufferevent * bufev )
```

Получите lock буферного события. Не имеет никакого эффекта, если lock не была включена с помощью BEV_OPT_THREADSAFE.

Только для использования пользовательскими программами; внутри мы должны вызывать либо bufferevent_incref_and_lock_(), либо BEV_LOCK.

**Нативный результат:** `void`.

**Форма вызова [`bufferevent_lock`](../net.lm2#L15830):**

```lm2
net\event\libevent\bufferevent_lock(input_bufev)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [bufferevent.c:1027](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=ru#line-1027)

Источник: [bufferevent.c:1024](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/bufferevent.c#L1024) · [bufferevent.h:554](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L554) · [bufferevent.h:559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L559)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_b5c49ff44eb2cf5e"></a>
## `bufferevent_new`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fd` | `evutil_socket_t` | file descriptor, из которого считываются и записываются данные. Этот file descriptor не может быть каналом (2). |
| `readcb` | `evbuffercb` | callback для вызова, когда есть данные для чтения, или NULL, если callback не требуется |
| `writecb` | `evbuffercb` | callback для вызова, когда file descriptor готов к записи, или NULL, если callback не требуется |
| `errorcb` | `everrorcb` | callback для вызова при возникновении ошибки в file descriptor |
| `cbarg` | `@` | argument, который будет передан каждому из callback (readcb, writecb и errorcb) |

**Тип результата LMX:** `@struct_bufferevent`.

```c
EVENT2_EXPORT_SYMBOL struct bufferevent * bufferevent_new ( evutil_socket_t fd , evbuffercb readcb , evbuffercb writecb , everrorcb errorcb , void * cbarg )
```

Создайте новое буферное событие для fd.

Эта function устарела.  Вместо этого используйте bufferevent_socket_new и bufferevent_set_callbacks.

Libevent предоставляет абстракцию поверх обычных callback событий.
Эта абстракция называется буферизованным событием.  Буферизованное событие предоставляет входные и output buffer, которые автоматически заполняются и опустошаются.  Пользователь буферизованного события больше не имеет дело непосредственно с вводом-выводом, а вместо этого читает входные данные и записывает в output buffer.

После инициализации structure bufferevent можно повторно использовать с помощью bufferevent_enable() и bufferevent_disable().

Если чтение включено, событие bufferevent попытается прочитать file descriptor и вызвать callback чтения.  callback записи выполняется всякий раз, когда output buffer опустошается ниже нижней границы записи, которая по умолчанию равна 0.

Если используются несколько баз, перед первым включением события buffer необходимо вызвать bufferevent_base_set().

**Результат:** pointer на вновь выделенную структуру bufferevent или NULL, если произошла ошибка

устарела: эта function устарела, поскольку она использует текущую базу событий и поэтому может быть подвержена ошибкам в многопоточных программах.
Вместо этого используйте bufferevent_socket_new().

см.: bufferevent_base_set(), bufferevent_free()

**Форма вызова [`bufferevent_new`](../net.lm2#L11425):**

```lm2
net\event\libevent\bufferevent_new(input_fd input_readcb input_writecb input_errorcb input_cbarg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [bufferevent_sock.c:559](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_sock.c&lang=ru#line-559)

Источник: [bufferevent_compat.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent_compat.h#L36) · [bufferevent_compat.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent_compat.h#L78)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_b4b139712bbbdbb8"></a>
## `bufferevent_openssl_filter_new`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `base` | `@struct_event_base` | event_base для использования для обнаружения чтения и записи.  Оно также должно быть основой для базового буферного события. |
| `underlying` | `@struct_bufferevent` | Розетка для этого SSL |
| `ssl` | `@struct_ssl_st` | object SSL* из openssl. |
| `state` | `enum_bufferevent_ssl_state` | Текущее состояние соединения SSL |
| `options` | `int` | Один или несколько bufferevent_options |

**Тип результата LMX:** `@struct_bufferevent`.

```c
EVENT2_EXPORT_SYMBOL struct bufferevent * bufferevent_openssl_filter_new ( struct event_base * base , struct bufferevent * underlying , struct ssl_st * ssl , enum bufferevent_ssl_state state , int options )
```

Создайте новое буферное событие SSL для отправки его данных через другое буферное событие.

**Результат:** Новое событие буфера в случае успеха или NULL в случае неудачи.

**Форма вызова [`bufferevent_openssl_filter_new`](../net.lm2#L13835):**

```lm2
net\event\libevent\bufferevent_openssl_filter_new(input_base input_underlying input_ssl input_state input_options)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bufferevent_ssl.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent_ssl.h#L56) · [bufferevent_ssl.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent_ssl.h#L69)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_39a3f257e34dbd57"></a>
## `bufferevent_openssl_get_allow_dirty_shutdown`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bev` | `@struct_bufferevent` | Соединение с буферизованным вводом-выводом, буферами чтения и записи и обработчиками. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int bufferevent_openssl_get_allow_dirty_shutdown ( struct bufferevent * bev )
```

Контролируйте, как сообщать о некорректных отключениях SSL.

Если партнер (или сеть, или злоумышленник) закрывает соединение TCP до закрытия канала SSL, а протокол SSL >= v3, это означает отключение "dirty".  Если allow_dirty_shutdown — 0 (по умолчанию), это отображается как BEV_EVENT_ERROR.

Если вместо allow_dirty_shutdown=1, a о грязном отключении сообщается как BEV_EVENT_EOF.

(Обратите внимание, что если протокол < SSLv3, вы всегда получите BEV_EVENT_EOF, поскольку SSL 2  и более ранние версии не могут распознать безопасный
соединение близко от грязного.  Это одна из причин (среди многих) не использовать SSL 2.).

**Нативный результат:** `int`.

**Форма вызова [`bufferevent_openssl_get_allow_dirty_shutdown`](../net.lm2#L15697):**

```lm2
net\event\libevent\bufferevent_openssl_get_allow_dirty_shutdown(input_bev)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bufferevent_ssl.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent_ssl.h#L93) · [bufferevent_ssl.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent_ssl.h#L110)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_cb8dd7f1d0e8c25e"></a>
## `bufferevent_openssl_get_ssl`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bufev` | `@struct_bufferevent` | Соединение с буферизованным вводом-выводом, буферами чтения и записи и обработчиками. † |

**Тип результата LMX:** `@struct_ssl_st`.

```c
EVENT2_EXPORT_SYMBOL struct ssl_st * bufferevent_openssl_get_ssl ( struct bufferevent * bufev )
```

Верните базовый object openssl SSL * для события буфера SSL.

**Нативный результат:** `struct ssl_st *`.

**Форма вызова [`bufferevent_openssl_get_ssl`](../net.lm2#L15797):**

```lm2
net\event\libevent\bufferevent_openssl_get_ssl(input_bufev)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bufferevent_ssl.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent_ssl.h#L115) · [bufferevent_ssl.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent_ssl.h#L118)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_706283a598bf318c"></a>
## `bufferevent_openssl_set_allow_dirty_shutdown`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bev` | `@struct_bufferevent` | Соединение с буферизованным вводом-выводом, буферами чтения и записи и обработчиками. † |
| `allow_dirty_shutdown` | `int` | Признак трактовки закрытия TLS без close-notify как обычного завершения. † |

```c
EVENT2_EXPORT_SYMBOL void bufferevent_openssl_set_allow_dirty_shutdown ( struct bufferevent * bev , int allow_dirty_shutdown )
```

**Нативный результат:** `void`.

**Форма вызова [`bufferevent_openssl_set_allow_dirty_shutdown`](../net.lm2#L11897):**

```lm2
net\event\libevent\bufferevent_openssl_set_allow_dirty_shutdown(input_bev input_allow_dirty_shutdown)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bufferevent_ssl.h:112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent_ssl.h#L112)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_f7092a1ab731d29a"></a>
## `bufferevent_openssl_socket_new`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `base` | `@struct_event_base` | event_base для использования для обнаружения чтения и записи. |
| `fd` | `evutil_socket_t` | Розетка для этого SSL |
| `ssl` | `@struct_ssl_st` | object SSL* из openssl. |
| `state` | `enum_bufferevent_ssl_state` | Текущее состояние соединения SSL |
| `options` | `int` | Один или несколько bufferevent_options |

**Тип результата LMX:** `@struct_bufferevent`.

```c
EVENT2_EXPORT_SYMBOL struct bufferevent * bufferevent_openssl_socket_new ( struct event_base * base , evutil_socket_t fd , struct ssl_st * ssl , enum bufferevent_ssl_state state , int options )
```

Создайте новое событие буфера SSL для отправки его данных через SSL * в socket.

**Результат:** Новое буферное событие в случае успеха или NULL в случае неудачи.

**Форма вызова [`bufferevent_openssl_socket_new`](../net.lm2#L13625):**

```lm2
net\event\libevent\bufferevent_openssl_socket_new(input_base input_fd input_ssl input_state input_options)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bufferevent_ssl.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent_ssl.h#L75) · [bufferevent_ssl.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent_ssl.h#L87)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_6736d7c14271b3c2"></a>
## `bufferevent_pair_get_partner`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bev` | `@struct_bufferevent` | Соединение с буферизованным вводом-выводом, буферами чтения и записи и обработчиками. † |

**Тип результата LMX:** `@struct_bufferevent`.

```c
EVENT2_EXPORT_SYMBOL struct bufferevent * bufferevent_pair_get_partner ( struct bufferevent * bev )
```

Учитывая одно буферное событие, возвращенное bufferevent_pair_new(), возвращает другое, если оно все еще существует. В противном случае возвращается NULL.

**Нативный результат:** `struct bufferevent *`.

**Форма вызова [`bufferevent_pair_get_partner`](../net.lm2#L15647):**

```lm2
net\event\libevent\bufferevent_pair_get_partner(input_bev)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [bufferevent_pair.c:340](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_pair.c&lang=ru#line-340)

Источник: [bufferevent.h:744](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L744) · [bufferevent.h:749](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L749)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_d20dd404394b1e79"></a>
## `bufferevent_pair_new`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `base` | `@struct_event_base` | База событий для связи с парой сокетов. |
| `options` | `int` | Набор опций для этого буферного события |
| `pair` | `struct_bufferevent_ptr_array_2` | pointer на array, в котором будут храниться два новых object bufferevent. |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int bufferevent_pair_new ( struct event_base * base , int options , struct bufferevent * pair [ 2 ] )
```

Выделите пару связанных буферных событий. События буфера ведут себя так же, как два instance bufferevent_sock, подключенные к противоположным концам пары сокетов(), за исключением того, что внутренняя пара сокетов не выделяется.

**Результат:** 0 в случае успеха, -1 в случае неудачи.

**Форма вызова [`bufferevent_pair_new`](../net.lm2#L13744):**

```lm2
net\event\libevent\bufferevent_pair_new(input_base input_options input_pair)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [bufferevent_pair.c:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_pair.c&lang=ru#line-115)

Источник: [bufferevent.h:730](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L730) · [bufferevent.h:741](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L741)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_eeec07cfb0a8e9e3"></a>
## `bufferevent_priority_set`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bufev` | `@struct_bufferevent` | структура буфера событий |
| `pri` | `int` | приоритет, который будет присвоен |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int bufferevent_priority_set ( struct bufferevent * bufev , int pri )
```

Назначьте приоритет буферному событию.

Поддерживается только для событий буфера socket.

XXXX Должны ли это поддерживать события, не относящиеся к socket буфера?

**Результат:** 0 в случае успеха или -1 в случае ошибки.

**Форма вызова [`bufferevent_priority_set`](../net.lm2#L11910):**

```lm2
net\event\libevent\bufferevent_priority_set(input_bufev input_pri)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [bufferevent_sock.c:654](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_sock.c&lang=ru#line-654)

Источник: [bufferevent_sock.c:652](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/bufferevent_sock.c#L652) · [bufferevent.h:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L276) · [bufferevent.h:286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L286)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_ba3dba401b5d422a"></a>
## `bufferevent_rate_limit_group_decrement_read`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@struct_bufferevent_rate_limit_group` | Общая группа пропускной способности с бюджетами токенов чтения и записи и суммарными счётчиками буферизованных соединений. † |
| `arg2` | `ev_ssize_t` | Число байтов, вычитаемых из выбранного бюджета токенов чтения или записи. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int bufferevent_rate_limit_group_decrement_read ( struct bufferevent_rate_limit_group * , ev_ssize_t )
```

**Нативный результат:** `int`.

**Форма вызова [`bufferevent_rate_limit_group_decrement_read`](../net.lm2#L11936):**

```lm2
net\event\libevent\bufferevent_rate_limit_group_decrement_read(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [bufferevent_ratelim.c:1025](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=ru#line-1025)

Источник: [bufferevent.h:977](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L977) · [bufferevent.h:991](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L991) · [bufferevent_ratelim.c:1025](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/bufferevent_ratelim.c#L1025)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_9855b531485b6d51"></a>
## `bufferevent_rate_limit_group_decrement_write`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@struct_bufferevent_rate_limit_group` | Общая группа пропускной способности с бюджетами токенов чтения и записи и суммарными счётчиками буферизованных соединений. † |
| `arg2` | `ev_ssize_t` | Число байтов, вычитаемых из выбранного бюджета токенов чтения или записи. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int bufferevent_rate_limit_group_decrement_write ( struct bufferevent_rate_limit_group * , ev_ssize_t )
```

**Нативный результат:** `int`.

**Форма вызова [`bufferevent_rate_limit_group_decrement_write`](../net.lm2#L11942):**

```lm2
net\event\libevent\bufferevent_rate_limit_group_decrement_write(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [bufferevent_ratelim.c:1045](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=ru#line-1045)

Источник: [bufferevent.h:994](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L994) · [bufferevent_ratelim.c:1045](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/bufferevent_ratelim.c#L1045)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_d2ba573208e512e2"></a>
## `bufferevent_rate_limit_group_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@struct_bufferevent_rate_limit_group` | Общая группа пропускной способности с бюджетами токенов чтения и записи и суммарными счётчиками буферизованных соединений. † |

```c
EVENT2_EXPORT_SYMBOL void bufferevent_rate_limit_group_free ( struct bufferevent_rate_limit_group * )
```

Освободите группу, ограничивающую скорость. При вызове этой function в группе не должно быть участников.

**Нативный результат:** `void`.

**Форма вызова [`bufferevent_rate_limit_group_free`](../net.lm2#L15864):**

```lm2
net\event\libevent\bufferevent_rate_limit_group_free(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [bufferevent_ratelim.c:724](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=ru#line-724)

Источник: [bufferevent.h:862](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L862) · [bufferevent.h:867](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L867) · [bufferevent_ratelim.c:724](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/bufferevent_ratelim.c#L724)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_2988151a202248ce"></a>
## `bufferevent_rate_limit_group_get_read_limit`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@struct_bufferevent_rate_limit_group` | Общая группа пропускной способности с бюджетами токенов чтения и записи и суммарными счётчиками буферизованных соединений. † |

**Тип результата LMX:** `ev_ssize_t`.

```c
EVENT2_EXPORT_SYMBOL ev_ssize_t bufferevent_rate_limit_group_get_read_limit ( struct bufferevent_rate_limit_group * )
```

В большинстве случаев вы не захотите использовать эту function изнутри libevent; bufferevent_get_read_max_() скорее всего то, что вам нужно.

**Нативный результат:** `ev_ssize_t`.

**Форма вызова [`bufferevent_rate_limit_group_get_read_limit`](../net.lm2#L15848):**

```lm2
net\event\libevent\bufferevent_rate_limit_group_get_read_limit(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [bufferevent_ratelim.c:945](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=ru#line-945)

Источник: [bufferevent_ratelim.c:942](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/bufferevent_ratelim.c#L942) · [bufferevent.h:940](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L940) · [bufferevent.h:950](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L950) · [bufferevent_ratelim.c:945](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/bufferevent_ratelim.c#L945)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_2d1d8f3645de34db"></a>
## `bufferevent_rate_limit_group_get_totals`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `grp` | `@struct_bufferevent_rate_limit_group` | Общая группа пропускной способности с бюджетами токенов чтения и записи и суммарными счётчиками буферизованных соединений. † |
| `total_read_out` | `@ev_uint64_t` | Принимает суммарное число байтов, прочитанных группой ограничения скорости. † |
| `total_written_out` | `@ev_uint64_t` | Принимает суммарное число байтов, записанных группой ограничения скорости. † |

```c
EVENT2_EXPORT_SYMBOL void bufferevent_rate_limit_group_get_totals ( struct bufferevent_rate_limit_group * grp , ev_uint64_t * total_read_out , ev_uint64_t * total_written_out )
```

Проверьте общее количество byte, прочитанных/записанных в группе.

Установите для переменной, на которую указывает total_read_out, общее количество byte, когда-либо прочитанных в grp, а для переменной, на которую указывает total_written_out, — общее количество byte, когда-либо записанных в grp.

**Нативный результат:** `void`.

**Форма вызова [`bufferevent_rate_limit_group_get_totals`](../net.lm2#L11969):**

```lm2
net\event\libevent\bufferevent_rate_limit_group_get_totals(input_grp input_total_read_out input_total_written_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [bufferevent_ratelim.c:1065](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=ru#line-1065)

Источник: [bufferevent.h:999](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L999) · [bufferevent.h:1006](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L1006)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_98dcb7b8fada4f17"></a>
## `bufferevent_rate_limit_group_get_write_limit`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@struct_bufferevent_rate_limit_group` | Общая группа пропускной способности с бюджетами токенов чтения и записи и суммарными счётчиками буферизованных соединений. † |

**Тип результата LMX:** `ev_ssize_t`.

```c
EVENT2_EXPORT_SYMBOL ev_ssize_t bufferevent_rate_limit_group_get_write_limit ( struct bufferevent_rate_limit_group * )
```

Чаще всего вы не захотите использовать эту function изнутри libevent; bufferevent_get_write_max_() — это, скорее всего, то, что вам нужно.

**Нативный результат:** `ev_ssize_t`.

**Форма вызова [`bufferevent_rate_limit_group_get_write_limit`](../net.lm2#L15855):**

```lm2
net\event\libevent\bufferevent_rate_limit_group_get_write_limit(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [bufferevent_ratelim.c:958](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=ru#line-958)

Источник: [bufferevent_ratelim.c:955](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/bufferevent_ratelim.c#L955) · [bufferevent.h:953](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L953) · [bufferevent_ratelim.c:958](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/bufferevent_ratelim.c#L958)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_9b173be54831dae7"></a>
## `bufferevent_rate_limit_group_new`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `base` | `@struct_event_base` | event_base для запуска всех необходимых timeout для группы. Обратите внимание, что все буферные события в группе не обязательно должны использовать этот event_base. |
| `cfg` | `@const_struct_ev_token_bucket_cfg` | Ограничение скорости для этой группы.  Обратите внимание, что все ограничения скорости в настоящее время являются максимально возможными: будущие версии Libevent могут реализовать их более жестко.  Также обратите внимание, что только некоторые type буферных событий в настоящее время поддерживают ограничение скорости. Это: буферные события на основе socket (обычные и на основе IOCP) и буферные события на основе SSL. |

**Тип результата LMX:** `@struct_bufferevent_rate_limit_group`.

```c
EVENT2_EXPORT_SYMBOL struct bufferevent_rate_limit_group * bufferevent_rate_limit_group_new ( struct event_base * base , const struct ev_token_bucket_cfg * cfg )
```

Создайте новую группу ограничения скорости для буферных событий. Группа ограничения скорости ограничивает максимальное количество отправленных и полученных byte в целом всеми ее буферными событиями.

**Нативный результат:** `struct bufferevent_rate_limit_group *`.

**Форма вызова [`bufferevent_rate_limit_group_new`](../net.lm2#L13774):**

```lm2
net\event\libevent\bufferevent_rate_limit_group_new(input_base input_cfg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [bufferevent_ratelim.c:638](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=ru#line-638)

Источник: [bufferevent.h:811](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L811) · [bufferevent.h:829](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L829)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_9a7bf1a6e7778e83"></a>
## `bufferevent_rate_limit_group_reset_totals`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `grp` | `@struct_bufferevent_rate_limit_group` | Общая группа пропускной способности с бюджетами токенов чтения и записи и суммарными счётчиками буферизованных соединений. † |

```c
EVENT2_EXPORT_SYMBOL void bufferevent_rate_limit_group_reset_totals ( struct bufferevent_rate_limit_group * grp )
```

Сброс общего количества прочитанных/записанных byte в группе.

Сбросьте количество byte, прочитанных или записанных в grp, как указано в bufferevent_rate_limit_group_reset_totals().

**Нативный результат:** `void`.

**Форма вызова [`bufferevent_rate_limit_group_reset_totals`](../net.lm2#L15873):**

```lm2
net\event\libevent\bufferevent_rate_limit_group_reset_totals(input_grp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [bufferevent_ratelim.c:1076](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=ru#line-1076)

Источник: [bufferevent.h:1010](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L1010) · [bufferevent.h:1017](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L1017)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_410138064b821df8"></a>
## `bufferevent_rate_limit_group_set_cfg`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@struct_bufferevent_rate_limit_group` | Общая группа пропускной способности с бюджетами токенов чтения и записи и суммарными счётчиками буферизованных соединений. † |
| `arg2` | `@const_struct_ev_token_bucket_cfg` | Настройки token bucket со скоростями чтения и записи, пределами всплесков и интервалом пополнения. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int bufferevent_rate_limit_group_set_cfg ( struct bufferevent_rate_limit_group * , const struct ev_token_bucket_cfg * )
```

Измените настройки ограничения скорости для данной группы ограничения скорости.

Возвращает 0 в случае успеха и -1 в случае неудачи.

**Нативный результат:** `int`.

**Форма вызова [`bufferevent_rate_limit_group_set_cfg`](../net.lm2#L11955):**

```lm2
net\event\libevent\bufferevent_rate_limit_group_set_cfg(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [bufferevent_ratelim.c:672](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=ru#line-672)

Источник: [bufferevent.h:832](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L832) · [bufferevent.h:838](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L838) · [bufferevent_ratelim.c:672](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/bufferevent_ratelim.c#L672)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_9ac10ff53b989e93"></a>
## `bufferevent_rate_limit_group_set_min_share`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@struct_bufferevent_rate_limit_group` | Общая группа пропускной способности с бюджетами токенов чтения и записи и суммарными счётчиками буферизованных соединений. † |
| `arg2` | `size_t` | Минимальная доля пропускной способности на соединение в группе ограничения, в байтах. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int bufferevent_rate_limit_group_set_min_share ( struct bufferevent_rate_limit_group * , size_t )
```

Измените наименьший такт, который мы готовы выделить любому отдельному буферному событию в группе для одновременного чтения или записи.

Обоснование заключается в том, что из-за накладных расходов протокола TCP/IP  и поведения ядра, если группа ограничения скорости настолько ограничена в пропускной способности, что вы готовы отправлять только 1 byte за такт на каждое буферное событие, вы можете вместо этого захотеть группировать операции чтения и записи, чтобы вы отправляли N byte на 1/N буферных событий (выбранных случайно) каждый такт, поэтому вы по-прежнему отправляете в среднем byte 1 за такт на одно буферное событие, но вы не отправляете так много крошечных packet.

Минимальная доля по умолчанию в настоящее время составляет 64 byte.

Возвращает 0 в случае успеха, -1 в случае неудачи.

**Нативный результат:** `int`.

**Форма вызова [`bufferevent_rate_limit_group_set_min_share`](../net.lm2#L11983):**

```lm2
net\event\libevent\bufferevent_rate_limit_group_set_min_share(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [bufferevent_ratelim.c:703](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=ru#line-703)

Источник: [bufferevent.h:842](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L842) · [bufferevent.h:859](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L859) · [bufferevent_ratelim.c:703](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/bufferevent_ratelim.c#L703)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_32316a48b363b8eb"></a>
## `bufferevent_read`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bufev` | `@struct_bufferevent` | буферное событие, из которого нужно прочитать |
| `data` | `@` | pointer на buffer, в котором будут храниться данные |
| `size` | `size_t` | размер buffer данных, в byte |

**Тип результата LMX:** `size_t`.

```c
EVENT2_EXPORT_SYMBOL size_t bufferevent_read ( struct bufferevent * bufev , void * data , size_t size )
```

Чтение данных из buffer buffer событий.

function bufferevent_read() используется для чтения данных из input buffer.

**Результат:** объем прочитанных данных в byte.

**Форма вызова [`bufferevent_read`](../net.lm2#L11999):**

```lm2
net\event\libevent\bufferevent_read(input_bufev input_data input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [bufferevent.c:470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=ru#line-470)

Источник: [bufferevent.h:403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L403) · [bufferevent.h:414](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L414)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_5065598a6f4c2f37"></a>
## `bufferevent_read_buffer`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bufev` | `@struct_bufferevent` | буферное событие, из которого нужно прочитать |
| `buf` | `@struct_evbuffer` | evbuffer, в который нужно добавить данные |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int bufferevent_read_buffer ( struct bufferevent * bufev , struct evbuffer * buf )
```

Считайте данные из buffer bufferevent в evbuffer. Это позволяет избежать копирования memory.

**Результат:** 0 в случае успеха или -1 в случае возникновения ошибки.

**Форма вызова [`bufferevent_read_buffer`](../net.lm2#L12094):**

```lm2
net\event\libevent\bufferevent_read_buffer(input_bufev input_buf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [bufferevent.c:476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=ru#line-476)

Источник: [bufferevent.h:416](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L416) · [bufferevent.h:425](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L425)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_6b6df8553b0a1abe"></a>
## `bufferevent_remove_from_rate_limit_group`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bev` | `@struct_bufferevent` | Соединение с буферизованным вводом-выводом, буферами чтения и записи и обработчиками. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int bufferevent_remove_from_rate_limit_group ( struct bufferevent * bev )
```

Удалите 'bev' из текущей группы ограничения скорости (если таковая имеется).

**Нативный результат:** `int`.

**Форма вызова [`bufferevent_remove_from_rate_limit_group`](../net.lm2#L15703):**

```lm2
net\event\libevent\bufferevent_remove_from_rate_limit_group(input_bev)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [bufferevent_ratelim.c:781](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=ru#line-781)

Источник: [bufferevent.h:883](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L883) · [bufferevent.h:885](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L885)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_52506e8a1ad8b7a1"></a>
## `bufferevent_set_max_single_read`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bev` | `@struct_bufferevent` | Соединение с буферизованным вводом-выводом, буферами чтения и записи и обработчиками. † |
| `size` | `size_t` | Максимальное число байтов одной базовой операции чтения или записи. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int bufferevent_set_max_single_read ( struct bufferevent * bev , size_t size )
```

Установите ограничение размера для одной операции чтения.

Установите значение 0 для разумного значения по умолчанию.

Возвращайте 0 в случае успеха и -1 в случае неудачи.

**Нативный результат:** `int`.

**Форма вызова [`bufferevent_set_max_single_read`](../net.lm2#L12236):**

```lm2
net\event\libevent\bufferevent_set_max_single_read(input_bev input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [bufferevent_ratelim.c:855](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=ru#line-855)

Источник: [bufferevent.h:887](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L887) · [bufferevent.h:895](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L895)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_30e01e461c606b03"></a>
## `bufferevent_set_max_single_write`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bev` | `@struct_bufferevent` | Соединение с буферизованным вводом-выводом, буферами чтения и записи и обработчиками. † |
| `size` | `size_t` | Максимальное число байтов одной базовой операции чтения или записи. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int bufferevent_set_max_single_write ( struct bufferevent * bev , size_t size )
```

Установите ограничение размера для одной операции записи.

Установите значение 0 для разумного значения по умолчанию.

Возвращайте 0 в случае успеха и -1 в случае неудачи.

**Нативный результат:** `int`.

**Форма вызова [`bufferevent_set_max_single_write`](../net.lm2#L12243):**

```lm2
net\event\libevent\bufferevent_set_max_single_write(input_bev input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [bufferevent_ratelim.c:869](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=ru#line-869)

Источник: [bufferevent.h:897](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L897) · [bufferevent.h:905](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L905)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_4cf86460fae63aa9"></a>
## `bufferevent_set_rate_limit`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bev` | `@struct_bufferevent` | Соединение с буферизованным вводом-выводом, буферами чтения и записи и обработчиками. † |
| `cfg` | `@struct_ev_token_bucket_cfg` | Настройки token bucket со скоростями чтения и записи, пределами всплесков и интервалом пополнения. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int bufferevent_set_rate_limit ( struct bufferevent * bev , struct ev_token_bucket_cfg * cfg )
```

Установите ограничение скорости для события буфера 'bev' на значение, указанное в 'cfg'. Если 'cfg' равен NULL, отключите любое ограничение скорости событий для каждого буфера на 'bev'.

Обратите внимание, что только некоторые type буферных событий в настоящее время поддерживают ограничение скорости.
Это: буферные события на основе socket (обычные и на основе IOCP) и буферные события на основе SSL.

Возвращает 0 в случае успеха и -1 в случае неудачи.

**Нативный результат:** `int`.

**Форма вызова [`bufferevent_set_rate_limit`](../net.lm2#L12080):**

```lm2
net\event\libevent\bufferevent_set_rate_limit(input_bev input_cfg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [bufferevent_ratelim.c:560](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=ru#line-560)

Источник: [bufferevent.h:796](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L796) · [bufferevent.h:808](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L808)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_d86936f97c63cd68"></a>
## `bufferevent_set_timeouts`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bufev` | `@struct_bufferevent` | буферное событие, которое нужно изменить |
| `timeout_read` | `@const_struct_timeval` | timeout чтения или NULL |
| `timeout_write` | `@const_struct_timeval` | timeout записи или NULL |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int bufferevent_set_timeouts ( struct bufferevent * bufev , const struct timeval * timeout_read , const struct timeval * timeout_write )
```

Установите timeout чтения и записи для буферного события.

timeout буферного события сработает в первый раз, когда пройдет указанное количество времени с момента успешной операции чтения или записи, во время которой буферное событие пыталось выполнить чтение или запись.

(Другими словами, если чтение или запись отключены или если операция чтения или записи буферного события была приостановлена из-за отсутствия данных для записи, недостаточной пропускной способности и т. д., timeout не активен. timeout становится активным только тогда, когда мы действительно хотим читать или писать.)

Вызов bufferevent_enable или установка timeout для буферного события, timeout которого уже ожидает, сбрасывает его timeout.

По истечении timeout соответствующая операция (EV_READ или EV_WRITE) становится неактивной до тех пор, пока вы не включите ее снова.  callback события буферного события вызывается с помощью BEV_EVENT_TIMEOUT|BEV_EVENT_READING  или BEV_EVENT_TIMEOUT|BEV_EVENT_WRITING..

**Нативный результат:** `int`.

**Форма вызова [`bufferevent_set_timeouts`](../net.lm2#L12052):**

```lm2
net\event\libevent\bufferevent_set_timeouts(input_bufev input_timeout_read input_timeout_write)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [bufferevent.c:506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=ru#line-506)

Источник: [bufferevent.h:485](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L485) · [bufferevent.h:512](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L512)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_e2ca9b661a28719e"></a>
## `bufferevent_setcb`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bufev` | `@struct_bufferevent` | object bufferevent, для которого можно изменить callback |
| `readcb` | `bufferevent_data_cb` | callback для вызова, когда есть данные для чтения, или NULL, если callback не требуется |
| `writecb` | `bufferevent_data_cb` | callback для вызова, когда file descriptor готов к записи, или NULL, если callback не требуется |
| `eventcb` | `bufferevent_event_cb` | callback для вызова при возникновении события в file descriptor |
| `cbarg` | `@` | argument, который будет передан каждому из callback (readcb, writecb и errorcb) |

```c
EVENT2_EXPORT_SYMBOL void bufferevent_setcb ( struct bufferevent * bufev , bufferevent_data_cb readcb , bufferevent_data_cb writecb , bufferevent_event_cb eventcb , void * cbarg )
```

Изменяет callback для буферного события.

**Нативный результат:** `void`.

см.: bufferevent_new()

**Форма вызова [`bufferevent_setcb`](../net.lm2#L11817):**

```lm2
net\event\libevent\bufferevent_setcb(input_bufev input_readcb input_writecb input_eventcb input_cbarg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [bufferevent.c:389](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=ru#line-389)

Источник: [bufferevent.h:308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L308) · [bufferevent.h:323](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L323)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_5075b5a423cec1ec"></a>
## `bufferevent_setfd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bufev` | `@struct_bufferevent` | object bufferevent, для которого нужно изменить file descriptor |
| `fd` | `evutil_socket_t` | file descriptor, с которым нужно работать |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int bufferevent_setfd ( struct bufferevent * bufev , evutil_socket_t fd )
```

Изменяет file descriptor, с которым работает буферное событие. Не поддерживается для всех type буферных событий.

**Нативный результат:** `int`.

**Форма вызова [`bufferevent_setfd`](../net.lm2#L11886):**

```lm2
net\event\libevent\bufferevent_setfd(input_bufev input_fd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [bufferevent.c:865](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=ru#line-865)

Источник: [bufferevent.h:348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L348) · [bufferevent.h:356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L356)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_257869a5b452b88e"></a>
## `bufferevent_settimeout`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bufev` | `@struct_bufferevent` | буферное событие, которое нужно изменить |
| `timeout_read` | `int` | timeout чтения |
| `timeout_write` | `int` | timeout записи |

```c
EVENT2_EXPORT_SYMBOL void bufferevent_settimeout ( struct bufferevent * bufev , int timeout_read , int timeout_write )
```

Установите timeout чтения и записи для буферизованного события.

Устарело; используйте bufferevent_set_timeouts

**Нативный результат:** `void`.

**Форма вызова [`bufferevent_settimeout`](../net.lm2#L11924):**

```lm2
net\event\libevent\bufferevent_settimeout(input_bufev input_timeout_read input_timeout_write)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [bufferevent.c:533](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=ru#line-533)

Источник: [bufferevent.c:531](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/bufferevent.c#L531) · [bufferevent_compat.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent_compat.h#L82) · [bufferevent_compat.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent_compat.h#L90)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_8544342c0102e0ac"></a>
## `bufferevent_setwatermark`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bufev` | `@struct_bufferevent` | буферное событие, которое нужно изменить |
| `events` | `short` | EV_READ, EV_WRITE или оба |
| `lowmark` | `size_t` | нижний водяной знак, который нужно установить |
| `highmark` | `size_t` | верхний водяной знак, который нужно установить |

```c
EVENT2_EXPORT_SYMBOL void bufferevent_setwatermark ( struct bufferevent * bufev , short events , size_t lowmark , size_t highmark )
```

Устанавливает водяные знаки для событий чтения и записи.

При вводе буферное событие не вызывает callback чтения пользователя, если в buffer нет данных хотя бы с нижним водяным знаком.	Если buffer чтения выходит за верхнюю границу, событие buffer прекращает чтение из сети.
Но имейте в виду, что buffer ввода/чтения bufferevent может превысить верхний предел водяного знака (типичный пример — openssl bufferevent), поэтому вам не следует ретранслировать это.

На выходе callback пользовательской записи вызывается всякий раз, когда буферизованные данные падают ниже нижнего уровня.  Фильтры, записывающие в этот buffer, будут стараться не записывать в этот buffer больше byte, чем позволяет верхний водяной знак, за исключением случаев очистки.

Устанавливает водяные знаки

**Нативный результат:** `void`.

**Форма вызова [`bufferevent_setwatermark`](../net.lm2#L12223):**

```lm2
net\event\libevent\bufferevent_setwatermark(input_bufev input_events input_lowmark input_highmark)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [bufferevent.c:594](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=ru#line-594)

Источник: [bufferevent.c:589](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/bufferevent.c#L589) · [bufferevent.h:515](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L515) · [bufferevent.h:537](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L537)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_8e11c81fc875ce47"></a>
## `bufferevent_socket_connect`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@struct_bufferevent` | Соединение с буферизованным вводом-выводом, буферами чтения и записи и обработчиками. † |
| `arg2` | `@const_struct_sockaddr` | Удалённый адрес сокета буферизованного соединения. † |
| `arg3` | `int` | Размер переданной структуры адреса сокета в байтах. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int bufferevent_socket_connect ( struct bufferevent * , const struct sockaddr * , int )
```

Запустите попытку подключения() с буферным событием на основе socket.

При успешном подключении будет вызван eventcb с установленным BEV_EVENT_CONNECTED.

Если для буферного события еще не установлен socket, мы выделяем здесь новый socket и делаем его неблокирующим, прежде чем начать.

Если адрес не указан, мы предполагаем, что socket уже подключается, и настраиваем событие буфера так, чтобы после завершения соединения было получено событие BEV_EVENT_CONNECTED.

**Результат:** 0 в случае успеха, -1 в случае неудачи.

**Форма вызова [`bufferevent_socket_connect`](../net.lm2#L12037):**

```lm2
net\event\libevent\bufferevent_socket_connect(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [bufferevent_sock.c:384](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_sock.c&lang=ru#line-384)

Источник: [bufferevent.h:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L192) · [bufferevent.h:212](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L212) · [bufferevent_sock.c:384](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/bufferevent_sock.c#L384)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_af1c99d06144c004"></a>
## `bufferevent_socket_connect_hostname`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@struct_bufferevent` | Соединение с буферизованным вводом-выводом, буферами чтения и записи и обработчиками. † |
| `arg2` | `@struct_evdns_base` | Контекст асинхронного разрешения DNS-имён. † |
| `arg3` | `int` | Семейство адресов для разрешения имени узла. † |
| `arg4` | `const_char_ptr` | Имя узла или сетевой адрес другой стороны соединения. † |
| `arg5` | `int` | Номер сетевого порта конечной точки. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int bufferevent_socket_connect_hostname ( struct bufferevent * , struct evdns_base * , int , const char * , int )
```

Разрешите имя хоста 'hostname' и подключитесь к нему, как в случае с bufferevent_socket_connect().

**Результат:** 0 в случае успеха, -1 в случае неудачи.

Распознаваемые format имен хостов:

www.example.com	(hostname)
1.2.3.4		(ipv4address)
::1		(ipv6address)
[::1]		([ipv6address])

Примечание по производительности: если вы не укажете evdns_base, эта function может заблокироваться, пока она ожидает ответа DNS.	 Вероятно, это не то, чего вы хотите.

**Форма вызова [`bufferevent_socket_connect_hostname`](../net.lm2#L12124):**

```lm2
net\event\libevent\bufferevent_socket_connect_hostname(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [bufferevent_sock.c:501](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_sock.c&lang=ru#line-501)

Источник: [bufferevent.h:215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L215) · [bufferevent.h:242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L242) · [bufferevent_sock.c:501](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/bufferevent_sock.c#L501)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_efd64d25a278d60a"></a>
## `bufferevent_socket_get_dns_error`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bev` | `@struct_bufferevent` | object буферного события. |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int bufferevent_socket_get_dns_error ( struct bufferevent * bev )
```

Возвращает error code последней неудачной попытки поиска DNS, предпринятой bufferevent_socket_connect_hostname().

**Результат:** error code DNS.

см.: evutil_gai_strerror()

**Форма вызова [`bufferevent_socket_get_dns_error`](../net.lm2#L15710):**

```lm2
net\event\libevent\bufferevent_socket_get_dns_error(input_bev)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [bufferevent_sock.c:535](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_sock.c&lang=ru#line-535)

Источник: [bufferevent.h:245](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L245) · [bufferevent.h:254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L254)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_51690e70e7eca968"></a>
## `bufferevent_socket_new`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `base` | `@struct_event_base` | база событий, которую нужно связать с новым буферным событием. |
| `fd` | `evutil_socket_t` | file descriptor, из которого считываются и записываются данные. Этот file descriptor не может быть каналом (2). Безопасно установить fd в -1, если вы позже установите его с помощью bufferevent_setfd или bufferevent_socket_connect(). |
| `options` | `int` | Ноль или более flag BEV_OPT_*. |

**Тип результата LMX:** `@struct_bufferevent`.

```c
EVENT2_EXPORT_SYMBOL struct bufferevent * bufferevent_socket_new ( struct event_base * base , evutil_socket_t fd , int options )
```

Создайте новое событие буфера socket поверх существующего socket.

**Результат:** pointer на вновь выделенную структуру bufferevent или NULL, если произошла ошибка

см.: bufferevent_free()

**Форма вызова [`bufferevent_socket_new`](../net.lm2#L13585):**

```lm2
net\event\libevent\bufferevent_socket_new(input_base input_fd input_options)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [bufferevent_sock.c:348](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_sock.c&lang=ru#line-348)

Источник: [bufferevent.h:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L176) · [bufferevent.h:190](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L190)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_4c97194268e08c2e"></a>
## `bufferevent_ssl_renegotiate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bev` | `@struct_bufferevent` | Соединение с буферизованным вводом-выводом, буферами чтения и записи и обработчиками. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int bufferevent_ssl_renegotiate ( struct bufferevent * bev )
```

Сообщает буферному событию начать повторное согласование SSL.

**Нативный результат:** `int`.

**Форма вызова [`bufferevent_ssl_renegotiate`](../net.lm2#L15716):**

```lm2
net\event\libevent\bufferevent_ssl_renegotiate(input_bev)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [bufferevent_ssl.h:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent_ssl.h#L120) · [bufferevent_ssl.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent_ssl.h#L122)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_142aef84ecf6949d"></a>
## `bufferevent_trigger`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bufev` | `@struct_bufferevent` | object буферного события |
| `iotype` | `short` | либо EV_READ, либо EV_WRITE, либо оба. |
| `options` | `int` | Параметры вызова обработчика, включая отложенный вызов, если он выбран. † |

```c
EVENT2_EXPORT_SYMBOL void bufferevent_trigger ( struct bufferevent * bufev , short iotype , int options )
```

Запускает callback данных буферного события.

function будет учитывать водяные знаки, если параметры не содержат BEV_TRIG_IGNORE_WATERMARKS. Если параметры содержат BEV_OPT_DEFER_CALLBACKS, callback откладываются.

**Нативный результат:** `void`.

**Форма вызова [`bufferevent_trigger`](../net.lm2#L12176):**

```lm2
net\event\libevent\bufferevent_trigger(input_bufev input_iotype input_options)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [bufferevent.c:277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=ru#line-277)

Источник: [bufferevent.h:637](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L637) · [bufferevent.h:649](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L649)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_492b387935babc8f"></a>
## `bufferevent_trigger_event`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bufev` | `@struct_bufferevent` | object буферного события |
| `what` | `short` | flag для передачи в callback события |
| `options` | `int` | Параметры вызова обработчика, включая отложенный вызов, если он выбран. † |

```c
EVENT2_EXPORT_SYMBOL void bufferevent_trigger_event ( struct bufferevent * bufev , short what , int options )
```

Запускает callback события bufferevent.

Если параметры содержат BEV_OPT_DEFER_CALLBACKS, callback откладываются.

**Нативный результат:** `void`.

**Форма вызова [`bufferevent_trigger_event`](../net.lm2#L12189):**

```lm2
net\event\libevent\bufferevent_trigger_event(input_bufev input_what input_options)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [bufferevent.c:301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=ru#line-301)

Источник: [bufferevent.h:652](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L652) · [bufferevent.h:662](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L662)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_47ed4d90ae9b532c"></a>
## `bufferevent_unlock`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bufev` | `@struct_bufferevent` | Соединение с буферизованным вводом-выводом, буферами чтения и записи и обработчиками. † |

```c
EVENT2_EXPORT_SYMBOL void bufferevent_unlock ( struct bufferevent * bufev )
```

Снимите lock буферного события. Не имеет никакого эффекта, если lock не была включена с помощью BEV_OPT_THREADSAFE.

**Нативный результат:** `void`.

**Форма вызова [`bufferevent_unlock`](../net.lm2#L15836):**

```lm2
net\event\libevent\bufferevent_unlock(input_bufev)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [bufferevent.c:1033](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=ru#line-1033)

Источник: [bufferevent.h:561](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L561) · [bufferevent.h:566](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L566)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_764036394060779f"></a>
## `bufferevent_write`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bufev` | `@struct_bufferevent` | буферное событие, в которое будет записано |
| `data` | `const_void_ptr` | pointer на данные, которые нужно записать |
| `size` | `size_t` | длина данных в byte |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int bufferevent_write ( struct bufferevent * bufev , const void * data , size_t size )
```

Запись данных в buffer buffer событий.

function bufferevent_write() можно использовать для записи данных в file descriptor.  Данные добавляются в output buffer и автоматически записываются в descriptor, когда он становится доступным для записи.

**Результат:** 0 в случае успеха или -1 в случае ошибки.

см.: bufferevent_write_buffer()

**Форма вызова [`bufferevent_write`](../net.lm2#L11855):**

```lm2
net\event\libevent\bufferevent_write(input_bufev input_data input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [bufferevent.c:452](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=ru#line-452)

Источник: [bufferevent.h:372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L372) · [bufferevent.h:386](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L386)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_34adc39941e45758"></a>
## `bufferevent_write_buffer`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bufev` | `@struct_bufferevent` | буферное событие, в которое будет записано |
| `buf` | `@struct_evbuffer` | евбуфер, который нужно записать |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int bufferevent_write_buffer ( struct bufferevent * bufev , struct evbuffer * buf )
```

Запись данных из evbuffer в buffer bufferevent. В результате evbuffer опустошается.

**Результат:** 0 в случае успеха или -1 в случае ошибки.

см.: bufferevent_write()

**Форма вызова [`bufferevent_write_buffer`](../net.lm2#L12102):**

```lm2
net\event\libevent\bufferevent_write_buffer(input_bufev input_buf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [bufferevent.c:461](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent.c&lang=ru#line-461)

Источник: [bufferevent.h:390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L390) · [bufferevent.h:400](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L400)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_2634b817fef112ed"></a>
## `ev_token_bucket_cfg_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cfg` | `@struct_ev_token_bucket_cfg` | Настройки token bucket со скоростями чтения и записи, пределами всплесков и интервалом пополнения. † |

```c
EVENT2_EXPORT_SYMBOL void ev_token_bucket_cfg_free ( struct ev_token_bucket_cfg * cfg )
```

Освободите все storage в 'cfg'.

Примечание. 'cfg' в настоящее время не учитывает ссылки; освобождать его небезопасно, пока ни одно буферное событие не использует его.

**Нативный результат:** `void`.

**Форма вызова [`ev_token_bucket_cfg_free`](../net.lm2#L15883):**

```lm2
net\event\libevent\ev_token_bucket_cfg_free(input_cfg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [bufferevent_ratelim.c:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=ru#line-176)

Источник: [bufferevent.h:788](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L788) · [bufferevent.h:794](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L794)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_f0f94c534d83c796"></a>
## `ev_token_bucket_cfg_new`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `read_rate` | `size_t` | Максимальное количество byte, которые можно прочитать за такт в среднем. |
| `read_burst` | `size_t` | Максимальное количество byte, которые можно прочитать за один такт. |
| `write_rate` | `size_t` | Максимальное количество byte, записываемых в среднем за такт. |
| `write_burst` | `size_t` | Максимальное количество byte для записи за один такт. |
| `tick_len` | `@const_struct_timeval` | Длина одного тика.	 По умолчанию одна секунда. Любые доли миллисекунды игнорируются.  Обратите внимание, что все ограничения скорости в настоящее время являются максимально возможными: будущие версии Libevent могут реализовать их более жестко. |

**Тип результата LMX:** `@struct_ev_token_bucket_cfg`.

```c
EVENT2_EXPORT_SYMBOL struct ev_token_bucket_cfg * ev_token_bucket_cfg_new ( size_t read_rate , size_t read_burst , size_t write_rate , size_t write_burst , const struct timeval * tick_len )
```

Инициализируйте и верните новый object, чтобы настроить поведение буферных событий, ограничивающее скорость.

**Нативный результат:** `struct ev_token_bucket_cfg *`.

**Форма вызова [`ev_token_bucket_cfg_new`](../net.lm2#L15081):**

```lm2
net\event\libevent\ev_token_bucket_cfg_new(input_read_rate input_read_burst input_write_rate input_write_burst input_tick_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [bufferevent_ratelim.c:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbufferevent_ratelim.c&lang=ru#line-143)

Источник: [bufferevent.h:766](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L766) · [bufferevent.h:783](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/bufferevent.h#L783)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_b0e425fd988ccb6a"></a>
## `evbuffer_add`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `@struct_evbuffer` | evbuffer, к которому нужно добавить |
| `data` | `const_void_ptr` | pointer на начало buffer данных |
| `datlen` | `size_t` | количество byte, которые необходимо скопировать из buffer данных |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evbuffer_add ( struct evbuffer * buf , const void * data , size_t datlen )
```

Добавить данные в конец evbuffer.

Добавляет данные в buffer событий

**Результат:** 0 в случае успеха, -1 в случае неудачи.

**Форма вызова [`evbuffer_add`](../net.lm2#L12333):**

```lm2
net\event\libevent\evbuffer_add(input_buf input_data input_datlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [buffer.c:1735](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-1735)

Источник: [buffer.c:1732](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/buffer.c#L1732) · [buffer.h:327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L327) · [buffer.h:336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L336)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_7802a076827cbab9"></a>
## `evbuffer_add_buffer`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `outbuf` | `@struct_evbuffer` | output buffer |
| `inbuf` | `@struct_evbuffer` | input buffer |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evbuffer_add_buffer ( struct evbuffer * outbuf , struct evbuffer * inbuf )
```

Переместите все данные из одного евбуфера в другой евбуфер.

Это деструктивное дополнение.  Данные из одного buffer перемещаются в другой buffer.  Однако ненужных копий memory не происходит.

**Результат:** 0 в случае успеха или -1 в случае ошибки.

см.: evbuffer_remove_buffer()

**Форма вызова [`evbuffer_add_buffer`](../net.lm2#L15951):**

```lm2
net\event\libevent\evbuffer_add_buffer(input_outbuf input_inbuf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [buffer.c:966](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-966)

Источник: [buffer.h:441](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L441) · [buffer.h:454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L454)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_2d9b4a1cbd5ad969"></a>
## `evbuffer_add_buffer_reference`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `outbuf` | `@struct_evbuffer` | output buffer |
| `inbuf` | `@struct_evbuffer` | input buffer |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evbuffer_add_buffer_reference ( struct evbuffer * outbuf , struct evbuffer * inbuf )
```

Скопируйте данные из одного евбуфера в другой евбуфер.

Это неразрушающее дополнение.  Данные из одного buffer копируются в другой buffer.  Однако ненужных копий memory не происходит.

Обратите внимание, что buffer, уже содержащие ссылки на buffer, не могут быть добавлены к другим buffer.

**Результат:** 0 в случае успеха или -1 в случае ошибки.

**Форма вызова [`evbuffer_add_buffer_reference`](../net.lm2#L15959):**

```lm2
net\event\libevent\evbuffer_add_buffer_reference(input_outbuf input_inbuf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [buffer.c:1012](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-1012)

Источник: [buffer.h:456](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L456) · [buffer.h:470](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L470)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_1d1e1a9cfb4eee91"></a>
## `evbuffer_add_cb`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `@struct_evbuffer` | evbuffer для мониторинга |
| `cb` | `evbuffer_cb_func` | callback, вызываемая при изменении evbuffer, или NULL для удаления всех callback. |
| `cbarg` | `@` | argument, который будет предоставлен callback |

**Тип результата LMX:** `@struct_evbuffer_cb_entry`.

```c
EVENT2_EXPORT_SYMBOL struct evbuffer_cb_entry * evbuffer_add_cb ( struct evbuffer * buffer , evbuffer_cb_func cb , void * cbarg )
```

Добавьте новый callback в evbuffer.

Последующие вызовы evbuffer_add_cb() добавляют новые callback.  Чтобы удалить этот callback, позвоните evbuffer_remove_cb или evbuffer_remove_cb_entry.

**Результат:** handle callback в случае успеха или NULL в случае неудачи.

**Форма вызова [`evbuffer_add_cb`](../net.lm2#L12660):**

```lm2
net\event\libevent\evbuffer_add_cb(input_buffer input_cb input_cbarg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [buffer.c:3339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-3339)

Источник: [buffer.h:895](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L895) · [buffer.h:907](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L907)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_624540f1d381286f"></a>
## `evbuffer_add_file`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `outbuf` | `@struct_evbuffer` | output buffer |
| `fd` | `int` | file descriptor |
| `offset` | `ev_off_t` | offset, из которого следует читать данные |
| `length` | `ev_off_t` | сколько данных читать, или -1, чтобы прочитать как можно больше. (-1 требует, чтобы 'fd' поддерживал fstat.) |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evbuffer_add_file ( struct evbuffer * outbuf , int fd , ev_off_t offset , ev_off_t length )
```

Скопируйте данные из файла в evbuffer для записи в socket.

Эта function позволяет избежать ненужного копирования данных между пользовательской областью и ядром.  Если файл отправки доступен и установлен flag EVBUFFER_FLAG_DRAINS_TO_FD, он использует эти function.  В противном случае он пытается использовать mmap (или CreateFileMapping в Windows).

function владеет полученным file descriptor и закроет его после завершения передачи данных.

Результаты использования evbuffer_remove() или evbuffer_pullup() для evbuffers, данные которых были добавлены с помощью этой function, не определены.

Для более детального управления используйте evbuffer_add_file_segment.

**Результат:** 0 в случае успеха или -1 в случае ошибки.

**Форма вызова [`evbuffer_add_file`](../net.lm2#L12780):**

```lm2
net\event\libevent\evbuffer_add_file(input_outbuf input_fd input_offset input_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [buffer.c:3301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-3301)

Источник: [buffer.h:502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L502) · [buffer.h:527](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L527)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_f66bed401731c3e7"></a>
## `evbuffer_add_file_segment`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `@struct_evbuffer` | evbuffer для добавления |
| `seg` | `@struct_evbuffer_file_segment` | сегмент, который нужно добавить |
| `offset` | `ev_off_t` | offset внутри сегмента, с которого начинается |
| `length` | `ev_off_t` | количество добавляемых данных или -1, чтобы добавить все. |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evbuffer_add_file_segment ( struct evbuffer * buf , struct evbuffer_file_segment * seg , ev_off_t offset , ev_off_t length )
```

Вставьте часть или весь evbuffer_file_segment в конец evbuffer.

Обратите внимание, что parameter offset и длины этой function имеют значение, отличное от значений, предоставленных evbuffer_file_segment_new: при создании сегмента offset — это offset _внутри file_, а длина — это длина _segment_, тогда как при добавлении сегмента в evbuffer offset равно _внутри segment_, а длина — длина _part сегмента, который вы хотите использовать.

Другими словами, если у вас есть KiB-файл 10 и вы создаете для него evbuffer_file_segment со offset 20 и длиной 1000, он будет ссылаться на byte 20..1019  включительно.  Если вы затем передадите этот сегмент в evbuffer_add_file_segment и укажете offset 20 и длину 50, вы добавите byte 40..99  включительно.

**Результат:** 0 в случае успеха, -1 в случае неудачи.

**Форма вызова [`evbuffer_add_file_segment`](../net.lm2#L12969):**

```lm2
net\event\libevent\evbuffer_add_file_segment(input_buf input_seg input_offset input_length)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [buffer.c:3199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-3199)

Источник: [buffer.h:623](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L623) · [buffer.h:646](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L646)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_4847650a7e057a14"></a>
## `evbuffer_add_iovec`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `@struct_evbuffer` | buffer назначения |
| `vec` | `@struct_evbuffer_iovec` | источник iovec |
| `n_vec` | `int` | количество structure iovec. |

**Тип результата LMX:** `size_t`.

```c
EVENT2_EXPORT_SYMBOL size_t evbuffer_add_iovec ( struct evbuffer * buffer , struct evbuffer_iovec * vec , int n_vec )
```

Добавить данные из 1 или более iovec в evbuffer.

Вычисляет количество byte, необходимых для structure iovec, и гарантирует, что все данные поместятся в одну цепочку. Может использоваться вместо функции, которая постоянно вызывает evbuffer_add() перед использованием для повышения производительности.

**Результат:** количество byte, успешно записанных в output buffer.

**Форма вызова [`evbuffer_add_iovec`](../net.lm2#L13000):**

```lm2
net\event\libevent\evbuffer_add_iovec(input_buffer input_vec input_n_vec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [buffer.c:635](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-635)

Источник: [buffer.h:1057](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L1057) · [buffer.h:1071](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L1071)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_c35aa7a491da2b58"></a>
## `evbuffer_add_printf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `@struct_evbuffer` | evbuffer, который будет добавлен к |
| `fmt` | `const_char_ptr` | string format |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evbuffer_add_printf ( struct evbuffer * buf , const char * fmt , ... ) __attribute__ ( ( format ( printf , 2 , 3 ) ) )
```

Добавьте отформатированную string в конец evbuffer.

string имеет формат printf.

... argument, которые будут переданы в printf(3)

**Результат:** Количество добавленных byte в случае успеха или -1 в случае возникновения ошибки.

см.: evutil_printf(), evbuffer_add_vprintf()

**Форма вызова `evbuffer_add_printf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [buffer.c:2913](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-2913)

Источник: [buffer.h:649](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L649) · [buffer.h:662](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L662)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_705c425142cd951b"></a>
## `evbuffer_add_reference`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `outbuf` | `@struct_evbuffer` | output buffer |
| `data` | `const_void_ptr` | memory для ссылки |
| `datlen` | `size_t` | как обращаться к memory |
| `cleanupfn` | `evbuffer_ref_cleanup_cb` | callback, который будет вызван, когда этот evbuffer больше не обращается к memory. |
| `cleanupfn_arg` | `@` | необязательный argument callback очистки |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evbuffer_add_reference ( struct evbuffer * outbuf , const void * data , size_t datlen , evbuffer_ref_cleanup_cb cleanupfn , void * cleanupfn_arg )
```

Ссылка на memory в евбуфер без копирования.

memory должна оставаться действительной до тех пор, пока все добавленные данные не будут прочитаны.  Эта function сохраняет только ссылку на memory, фактически не создавая накладных расходов на копирование.

**Результат:** 0 в случае успеха или -1 в случае ошибки.

**Форма вызова [`evbuffer_add_reference`](../net.lm2#L12369):**

```lm2
net\event\libevent\evbuffer_add_reference(input_outbuf input_data input_datlen input_cleanupfn input_cleanupfn_arg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [buffer.c:2926](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-2926)

Источник: [buffer.h:482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L482) · [buffer.h:498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L498)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_b99905c032e28617"></a>
## `evbuffer_add_vprintf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `@struct_evbuffer` | evbuffer, который будет добавлен к |
| `fmt` | `const_char_ptr` | string format |
| `ap` | `va_list` | array argument varargs va_list, который будет передан в vprintf(3) |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evbuffer_add_vprintf ( struct evbuffer * buf , const char * fmt , va_list ap ) __attribute__ ( ( format ( printf , 2 , 0 ) ) )
```

Добавьте string в формате va_list в конец evbuffer.

**Результат:** Количество добавленных byte в случае успеха или -1 в случае возникновения ошибки.

**Форма вызова [`evbuffer_add_vprintf`](../net.lm2#L12301):**

```lm2
net\event\libevent\evbuffer_add_vprintf(input_buf input_fmt input_ap)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [buffer.c:2849](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-2849)

Источник: [buffer.h:668](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L668) · [buffer.h:677](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L677)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_b8017abb69869fec"></a>
## `evbuffer_cb_clear_flags`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `@struct_evbuffer` | evbuffer, за которым наблюдает callback. |
| `cb` | `@struct_evbuffer_cb_entry` | callback, статус которого мы хотим изменить. |
| `flags` | `ev_uint32_t` | EVBUFFER_CB_ENABLED, чтобы отключить callback. |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evbuffer_cb_clear_flags ( struct evbuffer * buffer , struct evbuffer_cb_entry * cb , ev_uint32_t flags )
```

Измените flag, установленные для callback в buffer, удалив некоторые

**Результат:** 0 в случае успеха, -1 в случае неудачи.

**Форма вызова [`evbuffer_cb_clear_flags`](../net.lm2#L12942):**

```lm2
net\event\libevent\evbuffer_cb_clear_flags(input_buffer input_cb input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [buffer.c:3394](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-3394)

Источник: [buffer.h:948](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L948) · [buffer.h:956](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L956)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_0f0d9298e468b4eb"></a>
## `evbuffer_cb_set_flags`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `@struct_evbuffer` | evbuffer, за которым наблюдает callback. |
| `cb` | `@struct_evbuffer_cb_entry` | callback, статус которого мы хотим изменить. |
| `flags` | `ev_uint32_t` | EVBUFFER_CB_ENABLED, чтобы повторно включить callback. |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evbuffer_cb_set_flags ( struct evbuffer * buffer , struct evbuffer_cb_entry * cb , ev_uint32_t flags )
```

Измените flag, установленные для callback в buffer, добавив дополнительные.

**Результат:** 0 в случае успеха, -1 в случае неудачи.

**Форма вызова [`evbuffer_cb_set_flags`](../net.lm2#L12951):**

```lm2
net\event\libevent\evbuffer_cb_set_flags(input_buffer input_cb input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [buffer.c:3382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-3382)

Источник: [buffer.h:937](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L937) · [buffer.h:945](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L945)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_8c934c0bbb0246b6"></a>
## `evbuffer_clear_flags`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `@struct_evbuffer` | Расширяемый байтовый буфер для сетевого ввода-вывода. † |
| `flags` | `ev_uint64_t` | Один или несколько вариантов EVBUFFER_FLAG_* |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evbuffer_clear_flags ( struct evbuffer * buf , ev_uint64_t flags )
```

Измените flag, установленные для evbuffer, удалив некоторые из них.

**Результат:** 0 в случае успеха, -1 в случае неудачи.

**Форма вызова [`evbuffer_clear_flags`](../net.lm2#L12610):**

```lm2
net\event\libevent\evbuffer_clear_flags(input_buf input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [buffer.c:387](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-387)

Источник: [buffer.h:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L217) · [buffer.h:225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L225)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_1237d10fcae842ab"></a>
## `evbuffer_commit_space`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `@struct_evbuffer` | evbuffer, в котором резервируется пространство. |
| `vec` | `@struct_evbuffer_iovec` | один или два экстента, возвращаемые evbuffer_reserve_space. |
| `n_vecs` | `int` | количество экстентов. |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evbuffer_commit_space ( struct evbuffer * buf , struct evbuffer_iovec * vec , int n_vecs )
```

Зафиксирует ранее зарезервированное пространство.

Фиксирует часть пространства, ранее зарезервированного с помощью evbuffer_reserve_space().  После этого он становится доступен для чтения.

Эта function может вернуть ошибку, если pointer в экстентах не совпадает с pointer, возвращаемым из evbuffer_reserve_space, или если данные были добавлены в buffer после того, как место было зарезервировано.

Если вы хотите зафиксировать меньше данных, чем у вас есть зарезервированное пространство, измените pointer iov_len соответствующего экстента на меньшее значение.  Обратите внимание, что вы могли бы получить больше места, чем запрашивали, если бы оно было доступно!

**Результат:** 0 в случае успеха, -1 в случае ошибки.

см.: evbuffer_reserve_space()

**Форма вызова [`evbuffer_commit_space`](../net.lm2#L12985):**

```lm2
net\event\libevent\evbuffer_commit_space(input_buf input_vec input_n_vecs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [buffer.c:724](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-724)

Источник: [buffer.h:302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L302) · [buffer.h:324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L324)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_028e2337c95b04e3"></a>
## `evbuffer_copyout`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `@struct_evbuffer` | evbuffer, из которого нужно читать |
| `data_out` | `@` | buffer назначения для хранения результата |
| `datlen` | `size_t` | максимальный размер buffer назначения |

**Тип результата LMX:** `ev_ssize_t`.

```c
EVENT2_EXPORT_SYMBOL ev_ssize_t evbuffer_copyout ( struct evbuffer * buf , void * data_out , size_t datlen )
```

Считайте данные из evbuffer и оставьте buffer без изменений.

Если запрошено больше byte, чем доступно в evbuffer, мы извлекаем только столько byte, сколько доступно.

**Результат:** количество прочитанных byte или -1, если мы не можем очистить buffer.

**Форма вызова [`evbuffer_copyout`](../net.lm2#L12825):**

```lm2
net\event\libevent\evbuffer_copyout(input_buf input_data_out input_datlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [buffer.c:1189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-1189)

Источник: [buffer.h:353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L353) · [buffer.h:365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L365)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_2f8e510e096b3774"></a>
## `evbuffer_copyout_from`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `@struct_evbuffer` | evbuffer, из которого нужно читать |
| `pos` | `@const_struct_evbuffer_ptr` | позиция, с которой можно начать чтение |
| `data_out` | `@` | buffer назначения для хранения результата |
| `datlen` | `size_t` | максимальный размер buffer назначения |

**Тип результата LMX:** `ev_ssize_t`.

```c
EVENT2_EXPORT_SYMBOL ev_ssize_t evbuffer_copyout_from ( struct evbuffer * buf , const struct evbuffer_ptr * pos , void * data_out , size_t datlen )
```

Считайте данные из середины евбуфера и оставьте buffer без изменений.

Если запрошено больше byte, чем доступно в evbuffer, мы извлекаем только столько byte, сколько доступно.

**Результат:** количество прочитанных byte или -1, если мы не можем очистить buffer.

**Форма вызова [`evbuffer_copyout_from`](../net.lm2#L12843):**

```lm2
net\event\libevent\evbuffer_copyout_from(input_buf input_pos input_data_out input_datlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [buffer.c:1195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-1195)

Источник: [buffer.h:367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L367) · [buffer.h:380](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L380)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_d63eb49f4194c8ef"></a>
## `evbuffer_defer_callbacks`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `@struct_evbuffer` | Расширяемый байтовый буфер для сетевого ввода-вывода. † |
| `base` | `@struct_event_base` | Экземпляр цикла обработки зарегистрированных событий. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evbuffer_defer_callbacks ( struct evbuffer * buffer , struct event_base * base )
```

Принудительно запускать все callback в evbuffer не сразу после изменения evbuffer, а изнутри event loop.

Это можно использовать для сериализации всех callback в один thread выполнения.

**Нативный результат:** `int`.

**Форма вызова [`evbuffer_defer_callbacks`](../net.lm2#L13068):**

```lm2
net\event\libevent\evbuffer_defer_callbacks(input_buffer input_base)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [buffer.c:411](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-411)

Источник: [buffer.h:1047](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L1047) · [buffer.h:1055](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L1055)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_4b059911dfbbe405"></a>
## `evbuffer_drain`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `@struct_evbuffer` | evbuffer, который нужно осушить |
| `len` | `size_t` | количество byte, которые необходимо слить с начала buffer |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evbuffer_drain ( struct evbuffer * buf , size_t len )
```

Удалить указанное количество byte данных из начала evbuffer.

**Результат:** 0 в случае успеха, -1 в случае неудачи.

**Форма вызова [`evbuffer_drain`](../net.lm2#L13095):**

```lm2
net\event\libevent\evbuffer_drain(input_buf input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [buffer.c:1106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-1106)

Источник: [buffer.h:684](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L684) · [buffer.h:692](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L692)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_c44610cd7f8a0f1d"></a>
## `evbuffer_enable_locking`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `@struct_evbuffer` | Евбуфер, который можно заблокировать. |
| `lock` | `@` | object lock или NULL, если нам нужно выделить свой собственный. |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evbuffer_enable_locking ( struct evbuffer * buf , void * lock )
```

Включите блокировку evbuffer, чтобы его можно было безопасно использовать несколькими thread одновременно.

примечание: если lock включена, lock будет удерживаться при вызове callback.  Если вы не будете осторожны, это может привести к тупику.  Планируйте соответственно!

**Результат:** 0 в случае успеха, -1 в случае неудачи.

**Форма вызова [`evbuffer_enable_locking`](../net.lm2#L12794):**

```lm2
net\event\libevent\evbuffer_enable_locking(input_buf input_lock)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [buffer.c:424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-424)

Источник: [buffer.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L161) · [buffer.h:174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L174)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_0389714bb2b23d99"></a>
## `evbuffer_expand`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `@struct_evbuffer` | evbuffer будет расширен |
| `datlen` | `size_t` | новое требование минимальной длины |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evbuffer_expand ( struct evbuffer * buf , size_t datlen )
```

Расширяет доступное пространство в evbuffer.

Расширяет доступное пространство в evbuffer как минимум до datlen, так что добавление дополнительных byte datlen не потребует каких-либо новых выделений.

**Результат:** 0 в случае успеха или -1 в случае ошибки.

**Форма вызова [`evbuffer_expand`](../net.lm2#L13082):**

```lm2
net\event\libevent\evbuffer_expand(input_buf input_datlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [buffer.c:2166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-2166)

Источник: [buffer.h:251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L251) · [buffer.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L262)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_ae09cfaa3780e092"></a>
## `evbuffer_file_segment_add_cleanup_cb`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `seg` | `@struct_evbuffer_file_segment` | Область файла, на которую ссылается буфер событий, со смещением, длиной и состоянием очистки. † |
| `cb` | `evbuffer_file_segment_cleanup_cb` | Обработчик, вызываемый, когда указанный участок файла больше не нужен. † |
| `arg` | `@` | Контекст приложения для обработчика очистки участка файла. † |

```c
EVENT2_EXPORT_SYMBOL void evbuffer_file_segment_add_cleanup_cb ( struct evbuffer_file_segment * seg , evbuffer_file_segment_cleanup_cb cb , void * arg )
```

Добавьте callback очистки и argument для callback в evbuffer_file_segment.

callback очистки будет вызван, когда больше не будет ссылок на evbuffer_file_segment.

**Нативный результат:** `void`.

**Форма вызова [`evbuffer_file_segment_add_cleanup_cb`](../net.lm2#L12738):**

```lm2
net\event\libevent\evbuffer_file_segment_add_cleanup_cb(input_seg input_cb input_arg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [buffer.c:3151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-3151)

Источник: [buffer.h:612](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L612) · [buffer.h:620](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L620)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_6ded1e3a9fff4faf"></a>
## `evbuffer_file_segment_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `seg` | `@struct_evbuffer_file_segment` | Область файла, на которую ссылается буфер событий, со смещением, длиной и состоянием очистки. † |

```c
EVENT2_EXPORT_SYMBOL void evbuffer_file_segment_free ( struct evbuffer_file_segment * seg )
```

Бесплатно evbuffer_file_segment

Эту function можно безопасно вызывать, даже если сегмент был добавлен в один или несколько evbuffers.  evbuffer_file_segment не будет освобожден до тех пор, пока на него больше не останется ссылок.

**Нативный результат:** `void`.

**Форма вызова [`evbuffer_file_segment_free`](../net.lm2#L15969):**

```lm2
net\event\libevent\evbuffer_file_segment_free(input_seg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [buffer.c:3160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-3160)

Источник: [buffer.h:602](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L602) · [buffer.h:610](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L610)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_7cbec1fceb92412f"></a>
## `evbuffer_file_segment_new`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fd` | `int` | открытый файл для чтения. |
| `offset` | `ev_off_t` | index внутри файла, с которого начинается чтение |
| `length` | `ev_off_t` | сколько данных читать, или -1, чтобы прочитать как можно больше. (-1 требует, чтобы 'fd' поддерживал fstat.) |
| `flags` | `uint` | любое количество flag EVBUF_FS_* |

**Тип результата LMX:** `@struct_evbuffer_file_segment`.

```c
EVENT2_EXPORT_SYMBOL struct evbuffer_file_segment * evbuffer_file_segment_new ( int fd , ev_off_t offset , ev_off_t length , unsigned flags )
```

Создайте и верните новый evbuffer_file_segment для чтения данных из файла и отправки их через evbuffer.

Эта function позволяет избежать ненужного копирования данных между пользовательской областью и ядром.  Там, где это возможно, он использует файл отправки или соединение.

file descriptor не должен закрываться, пока какой-либо evbuffer использует этот сегмент.

Результаты использования evbuffer_remove() или evbuffer_pullup() или любой другой function, которая считывает byte из evbuffer в любом evbuffer, содержащем вновь возвращенный сегмент, не определены, если вы не передадите flag EVBUF_FS_DISABLE_SENDFILE этой function.

TODO(niels): мы можем добавить автоматическое преобразование в mmap, если используются evbuffer_remove() или evbuffer_pullup().

**Результат:** новый evbuffer_file_segment или NULL в случае сбоя.

**Форма вызова [`evbuffer_file_segment_new`](../net.lm2#L11543):**

```lm2
net\event\libevent\evbuffer_file_segment_new(input_fd input_offset input_length input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [buffer.c:2969](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-2969)

Источник: [buffer.c:2965](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/buffer.c#L2965) · [buffer.h:576](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L576) · [buffer.h:599](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L599)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_643d7c7ed8f34ea6"></a>
## `evbuffer_find`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `@struct_evbuffer` | evbuffer для поиска |
| `what` | `const_uchar_ptr` | string, которую нужно найти |
| `len` | `size_t` | длина string поиска |

**Тип результата LMX:** `@uchar`.

```c
EVENT2_EXPORT_SYMBOL unsigned char * evbuffer_find ( struct evbuffer * buffer , const unsigned char * what , size_t len )
```

Найдите string в evbuffer.

**Результат:** pointer на начало string поиска или NULL, если поиск не удался.

**Форма вызова [`evbuffer_find`](../net.lm2#L12317):**

```lm2
net\event\libevent\evbuffer_find(input_buffer input_what input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [buffer.c:2583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-2583)

Источник: [buffer_compat.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer_compat.h#L99) · [buffer_compat.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer_compat.h#L108)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_11158103da0a59d2"></a>
## `evbuffer_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `@struct_evbuffer` | pointer на evbuffer, который нужно освободить |

```c
EVENT2_EXPORT_SYMBOL void evbuffer_free ( struct evbuffer * buf )
```

Освободите память для evbuffer.

**Нативный результат:** `void`.

**Форма вызова [`evbuffer_free`](../net.lm2#L15893):**

```lm2
net\event\libevent\evbuffer_free(input_buf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [buffer.c:588](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-588)

Источник: [buffer.h:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L153) · [buffer.h:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L159)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_e943363c3a6fc5d9"></a>
## `evbuffer_freeze`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `@struct_evbuffer` | buffer для заморозки |
| `at_front` | `int` | Если это правда, мы замораживаем переднюю часть buffer.  Если false, мы замораживаем обратную сторону. |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evbuffer_freeze ( struct evbuffer * buf , int at_front )
```

Предотвратите успешные вызовы, которые изменяют evbuffer. buffer может быть заморожен спереди, сзади или одновременно спереди и сзади.

Если передняя часть buffer заморожена, операции, которые сливают данные из передней части buffer или добавляют данные в buffer, завершатся неудачно, пока он не будет разморожен.   Если задний buffer заморожен, операции по добавлению данных из buffer завершатся неудачно, пока он не будет разморожен.

**Результат:** 0 в случае успеха, -1 в случае неудачи.

**Форма вызова [`evbuffer_freeze`](../net.lm2#L12753):**

```lm2
net\event\libevent\evbuffer_freeze(input_buf input_at_front)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [buffer.c:3406](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-3406)

Источник: [buffer.h:1019](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L1019) · [buffer.h:1034](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L1034)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_b4d4af7d8f99346d"></a>
## `evbuffer_get_contiguous_space`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `@const_struct_evbuffer` | pointer на евбуфер |

**Тип результата LMX:** `size_t`.

```c
EVENT2_EXPORT_SYMBOL size_t evbuffer_get_contiguous_space ( const struct evbuffer * buf )
```

Возвращает количество смежных доступных byte в первой цепочке buffer.

Это полезно при обработке данных, которые могут быть разделены на несколько цепочек или все они могут находиться в первой цепочке.  Таким образом, можно избежать вызовов evbuffer_pullup(), которые вызывают перераспределение и копирование данных.

**Результат:** 0, если данные недоступны, в противном случае количество доступных byte в первой цепочке buffer.

**Форма вызова [`evbuffer_get_contiguous_space`](../net.lm2#L15390):**

```lm2
net\event\libevent\evbuffer_get_contiguous_space(input_buf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [buffer.c:621](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-621)

Источник: [buffer.h:236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L236) · [buffer.h:249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L249)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_72cf4e02aeee7df6"></a>
## `evbuffer_get_length`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `@const_struct_evbuffer` | pointer на евбуфер |

**Тип результата LMX:** `size_t`.

```c
EVENT2_EXPORT_SYMBOL size_t evbuffer_get_length ( const struct evbuffer * buf )
```

Возвращает общее количество byte, хранящихся в evbuffer

**Результат:** количество byte, хранящихся в evbuffer

**Форма вызова [`evbuffer_get_length`](../net.lm2#L15397):**

```lm2
net\event\libevent\evbuffer_get_length(input_buf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [buffer.c:607](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-607)

Источник: [buffer.h:227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L227) · [buffer.h:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L234)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_ab5f7f8fca590f64"></a>
## `evbuffer_lock`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `@struct_evbuffer` | Расширяемый байтовый буфер для сетевого ввода-вывода. † |

```c
EVENT2_EXPORT_SYMBOL void evbuffer_lock ( struct evbuffer * buf )
```

Получите lock evbuffer. Не имеет никакого эффекта, если lock не была включена с помощью evbuffer_enable_locking.

**Нативный результат:** `void`.

**Форма вызова [`evbuffer_lock`](../net.lm2#L15899):**

```lm2
net\event\libevent\evbuffer_lock(input_buf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [buffer.c:595](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-595)

Источник: [buffer.h:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L176) · [buffer.h:181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L181)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_a3988625fe2c8b6e"></a>
## `evbuffer_new`

### Аргументы

Без аргументов.

**Тип результата LMX:** `@struct_evbuffer`.

```c
EVENT2_EXPORT_SYMBOL struct evbuffer * evbuffer_new ( void )
```

Выделите память для нового evbuffer.

**Результат:** pointer на вновь выделенную структуру evbuffer или NULL, если произошла ошибка

**Форма вызова [`evbuffer_new`](../net.lm2#L15229):**

```lm2
net\event\libevent\evbuffer_new()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [buffer.c:362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-362)

Источник: [buffer.h:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L145) · [buffer.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L152)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_5660f15d3f8efe3e"></a>
## `evbuffer_peek`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `@struct_evbuffer` | евбуфер, в который можно заглянуть, |
| `len` | `ev_ssize_t` | количество byte, которые нужно попытаться просмотреть.  Если len отрицательный, мы постараемся заполнить как можно большую часть vec_out.  Если len отрицательное значение и vec_out не указан, мы возвращаем число evbuffer_iovecs, которое потребуется для получения всех данных в buffer. |
| `start_at` | `@struct_evbuffer_ptr` | evbuffer_ptr, указывающий точку, с которой нам следует начать поиск данных.  NULL означает «В начале buffer». |
| `vec_out` | `@struct_evbuffer_iovec` | array evbuffer_iovec |
| `n_vec` | `int` | длина vec_out.  Если 0, мы подсчитываем только то, сколько экстентов необходимо, чтобы указать на запрошенный объем данных. |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evbuffer_peek ( struct evbuffer * buffer , ev_ssize_t len , struct evbuffer_ptr * start_at , struct evbuffer_iovec * vec_out , int n_vec )
```

function для просмотра данных внутри evbuffer без их удаления или копирования.

pointer на данные возвращаются путем заполнения array 'vec_out' pointer на один или несколько экстентов данных внутри buffer.

Общий объем данных в экстентах, которые вы получаете обратно, может быть больше, чем вы запрашивали (если в последнем экстенте данных больше, чем вы запросили) или меньше (если вы не предоставили достаточное количество evbuffer_iovecs или если в buffer не так много данных, как вы просили).

**Результат:** Необходимое количество экстентов.  Это может быть меньше, чем n_vec, если нам не нужны все данные evbuffer_iovecs, или больше, чем n_vec, если нам нужно больше, чтобы вернуть все запрошенные данные.

**Форма вызова [`evbuffer_peek`](../net.lm2#L12429):**

```lm2
net\event\libevent\evbuffer_peek(input_buffer input_len input_start_at input_vec_out input_n_vec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [buffer.c:2790](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-2790)

Источник: [buffer.h:825](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L825) · [buffer.h:854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L854)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_648ced87792f0757"></a>
## `evbuffer_prepend`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `@struct_evbuffer` | evbuffer, к которому добавляются данные |
| `data` | `const_void_ptr` | pointer на memory для добавления |
| `size` | `size_t` | количество byte для добавления в начало |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evbuffer_prepend ( struct evbuffer * buf , const void * data , size_t size )
```

Добавляет данные в начало evbuffer

**Результат:** 0 в случае успеха или -1 в противном случае.

**Форма вызова [`evbuffer_prepend`](../net.lm2#L12348):**

```lm2
net\event\libevent\evbuffer_prepend(input_buf input_data input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [buffer.c:1832](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-1832)

Источник: [buffer.h:996](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L996) · [buffer.h:1006](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L1006)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_34e127f50a504c0d"></a>
## `evbuffer_prepend_buffer`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dst` | `@struct_evbuffer` | evbuffer, к которому добавляются данные |
| `src` | `@struct_evbuffer` | evbuffer для добавления; в результате он будет опустошен |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evbuffer_prepend_buffer ( struct evbuffer * dst , struct evbuffer * src )
```

Добавляет все данные из src evbuffer в начало dst evbuffer.

**Результат:** 0 в случае успеха или -1 в противном случае.

**Форма вызова [`evbuffer_prepend_buffer`](../net.lm2#L15929):**

```lm2
net\event\libevent\evbuffer_prepend_buffer(input_dst input_src)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [buffer.c:1060](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-1060)

Источник: [buffer.h:1008](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L1008) · [buffer.h:1017](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L1017)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_5c1392d6294477ea"></a>
## `evbuffer_ptr_set`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `@struct_evbuffer` | evbuffer для поиска |
| `ptr` | `@struct_evbuffer_ptr` | pointer на структуру evbuffer_ptr |
| `position` | `size_t` | позиция, с которой следует начать следующий поиск |
| `how` | `enum_evbuffer_ptr_how` | определяет, как следует манипулировать pointer. |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evbuffer_ptr_set ( struct evbuffer * buffer , struct evbuffer_ptr * ptr , size_t position , enum evbuffer_ptr_how how )
```

Устанавливает pointer поиска в buffer в положение.

Есть два способа использовать эту function: вы можете вызвать evbuffer_ptr_set(buf, &pos, N, EVBUFFER_PTR_SET), чтобы переместить 'pos' на позицию 'N' byte после начала buffer, или evbuffer_ptr_set(buf, &pos, N, EVBUFFER_PTR_ADD), чтобы переместить 'pos' вперед на 'N' byte.

Если evbuffer_ptr не инициализирован, эту function можно вызвать только с помощью EVBUFFER_PTR_SET.

evbuffer_ptr может представлять любую позицию от начала buffer до позиции сразу после конца buffer.

**Результат:** 0 в случае успеха или -1 в противном случае.

**Форма вызова [`evbuffer_ptr_set`](../net.lm2#L13037):**

```lm2
net\event\libevent\evbuffer_ptr_set(input_buffer input_ptr input_position input_how)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [buffer.c:2628](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-2628)

Источник: [buffer.h:780](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L780) · [buffer.h:803](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L803)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_0a56f3c7e1d0dd23"></a>
## `evbuffer_pullup`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `@struct_evbuffer` | evbuffer, чтобы сделать непрерывным |
| `size` | `ev_ssize_t` | количество byte, которые необходимо сделать непрерывными, или -1, чтобы сделать весь buffer непрерывным. |

**Тип результата LMX:** `@uchar`.

```c
EVENT2_EXPORT_SYMBOL unsigned char * evbuffer_pullup ( struct evbuffer * buf , ev_ssize_t size )
```

Делает данные в начале evbuffer непрерывными.

**Результат:** pointer на непрерывный array memory или NULL, если размер параметра запрашивает больше данных, чем присутствует в buffer.

**Форма вызова [`evbuffer_pullup`](../net.lm2#L12384):**

```lm2
net\event\libevent\evbuffer_pullup(input_buf input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [buffer.c:1355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-1355)

Источник: [buffer.h:983](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L983) · [buffer.h:994](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L994)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_949c8ef7e4a95156"></a>
## `evbuffer_read`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `@struct_evbuffer` | evbuffer для хранения результата |
| `fd` | `evutil_socket_t` | file descriptor для чтения |
| `howmuch` | `int` | количество byte, которые необходимо прочитать. Если заданное число отрицательное или превышает максимальное количество byte за одно чтение, будет прочитано столько byte, сколько возможно. |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evbuffer_read ( struct evbuffer * buffer , evutil_socket_t fd , int howmuch )
```

Прочитайте file descriptor и сохраните результат в evbuffer.

TODO(niels): должна ли эта function возвращать ev_ssize_t и сколько принимать ev_ssize_t?

**Результат:** количество прочитанных byte или -1, если произошла ошибка

см.: evbuffer_write()

**Форма вызова [`evbuffer_read`](../net.lm2#L12724):**

```lm2
net\event\libevent\evbuffer_read(input_buffer input_fd input_howmuch)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [buffer.c:2289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-2289)

Источник: [buffer.c:2286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/buffer.c#L2286) · [buffer.h:724](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L724) · [buffer.h:735](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L735)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_86c5f9075ffbefcc"></a>
## `evbuffer_readline`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `@struct_evbuffer` | evbuffer для чтения |

**Тип результата LMX:** `@char`.

```c
EVENT2_EXPORT_SYMBOL char * evbuffer_readline ( struct evbuffer * buffer )
```

Устаревший псевдоним для evbuffer_readln(buffer, NULL, EVBUFFER_EOL_ANY).

Считывает строку, оканчивающуюся либо '\r\n', '\n\r', либо '\r', либо '\n'.
Возвращенный buffer должен быть освобожден вызываемым объектом.

**Результат:** pointer на одну строку или NULL, если произошла ошибка

устарела: эта function признана устаревшей, поскольку ее поведение некорректно практически для любого протокола, а также потому, что она полностью включена в состав evbuffer_readln().

**Форма вызова [`evbuffer_readline`](../net.lm2#L15916):**

```lm2
net\event\libevent\evbuffer_readline(input_buffer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [buffer.c:1473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-1473)

Источник: [buffer.c:1468](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/buffer.c#L1468) · [buffer_compat.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer_compat.h#L39) · [buffer_compat.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer_compat.h#L51)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_ba96eb7180da3634"></a>
## `evbuffer_readln`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `@struct_evbuffer` | evbuffer для чтения |
| `n_read_out` | `@size_t` | если не NULL, указывает на size_t, для которого установлено количество символов в возвращаемой string.  Это полезно для string, которые могут содержать символы NUL. |
| `eol_style` | `enum_evbuffer_eol_style` | стиль окончания строки, который нужно использовать. |

**Тип результата LMX:** `@char`.

```c
EVENT2_EXPORT_SYMBOL char * evbuffer_readln ( struct evbuffer * buffer , size_t * n_read_out , enum evbuffer_eol_style eol_style )
```

Прочитайте одну строку из evbuffer.

Считывает строку, оканчивающуюся EOL, как определено argument evbuffer_eol_style.  Возвращает вновь выделенную строку, завершающуюся нулем; вызывающая сторона должна освободить возвращаемое значение.  EOL не включен в возвращаемую строку.

**Результат:** pointer на одну строку или NULL, если произошла ошибка

**Форма вызова [`evbuffer_readln`](../net.lm2#L12912):**

```lm2
net\event\libevent\evbuffer_readln(input_buffer input_n_read_out input_eol_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [buffer.c:1692](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-1692)

Источник: [buffer.h:423](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L423) · [buffer.h:438](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L438)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_c4b2d2df298741c6"></a>
## `evbuffer_remove`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `@struct_evbuffer` | evbuffer, из которого нужно читать |
| `data` | `@` | buffer назначения для хранения результата |
| `datlen` | `size_t` | максимальный размер buffer назначения |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evbuffer_remove ( struct evbuffer * buf , void * data , size_t datlen )
```

Считайте данные из evbuffer и очистите прочитанные byte.

Если запрошено больше byte, чем доступно в evbuffer, мы извлекаем только столько byte, сколько доступно.

Считывает данные из buffer событий и сливает прочитанные byte.

**Результат:** количество прочитанных byte или -1, если мы не можем очистить buffer.

**Форма вызова [`evbuffer_remove`](../net.lm2#L12810):**

```lm2
net\event\libevent\evbuffer_remove(input_buf input_data input_datlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [buffer.c:1175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-1175)

Источник: [buffer.c:1173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/buffer.c#L1173) · [buffer.h:339](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L339) · [buffer.h:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L351)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_814884cfe44fb79e"></a>
## `evbuffer_remove_buffer`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src` | `@struct_evbuffer` | evbuffer, из которого нужно читать |
| `dst` | `@struct_evbuffer` | целевой evbuffer для сохранения результата |
| `datlen` | `size_t` | максимальное количество byte для передачи |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evbuffer_remove_buffer ( struct evbuffer * src , struct evbuffer * dst , size_t datlen )
```

Считайте данные из евбуфера в другой евбуфер, сливая byte из исходного buffer. Эта function позволяет избежать операций копирования, насколько это возможно.

Если запрошено больше byte, чем доступно в src, buffer src полностью опорожняется.

XXXX должен вернуть ev_ssize_t.

**Результат:** количество прочитанных byte

**Форма вызова [`evbuffer_remove_buffer`](../net.lm2#L13054):**

```lm2
net\event\libevent\evbuffer_remove_buffer(input_src input_dst input_datlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [buffer.c:1265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-1265)

Источник: [buffer.c:1263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/buffer.c#L1263) · [buffer.h:382](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L382) · [buffer.h:396](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L396)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_d842805fe012271c"></a>
## `evbuffer_remove_cb`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `@struct_evbuffer` | Расширяемый байтовый буфер для сетевого ввода-вывода. † |
| `cb` | `evbuffer_cb_func` | Ранее зарегистрированный обработчик изменения буфера для удаления. † |
| `cbarg` | `@` | Зарегистрированный контекст обработчика, используемый вместе с функцией для поиска записи. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evbuffer_remove_cb ( struct evbuffer * buffer , evbuffer_cb_func cb , void * cbarg )
```

Удалите callback из evbuffer, учитывая function и argument, использованные для его добавления.

**Результат:** 0, если callback был удален, или -1, если соответствующий callback не найден.

**Форма вызова [`evbuffer_remove_cb`](../net.lm2#L12644):**

```lm2
net\event\libevent\evbuffer_remove_cb(input_buffer input_cb input_cbarg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [buffer.c:3365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-3365)

Источник: [buffer.h:921](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L921) · [buffer.h:928](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L928)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_9e885280a6afc133"></a>
## `evbuffer_remove_cb_entry`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `@struct_evbuffer` | Расширяемый байтовый буфер для сетевого ввода-вывода. † |
| `ent` | `@struct_evbuffer_cb_entry` | Запись зарегистрированного обработчика изменения буфера событий. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evbuffer_remove_cb_entry ( struct evbuffer * buffer , struct evbuffer_cb_entry * ent )
```

Удалить callback из евбуфера, учитывая handle, возвращенный из evbuffer_add_cb.

Вызов этой function делает handle недействительным.

**Результат:** 0, если callback был удален, или -1, если соответствующий callback не найден.

**Форма вызова [`evbuffer_remove_cb_entry`](../net.lm2#L12926):**

```lm2
net\event\libevent\evbuffer_remove_cb_entry(input_buffer input_ent)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [buffer.c:3354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-3354)

Источник: [buffer.h:909](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L909) · [buffer.h:918](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L918)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_6dc354419e0f524e"></a>
## `evbuffer_reserve_space`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `@struct_evbuffer` | evbuffer, в котором резервируется пространство. |
| `size` | `ev_ssize_t` | как минимум, сколько места освободить.  Общая длина экстентов может превышать запрошенную длину. |
| `vec` | `@struct_evbuffer_iovec` | array из одной или нескольких structure evbuffer_iovec для хранения pointer на зарезервированные области memory. |
| `n_vec` | `int` | Длина array vec.  Должно быть как минимум 1; 2 , это более эффективно. |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evbuffer_reserve_space ( struct evbuffer * buf , ev_ssize_t size , struct evbuffer_iovec * vec , int n_vec )
```

Резервирует место в последней цепочке или цепочках евбуфера.

Предоставляет пространство в последней цепочке или цепочках evbuffer, куда пользователь может произвольно записывать.  Пространство не станет доступным для чтения, пока оно не будет зафиксировано с помощью evbuffer_commit_space().

Пространство доступно в виде одного или нескольких экстентов, представленных начальным pointer и длиной.  Вы можете сделать memory доступной только в одном экстенте.  Однако разрешение большего количества экстентов делает function более эффективной.

Несколько последующих вызовов этой function сделают одно и то же пространство доступным до тех пор, пока не будет вызван evbuffer_commit_space().

Делать что-либо, что перемещается по structure внутренней memory buffer, прежде чем зафиксировать пространство, является ошибкой.

Примечание. В настоящее время код не использует более двух экстентов.
Это может измениться в будущих версиях.

**Результат:** количество предоставленных экстентов или -1 в случае ошибки.

см.: evbuffer_commit_space()

**Форма вызова [`evbuffer_reserve_space`](../net.lm2#L12404):**

```lm2
net\event\libevent\evbuffer_reserve_space(input_buf input_size input_vec input_n_vec)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [buffer.c:671](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-671)

Источник: [buffer.h:264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L264) · [buffer.h:299](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L299)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_c0a03c7647626e96"></a>
## `evbuffer_search`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `@struct_evbuffer` | evbuffer для поиска |
| `what` | `const_char_ptr` | string, которую нужно найти |
| `len` | `size_t` | длина string поиска |
| `start` | `@const_struct_evbuffer_ptr` | NULL или pointer на действительную структуру evbuffer_ptr. |

**Тип результата LMX:** `struct_evbuffer_ptr`.

```c
EVENT2_EXPORT_SYMBOL struct evbuffer_ptr evbuffer_search ( struct evbuffer * buffer , const char * what , size_t len , const struct evbuffer_ptr * start )
```

Найдите string в evbuffer.

**Результат:** структура evbuffer_ptr, field 'pos' которой имеет offset первого вхождения string в buffer после 'start'.  field 'pos' результата равно -1, если string не найдена.

**Форма вызова [`evbuffer_search`](../net.lm2#L12285):**

```lm2
net\event\libevent\evbuffer_search(input_buffer input_what input_len input_start)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [buffer.c:2720](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-2720)

Источник: [buffer.h:737](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L737) · [buffer.h:749](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L749)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_d1d5fe817e5b8610"></a>
## `evbuffer_search_eol`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `@struct_evbuffer` | evbuffer для поиска |
| `start` | `@struct_evbuffer_ptr` | NULL или pointer на действительную структуру evbuffer_ptr, с которой следует начать поиск. |
| `eol_len_out` | `@size_t` | Если это не NULL, указанное значение будет установлено равным длине строки конца строки. |
| `eol_style` | `enum_evbuffer_eol_style` | Тип EOL, который нужно искать; см. evbuffer_readln() для получения дополнительной информации. |

**Тип результата LMX:** `struct_evbuffer_ptr`.

```c
EVENT2_EXPORT_SYMBOL struct evbuffer_ptr evbuffer_search_eol ( struct evbuffer * buffer , struct evbuffer_ptr * start , size_t * eol_len_out , enum evbuffer_eol_style eol_style )
```

Найдите строку конца строки в evbuffer.

**Результат:** структура evbuffer_ptr, field 'pos' которой имеет offset первого вхождения EOL в buffer после 'start'.  field 'pos' результата равно -1, если string не найдена.

**Форма вызова [`evbuffer_search_eol`](../net.lm2#L13019):**

```lm2
net\event\libevent\evbuffer_search_eol(input_buffer input_start input_eol_len_out input_eol_style)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [buffer.c:1602](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-1602)

Источник: [buffer.h:806](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L806) · [buffer.h:821](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L821)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_eed07744eba6205b"></a>
## `evbuffer_search_range`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `@struct_evbuffer` | evbuffer для поиска |
| `what` | `const_char_ptr` | string, которую нужно найти |
| `len` | `size_t` | длина string поиска |
| `start` | `@const_struct_evbuffer_ptr` | NULL или pointer на действительную структуру evbuffer_ptr, указывающую, с чего нам следует начать поиск. |
| `end` | `@const_struct_evbuffer_ptr` | NULL или pointer на действительную структуру evbuffer_ptr, указывающую, где нам следует прекратить поиск. |

**Тип результата LMX:** `struct_evbuffer_ptr`.

```c
EVENT2_EXPORT_SYMBOL struct evbuffer_ptr evbuffer_search_range ( struct evbuffer * buffer , const char * what , size_t len , const struct evbuffer_ptr * start , const struct evbuffer_ptr * end )
```

Поиск string внутри части evbuffer.

**Результат:** структура evbuffer_ptr, field 'pos' которой имеет offset первого вхождения string в buffer после 'start'.  field 'pos' результата равно -1, если string не найдена.

**Форма вызова [`evbuffer_search_range`](../net.lm2#L12266):**

```lm2
net\event\libevent\evbuffer_search_range(input_buffer input_what input_len input_start input_end)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [buffer.c:2726](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-2726)

Источник: [buffer.h:751](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L751) · [buffer.h:766](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L766)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_e02238133067da18"></a>
## `evbuffer_set_flags`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `@struct_evbuffer` | Расширяемый байтовый буфер для сетевого ввода-вывода. † |
| `flags` | `ev_uint64_t` | Один или несколько вариантов EVBUFFER_FLAG_* |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evbuffer_set_flags ( struct evbuffer * buf , ev_uint64_t flags )
```

Измените flag, установленные для evbuffer, добавив дополнительные.

**Результат:** 0 в случае успеха, -1 в случае неудачи.

**Форма вызова [`evbuffer_set_flags`](../net.lm2#L12618):**

```lm2
net\event\libevent\evbuffer_set_flags(input_buf input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [buffer.c:378](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-378)

Источник: [buffer.h:208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L208) · [buffer.h:216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L216)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_c3661f1613d8897d"></a>
## `evbuffer_setcb`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `@struct_evbuffer` | evbuffer для мониторинга |
| `cb` | `evbuffer_cb` | callback, вызываемая при изменении evbuffer, или NULL для удаления всех callback. |
| `cbarg` | `@` | argument, который будет предоставлен callback |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evbuffer_setcb ( struct evbuffer * buffer , evbuffer_cb cb , void * cbarg )
```

Замените все callback в evbuffer одним новым callback или удалите их.

Последующие вызовы evbuffer_setcb() заменяют callback, установленные предыдущими вызовами.  Установка callback на NULL удаляет любой ранее установленный callback.

**Результат:** 0 в случае успеха или -1 в случае ошибки.

устарела: эта function устарела, поскольку она очищает все предыдущие callback, установленные в evbuffer, что может привести к путанице в поведении, если несколько частей кода хотят добавить свои собственные callback в buffer.  Вместо этого используйте evbuffer_add(), evbuffer_del(),  и evbuffer_setflags() для управления собственными callback evbuffer, не мешая callback, установленным другими.

**Форма вызова [`evbuffer_setcb`](../net.lm2#L12677):**

```lm2
net\event\libevent\evbuffer_setcb(input_buffer input_cb input_cbarg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [buffer.c:3317](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-3317)

Источник: [buffer_compat.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer_compat.h#L75) · [buffer_compat.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer_compat.h#L96)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_c21ce1dd972764a5"></a>
## `evbuffer_unfreeze`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `@struct_evbuffer` | buffer для размораживания |
| `at_front` | `int` | Если это правда, мы размораживаем переднюю часть buffer.  Если false, мы размораживаем заднюю часть. |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evbuffer_unfreeze ( struct evbuffer * buf , int at_front )
```

Повторно включите вызовы, которые изменяют evbuffer.

**Результат:** 0 в случае успеха, -1 в случае неудачи.

**Форма вызова [`evbuffer_unfreeze`](../net.lm2#L12761):**

```lm2
net\event\libevent\evbuffer_unfreeze(input_buf input_at_front)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [buffer.c:3418](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-3418)

Источник: [buffer.h:1035](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L1035) · [buffer.h:1044](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L1044)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_63bb26fa61d84ce3"></a>
## `evbuffer_unlock`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `@struct_evbuffer` | Расширяемый байтовый буфер для сетевого ввода-вывода. † |

```c
EVENT2_EXPORT_SYMBOL void evbuffer_unlock ( struct evbuffer * buf )
```

Снимите lock evbuffer. Не имеет никакого эффекта, если lock не была включена с помощью evbuffer_enable_locking.

**Нативный результат:** `void`.

**Форма вызова [`evbuffer_unlock`](../net.lm2#L15905):**

```lm2
net\event\libevent\evbuffer_unlock(input_buf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [buffer.c:601](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-601)

Источник: [buffer.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L183) · [buffer.h:188](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L188)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_592aa37cf267c117"></a>
## `evbuffer_write`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `@struct_evbuffer` | evbuffer будет записан и очищен |
| `fd` | `evutil_socket_t` | file descriptor, в который нужно записать |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evbuffer_write ( struct evbuffer * buffer , evutil_socket_t fd )
```

Запишите содержимое evbuffer в file descriptor.

Евбуфер будет опустошен после успешной записи byte.

**Результат:** количество записанных byte или -1, если произошла ошибка

см.: evbuffer_read()

**Форма вызова [`evbuffer_write`](../net.lm2#L12691):**

```lm2
net\event\libevent\evbuffer_write(input_buffer input_fd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [buffer.c:2577](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-2577)

Источник: [buffer.h:695](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L695) · [buffer.h:706](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L706)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_5fc51324cb92d00d"></a>
## `evbuffer_write_atmost`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `@struct_evbuffer` | evbuffer будет записан и очищен |
| `fd` | `evutil_socket_t` | file descriptor, в который нужно записать |
| `howmuch` | `ev_ssize_t` | максимально допустимое количество byte для записи или -1, чтобы записать как можно больше byte. |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evbuffer_write_atmost ( struct evbuffer * buffer , evutil_socket_t fd , ev_ssize_t howmuch )
```

Запишите часть содержимого evbuffer в file descriptor.

Евбуфер будет опустошен после успешной записи byte.

**Результат:** количество записанных byte или -1, если произошла ошибка

см.: evbuffer_read()

**Форма вызова [`evbuffer_write_atmost`](../net.lm2#L12707):**

```lm2
net\event\libevent\evbuffer_write_atmost(input_buffer input_fd input_howmuch)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [buffer.c:2529](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fbuffer.c&lang=ru#line-2529)

Источник: [buffer.h:708](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L708) · [buffer.h:721](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/buffer.h#L721)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_9dbdf34711134aa9"></a>
## `evconnlistener_disable`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `lev` | `@struct_evconnlistener` | Объект прослушивания и приёма входящих сетевых соединений. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evconnlistener_disable ( struct evconnlistener * lev )
```

Прекратите прослушивание соединений на evconnlistener.

**Нативный результат:** `int`.

**Форма вызова [`evconnlistener_disable`](../net.lm2#L15990):**

```lm2
net\event\libevent\evconnlistener_disable(input_lev)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [listener.c:307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Flistener.c&lang=ru#line-307)

Источник: [listener.h:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/listener.h#L163) · [listener.h:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/listener.h#L167)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_b5d470def06317ef"></a>
## `evconnlistener_enable`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `lev` | `@struct_evconnlistener` | Объект прослушивания и приёма входящих сетевых соединений. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evconnlistener_enable ( struct evconnlistener * lev )
```

Повторно включите evconnlistener, который был отключен.

**Нативный результат:** `int`.

**Форма вызова [`evconnlistener_enable`](../net.lm2#L15996):**

```lm2
net\event\libevent\evconnlistener_enable(input_lev)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [listener.c:293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Flistener.c&lang=ru#line-293)

Источник: [listener.h:158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/listener.h#L158) · [listener.h:162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/listener.h#L162)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_bd4cc8834e9ca45a"></a>
## `evconnlistener_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `lev` | `@struct_evconnlistener` | Объект прослушивания и приёма входящих сетевых соединений. † |

```c
EVENT2_EXPORT_SYMBOL void evconnlistener_free ( struct evconnlistener * lev )
```

Отключите и освободите evconnlistener.

**Нативный результат:** `void`.

**Форма вызова [`evconnlistener_free`](../net.lm2#L16015):**

```lm2
net\event\libevent\evconnlistener_free(input_lev)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [listener.c:270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Flistener.c&lang=ru#line-270)

Источник: [listener.h:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/listener.h#L153) · [listener.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/listener.h#L157)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_7194d1849c432b97"></a>
## `evconnlistener_get_base`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `lev` | `@struct_evconnlistener` | Объект прослушивания и приёма входящих сетевых соединений. † |

**Тип результата LMX:** `@struct_event_base`.

```c
EVENT2_EXPORT_SYMBOL struct event_base * evconnlistener_get_base ( struct evconnlistener * lev )
```

Возвращает связанный с evconnlistener event_base.

**Нативный результат:** `struct event_base *`.

**Форма вызова [`evconnlistener_get_base`](../net.lm2#L16006):**

```lm2
net\event\libevent\evconnlistener_get_base(input_lev)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [listener.c:352](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Flistener.c&lang=ru#line-352)

Источник: [listener.h:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/listener.h#L169) · [listener.h:171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/listener.h#L171)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_ce52c2ea240c76f3"></a>
## `evconnlistener_get_fd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `lev` | `@struct_evconnlistener` | Объект прослушивания и приёма входящих сетевых соединений. † |

**Тип результата LMX:** `evutil_socket_t`.

```c
EVENT2_EXPORT_SYMBOL evutil_socket_t evconnlistener_get_fd ( struct evconnlistener * lev )
```

Возвращает socket, который прослушивает evconnlistner.

**Нативный результат:** `evutil_socket_t`.

**Форма вызова [`evconnlistener_get_fd`](../net.lm2#L15980):**

```lm2
net\event\libevent\evconnlistener_get_fd(input_lev)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [listener.c:334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Flistener.c&lang=ru#line-334)

Источник: [listener.h:173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/listener.h#L173) · [listener.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/listener.h#L175)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_73d6553b008a99e0"></a>
## `evconnlistener_new`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `base` | `@struct_event_base` | База событий, с которой можно связать прослушиватель. |
| `cb` | `evconnlistener_cb` | callback, который будет вызываться при поступлении нового соединения.  Если callback — NULL, прослушиватель будет считаться отключенным до тех пор, пока callback не будет установлен. |
| `ptr` | `@` | Предоставленный пользователем pointer для callback. |
| `flags` | `uint` | Любое количество flag LEV_OPT_*. |
| `backlog` | `int` | Передается в вызов Listen() для определения длины допустимого отставания соединения.  Установите значение -1 для разумного значения по умолчанию. Установите значение 0, если socket уже прослушивает. |
| `fd` | `evutil_socket_t` | file descriptor для прослушивания.  Это должен быть неблокирующий file descriptor, и он уже должен быть привязан к соответствующему порту и адресу. |

**Тип результата LMX:** `@struct_evconnlistener`.

```c
EVENT2_EXPORT_SYMBOL struct evconnlistener * evconnlistener_new ( struct event_base * base , evconnlistener_cb cb , void * ptr , unsigned flags , int backlog , evutil_socket_t fd )
```

Выделите новый object evconnlistener для прослушивания входящих соединений TCP по заданному file descriptor.

**Нативный результат:** `struct evconnlistener *`.

**Форма вызова [`evconnlistener_new`](../net.lm2#L13525):**

```lm2
net\event\libevent\evconnlistener_new(input_base input_cb input_ptr input_flags input_backlog input_fd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [listener.c:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Flistener.c&lang=ru#line-157)

Источник: [listener.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/listener.h#L113) · [listener.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/listener.h#L131)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_27184447febf8ebe"></a>
## `evconnlistener_new_bind`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `base` | `@struct_event_base` | База событий, с которой можно связать прослушиватель. |
| `cb` | `evconnlistener_cb` | callback, который будет вызываться при поступлении нового соединения. Если callback — NULL, прослушиватель будет считаться отключенным до тех пор, пока callback не будет установлен. |
| `ptr` | `@` | Предоставленный пользователем pointer для callback. |
| `flags` | `uint` | Любое количество flag LEV_OPT_*. |
| `backlog` | `int` | Передается в вызов Listen() для определения длины допустимого отставания соединения.  Установите значение -1 для разумного значения по умолчанию. |
| `sa` | `@const_struct_sockaddr` | Локальный адрес сокета для приёма входящих соединений. † |
| `socklen` | `int` | Длина адреса. |

**Тип результата LMX:** `@struct_evconnlistener`.

```c
EVENT2_EXPORT_SYMBOL struct evconnlistener * evconnlistener_new_bind ( struct event_base * base , evconnlistener_cb cb , void * ptr , unsigned flags , int backlog , const struct sockaddr * sa , int socklen )
```

Выделите новый object evconnlistener для прослушивания входящих соединений TCP по заданному адресу.

**Нативный результат:** `struct evconnlistener *`.

**Форма вызова [`evconnlistener_new_bind`](../net.lm2#L13550):**

```lm2
net\event\libevent\evconnlistener_new_bind(input_base input_cb input_ptr input_flags input_backlog input_sa input_socklen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [listener.c:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Flistener.c&lang=ru#line-211)

Источник: [listener.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/listener.h#L134) · [listener.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/listener.h#L150)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_80573c199290c681"></a>
## `evconnlistener_set_cb`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `lev` | `@struct_evconnlistener` | Объект прослушивания и приёма входящих сетевых соединений. † |
| `cb` | `evconnlistener_cb` | Обработчик каждого вновь принятого соединения. † |
| `arg` | `@` | Контекст приложения для обработчика приёма соединения. † |

```c
EVENT2_EXPORT_SYMBOL void evconnlistener_set_cb ( struct evconnlistener * lev , evconnlistener_cb cb , void * arg )
```

Измените callback прослушивателя на cb, а его user_data на arg.

**Нативный результат:** `void`.

**Форма вызова [`evconnlistener_set_cb`](../net.lm2#L13109):**

```lm2
net\event\libevent\evconnlistener_set_cb(input_lev input_cb input_arg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [listener.c:370](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Flistener.c&lang=ru#line-370)

Источник: [listener.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/listener.h#L177) · [listener.h:180](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/listener.h#L180)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_a43d430d05ffdc5e"></a>
## `evconnlistener_set_error_cb`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `lev` | `@struct_evconnlistener` | Объект прослушивания и приёма входящих сетевых соединений. † |
| `errorcb` | `evconnlistener_errorcb` | Обработчик уведомления об ошибках слушателя соединений. † |

```c
EVENT2_EXPORT_SYMBOL void evconnlistener_set_error_cb ( struct evconnlistener * lev , evconnlistener_errorcb errorcb )
```

Установите callback ошибки evconnlistener.

**Нативный результат:** `void`.

**Форма вызова [`evconnlistener_set_error_cb`](../net.lm2#L13121):**

```lm2
net\event\libevent\evconnlistener_set_error_cb(input_lev input_errorcb)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [listener.c:385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Flistener.c&lang=ru#line-385)

Источник: [listener.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/listener.h#L183) · [listener.h:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/listener.h#L185)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_8fa483fc2c17b195"></a>
## `evdns_add_server_port`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `socket` | `evutil_socket_t` | Сокет UDP, на котором DNS-сервер принимает запросы. † |
| `flags` | `int` | Флаги настройки DNS-сервера или записи, определённые для этой операции DNS в libevent. † |
| `callback` | `evdns_request_callback_fn_type` | Обработчик DNS-запросов, полученных серверным сокетом. † |
| `user_data` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

**Тип результата LMX:** `@struct_evdns_server_port`.

```c
EVENT2_EXPORT_SYMBOL struct evdns_server_port * evdns_add_server_port ( evutil_socket_t socket , int flags , evdns_request_callback_fn_type callback , void * user_data )
```

Как evdns_server_new_with_base.

**Нативный результат:** `struct evdns_server_port *`.

устарела: эта function устарела, поскольку она не позволяет вызывающему объекту указать, какой even_base он использует.  Рекомендуемая function — evdns_add_server_port_with_base().

**Форма вызова [`evdns_add_server_port`](../net.lm2#L11442):**

```lm2
net\event\libevent\evdns_add_server_port(input_socket input_flags input_callback input_user_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evdns.c:1757](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-1757)

Источник: [dns_compat.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L335) · [dns_compat.h:345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L345)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_799f57d505f061f5"></a>
## `evdns_add_server_port_with_base`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `base` | `@struct_event_base` | База событий для обработки событий для порта сервера. |
| `socket` | `evutil_socket_t` | socket UDP для приема запросов DNS. |
| `flags` | `int` | Пока всегда 0. |
| `callback` | `evdns_request_callback_fn_type` | function, вызываемая всякий раз, когда мы получаем запрос DNS в socket. |
| `user_data` | `@` | Данные для передачи в callback. |

**Тип результата LMX:** `@struct_evdns_server_port`.

```c
EVENT2_EXPORT_SYMBOL struct evdns_server_port * evdns_add_server_port_with_base ( struct event_base * base , evutil_socket_t socket , int flags , evdns_request_callback_fn_type callback , void * user_data )
```

Создайте новый порт сервера DNS.

экспортированная function

**Результат:** structure evdns_server_port для этого порта сервера или NULL, если произошла ошибка.

**Форма вызова [`evdns_add_server_port_with_base`](../net.lm2#L13605):**

```lm2
net\event\libevent\evdns_add_server_port_with_base(input_base input_socket input_flags input_callback input_user_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evdns.c:1726](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-1726)

Источник: [evdns.c:1724](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evdns.c#L1724) · [dns.h:643](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L643) · [dns.h:655](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L655)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_006dd407b75d3f05"></a>
## `evdns_base_clear_host_addresses`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `base` | `@struct_evdns_base` | Контекст асинхронного разрешения DNS-имён. † |

```c
EVENT2_EXPORT_SYMBOL void evdns_base_clear_host_addresses ( struct evdns_base * base )
```

Удалите все записи хостов, которые были загружены в event_base через evdns_base_load_hosts или через event_base_resolv_conf_parse.

**Нативный результат:** `void`.

**Форма вызова [`evdns_base_clear_host_addresses`](../net.lm2#L16062):**

```lm2
net\event\libevent\evdns_base_clear_host_addresses(input_base)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evdns.c:4173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-4173)

Источник: [dns.h:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L276) · [dns.h:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L283)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_d945bf513b071b85"></a>
## `evdns_base_clear_nameservers_and_suspend`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `base` | `@struct_evdns_base` | evdns_base, к которому можно применить эту операцию |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evdns_base_clear_nameservers_and_suspend ( struct evdns_base * base )
```

Удалите все настроенные серверы имен и приостановите все ожидающие разрешения.

Resolves не обязательно будет повторяться до тех пор, пока не будет вызван evdns_base_resume().

экспортированная function

**Результат:** 0 в случае успеха или -1 в случае ошибки.

см.: evdns_base_resume()

**Форма вызова [`evdns_base_clear_nameservers_and_suspend`](../net.lm2#L16038):**

```lm2
net\event\libevent\evdns_base_clear_nameservers_and_suspend(input_base)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evdns.c:2416](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-2416)

Источник: [evdns.c:2414](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evdns.c#L2414) · [dns.h:325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L325) · [dns.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L335)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_e1fe4c94a7706979"></a>
## `evdns_base_config_windows_nameservers`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@struct_evdns_base` | Контекст асинхронного разрешения DNS-имён. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evdns_base_config_windows_nameservers ( struct evdns_base * )
```

Получите информацию о сервере имен с помощью Windows API.

Попытайтесь настроить набор серверов имен на основе настроек платформы на хосте win32.  Предпочтительно пытается использовать GetNetworkParams; если это не помогает, ищет в реестре.

**Результат:** 0 в случае успеха или -1 в случае ошибки.

см.: evdns_resolv_conf_parse()

**Форма вызова [`evdns_base_config_windows_nameservers`](../net.lm2#L16027):**

```lm2
net\event\libevent\evdns_base_config_windows_nameservers(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evdns.c:3928](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-3928)

Источник: [dns.h:515](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L515) · [dns.h:526](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L526) · [evdns.c:3928](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evdns.c#L3928)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_34eb19bbe7fc2b7f"></a>
## `evdns_base_count_nameservers`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `base` | `@struct_evdns_base` | evdns_base, к которому можно применить эту операцию |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evdns_base_count_nameservers ( struct evdns_base * base )
```

Получите количество настроенных серверов имен.

Это возвращает количество настроенных серверов имен (не обязательно количество работающих серверов имен).  Это полезно для double-проверки успешности наших вызовов различных function конфигурации сервера имен.

экспортированная function

**Результат:** количество настроенных серверов имен

см.: evdns_base_nameserver_add()

**Форма вызова [`evdns_base_count_nameservers`](../net.lm2#L16045):**

```lm2
net\event\libevent\evdns_base_count_nameservers(input_base)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evdns.c:2390](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-2390)

Источник: [evdns.c:2388](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evdns.c#L2388) · [dns.h:310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L310) · [dns.h:323](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L323)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_5c3183154252f58f"></a>
## `evdns_base_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `base` | `@struct_evdns_base` | Контекст асинхронного разрешения DNS-имён. † |
| `fail_requests` | `int` | если ноль, активные запросы будут прерваны; если ненулевое значение, активные запросы вернут DNS_ERR_SHUTDOWN. |

```c
EVENT2_EXPORT_SYMBOL void evdns_base_free ( struct evdns_base * base , int fail_requests )
```

Завершите работу асинхронного преобразователя DNS и завершите все активные запросы.

Если опция 'fail_requests' включена, все активные запросы будут возвращать пустой результат с flag ошибки, установленным на DNS_ERR_SHUTDOWN. В противном случае запросы будут автоматически отброшены.

**Нативный результат:** `void`.

см.: evdns_base_new()

**Форма вызова [`evdns_base_free`](../net.lm2#L13251):**

```lm2
net\event\libevent\evdns_base_free(input_base input_fail_requests)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evdns.c:4166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-4166)

Источник: [dns.h:261](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L261) · [dns.h:274](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L274)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_5cc04eb8f8ad92bb"></a>
## `evdns_base_get_nameserver_addr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `base` | `@struct_evdns_base` | evdns_base для проверки. |
| `idx` | `int` | index сервера имен, адрес которого требуется получить. |
| `sa` | `@struct_sockaddr` | Место для получения адреса сервера. |
| `len` | `ev_socklen_t` | Количество byte, доступных в sa. |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evdns_base_get_nameserver_addr ( struct evdns_base * base , int idx , struct sockaddr * sa , ev_socklen_t len )
```

Получите адрес настроенного сервера имен 'idx'th.

**Результат:** количество byte, записанных в sa в случае успеха.  В случае ошибки возвращает -1, если idx больше количества настроенных серверов имен, или значение больше 'len', если len недостаточно велико.

**Форма вызова [`evdns_base_get_nameserver_addr`](../net.lm2#L13287):**

```lm2
net\event\libevent\evdns_base_get_nameserver_addr(input_base input_idx input_sa input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evdns.c:2691](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-2691)

Источник: [dns.h:731](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L731) · [dns.h:744](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L744)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_4fade54cf054025b"></a>
## `evdns_base_load_hosts`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `base` | `@struct_evdns_base` | Контекст асинхронного разрешения DNS-имён. † |
| `hosts_fname` | `const_char_ptr` | Путь локального файла hosts для загрузки соответствий имён и адресов. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evdns_base_load_hosts ( struct evdns_base * base , const char * hosts_fname )
```

Загрузите файл в стиле /etc/hosts из 'hosts_fname' в 'base'.

Если hosts_fname — это NULL, добавьте минимум записей для localhost и ничего больше.

Обратите внимание, что только evdns_getaddrinfo использует записи /etc/hosts.

Эта function не заменяет ранее загруженные записи хостов; для этого сначала позвоните по evdns_base_clear_host_addresses.

Возвращает 0 в случае успеха и отрицательный результат в случае неудачи.

**Нативный результат:** `int`.

**Форма вызова [`evdns_base_load_hosts`](../net.lm2#L13145):**

```lm2
net\event\libevent\evdns_base_load_hosts(input_base input_hosts_fname)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evdns.c:4289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-4289)

Источник: [dns.h:498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L498) · [dns.h:512](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L512)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_cf5d9cd26e0346cc"></a>
## `evdns_base_nameserver_add`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `base` | `@struct_evdns_base` | evdns_base, к которому нужно добавить сервер имен |
| `address` | `ulong` | адрес IP в сетевом byte order |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evdns_base_nameserver_add ( struct evdns_base * base , unsigned long int address )
```

Добавьте сервер имен.

Адрес должен быть адресом IPv4 в сетевом byte order.
type адреса выбирается таким, чтобы он соответствовал экспортированной function in_addr.s_addr.

.

**Результат:** 0 в случае успеха или -1 в случае ошибки.

см.: evdns_base_nameserver_ip_add()

**Форма вызова [`evdns_base_nameserver_add`](../net.lm2#L13370):**

```lm2
net\event\libevent\evdns_base_nameserver_add(input_base input_address)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evdns.c:2605](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-2605)

Источник: [evdns.c:2603](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evdns.c#L2603) · [dns.h:295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L295) · [dns.h:307](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L307)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_3824488bd37c7c83"></a>
## `evdns_base_nameserver_ip_add`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `base` | `@struct_evdns_base` | evdns_base, к которому можно применить эту операцию |
| `ip_as_string` | `const_char_ptr` | Текстовый IP-адрес DNS-сервера с необязательным явным портом. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evdns_base_nameserver_ip_add ( struct evdns_base * base , const char * ip_as_string )
```

Добавьте сервер имен по строковому адресу.

Эта function анализирует адрес IPv4 или IPv6 из string и добавляет его в качестве сервера имен.  Он поддерживает следующие format:
- [IPv6Address]:port
- [IPv6Address]
- IPv6Address
- IPv4Address:port
- IPv4Address

Если порт не указан, по умолчанию используется 53.

экспортированная function

**Результат:** 0 в случае успеха или -1 в случае ошибки.

см.: evdns_base_nameserver_add()

**Форма вызова [`evdns_base_nameserver_ip_add`](../net.lm2#L13158):**

```lm2
net\event\libevent\evdns_base_nameserver_ip_add(input_base input_ip_as_string)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evdns.c:2650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-2650)

Источник: [evdns.c:2648](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evdns.c#L2648) · [dns.h:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L351) · [dns.h:369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L369)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_7f24a65f8ff2e9d7"></a>
## `evdns_base_nameserver_sockaddr_add`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `base` | `@struct_evdns_base` | Контекст асинхронного разрешения DNS-имён. † |
| `sa` | `@const_struct_sockaddr` | Адрес сокета DNS-сервера для добавления в резолвер. † |
| `len` | `ev_socklen_t` | Размер структуры адреса сокета DNS-сервера в байтах. † |
| `flags` | `uint` | Флаги настройки DNS-сервера или записи, определённые для этой операции DNS в libevent. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evdns_base_nameserver_sockaddr_add ( struct evdns_base * base , const struct sockaddr * sa , ev_socklen_t len , unsigned flags )
```

Добавьте сервер имен с помощью sockaddr.

**Нативный результат:** `int`.

**Форма вызова [`evdns_base_nameserver_sockaddr_add`](../net.lm2#L13344):**

```lm2
net\event\libevent\evdns_base_nameserver_sockaddr_add(input_base input_sa input_len input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evdns.c:2679](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-2679)

Источник: [dns.h:372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L372) · [dns.h:377](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L377)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_1bcfab65d6580d34"></a>
## `evdns_base_new`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `event_base` | `@struct_event_base` | база событий для связи DNS-клиента с |
| `initialize_nameservers` | `int` | Признак загрузки системных настроек DNS-серверов при создании базы DNS. † |

**Тип результата LMX:** `@struct_evdns_base`.

```c
EVENT2_EXPORT_SYMBOL struct evdns_base * evdns_base_new ( struct event_base * event_base , int initialize_nameservers )
```

Инициализируйте асинхронную библиотеку DNS.

Эта function инициализирует поддержку неблокирующего разрешения имен путем вызова evdns_resolv_conf_parse() в UNIX и evdns_config_windows_nameservers() в Windows.

**Результат:** object evdns_base в случае успеха или NULL в случае возникновения ошибки.

см.: evdns_base_free()

**Форма вызова [`evdns_base_new`](../net.lm2#L13727):**

```lm2
net\event\libevent\evdns_base_new(input_event_base input_initialize_nameservers)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evdns.c:3966](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-3966)

Источник: [dns.h:244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L244) · [dns.h:258](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L258)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_9ab972531dc51df6"></a>
## `evdns_base_resolv_conf_parse`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `base` | `@struct_evdns_base` | evdns_base, к которому можно применить эту операцию |
| `flags` | `int` | любой из DNS_OPTION_NAMESERVERS\|DNS_OPTION_SEARCH\|DNS_OPTION_MISC\| DNS_OPTION_HOSTSFILE\|DNS_OPTIONS_ALL\|DNS_OPTION_NAMESERVERS_NO_DEFAULT |
| `filename` | `const_char_ptr_const` | путь к файлу resolv.conf |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evdns_base_resolv_conf_parse ( struct evdns_base * base , int flags , const char * const filename )
```

Разберите файл resolv.conf.

parameter 'flags' определяет, какая информация анализируется из файла resolv.conf. format этого файла см. на странице руководства resolv.conf.

Следующие директивы не анализируются из файла: sortlist, Rotate, no-check-names, inet6, debug.

Если эта function обнаруживает ошибку, возможные return value: 1 = не удалось открыть файл, 2 = не удалось выполнить статистику файла, 3 = файл слишком большой, 4 = недостаточно memory, 5 = короткое чтение из файла, 6 = в списке нет серверов имен. файл

5 короткое чтение из файла

**Результат:** 0 в случае успеха или различные положительные error code в случае возникновения ошибки (см. выше).

см.: resolv.conf(3), evdns_config_windows_nameservers()

**Форма вызова [`evdns_base_resolv_conf_parse`](../net.lm2#L13268):**

```lm2
net\event\libevent\evdns_base_resolv_conf_parse(input_base input_flags input_filename)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evdns.c:3632](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-3632)

Источник: [evdns.c:3630](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evdns.c#L3630) · [dns.h:473](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L473) · [dns.h:496](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L496)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_02cc02a7111188e2"></a>
## `evdns_base_resolve_ipv4`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `base` | `@struct_evdns_base` | evdns_base, к которому можно применить эту операцию |
| `name` | `const_char_ptr` | имя хоста DNS |
| `flags` | `int` | либо 0, либо DNS_QUERY_NO_SEARCH, чтобы отключить поиск по этому запросу. |
| `callback` | `evdns_callback_type` | callback, вызываемая после завершения запроса |
| `ptr` | `@` | argument для передачи в callback |

**Тип результата LMX:** `@struct_evdns_request`.

```c
EVENT2_EXPORT_SYMBOL struct evdns_request * evdns_base_resolve_ipv4 ( struct evdns_base * base , const char * name , int flags , evdns_callback_type callback , void * ptr )
```

Найдите record A для заданного имени.

экспортированная function

**Результат:** object evdns_request в случае успеха или NULL в случае возникновения ошибки.

см.: evdns_resolve_ipv6(), evdns_resolve_reverse(), evdns_resolve_reverse_ipv6(), evdns_cancel_request()

**Форма вызова [`evdns_base_resolve_ipv4`](../net.lm2#L13215):**

```lm2
net\event\libevent\evdns_base_resolve_ipv4(input_base input_name input_flags input_callback input_ptr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evdns.c:2918](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-2918)

Источник: [evdns.c:2916](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evdns.c#L2916) · [dns.h:382](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L382) · [dns.h:394](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L394)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_fbac7dc5f8b88385"></a>
## `evdns_base_resolve_ipv6`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `base` | `@struct_evdns_base` | evdns_base, к которому можно применить эту операцию |
| `name` | `const_char_ptr` | имя хоста DNS |
| `flags` | `int` | либо 0, либо DNS_QUERY_NO_SEARCH, чтобы отключить поиск по этому запросу. |
| `callback` | `evdns_callback_type` | callback, вызываемая после завершения запроса |
| `ptr` | `@` | argument для передачи в callback |

**Тип результата LMX:** `@struct_evdns_request`.

```c
EVENT2_EXPORT_SYMBOL struct evdns_request * evdns_base_resolve_ipv6 ( struct evdns_base * base , const char * name , int flags , evdns_callback_type callback , void * ptr )
```

Найдите record AAAA по заданному имени.

экспортированная function

**Результат:** object evdns_request в случае успеха или NULL в случае возникновения ошибки.

см.: evdns_resolve_ipv4(), evdns_resolve_reverse(), evdns_resolve_reverse_ipv6(), evdns_cancel_request()

**Форма вызова [`evdns_base_resolve_ipv6`](../net.lm2#L13226):**

```lm2
net\event\libevent\evdns_base_resolve_ipv6(input_base input_name input_flags input_callback input_ptr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evdns.c:2955](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-2955)

Источник: [evdns.c:2953](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evdns.c#L2953) · [dns.h:396](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L396) · [dns.h:408](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L408)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_8eddfd2058a04b44"></a>
## `evdns_base_resolve_reverse`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `base` | `@struct_evdns_base` | evdns_base, к которому можно применить эту операцию |
| `in` | `@const_struct_in_addr` | IPv4-адрес |
| `flags` | `int` | либо 0, либо DNS_QUERY_NO_SEARCH, чтобы отключить поиск по этому запросу. |
| `callback` | `evdns_callback_type` | callback, вызываемая после завершения запроса |
| `ptr` | `@` | argument для передачи в callback |

**Тип результата LMX:** `@struct_evdns_request`.

```c
EVENT2_EXPORT_SYMBOL struct evdns_request * evdns_base_resolve_reverse ( struct evdns_base * base , const struct in_addr * in , int flags , evdns_callback_type callback , void * ptr )
```

Найдите record PTR для заданного адреса IP.

**Результат:** object evdns_request в случае успеха или NULL в случае возникновения ошибки.

см.: evdns_resolve_reverse_ipv6(), evdns_cancel_request()

**Форма вызова [`evdns_base_resolve_reverse`](../net.lm2#L13327):**

```lm2
net\event\libevent\evdns_base_resolve_reverse(input_base input_in input_flags input_callback input_ptr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evdns.c:2990](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-2990)

Источник: [dns.h:413](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L413) · [dns.h:425](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L425)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_225bcf2b3c13c06d"></a>
## `evdns_base_resolve_reverse_ipv6`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `base` | `@struct_evdns_base` | evdns_base, к которому можно применить эту операцию |
| `in` | `@const_struct_in6_addr` | IPv6-адрес |
| `flags` | `int` | либо 0, либо DNS_QUERY_NO_SEARCH, чтобы отключить поиск по этому запросу. |
| `callback` | `evdns_callback_type` | callback, вызываемая после завершения запроса |
| `ptr` | `@` | argument для передачи в callback |

**Тип результата LMX:** `@struct_evdns_request`.

```c
EVENT2_EXPORT_SYMBOL struct evdns_request * evdns_base_resolve_reverse_ipv6 ( struct evdns_base * base , const struct in6_addr * in , int flags , evdns_callback_type callback , void * ptr )
```

Найдите record PTR для данного адреса IPv6.

**Результат:** object evdns_request в случае успеха или NULL в случае возникновения ошибки.

см.: evdns_resolve_reverse_ipv6(), evdns_cancel_request()

**Форма вызова [`evdns_base_resolve_reverse_ipv6`](../net.lm2#L13307):**

```lm2
net\event\libevent\evdns_base_resolve_reverse_ipv6(input_base input_in input_flags input_callback input_ptr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evdns.c:3024](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-3024)

Источник: [dns.h:428](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L428) · [dns.h:440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L440)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_2b924d11610d13b9"></a>
## `evdns_base_resume`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `base` | `@struct_evdns_base` | evdns_base, к которому можно применить эту операцию |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evdns_base_resume ( struct evdns_base * base )
```

Возобновите нормальную работу и продолжайте выполнение всех приостановленных запросов на разрешение.

Повторная попытка остается в подвешенном состоянии после предыдущего вызова evdns_base_clear_nameservers_and_suspend().

экспортированная function

**Результат:** 0 в случае успеха или -1 в случае ошибки.

см.: evdns_base_clear_nameservers_and_suspend()

**Форма вызова [`evdns_base_resume`](../net.lm2#L16052):**

```lm2
net\event\libevent\evdns_base_resume(input_base)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evdns.c:2489](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-2489)

Источник: [evdns.c:2487](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evdns.c#L2487) · [dns.h:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L338) · [dns.h:349](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L349)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_46bd7f292c672611"></a>
## `evdns_base_search_add`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `base` | `@struct_evdns_base` | Контекст асинхронного разрешения DNS-имён. † |
| `domain` | `const_char_ptr` | домен, который нужно добавить в список поиска |

```c
EVENT2_EXPORT_SYMBOL void evdns_base_search_add ( struct evdns_base * base , const char * domain )
```

Добавить домен в список поисковых доменов

экспортированная function

**Нативный результат:** `void`.

**Форма вызова [`evdns_base_search_add`](../net.lm2#L13133):**

```lm2
net\event\libevent\evdns_base_search_add(input_base input_domain)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evdns.c:3175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-3175)

Источник: [evdns.c:3173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evdns.c#L3173) · [dns.h:538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L538) · [dns.h:544](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L544)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_f0510649d1dafadd"></a>
## `evdns_base_search_clear`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `base` | `@struct_evdns_base` | Контекст асинхронного разрешения DNS-имён. † |

```c
EVENT2_EXPORT_SYMBOL void evdns_base_search_clear ( struct evdns_base * base )
```

Очистите список поисковых доменов.

экспортированная function

**Нативный результат:** `void`.

**Форма вызова [`evdns_base_search_clear`](../net.lm2#L16068):**

```lm2
net\event\libevent\evdns_base_search_clear(input_base)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evdns.c:3123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-3123)

Источник: [evdns.c:3121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evdns.c#L3121) · [dns.h:531](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L531) · [dns.h:535](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L535)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_f9cdd4c5d977a792"></a>
## `evdns_base_search_ndots_set`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `base` | `@struct_evdns_base` | Контекст асинхронного разрешения DNS-имён. † |
| `ndots` | `const_int` | новый parameter ndots |

```c
EVENT2_EXPORT_SYMBOL void evdns_base_search_ndots_set ( struct evdns_base * base , const int ndots )
```

Установите parameter 'ndots' для поиска.

Устанавливает количество точек, при обнаружении которых в имени первый запрос будет без какого-либо домена поиска.

экспортированная function

**Нативный результат:** `void`.

**Форма вызова [`evdns_base_search_ndots_set`](../net.lm2#L13238):**

```lm2
net\event\libevent\evdns_base_search_ndots_set(input_base input_ndots)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evdns.c:3187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-3187)

Источник: [evdns.c:3185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evdns.c#L3185) · [dns.h:547](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L547) · [dns.h:556](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L556)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_a4c06117174516a3"></a>
## `evdns_base_set_option`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `base` | `@struct_evdns_base` | evdns_base, к которому можно применить эту операцию |
| `option` | `const_char_ptr` | имя параметра конфигурации, который нужно изменить |
| `val` | `const_char_ptr` | значение, которое нужно установить |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evdns_base_set_option ( struct evdns_base * base , const char * option , const char * val )
```

Установите значение параметра конфигурации.

Доступные на данный момент параметры конфигурации:

ndots, timeout, макс-timeout, макс-inflight, попытки, случай рандомизации, привязка, timeout начального зонда, getaddrinfo-allow-skew, so-rcvbuf, so-sndbuf.

В версиях до Libevent 2.0.3-alpha имя опции должно было заканчиваться двоеточием.

экспортированная function

**Результат:** 0 в случае успеха или -1 в случае ошибки.

**Форма вызова [`evdns_base_set_option`](../net.lm2#L13174):**

```lm2
net\event\libevent\evdns_base_set_option(input_base input_option input_val)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evdns.c:3461](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-3461)

Источник: [evdns.c:3459](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evdns.c#L3459) · [dns.h:452](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L452) · [dns.h:470](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L470)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_54500d07803e88fa"></a>
## `evdns_cancel_request`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `base` | `@struct_evdns_base` | evdns_base, который использовался для выполнения запроса |
| `req` | `@struct_evdns_request` | evdns_request, который был возвращен при вызове function разрешения. |

```c
EVENT2_EXPORT_SYMBOL void evdns_cancel_request ( struct evdns_base * base , struct evdns_request * req )
```

Отменяет ожидающий запрос разрешения DNS.

экспортированная function

**Нативный результат:** `void`.

см.: evdns_base_resolve_ipv4(), evdns_base_resolve_ipv6, evdns_base_resolve_reverse

**Форма вызова [`evdns_cancel_request`](../net.lm2#L13356):**

```lm2
net\event\libevent\evdns_cancel_request(input_base input_req)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evdns.c:2882](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-2882)

Источник: [evdns.c:2880](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evdns.c#L2880) · [dns.h:442](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L442) · [dns.h:450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L450)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_3380e5269ae40c3e"></a>
## `evdns_clear_nameservers_and_suspend`

### Аргументы

Без аргументов.

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evdns_clear_nameservers_and_suspend ( void )
```

Удалите все настроенные серверы имен и приостановите все ожидающие разрешения.

Resolves не обязательно будет повторяться до тех пор, пока не будет вызван evdns_resume().

**Результат:** 0 в случае успеха или -1 в случае ошибки.

устарела: эта function устарела, поскольку она не позволяет вызывающей стороне указать, к какому evdns_base она применяется.  Рекомендуемая function — evdns_base_clear_nameservers_and_suspend().

см.: evdns_resume()

**Форма вызова [`evdns_clear_nameservers_and_suspend`](../net.lm2#L15155):**

```lm2
net\event\libevent\evdns_clear_nameservers_and_suspend()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [evdns.c:2481](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-2481)

Источник: [dns_compat.h:137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L137) · [dns_compat.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L150)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_039eb0cadd5352fe"></a>
## `evdns_close_server_port`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `port` | `@struct_evdns_server_port` | Слушающий конец DNS-сервера с сокетом и обработчиком запросов. † |

```c
EVENT2_EXPORT_SYMBOL void evdns_close_server_port ( struct evdns_server_port * port )
```

Закройте порт сервера DNS и освободите связанные structure.

экспортированная function

**Нативный результат:** `void`.

**Форма вызова [`evdns_close_server_port`](../net.lm2#L16089):**

```lm2
net\event\libevent\evdns_close_server_port(input_port)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evdns.c:1764](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-1764)

Источник: [evdns.c:1762](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evdns.c#L1762) · [dns.h:656](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L656) · [dns.h:658](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L658)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_ee87eee98a881e67"></a>
## `evdns_config_windows_nameservers`

### Аргументы

Без аргументов.

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evdns_config_windows_nameservers ( void )
```

**Нативный результат:** `int`.

**Форма вызова [`evdns_config_windows_nameservers`](../net.lm2#L15160):**

```lm2
net\event\libevent\evdns_config_windows_nameservers()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [evdns.c:3954](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-3954)

Источник: [dns_compat.h:350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L350)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_de13133b74486fb3"></a>
## `evdns_count_nameservers`

### Аргументы

Без аргументов.

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evdns_count_nameservers ( void )
```

Получите количество настроенных серверов имен.

Это возвращает количество настроенных серверов имен (не обязательно количество работающих серверов имен).  Это полезно для double-проверки успешности наших вызовов различных function конфигурации сервера имен.

**Результат:** количество настроенных серверов имен

устарела: эта function устарела, поскольку она не позволяет вызывающей стороне указать, к какому evdns_base она применяется.  Рекомендуемая function — evdns_base_count_nameservers().

см.: evdns_nameserver_add()

**Форма вызова [`evdns_count_nameservers`](../net.lm2#L15167):**

```lm2
net\event\libevent\evdns_count_nameservers()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [evdns.c:2409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-2409)

Источник: [dns_compat.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L119) · [dns_compat.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L135)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_8cfa2f49ac4f6674"></a>
## `evdns_err_to_string`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `err` | `int` | error code DNS |

**Тип результата LMX:** `const_char_ptr`.

```c
EVENT2_EXPORT_SYMBOL const char * evdns_err_to_string ( int err )
```

Преобразуйте error code DNS в string.

**Результат:** string, содержащая объяснение error code

**Форма вызова [`evdns_err_to_string`](../net.lm2#L11131):**

```lm2
net\event\libevent\evdns_err_to_string(input_err)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evdns.c:4067](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-4067)

Источник: [dns.h:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L285) · [dns.h:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L292)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_c28b906639162a8c"></a>
## `evdns_get_global_base`

### Аргументы

Без аргументов.

**Тип результата LMX:** `@struct_evdns_base`.

```c
EVENT2_EXPORT_SYMBOL struct evdns_base * evdns_get_global_base ( void )
```

Верните глобальный evdns_base, созданный event_init() и используемый другими устаревшими function.

**Нативный результат:** `struct evdns_base *`.

устарела: эта function устарела, поскольку использование глобального evdns_base подвержено ошибкам.

**Форма вызова [`evdns_get_global_base`](../net.lm2#L15238):**

```lm2
net\event\libevent\evdns_get_global_base()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [evdns.c:383](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-383)

Источник: [dns_compat.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L74) · [dns_compat.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L82)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_cce549c09fbf80d3"></a>
## `evdns_getaddrinfo`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dns_base` | `@struct_evdns_base` | Контекст асинхронного разрешения DNS-имён. † |
| `nodename` | `const_char_ptr` | Имя узла либо числовой адрес узла для разрешения. † |
| `servname` | `const_char_ptr` | Имя сервиса либо текстовый номер порта для разрешения у запрошенного узла. † |
| `hints_in` | `@const_struct_evutil_addrinfo` | Ограничения разрешения адресов: семейство адресов, тип сокета, протокол и флаги разрешения. † |
| `cb` | `evdns_getaddrinfo_cb` | Обработчик завершённого асинхронного результата разрешения адресов. † |
| `arg` | `@` | Контекст приложения для обработчика разрешения адресов. † |

**Тип результата LMX:** `@struct_evdns_getaddrinfo_request`.

```c
EVENT2_EXPORT_SYMBOL struct evdns_getaddrinfo_request * evdns_getaddrinfo ( struct evdns_base * dns_base , const char * nodename , const char * servname , const struct evutil_addrinfo * hints_in , evdns_getaddrinfo_cb cb , void * arg )
```

Сделайте неблокирующий запрос getaddrinfo, используя dns_base в 'dns_base'.

Если мы можем ответить на запрос немедленно (с ошибкой или нет!), то мы немедленно вызываем cb и возвращаем NULL.  В противном случае мы возвращаем evdns_getaddrinfo_request и вызываем cb позже.

Когда вызывается callback, мы передаем в качестве его первого argument error code, который вернет getaddrinfo (или 0, если ошибки нет).  В качестве второго argument мы передаем найденные нами structure evutil_addrinfo (или NULL в случае ошибки).  Мы передаем 'arg' в качестве третьего argument.

Ограничения:

- flag AI_V4MAPPED и AI_ALL в настоящее время не реализованы.
- Для ai_socktype мы обрабатываем только SOCKTYPE_STREAM, SOCKTYPE_UDP,  и 0.
- Для ai_protocol мы обрабатываем только IPPROTO_TCP, IPPROTO_UDP,  и 0.

**Нативный результат:** `struct evdns_getaddrinfo_request *`.

**Форма вызова [`evdns_getaddrinfo`](../net.lm2#L13195):**

```lm2
net\event\libevent\evdns_getaddrinfo(input_dns_base input_nodename input_servname input_hints_in input_cb input_arg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evdns.c:4704](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-4704)

Источник: [dns.h:701](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L701) · [dns.h:719](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L719)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_3b87e7b31e4110b3"></a>
## `evdns_getaddrinfo_cancel`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `req` | `@struct_evdns_getaddrinfo_request` | Ожидающий асинхронный запрос разрешения имени узла и сервиса. † |

```c
EVENT2_EXPORT_SYMBOL void evdns_getaddrinfo_cancel ( struct evdns_getaddrinfo_request * req )
```

Отмените незавершенное задание evdns_getaddrinfo. Его нельзя вызывать после вызова callback getaddrinfo. Решения будут отменены, а callback будет вызван с ошибкой EVUTIL_EAI_CANCEL.

**Нативный результат:** `void`.

**Форма вызова [`evdns_getaddrinfo_cancel`](../net.lm2#L16079):**

```lm2
net\event\libevent\evdns_getaddrinfo_cancel(input_req)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evdns.c:4836](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-4836)

Источник: [dns.h:725](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L725) · [dns.h:729](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L729)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_ed1be4a534686786"></a>
## `evdns_init`

### Аргументы

Без аргументов.

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evdns_init ( void )
```

Инициализируйте асинхронную библиотеку DNS.

Эта function инициализирует поддержку неблокирующего разрешения имен путем вызова evdns_resolv_conf_parse() в UNIX и evdns_config_windows_nameservers() в Windows.

**Результат:** 0 в случае успеха или -1 в случае ошибки.

устарела: эта function устарела, поскольку она всегда использует текущую базу событий и ее легко сбить с толку многократными вызовами event_init(), поэтому она небезопасна для многопоточного использования.  Кроме того, он выделяет глобальную structure, которую может использовать только один thread. Замена — evdns_base_new().

см.: evdns_shutdown()

**Форма вызова [`evdns_init`](../net.lm2#L15174):**

```lm2
net\event\libevent\evdns_init()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [evdns.c:4055](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-4055)

Источник: [dns_compat.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L54) · [dns_compat.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L71)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_0a8e0a2dc3c013b7"></a>
## `evdns_nameserver_add`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `address` | `ulong` | адрес IP в сетевом byte order |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evdns_nameserver_add ( unsigned long int address )
```

Добавьте сервер имен.

Адрес должен быть адресом IPv4 в сетевом byte order.
type адреса выбран такой, чтобы он соответствовал in_addr.s_addr..

**Результат:** 0 в случае успеха или -1 в случае ошибки.

устарела: эта function устарела, поскольку она не позволяет вызывающей стороне указать, к какому evdns_base она применяется.  Рекомендуемая function — evdns_base_nameserver_add().

см.: evdns_nameserver_ip_add()

**Форма вызова [`evdns_nameserver_add`](../net.lm2#L16972):**

```lm2
net\event\libevent\evdns_nameserver_add(input_address)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evdns.c:2620](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-2620)

Источник: [dns_compat.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L102) · [dns_compat.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L117)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_85c60de4273b12f6"></a>
## `evdns_nameserver_ip_add`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ip_as_string` | `const_char_ptr` | Текстовый IP-адрес DNS-сервера с необязательным явным портом. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evdns_nameserver_ip_add ( const char * ip_as_string )
```

Добавьте сервер имен.

Это оборачивает function evdns_nameserver_add(), анализируя string как адрес IP и добавляя ее в качестве сервера имен.

**Результат:** 0 в случае успеха или -1 в случае ошибки.

устарела: эта function устарела, поскольку она не позволяет вызывающей стороне указать, к какому evdns_base она применяется.  Рекомендуемая function — evdns_base_nameserver_ip_add().

см.: evdns_nameserver_add()

**Форма вызова [`evdns_nameserver_ip_add`](../net.lm2#L10012):**

```lm2
net\event\libevent\evdns_nameserver_ip_add(input_ip_as_string)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evdns.c:2672](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-2672)

Источник: [dns_compat.h:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L168) · [dns_compat.h:182](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L182)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_b64b653ea7facd00"></a>
## `evdns_resolv_conf_parse`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `flags` | `int` | любой из DNS_OPTION_NAMESERVERS\|DNS_OPTION_SEARCH\|DNS_OPTION_MISC\| DNS_OPTIONS_ALL |
| `filename` | `const_char_ptr_const` | путь к файлу resolv.conf |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evdns_resolv_conf_parse ( int flags , const char * const filename )
```

Разберите файл resolv.conf.

parameter 'flags' определяет, какая информация анализируется из файла resolv.conf. format этого файла см. на странице руководства resolv.conf.

Следующие директивы не анализируются из файла: sortlist, Rotate, no-check-names, inet6, debug.

Если эта function обнаруживает ошибку, возможные return value: 1 = не удалось открыть файл, 2 = не удалось выполнить статистику файла, 3 = файл слишком большой, 4 = недостаточно memory, 5 = короткое чтение из файла, 6 = в списке нет серверов имен. файл

**Результат:** 0 в случае успеха или различные положительные error code в случае возникновения ошибки (см. выше).

устарела: эта function устарела, поскольку она не позволяет вызывающей стороне указать, к какому evdns_base она применяется.  Рекомендуемая function — evdns_base_resolv_conf_parse().

см.: resolv.conf(3), evdns_config_windows_nameservers()

**Форма вызова [`evdns_resolv_conf_parse`](../net.lm2#L11475):**

```lm2
net\event\libevent\evdns_resolv_conf_parse(input_flags input_filename)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evdns.c:3728](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-3728)

Источник: [dns_compat.h:270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L270) · [dns_compat.h:296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L296)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_040544eb9f3899d0"></a>
## `evdns_resolve_ipv4`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `name` | `const_char_ptr` | имя хоста DNS |
| `flags` | `int` | либо 0, либо DNS_QUERY_NO_SEARCH, чтобы отключить поиск по этому запросу. |
| `callback` | `evdns_callback_type` | callback, вызываемая после завершения запроса |
| `ptr` | `@` | argument для передачи в callback |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evdns_resolve_ipv4 ( const char * name , int flags , evdns_callback_type callback , void * ptr )
```

Найдите record A для заданного имени.

**Результат:** 0 в случае успеха или -1 в случае ошибки.

устарела: эта function устарела, поскольку она не позволяет вызывающей стороне указать, к какому evdns_base она применяется.  Рекомендуемая function — evdns_base_resolve_ipv4().

см.: evdns_resolve_ipv6(), evdns_resolve_reverse(), evdns_resolve_reverse_ipv6()

**Форма вызова [`evdns_resolve_ipv4`](../net.lm2#L11267):**

```lm2
net\event\libevent\evdns_resolve_ipv4(input_name input_flags input_callback input_ptr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evdns.c:2945](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-2945)

Источник: [dns_compat.h:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L184) · [dns_compat.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L199)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_e0a3d05a8394a85c"></a>
## `evdns_resolve_ipv6`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `name` | `const_char_ptr` | имя хоста DNS |
| `flags` | `int` | либо 0, либо DNS_QUERY_NO_SEARCH, чтобы отключить поиск по этому запросу. |
| `callback` | `evdns_callback_type` | callback, вызываемая после завершения запроса |
| `ptr` | `@` | argument для передачи в callback |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evdns_resolve_ipv6 ( const char * name , int flags , evdns_callback_type callback , void * ptr )
```

Найдите record AAAA по заданному имени.

**Результат:** 0 в случае успеха или -1 в случае ошибки.

см.: evdns_resolve_ipv4(), evdns_resolve_reverse(), evdns_resolve_reverse_ipv6()

**Форма вызова [`evdns_resolve_ipv6`](../net.lm2#L11277):**

```lm2
net\event\libevent\evdns_resolve_ipv6(input_name input_flags input_callback input_ptr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evdns.c:2983](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-2983)

Источник: [dns_compat.h:201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L201) · [dns_compat.h:212](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L212)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_01dc36860f7d1a5b"></a>
## `evdns_resolve_reverse`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `in` | `@const_struct_in_addr` | IPv4-адрес |
| `flags` | `int` | либо 0, либо DNS_QUERY_NO_SEARCH, чтобы отключить поиск по этому запросу. |
| `callback` | `evdns_callback_type` | callback, вызываемая после завершения запроса |
| `ptr` | `@` | argument для передачи в callback |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evdns_resolve_reverse ( const struct in_addr * in , int flags , evdns_callback_type callback , void * ptr )
```

Найдите record PTR для заданного адреса IP.

**Результат:** 0 в случае успеха или -1 в случае ошибки.

устарела: эта function устарела, поскольку она не позволяет вызывающей стороне указать, к какому evdns_base она применяется.  Рекомендуемая function — evdns_base_resolve_reverse().

см.: evdns_resolve_reverse_ipv6()

**Форма вызова [`evdns_resolve_reverse`](../net.lm2#L11780):**

```lm2
net\event\libevent\evdns_resolve_reverse(input_in input_flags input_callback input_ptr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evdns.c:3018](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-3018)

Источник: [dns_compat.h:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L217) · [dns_compat.h:232](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L232)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_9fb0ad58aaf8746d"></a>
## `evdns_resolve_reverse_ipv6`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `in` | `@const_struct_in6_addr` | IPv6-адрес |
| `flags` | `int` | либо 0, либо DNS_QUERY_NO_SEARCH, чтобы отключить поиск по этому запросу. |
| `callback` | `evdns_callback_type` | callback, вызываемая после завершения запроса |
| `ptr` | `@` | argument для передачи в callback |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evdns_resolve_reverse_ipv6 ( const struct in6_addr * in , int flags , evdns_callback_type callback , void * ptr )
```

Найдите record PTR для данного адреса IPv6.

**Результат:** 0 в случае успеха или -1 в случае ошибки.

устарела: эта function устарела, поскольку она не позволяет вызывающей стороне указать, к какому evdns_base она применяется.  Рекомендуемая function — evdns_base_resolve_reverse_ipv6().

см.: evdns_resolve_reverse_ipv6()

**Форма вызова [`evdns_resolve_reverse_ipv6`](../net.lm2#L11762):**

```lm2
net\event\libevent\evdns_resolve_reverse_ipv6(input_in input_flags input_callback input_ptr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evdns.c:3058](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-3058)

Источник: [dns_compat.h:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L234) · [dns_compat.h:249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L249)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_981755167c6bbbd1"></a>
## `evdns_resume`

### Аргументы

Без аргументов.

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evdns_resume ( void )
```

Возобновите нормальную работу и продолжайте выполнение всех приостановленных запросов на разрешение.

Повторная попытка остается в подвешенном состоянии после предыдущего вызова evdns_clear_nameservers_and_suspend().

**Результат:** 0 в случае успеха или -1 в случае ошибки.

устарела: эта function устарела, поскольку она не позволяет вызывающей стороне указать, к какому evdns_base она применяется.  Рекомендуемая function — evdns_base_resume().

см.: evdns_clear_nameservers_and_suspend()

**Форма вызова [`evdns_resume`](../net.lm2#L15181):**

```lm2
net\event\libevent\evdns_resume()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [evdns.c:2499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-2499)

Источник: [dns_compat.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L152) · [dns_compat.h:166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L166)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_eb6a83188878671b"></a>
## `evdns_search_add`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `domain` | `const_char_ptr` | домен, который нужно добавить в список поиска |

```c
EVENT2_EXPORT_SYMBOL void evdns_search_add ( const char * domain )
```

Добавить домен в список поисковых доменов

**Нативный результат:** `void`.

устарела: эта function устарела, поскольку она не позволяет вызывающей стороне указать, к какому evdns_base она применяется.  Рекомендуемая function — evdns_base_search_add().

**Форма вызова [`evdns_search_add`](../net.lm2#L9990):**

```lm2
net\event\libevent\evdns_search_add(input_domain)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evdns.c:3181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-3181)

Источник: [dns_compat.h:308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L308) · [dns_compat.h:318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L318)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_afe93db6ce0b69e1"></a>
## `evdns_search_clear`

### Аргументы

Без аргументов.

```c
EVENT2_EXPORT_SYMBOL void evdns_search_clear ( void )
```

Очистите список поисковых доменов.

**Нативный результат:** `void`.

устарела: эта function устарела, поскольку она не позволяет вызывающей стороне указать, к какому evdns_base она применяется.  Рекомендуемая function — evdns_base_search_clear().

**Форма вызова [`evdns_search_clear`](../net.lm2#L15309):**

```lm2
net\event\libevent\evdns_search_clear()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [evdns.c:3131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-3131)

Источник: [dns_compat.h:298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L298) · [dns_compat.h:306](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L306)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_f2e3f52ddc9703a3"></a>
## `evdns_search_ndots_set`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ndots` | `const_int` | новый parameter ndots |

```c
EVENT2_EXPORT_SYMBOL void evdns_search_ndots_set ( const int ndots )
```

Установите parameter 'ndots' для поиска.

Устанавливает количество точек, при обнаружении которых в имени первый запрос будет без какого-либо домена поиска.

**Нативный результат:** `void`.

устарела: эта function устарела, поскольку она не позволяет вызывающей стороне указать, к какому evdns_base она применяется.  Рекомендуемая function — evdns_base_search_ndots_set().

**Форма вызова [`evdns_search_ndots_set`](../net.lm2#L10071):**

```lm2
net\event\libevent\evdns_search_ndots_set(input_ndots)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evdns.c:3195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-3195)

Источник: [dns_compat.h:320](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L320) · [dns_compat.h:333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L333)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_381cc6042d1846c0"></a>
## `evdns_server_request_add_a_reply`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `req` | `@struct_evdns_server_request` | Входящий DNS-запрос, обрабатываемый серверным обработчиком. † |
| `name` | `const_char_ptr` | DNS-имя владельца записи ответа. † |
| `n` | `int` | Число IP-адресов в DNS-ответе. † |
| `addrs` | `const_void_ptr` | Массив двоичных адресов IPv4/IPv6, возвращаемых в DNS-ответе. † |
| `ttl` | `int` | Время жизни в секундах, присоединяемое к записи DNS-ответа. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evdns_server_request_add_a_reply ( struct evdns_server_request * req , const char * name , int n , const void * addrs , int ttl )
```

экспортированная function

**Нативный результат:** `int`.

**Форма вызова [`evdns_server_request_add_a_reply`](../net.lm2#L13406):**

```lm2
net\event\libevent\evdns_server_request_add_a_reply(input_req input_name input_n input_addrs input_ttl)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evdns.c:1851](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-1851)

Источник: [evdns.c:1849](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evdns.c#L1849) · [dns.h:671](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L671)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_2e5760c67a7bafc9"></a>
## `evdns_server_request_add_aaaa_reply`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `req` | `@struct_evdns_server_request` | Входящий DNS-запрос, обрабатываемый серверным обработчиком. † |
| `name` | `const_char_ptr` | DNS-имя владельца записи ответа. † |
| `n` | `int` | Число IP-адресов в DNS-ответе. † |
| `addrs` | `const_void_ptr` | Массив двоичных адресов IPv4/IPv6, возвращаемых в DNS-ответе. † |
| `ttl` | `int` | Время жизни в секундах, присоединяемое к записи DNS-ответа. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evdns_server_request_add_aaaa_reply ( struct evdns_server_request * req , const char * name , int n , const void * addrs , int ttl )
```

экспортированная function

**Нативный результат:** `int`.

**Форма вызова [`evdns_server_request_add_aaaa_reply`](../net.lm2#L13416):**

```lm2
net\event\libevent\evdns_server_request_add_aaaa_reply(input_req input_name input_n input_addrs input_ttl)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evdns.c:1860](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-1860)

Источник: [evdns.c:1858](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evdns.c#L1858) · [dns.h:673](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L673)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_b81c8bbe519985c0"></a>
## `evdns_server_request_add_cname_reply`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `req` | `@struct_evdns_server_request` | Входящий DNS-запрос, обрабатываемый серверным обработчиком. † |
| `name` | `const_char_ptr` | DNS-имя владельца записи ответа. † |
| `cname` | `const_char_ptr` | Каноническое DNS-имя цели записи CNAME. † |
| `ttl` | `int` | Время жизни в секундах, присоединяемое к записи DNS-ответа. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evdns_server_request_add_cname_reply ( struct evdns_server_request * req , const char * name , const char * cname , int ttl )
```

экспортированная function

**Нативный результат:** `int`.

**Форма вызова [`evdns_server_request_add_cname_reply`](../net.lm2#L13387):**

```lm2
net\event\libevent\evdns_server_request_add_cname_reply(input_req input_name input_cname input_ttl)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evdns.c:1893](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-1893)

Источник: [evdns.c:1891](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evdns.c#L1891) · [dns.h:677](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L677)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_66b6066da8cddcab"></a>
## `evdns_server_request_add_ptr_reply`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `req` | `@struct_evdns_server_request` | Входящий DNS-запрос, обрабатываемый серверным обработчиком. † |
| `in` | `@struct_in_addr` | IPv4-адрес, для которого строится обратный ответ PTR. † |
| `inaddr_name` | `const_char_ptr` | Имя обратного DNS, переданное для ответа PTR. † |
| `hostname` | `const_char_ptr` | Имя узла или сетевой адрес другой стороны соединения. † |
| `ttl` | `int` | Время жизни в секундах, присоединяемое к записи DNS-ответа. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evdns_server_request_add_ptr_reply ( struct evdns_server_request * req , struct in_addr * in , const char * inaddr_name , const char * hostname , int ttl )
```

экспортированная function

**Нативный результат:** `int`.

**Форма вызова [`evdns_server_request_add_ptr_reply`](../net.lm2#L13486):**

```lm2
net\event\libevent\evdns_server_request_add_ptr_reply(input_req input_in input_inaddr_name input_hostname input_ttl)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evdns.c:1869](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-1869)

Источник: [evdns.c:1867](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evdns.c#L1867) · [dns.h:675](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L675)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_43ea2308600523bd"></a>
## `evdns_server_request_add_reply`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `req` | `@struct_evdns_server_request` | Входящий DNS-запрос, обрабатываемый серверным обработчиком. † |
| `section` | `int` | Раздел DNS-ответа, в который вставляется запись. † |
| `name` | `const_char_ptr` | DNS-имя владельца записи ответа. † |
| `type` | `int` | Тип ресурсной записи DNS вставляемого ответа. † |
| `dns_class` | `int` | Класс DNS вставляемого ответа. † |
| `ttl` | `int` | Время жизни в секундах, присоединяемое к записи DNS-ответа. † |
| `datalen` | `int` | Длина или размер данных, на которые ссылается `data`. † |
| `is_name` | `int` | Признак кодирования полезных данных записи как DNS-имени. † |
| `data` | `const_char_ptr` | Полезные данные выбранного типа DNS-записи для включения в ответ. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evdns_server_request_add_reply ( struct evdns_server_request * req , int section , const char * name , int type , int dns_class , int ttl , int datalen , int is_name , const char * data )
```

function для добавления ответа к обрабатываемому ответу DNS.

экспортированная function

**Нативный результат:** `int`.

**Форма вызова [`evdns_server_request_add_reply`](../net.lm2#L13467):**

```lm2
net\event\libevent\evdns_server_request_add_reply(input_req input_section input_name input_type input_dns_class input_ttl input_datalen input_is_name input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evdns.c:1778](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-1778)

Источник: [evdns.c:1776](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evdns.c#L1776) · [dns.h:666](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L666) · [dns.h:669](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L669)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_ac091d22e584d78b"></a>
## `evdns_server_request_drop`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `req` | `@struct_evdns_server_request` | Входящий DNS-запрос, обрабатываемый серверным обработчиком. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evdns_server_request_drop ( struct evdns_server_request * req )
```

Освободите запрос DNS без отправки ответа.

экспортированная function

**Нативный результат:** `int`.

**Форма вызова [`evdns_server_request_drop`](../net.lm2#L16100):**

```lm2
net\event\libevent\evdns_server_request_drop(input_req)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evdns.c:2156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-2156)

Источник: [evdns.c:2154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evdns.c#L2154) · [dns.h:684](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L684) · [dns.h:688](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L688)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_0cbbb6b3e89a932b"></a>
## `evdns_server_request_get_requesting_addr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `req` | `@struct_evdns_server_request` | Входящий DNS-запрос, обрабатываемый серверным обработчиком. † |
| `sa` | `@struct_sockaddr` | Место записи адреса сокета отправителя DNS-запроса. † |
| `addr_len` | `int` | Вместимость целевого буфера адреса сокета в байтах. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evdns_server_request_get_requesting_addr ( struct evdns_server_request * req , struct sockaddr * sa , int addr_len )
```

Получите адрес, с которого был сделан запрос DNS.

экспортированная function

**Нативный результат:** `int`.

**Форма вызова [`evdns_server_request_get_requesting_addr`](../net.lm2#L13501):**

```lm2
net\event\libevent\evdns_server_request_get_requesting_addr(input_req input_sa input_addr_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evdns.c:2165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-2165)

Источник: [evdns.c:2163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evdns.c#L2163) · [dns.h:690](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L690) · [dns.h:694](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L694)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_a1a786dcc153bc7a"></a>
## `evdns_server_request_respond`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `req` | `@struct_evdns_server_request` | Входящий DNS-запрос, обрабатываемый серверным обработчиком. † |
| `err` | `int` | Код ошибки или состояния DNS-ответа для отправки запрашивающему. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evdns_server_request_respond ( struct evdns_server_request * req , int err )
```

Отправьте ответ на запрос DNS и освободите structure запроса.

экспортированная function

**Нативный результат:** `int`.

**Форма вызова [`evdns_server_request_respond`](../net.lm2#L13429):**

```lm2
net\event\libevent\evdns_server_request_respond(input_req input_err)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evdns.c:2008](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-2008)

Источник: [evdns.c:2006](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evdns.c#L2006) · [dns.h:679](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L679) · [dns.h:683](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L683)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_10e2d0e9ad3ea970"></a>
## `evdns_server_request_set_flags`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `req` | `@struct_evdns_server_request` | Входящий DNS-запрос, обрабатываемый серверным обработчиком. † |
| `flags` | `int` | Флаги настройки DNS-сервера или записи, определённые для этой операции DNS в libevent. † |

```c
EVENT2_EXPORT_SYMBOL void evdns_server_request_set_flags ( struct evdns_server_request * req , int flags )
```

Устанавливает некоторые flag в ответе, который мы создаем. Позволяет устанавливать flag AA или RD.

экспортированная function

**Нативный результат:** `void`.

**Форма вызова [`evdns_server_request_set_flags`](../net.lm2#L13440):**

```lm2
net\event\libevent\evdns_server_request_set_flags(input_req input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evdns.c:1902](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-1902)

Источник: [evdns.c:1900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evdns.c#L1900) · [dns.h:660](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L660) · [dns.h:664](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L664)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_14a2f8295f36de73"></a>
## `evdns_set_log_fn`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fn` | `evdns_debug_log_fn_type` | callback, который будет вызываться при создании сообщения журнала |

```c
EVENT2_EXPORT_SYMBOL void evdns_set_log_fn ( evdns_debug_log_fn_type fn )
```

Установите callback для обработки сообщений журнала DNS. Если этот callback не установлен, сообщения журнала evdns обрабатываются с помощью обычной системы журналирования Libevent.

**Нативный результат:** `void`.

**Форма вызова [`evdns_set_log_fn`](../net.lm2#L10504):**

```lm2
net\event\libevent\evdns_set_log_fn(input_fn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evdns.c:439](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-439)

Источник: [dns.h:567](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L567) · [dns.h:575](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L575)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_7bc999be1e9ea6bd"></a>
## `evdns_set_option`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `option` | `const_char_ptr` | имя параметра конфигурации, который нужно изменить |
| `val` | `const_char_ptr` | значение, которое нужно установить |
| `flags` | `int` | Игнорируется. |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evdns_set_option ( const char * option , const char * val , int flags )
```

Установите значение параметра конфигурации.

Доступные на данный момент параметры конфигурации:

ndots, timeout, максимальное timeout, максимальное время в полете и попытки

**Результат:** 0 в случае успеха или -1 в случае ошибки.

устарела: эта function устарела, поскольку она не позволяет вызывающей стороне указать, к какому evdns_base она применяется.  Рекомендуемая function — evdns_base_set_option().

**Форма вызова [`evdns_set_option`](../net.lm2#L11172):**

```lm2
net\event\libevent\evdns_set_option(input_option input_val input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evdns.c:3576](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-3576)

Источник: [dns_compat.h:251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L251) · [dns_compat.h:268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L268)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_e681641ccf39b6aa"></a>
## `evdns_set_random_bytes_fn`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fn` | `evdns_set_random_bytes_fn_fn_callback` | Генератор случайных байтов для рандомизации DNS-запросов. † |

```c
EVENT2_EXPORT_SYMBOL void evdns_set_random_bytes_fn ( void ( * fn ) ( char * , size_t ) )
```

Установите callback, используемый для генерации случайных byte. По умолчанию мы используем ту же function, что и evdns_set_transaction_id_fn, для генерации byte по два за раз. Если здесь указана function, она также используется для генерации transaction IDs.

Примечание. Эта function не действует в Libevent 2.0.4-alpha и более поздних версиях, поскольку Libevent теперь предоставляет собственный безопасный RNG.

**Нативный результат:** `void`.

**Форма вызова [`evdns_set_random_bytes_fn`](../net.lm2#L10546):**

```lm2
net\event\libevent\evdns_set_random_bytes_fn(input_fn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evdns.c:1327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-1327)

Источник: [dns.h:590](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L590) · [dns.h:600](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L600)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_95dccda8052e2146"></a>
## `evdns_set_transaction_id_fn`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fn` | `evdns_set_transaction_id_fn_fn_callback` | новый callback или NULL, чтобы использовать значение по умолчанию.  Примечание. Эта function не действует в Libevent 2.0.4-alpha и более поздних версиях, поскольку Libevent теперь предоставляет собственный безопасный RNG. |

```c
EVENT2_EXPORT_SYMBOL void evdns_set_transaction_id_fn ( ev_uint16_t ( * fn ) ( void ) )
```

Установите callback, который будет вызываться для генерации transaction IDs. По умолчанию мы выбираем transaction IDs на основе текущего времени, что плохо для безопасности.

**Нативный результат:** `void`.

**Форма вызова [`evdns_set_transaction_id_fn`](../net.lm2#L10568):**

```lm2
net\event\libevent\evdns_set_transaction_id_fn(input_fn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evdns.c:1322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-1322)

Источник: [dns.h:577](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L577) · [dns.h:588](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns.h#L588)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_b761cb3f5bd608a4"></a>
## `evdns_shutdown`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fail_requests` | `int` | если ноль, активные запросы будут прерваны; если ненулевое значение, активные запросы вернут DNS_ERR_SHUTDOWN. |

```c
EVENT2_EXPORT_SYMBOL void evdns_shutdown ( int fail_requests )
```

Завершите работу асинхронного преобразователя DNS и завершите все активные запросы.

Если опция 'fail_requests' включена, все активные запросы будут возвращать пустой результат с flag ошибки, установленным на DNS_ERR_SHUTDOWN. В противном случае запросы будут автоматически отброшены.

**Нативный результат:** `void`.

устарела: эта function устарела, поскольку она не позволяет вызывающей стороне указать, к какому evdns_base она применяется.  Рекомендуемая function — evdns_base_shutdown().

см.: evdns_init()

**Форма вызова [`evdns_shutdown`](../net.lm2#L11156):**

```lm2
net\event\libevent\evdns_shutdown(input_fail_requests)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evdns.c:4185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevdns.c&lang=ru#line-4185)

Источник: [dns_compat.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L84) · [dns_compat.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/dns_compat.h#L100)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_aa37703d68629e10"></a>
## `event_active`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ev` | `@struct_event` | событие, которое нужно активизировать. |
| `res` | `int` | набор flag для передачи callback события. |
| `ncalls` | `short` | устаревший argument: он игнорируется. |

```c
EVENT2_EXPORT_SYMBOL void event_active ( struct event * ev , int res , short ncalls )
```

Сделайте событие активным.

Вы можете использовать эту function для ожидающего или не ожидающего события, чтобы сделать его активным, чтобы его callback выполнялся с помощью event_base_dispatch() или event_base_loop().

Одним из распространенных способов использования в многопоточных программах является пробуждение thread, выполняющего event_base_loop(), из другого thread.

**Нативный результат:** `void`.

**Форма вызова [`event_active`](../net.lm2#L14076):**

```lm2
net\event\libevent\active(input_ev input_res input_ncalls)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [event.c:2915](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-2915)

Источник: [event.h:1276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1276) · [event.h:1291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1291)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_2778bef8bf38c4f4"></a>
## `event_add`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ev` | `@struct_event` | структура события, инициализированная с помощью event_assign() или event_new() |
| `timeout` | `@const_struct_timeval` | максимальное время ожидания события или NULL, чтобы ждать вечно |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int event_add ( struct event * ev , const struct timeval * timeout )
```

Добавьте событие в набор ожидающих событий.

function event_add() планирует выполнение события 'ev', когда происходит условие, указанное event_assign() или event_new(), или когда время, указанное в timeout, истекло.  Если timeout равен NULL, timeout не возникает, и function будет вызываться только в случае возникновения соответствующего события.  Событие в argument ev должно быть уже инициализировано function event_assign() или event_new() и не может использоваться в вызовах event_assign() до тех пор, пока оно не перестанет быть ожидающим.

Если событие в argument ev уже имеет запланированный timeout, вызов event_add() заменяет старый timeout новым, если tv не NULL.

**Результат:** 0 в случае успеха или -1 в случае ошибки.

см.: event_del(), event_assign(), event_new()

**Форма вызова [`event_add`](../net.lm2#L14090):**

```lm2
net\event\libevent\add(input_ev input_timeout)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [event.c:2498](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-2498)

Источник: [event.h:1211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1211) · [event.h:1233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1233)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_51b37fa35eef5070"></a>
## `event_assign`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@struct_event` | Зарегистрированное событие с условиями срабатывания и состоянием обработчика. † |
| `arg2` | `@struct_event_base` | Экземпляр цикла обработки зарегистрированных событий. † |
| `arg3` | `evutil_socket_t` | Дескриптор сокета или номер сигнала, связанный с событием. † |
| `arg4` | `short` | Регистрируемые флаги чтения, записи, сигнала и постоянства события. † |
| `arg5` | `event_callback_fn` | Обработчик, вызываемый при активации назначенного события. † |
| `arg6` | `@` | Контекст приложения для обработчика назначенного события. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int event_assign ( struct event * , struct event_base * , evutil_socket_t , short , event_callback_fn , void * )
```

Подготовьте новую, уже выделенную structure событий для добавления.

function event_assign() подготавливает structure событий ev для использования в будущих вызовах event_add() и event_del().  В отличие от event_new(), он сам не выделяет memory: для этого требуется, чтобы вы уже выделили событие structure, возможно, в heap.  Обычно это приводит к тому, что ваш код будет зависеть от размера structure событий и тем самым создаст несовместимость с будущими версиями Libevent.

Самый простой способ избежать этой проблемы — просто использовать event_new() и
Вместо этого event_free().

Немного более сложный способ обеспечить готовность вашего кода к будущему — использовать event_get_struct_event_size() для определения необходимого размера события во время выполнения.

Обратите внимание, что вызывать эту function для активного или ожидающего события небезопасно.  При этом WILL повреждает внутренние structure данных в Libevent и приводит к странным, трудно диагностируемым ошибкам.  Вы _can_ используете event_assign для изменения существующего события, но только если оно не активно или не ожидает!

argument этой function и поведение создаваемых ею событий такие же, как для event_new().

**Результат:** 0 в случае успеха или -1 в случае недопустимых argument.

см.: event_new(), event_add(), event_del(), event_base_once(),
event_get_struct_event_size()

**Форма вызова [`event_assign`](../net.lm2#L14112):**

```lm2
net\event\libevent\assign(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [event.c:2127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-2127)

Источник: [event.h:1093](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1093) · [event.h:1132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1132)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_cfa23c3fd857adaf"></a>
## `event_base_active_by_fd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `base` | `@struct_event_base` | event_base, на котором активируются события. |
| `fd` | `evutil_socket_t` | FD для активных событий. |
| `events` | `short` | Один или несколько из EV_{READ,WRITE,TIMEOUT}. |

```c
EVENT2_EXPORT_SYMBOL void event_base_active_by_fd ( struct event_base * base , evutil_socket_t fd , short events )
```

Активирует все ожидающие события для данного fd и mask событий.

Эта function активирует только ожидающие события.  События, которые не были добавлены, не станут активными.

**Нативный результат:** `void`.

**Форма вызова [`event_base_active_by_fd`](../net.lm2#L13639):**

```lm2
net\event\libevent\base_active_by_fd(input_base input_fd input_events)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [event.c:3840](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-3840)

Источник: [event.h:1562](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1562) · [event.h:1573](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1573)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_62734ad1bcca81ce"></a>
## `event_base_active_by_signal`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `base` | `@struct_event_base` | event_base, на котором активируются события. |
| `sig` | `int` | Номер сигнала, зарегистрированные события которого следует активировать. † |

```c
EVENT2_EXPORT_SYMBOL void event_base_active_by_signal ( struct event_base * base , int sig )
```

Активирует все ожидающие сигналы с заданным номером сигнала

Эта function активирует только ожидающие события.  События, которые не были добавлены, не станут активными.

**Нативный результат:** `void`.

**Форма вызова [`event_base_active_by_signal`](../net.lm2#L13714):**

```lm2
net\event\libevent\base_active_by_signal(input_base input_sig)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [event.c:3876](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-3876)

Источник: [event.h:1575](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1575) · [event.h:1585](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1585)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_32409816402c5b1f"></a>
## `event_base_dispatch`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@struct_event_base` | Экземпляр цикла обработки зарегистрированных событий. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int event_base_dispatch ( struct event_base * )
```

Цикл диспетчеризации событий

Этот цикл будет запускать базу событий до тех пор, пока не исчезнут ожидающие или активные события, или пока что-то не вызовет event_base_loopbreak() или event_base_loopexit().

**Результат:** 0 в случае успеха, -1, если произошла ошибка, или 1, если мы вышли из-за отсутствия ожидающих или активных событий.

см.: event_base_loop()

**Форма вызова [`event_base_dispatch`](../net.lm2#L16165):**

```lm2
net\event\libevent\base_dispatch(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [event.c:1829](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-1829)

Источник: [event.h:359](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L359) · [event.h:373](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L373) · [event.c:1829](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/event.c#L1829)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_c84316023cb6570f"></a>
## `event_base_dump_events`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@struct_event_base` | Экземпляр цикла обработки зарегистрированных событий. † |
| `arg2` | `@FILE` | Файловый поток C, используемый операцией. † |

```c
EVENT2_EXPORT_SYMBOL void event_base_dump_events ( struct event_base * , FILE * )
```

Записывает удобочитаемое описание всех вставленных и/или активных событий в предоставленный stream stdio.

Это предназначено для отладки; его format не может быть одинаковым в разных версиях libevent.

**Нативный результат:** `void`.

**Форма вызова [`event_base_dump_events`](../net.lm2#L13756):**

```lm2
net\event\libevent\base_dump_events(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [event.c:3828](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-3828)

Источник: [event.h:1548](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1548) · [event.h:1559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1559) · [event.c:3828](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/event.c#L3828)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_16e4f7480de8b912"></a>
## `event_base_foreach_event`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `base` | `@struct_event_base` | event_base для сканирования событий. |
| `fn` | `event_base_foreach_event_cb` | callback для получения событий. |
| `arg` | `@` | argument, передаваемый в callback. |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int event_base_foreach_event ( struct event_base * base , event_base_foreach_event_cb fn , void * arg )
```

Перебирайте все добавленные или активные события в event loop и вызывайте заданный callback для каждого из них.

callback не должен вызывать какую-либо function, которая изменяет базу событий, изменяет какое-либо событие в базе событий или добавляет или удаляет какое-либо событие из базы событий.  Это не поддерживается и приведет к неопределенному поведению — вероятно, к сбоям.

event_base_foreach_event() удерживает lock event_base() в течение всего времени его работы: медленные callback не рекомендуются.

Обратите внимание, что Libevent добавляет некоторые собственные события, чтобы часть его функциональности работала.  Вы не должны предполагать, что единственные события, с которыми вы столкнетесь, будут теми, которые вы добавили сами.

callback должна вернуть 0, чтобы продолжить итерацию, или какое-либо другое integer, чтобы остановить итерацию.

**Результат:** 0, если мы перебирали каждое событие, или значение, возвращаемое callback, если цикл завершился досрочно.

**Форма вызова [`event_base_foreach_event`](../net.lm2#L13567):**

```lm2
net\event\libevent\base_foreach_event(input_base input_fn input_arg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [event.c:3813](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-3813)

Источник: [event.h:1592](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1592) · [event.h:1618](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1618)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_4a48b24cff169686"></a>
## `event_base_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@struct_event_base` | Экземпляр цикла обработки зарегистрированных событий. † |

```c
EVENT2_EXPORT_SYMBOL void event_base_free ( struct event_base * )
```

Освободите всю memory, связанную с event_base, и освободите базу.

Обратите внимание, что эта function не закроет файлы fds и не освободит memory, переданную event_new в качестве argument callback.

Если есть какие-либо ожидающие callback финализатора, эта function вызовет их.

**Нативный результат:** `void`.

**Форма вызова [`event_base_free`](../net.lm2#L16202):**

```lm2
net\event\libevent\base_free(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [event.c:955](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-955)

Источник: [event.h:680](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L680) · [event.h:692](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L692) · [event.c:955](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/event.c#L955)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_09bd217470e59479"></a>
## `event_base_free_nofinalize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@struct_event_base` | Экземпляр цикла обработки зарегистрированных событий. † |

```c
EVENT2_EXPORT_SYMBOL void event_base_free_nofinalize ( struct event_base * )
```

Как event_base_free, но не запускать финализаторы.

**Нативный результат:** `void`.

**Форма вызова [`event_base_free_nofinalize`](../net.lm2#L16208):**

```lm2
net\event\libevent\base_free_nofinalize(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [event.c:949](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-949)

Источник: [event.h:694](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L694) · [event.h:698](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L698) · [event.c:949](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/event.c#L949)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_92c9cde96a6fb1d2"></a>
## `event_base_get_features`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `base` | `@const_struct_event_base` | Экземпляр цикла обработки зарегистрированных событий. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int event_base_get_features ( const struct event_base * base )
```

Возвращает bitmask функций, реализованных базой событий. Это будет побитовое OR одного или нескольких значений event_method_feature.

**Нативный результат:** `int`.

см.: event_method_feature

**Форма вызова [`event_base_get_features`](../net.lm2#L15488):**

```lm2
net\event\libevent\base_get_features(input_base)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [event.c:564](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-564)

Источник: [event.h:576](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L576) · [event.h:584](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L584)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_2b7b0bbd45a3ad46"></a>
## `event_base_get_max_events`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@struct_event_base` | Экземпляр цикла обработки зарегистрированных событий. † |
| `arg2` | `uint` | Маска категорий зарегистрированных, активных или виртуальных событий для подсчёта. † |
| `arg3` | `int` | Признак сброса записанного максимума после запроса. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int event_base_get_max_events ( struct event_base * , unsigned int , int )
```

Получите максимальное количество событий в заданном event_base, как указано в flag.

**Результат:** количество событий, указанное во flag

**Форма вызова [`event_base_get_max_events`](../net.lm2#L13949):**

```lm2
net\event\libevent\base_get_max_events(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [event.c:1315](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-1315)

Источник: [event.h:443](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L443) · [event.h:454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L454) · [event.c:1315](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/event.c#L1315)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_59469cea266f6a57"></a>
## `event_base_get_method`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@const_struct_event_base` | Экземпляр цикла обработки зарегистрированных событий. † |

**Тип результата LMX:** `const_char_ptr`.

```c
EVENT2_EXPORT_SYMBOL const char * event_base_get_method ( const struct event_base * )
```

Получите механизм уведомления о событиях ядра, используемый Libevent.

**Результат:** string, идентифицирующая механизм событий ядра (kqueue, epoll и т. д.).

**Форма вызова [`event_base_get_method`](../net.lm2#L15477):**

```lm2
net\event\libevent\base_get_method(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [event.c:1835](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-1835)

Источник: [event.h:375](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L375) · [event.h:382](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L382) · [event.c:1835](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/event.c#L1835)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_908f177a39f2cda5"></a>
## `event_base_get_npriorities`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `eb` | `@struct_event_base` | structure event_base, возвращаемая event_base_new() |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int event_base_get_npriorities ( struct event_base * eb )
```

Получите количество различных приоритетов событий.

**Результат:** Количество различных приоритетов событий

см.: event_base_priority_init()

**Форма вызова [`event_base_get_npriorities`](../net.lm2#L16277):**

```lm2
net\event\libevent\base_get_npriorities(input_eb)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [event.c:1280](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-1280)

Источник: [event.h:1471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1471) · [event.h:1479](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1479)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_f39065169f2b00fa"></a>
## `event_base_get_num_events`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@struct_event_base` | Экземпляр цикла обработки зарегистрированных событий. † |
| `arg2` | `uint` | Маска категорий зарегистрированных, активных или виртуальных событий для подсчёта. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int event_base_get_num_events ( struct event_base * , unsigned int )
```

Получает количество событий в event_base, указанное в flag.

Поскольку в базу событий добавлены некоторые внутренние события для работы некоторых ее функций, EVENT_BASE_COUNT_ADDED может возвращать больше событий, чем количество событий, добавленных вами с помощью event_add().

Если вы передадите EVENT_BASE_COUNT_ACTIVE и EVENT_BASE_COUNT_ADDED вместе, активное событие будет засчитано дважды. Однако в будущих версиях libevent это может измениться.  return value является показателем рабочей нагрузки, но пользователю не следует полагаться на точное значение, поскольку оно может измениться в будущем.

**Результат:** количество событий, указанное во flag

**Форма вызова [`event_base_get_num_events`](../net.lm2#L13933):**

```lm2
net\event\libevent\base_get_num_events(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [event.c:1294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-1294)

Источник: [event.h:422](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L422) · [event.h:441](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L441) · [event.c:1294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/event.c#L1294)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_6dda938c70b4c28b"></a>
## `event_base_get_running_event`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `base` | `@struct_event_base` | Экземпляр цикла обработки зарегистрированных событий. † |

**Тип результата LMX:** `@struct_event`.

```c
EVENT2_EXPORT_SYMBOL struct event * event_base_get_running_event ( struct event_base * base )
```

Если вызывается из callback для события, возвращает это событие.

Поведение этой function не определено при вызове извне callback для события.

**Нативный результат:** `struct event *`.

**Форма вызова [`event_base_get_running_event`](../net.lm2#L16243):**

```lm2
net\event\libevent\base_get_running_event(input_base)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [event.c:2208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-2208)

Источник: [event.h:1309](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1309) · [event.h:1316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1316)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_1076e3ce8a395c35"></a>
## `event_base_gettimeofday_cached`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `base` | `@struct_event_base` | Экземпляр цикла обработки зарегистрированных событий. † |
| `tv` | `@struct_timeval` | Принимает кэшированное время часов реального времени цикла событий. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int event_base_gettimeofday_cached ( struct event_base * base , struct timeval * tv )
```

Устанавливает 'tv' в текущее время (возвращенное функцией gettimeofday()), просматривая кэшированное значение в 'base', если это возможно, и вызывая gettimeofday() или clock_gettime() в зависимости от ситуации, если кэшированного времени нет.

Как правило, это значение будет кэшироваться только во время фактической обработки callback событий и может быть очень неточным, если выполнение callback занимает много времени.

Возвращает 0 в случае успеха и отрицательное значение в случае неудачи.

**Нативный результат:** `int`.

**Форма вызова [`event_base_gettimeofday_cached`](../net.lm2#L13919):**

```lm2
net\event\libevent\base_gettimeofday_cached(input_base input_tv)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [event.c:438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-438)

Источник: [event.h:1621](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1621) · [event.h:1633](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1633)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_f4c02001c59e8b83"></a>
## `event_base_got_break`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@struct_event_base` | Экземпляр цикла обработки зарегистрированных событий. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int event_base_got_break ( struct event_base * )
```

Проверяет, было ли указание event_base_loopbreak() немедленно прервать event loop.

Эта function вернет true для event_base в каждой точке после вызова event_base_loopbreak(), пока не будет выполнен следующий вход в event loop.

**Результат:** true, если event_base_loopbreak() был вызван в этой базе событий, или 0 в противном случае

см.: event_base_loopbreak()
см.: event_base_got_exit()

**Форма вызова [`event_base_got_break`](../net.lm2#L16172):**

```lm2
net\event\libevent\base_got_break(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [event.c:1909](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-1909)

Источник: [event.h:897](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L897) · [event.h:910](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L910) · [event.c:1909](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/event.c#L1909)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_31fd4ec49747bbb6"></a>
## `event_base_got_exit`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@struct_event_base` | Экземпляр цикла обработки зарегистрированных событий. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int event_base_got_exit ( struct event_base * )
```

Проверяет, получил ли event loop команду event_base_loopexit() на выход.

Эта function вернет true для event_base в каждой точке после вызова event_loopexit(), пока не будет выполнен следующий вход в event loop.

**Результат:** true, если event_base_loopexit() был вызван в этой базе событий, или 0 в противном случае

см.: event_base_loopexit()
см.: event_base_got_break()

**Форма вызова [`event_base_got_exit`](../net.lm2#L16179):**

```lm2
net\event\libevent\base_got_exit(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [event.c:1919](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-1919)

Источник: [event.h:882](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L882) · [event.h:895](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L895) · [event.c:1919](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/event.c#L1919)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_4fef9bfbb6a0040c"></a>
## `event_base_init_common_timeout`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `base` | `@struct_event_base` | Экземпляр цикла обработки зарегистрированных событий. † |
| `duration` | `@const_struct_timeval` | Интервал тайм-аута для эффективного совместного использования многими событиями. † |

**Тип результата LMX:** `@const_struct_timeval`.

```c
EVENT2_EXPORT_SYMBOL const struct timeval * event_base_init_common_timeout ( struct event_base * base , const struct timeval * duration )
```

Подготовьте event_base для использования большого количества timeout одинаковой продолжительности.

Алгоритм планирования Libevent по умолчанию оптимизирован для использования большого количества timeout с более или менее случайным распределением их длительности.  Но если у вас большое количество timeout одинаковой продолжительности (например, если у вас есть большое количество соединений, у которых timeout составляет 10 секунды), то вы можете улучшить производительность Libevent, сообщив об этом Libevent.

Для этого вызовем эту function с общей длительностью.  Он вернет pointer на другое непрозрачное значение timeout.  (Не зависьте от его фактического содержимого!) Когда вы используете это значение timeout в event_add(), Libevent будет планировать событие более эффективно.

(Эта оптимизация, вероятно, не будет иметь смысла, пока у вас не будут тысячи или десятки тысяч событий с одинаковым timeout.)

**Нативный результат:** `const struct timeval *`.

**Форма вызова [`event_base_init_common_timeout`](../net.lm2#L13800):**

```lm2
net\event\libevent\base_init_common_timeout(input_base input_duration)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [event.c:1501](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-1501)

Источник: [event.h:1492](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1492) · [event.h:1512](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1512)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_078414b9fe964ae4"></a>
## `event_base_loop`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@struct_event_base` | Экземпляр цикла обработки зарегистрированных событий. † |
| `arg2` | `int` | Флаги запуска цикла событий, например одна итерация или неблокирующая диспетчеризация. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int event_base_loop ( struct event_base * , int )
```

Подождите, пока события станут активными, и запустите их callback.

Это более гибкая версия event_base_dispatch().

По умолчанию этот цикл будет запускать базу событий до тех пор, пока не исчезнут ожидающие или активные события или пока что-то не вызовет event_base_loopbreak() или event_base_loopexit().  Вы можете переопределить это поведение с помощью argument 'flags'.

**Результат:** 0 в случае успеха, -1, если произошла ошибка, или 1, если мы вышли из-за отсутствия ожидающих или активных событий.

см.: event_base_loopexit(), event_base_dispatch(), EVLOOP_ONCE,
EVLOOP_NONBLOCK

**Форма вызова [`event_base_loop`](../net.lm2#L13695):**

```lm2
net\event\libevent\base_loop(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [event.c:1937](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-1937)

Источник: [event.h:807](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L807) · [event.h:826](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L826) · [event.c:1937](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/event.c#L1937)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_484f1091a0b8b1ba"></a>
## `event_base_loopbreak`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@struct_event_base` | Экземпляр цикла обработки зарегистрированных событий. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int event_base_loopbreak ( struct event_base * )
```

Немедленно прервите активную функцию event_base_loop().

event_base_loop() прервет цикл после завершения следующего события; event_base_loopbreak() обычно вызывается из callback этого события.
Это поведение аналогично оператору "break;".

Последующие вызовы event_base_loop() будут выполняться нормально.

**Результат:** 0 в случае успеха или -1 в случае ошибки.

см.: event_base_loopexit()

**Форма вызова [`event_base_loopbreak`](../net.lm2#L16186):**

```lm2
net\event\libevent\base_loopbreak(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [event.c:1871](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-1871)

Источник: [event.h:846](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L846) · [event.h:860](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L860) · [event.c:1871](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/event.c#L1871)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_cfa33e90186fe5db"></a>
## `event_base_loopcontinue`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@struct_event_base` | Экземпляр цикла обработки зарегистрированных событий. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int event_base_loopcontinue ( struct event_base * )
```

Прикажите активному event_base_loop() немедленно выполнить поиск новых событий.

Вызов этой function заставляет активную в данный момент event_base_loop() запустить цикл заново (сканируя новые события) после завершения callback текущего события.  Если event loop не запущен, эта function не имеет никакого эффекта.

event_base_loopbreak() обычно вызывается из callback этого события.
Это поведение аналогично оператору "continue;".

Последующие вызовы event loop будут выполняться нормально.

**Результат:** 0 в случае успеха или -1 в случае ошибки.

см.: event_base_loopbreak()

**Форма вызова [`event_base_loopcontinue`](../net.lm2#L16193):**

```lm2
net\event\libevent\base_loopcontinue(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [event.c:1890](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-1890)

Источник: [event.h:862](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L862) · [event.h:880](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L880) · [event.c:1890](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/event.c#L1890)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_6198be5e3c1b5d10"></a>
## `event_base_loopexit`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@struct_event_base` | Экземпляр цикла обработки зарегистрированных событий. † |
| `arg2` | `@const_struct_timeval` | Задержка до выхода из цикла событий; отсутствие интервала запрашивает выход после текущих обработчиков. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int event_base_loopexit ( struct event_base * , const struct timeval * )
```

Выйти из event loop через указанное время

Следующая итерация event_base_loop() после истечения заданного таймера завершится нормально (обработав все события в очереди), а затем завершится без повторной блокировки событий.

Последующие вызовы event_base_loop() будут проходить нормально.

**Результат:** 0 в случае успеха или -1 в случае ошибки.

см.: event_base_loopbreak()

**Форма вызова [`event_base_loopexit`](../net.lm2#L13788):**

```lm2
net\event\libevent\base_loopexit(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [event.c:1858](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-1858)

Источник: [event.h:828](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L828) · [event.h:844](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L844) · [event.c:1858](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/event.c#L1858)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_085861865ad929fa"></a>
## `event_base_new`

### Аргументы

Без аргументов.

**Тип результата LMX:** `@struct_event_base`.

```c
EVENT2_EXPORT_SYMBOL struct event_base * event_base_new ( void )
```

Создайте и верните новый event_base для использования с остальной частью Libevent.

**Результат:** новый event_base в случае успеха или NULL в случае неудачи.

см.: event_base_free(), event_base_new_with_config()

**Форма вызова [`event_base_new`](../net.lm2#L15248):**

```lm2
net\event\libevent\base_new()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [event.c:520](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-520)

Источник: [event.h:336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L336) · [event.h:344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L344)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_ee64172afe9db741"></a>
## `event_base_new_with_config`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@const_struct_event_config` | Настройки цикла событий: возможности бэкенда, пределы диспетчеризации и поведение цикла. † |

**Тип результата LMX:** `@struct_event_base`.

```c
EVENT2_EXPORT_SYMBOL struct event_base * event_base_new_with_config ( const struct event_config * )
```

Инициализируйте событие API.

Используйте event_base_new_with_config() для инициализации новой базы событий, принимая во внимание указанную конфигурацию.  В настоящее время object конфигурации можно использовать, чтобы избежать определенных механизмов уведомления о событиях.

**Результат:** инициализированный event_base, который можно использовать для регистрации событий, или NULL, если с помощью запрошенного event_config невозможно создать базу событий.

см.: event_base_new(), event_base_free(), event_init(), event_assign()

**Форма вызова [`event_base_new_with_config`](../net.lm2#L15501):**

```lm2
net\event\libevent\base_new_with_config(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [event.c:605](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-605)

Источник: [event.h:665](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L665) · [event.h:678](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L678) · [event.c:605](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/event.c#L605)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_cc31fc81ea9fdc12"></a>
## `event_base_once`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@struct_event_base` | Экземпляр цикла обработки зарегистрированных событий. † |
| `arg2` | `evutil_socket_t` | Дескриптор сокета или номер сигнала, наблюдаемый новым событием. † |
| `arg3` | `short` | Маска события для выбора чтения, записи, сигнала, постоянства и других флагов регистрации. † |
| `arg4` | `event_callback_fn` | Обработчик, вызываемый при активации события. † |
| `arg5` | `@` | Контекст приложения для обработчика события. † |
| `arg6` | `@const_struct_timeval` | Интервал тайм-аута, после которого активируется однократное событие. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int event_base_once ( struct event_base * , evutil_socket_t , short , event_callback_fn , void * , const struct timeval * )
```

Запланируйте разовое мероприятие

function event_base_once() аналогична event_new().  Однако он планирует callback ровно один раз и не требует от вызывающей стороны подготовки structure событий.

Обратите внимание, что в Libevent 2.0 и более ранних версиях, если событие никогда не запускается, внутренняя memory, используемая для его хранения, никогда не будет освобождена.  В Libevent 2.1 внутренняя memory будет освобождена с помощью event_base_free(), если событие никогда не инициируется.  Однако значение 'arg' не будет освобождено в любом случае — вам придется освободить его самостоятельно, если вы хотите, чтобы оно исчезло.

**Результат:** 0 в случае успеха или -1 в случае ошибки.

**Форма вызова [`event_base_once`](../net.lm2#L13661):**

```lm2
net\event\libevent\base_once(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [event.c:2065](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-2065)

Источник: [event.h:1184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1184) · [event.h:1209](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1209)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_3477461d34689354"></a>
## `event_base_priority_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@struct_event_base` | Экземпляр цикла обработки зарегистрированных событий. † |
| `arg2` | `int` | Число настраиваемых очередей приоритета событий. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int event_base_priority_init ( struct event_base * , int )
```

Установите количество различных приоритетов событий

По умолчанию Libevent планирует все активные события с одинаковым приоритетом.
Однако некоторое время желательно обрабатывать некоторые события с более высоким приоритетом, чем другие.  По этой причине Libevent поддерживает queue со строгим приоритетом.  Активные события с более низким приоритетом всегда обрабатываются раньше событий с более высоким приоритетом.

Количество различных приоритетов можно изначально установить с помощью function event_base_priority_init().  Эту function следует вызывать перед первым вызовом event_base_dispatch().  function event_priority_set() можно использовать для назначения приоритета событию.  По умолчанию Libevent назначает средний приоритет всем событиям, если их приоритет не установлен явно.

Обратите внимание, что события со срочным приоритетом могут остановить события с менее срочным приоритетом: после выполнения всех callback с срочным приоритетом Libevent снова проверяет наличие более срочных событий, прежде чем запускать менее срочные события.  callback менее срочных событий не будут выполняться до тех пор, пока не останется более срочных событий, чем они, которые хотят быть активными.

**Результат:** 0 в случае успеха или -1 в случае ошибки.

см.: event_priority_set()

**Форма вызова [`event_base_priority_init`](../net.lm2#L13703):**

```lm2
net\event\libevent\base_priority_init(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [event.c:1240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-1240)

Источник: [event.h:1441](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1441) · [event.h:1469](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1469) · [event.c:1240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/event.c#L1240)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_fcecdccc8b9e7b79"></a>
## `event_base_set`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@struct_event_base` | Экземпляр цикла обработки зарегистрированных событий. † |
| `arg2` | `@struct_event` | Зарегистрированное событие с условиями срабатывания и состоянием обработчика. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int event_base_set ( struct event_base * , struct event * )
```

Свяжите другую базу событий с событием.

Событие, которое необходимо связать, не должно быть в данный момент активным или ожидающим.

**Результат:** 0 в случае успеха, -1 в случае неудачи.

**Форма вызова [`event_base_set`](../net.lm2#L13893):**

```lm2
net\event\libevent\base_set(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [event.c:2178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-2178)

Источник: [event.h:777](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L777) · [event.h:787](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L787) · [event.c:2178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/event.c#L2178)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_3ab997edb248fb3a"></a>
## `event_base_update_cache_time`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `base` | `@struct_event_base` | Экземпляр цикла обработки зарегистрированных событий. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int event_base_update_cache_time ( struct event_base * base )
```

Обновите cached_tv в 'base' до текущего времени.

Эту function можно использовать для выборочного повышения точности значения кэшированного времени в 'base' во время callback, выполнение которых занимает много времени.

Эта function не оказывает никакого эффекта, если база в данный момент не находится в event loop или если кэширование времени отключено с помощью EVENT_BASE_FLAG_NO_CACHE_TIME.

**Результат:** 0 в случае успеха, -1 в случае неудачи.

**Форма вызова [`event_base_update_cache_time`](../net.lm2#L16219):**

```lm2
net\event\libevent\base_update_cache_time(input_base)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [event.c:475](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-475)

Источник: [event.h:1636](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1636) · [event.h:1649](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1649)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_eb8d012952d41e6d"></a>
## `event_config_avoid_method`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cfg` | `@struct_event_config` | object конфигурации события |
| `method` | `const_char_ptr` | имя method события, которого следует избегать |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int event_config_avoid_method ( struct event_config * cfg , const char * method )
```

Вводит method события, которого следует избегать в конфигурации.

Это можно использовать, чтобы избежать механизмов событий, которые не поддерживают определенные type file descriptor, или для отладки, чтобы избежать определенных механизмов событий.  Приложение может использовать несколько баз событий для размещения несовместимых type file descriptor.

**Результат:** 0 в случае успеха, -1 в случае неудачи.

**Форма вызова [`event_config_avoid_method`](../net.lm2#L13963):**

```lm2
net\event\libevent\config_avoid_method(input_cfg input_method)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [event.c:1181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-1181)

Источник: [event.h:477](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L477) · [event.h:490](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L490)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_ac141703798839e9"></a>
## `event_config_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cfg` | `@struct_event_config` | object конфигурации события, который необходимо освободить. |

```c
EVENT2_EXPORT_SYMBOL void event_config_free ( struct event_config * cfg )
```

Освобождает всю memory, связанную с object конфигурации события.

**Нативный результат:** `void`.

**Форма вызова [`event_config_free`](../net.lm2#L16287):**

```lm2
net\event\libevent\config_free(input_cfg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [event.c:1160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-1160)

Источник: [event.h:469](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L469) · [event.h:475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L475)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_112cf53faa61fce1"></a>
## `event_config_new`

### Аргументы

Без аргументов.

**Тип результата LMX:** `@struct_event_config`.

```c
EVENT2_EXPORT_SYMBOL struct event_config * event_config_new ( void )
```

Выделяет новый object конфигурации событий.

object конфигурации событий можно использовать для изменения поведения базы событий.

**Результат:** object event_config, который можно использовать для хранения конфигурации, или NULL, если возникла ошибка.

см.: event_base_new_with_config(), event_config_free(), event_config

**Форма вызова [`event_config_new`](../net.lm2#L15264):**

```lm2
net\event\libevent\config_new()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [event.c:1136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-1136)

Источник: [event.h:456](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L456) · [event.h:467](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L467)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_5e070aac9bcbdc0f"></a>
## `event_config_require_features`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cfg` | `@struct_event_config` | object конфигурации события |
| `feature` | `int` | битовое поле одного или нескольких значений event_method_feature. Заменяет значения из предыдущих вызовов этой function. |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int event_config_require_features ( struct event_config * cfg , int feature )
```

Вводит обязательную функцию method события, необходимую приложению.

Обратите внимание, что не каждая функция или комбинация функций поддерживается на каждой платформе.  Код, запрашивающий функции, должен быть подготовлен к обработке случая, когда event_base_new_with_config() возвращает NULL, например:

event_config_require_features(cfg, EV_FEATURE_ET); база = event_base_new_with_config(cfg); if (base == NULL) { Здесь мы не можем получить поведение, запускаемое по краю.
event_config_require_features(cfg, 0); база = event_base_new_with_config(cfg); }

**Результат:** 0 в случае успеха, -1 в случае неудачи.

см.: event_method_feature, event_base_new_with_config()

**Форма вызова [`event_config_require_features`](../net.lm2#L13992):**

```lm2
net\event\libevent\config_require_features(input_cfg input_feature)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [event.c:1198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-1198)

Источник: [event.h:586](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L586) · [event.h:609](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L609)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_0caeb88ecdeb45ba"></a>
## `event_config_set_flag`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cfg` | `@struct_event_config` | Настройки цикла событий: возможности бэкенда, пределы диспетчеризации и поведение цикла. † |
| `flag` | `int` | Включаемый флаг настройки базы событий. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int event_config_set_flag ( struct event_config * cfg , int flag )
```

Устанавливает один или несколько flag для настройки того, какие части конечного event_base будут инициализированы и как они будут работать.

**Нативный результат:** `int`.

см.: event_base_config_flags, event_base_new_with_config()

**Форма вызова [`event_config_set_flag`](../net.lm2#L14005):**

```lm2
net\event\libevent\config_set_flag(input_cfg input_flag)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [event.c:1172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-1172)

Источник: [event.h:611](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L611) · [event.h:618](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L618)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_f9bfeda706c15992"></a>
## `event_config_set_max_dispatch_interval`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cfg` | `@struct_event_config` | object конфигурации event_base. |
| `max_interval` | `@const_struct_timeval` | Интервал, по истечении которого Libevent должен прекратить выполнение callback и проверить наличие дополнительных событий, или NULL, если такого интервала не должно быть. |
| `max_callbacks` | `int` | Количество callback, после которых Libevent должен прекратить выполнение callback и проверить наличие дополнительных событий, или -1, если такого ограничения не должно быть. |
| `min_priority` | `int` | Приоритет, ниже которого max_interval и max_callbacks не должны применяться.  Если для этого параметра установлено значение 0, они применяются для событий любого приоритета; если для него установлено значение 1, они применяются для событий с приоритетом 1 и выше и так далее. |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int event_config_set_max_dispatch_interval ( struct event_config * cfg , const struct timeval * max_interval , int max_callbacks , int min_priority )
```

Запишите интервал и/или количество callback, после которых база событий должна проверить наличие новых событий. По умолчанию база событий будет запускать столько событий, сколько активировано с наивысшим активированным приоритетом, прежде чем проверять наличие новых событий. Если вы настроите его, установив max_interval, он будет проверять время после каждого callback и не позволит пройти более max_interval перед проверкой новых событий. Если вы настроите его, установив для max_callbacks значение >= 0, перед проверкой новых событий он будет выполнять не более callback max_callbacks.

Эта опция может уменьшить задержку событий с высоким приоритетом и избежать инверсии приоритетов, когда несколько событий с низким приоритетом не позволяют нам опросить события с высоким приоритетом, но за счет небольшого снижения пропускной способности.  Используйте его с осторожностью!

**Результат:** 0 в случае успеха, -1 в случае неудачи.

**Форма вызова [`event_config_set_max_dispatch_interval`](../net.lm2#L14030):**

```lm2
net\event\libevent\config_set_max_dispatch_interval(input_cfg input_max_interval input_max_callbacks input_min_priority)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [event.c:1217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-1217)

Источник: [event.h:632](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L632) · [event.h:661](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L661)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_04f0409438304710"></a>
## `event_config_set_num_cpus_hint`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cfg` | `@struct_event_config` | object конфигурации события |
| `cpus` | `int` | количество процессоров |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int event_config_set_num_cpus_hint ( struct event_config * cfg , int cpus )
```

Записывает подсказку о количестве процессоров в системе. Это используется для настройки thread pool и т. д. для достижения оптимальной производительности. В Libevent 2.0 он есть только в Windows и только тогда, когда используется IOCP.

**Результат:** 0 в случае успеха, -1 в случае неудачи.

**Форма вызова [`event_config_set_num_cpus_hint`](../net.lm2#L13978):**

```lm2
net\event\libevent\config_set_num_cpus_hint(input_cfg input_cpus)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [event.c:1208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-1208)

Источник: [event.h:620](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L620) · [event.h:630](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L630)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_119b9432b55ba9d2"></a>
## `event_debug_unassign`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@struct_event` | Зарегистрированное событие с условиями срабатывания и состоянием обработчика. † |

```c
EVENT2_EXPORT_SYMBOL void event_debug_unassign ( struct event * )
```

Когда режим отладки включен, сообщает Libevent, что событие больше не следует считать назначенным. Когда режим отладки не включен, ничего не делает.

Эту function следует вызывать только в случае недобавленного события.

**Нативный результат:** `void`.

см.: event_enable_debug_mode()

**Форма вызова [`event_debug_unassign`](../net.lm2#L16122):**

```lm2
net\event\libevent\debug_unassign(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [event.c:2251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-2251)

Источник: [event.h:324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L324) · [event.h:334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L334) · [event.c:2251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/event.c#L2251)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_ed45d876d0d16da8"></a>
## `event_del`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@struct_event` | Зарегистрированное событие с условиями срабатывания и состоянием обработчика. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int event_del ( struct event * )
```

Удалить событие из набора отслеживаемых событий.

function event_del() отменит событие в argument ev.  Если событие уже выполнено или никогда не добавлялось, вызов не будет иметь никакого эффекта.

**Результат:** 0 в случае успеха или -1 в случае ошибки.

см.: event_add()

**Форма вызова [`event_del`](../net.lm2#L16112):**

```lm2
net\event\libevent\del(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [event.c:2801](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-2801)

Источник: [event.h:1247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1247) · [event.h:1259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1259) · [event.c:2801](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/event.c#L2801)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_18d4867401e46262"></a>
## `event_del_block`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ev` | `@struct_event` | Зарегистрированное событие с условиями срабатывания и состоянием обработчика. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int event_del_block ( struct event * ev )
```

Аналогично event_del(), но всегда блокируется, пока callback события выполняется в другом thread, даже если событие было создано с flag EV_FINALIZE.

**Нативный результат:** `int`.

**Форма вызова [`event_del_block`](../net.lm2#L16139):**

```lm2
net\event\libevent\del_block(input_ev)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [event.c:2807](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-2807)

Источник: [event.h:1268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1268) · [event.h:1274](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1274)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_bdf387f0cc5f561c"></a>
## `event_del_noblock`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ev` | `@struct_event` | Зарегистрированное событие с условиями срабатывания и состоянием обработчика. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int event_del_noblock ( struct event * ev )
```

Как event_del(), но никогда не блокируется, пока callback события выполняется в другом thread, даже если событие было создано без flag EV_FINALIZE.

**Нативный результат:** `int`.

**Форма вызова [`event_del_noblock`](../net.lm2#L16146):**

```lm2
net\event\libevent\del_noblock(input_ev)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [event.c:2813](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-2813)

Источник: [event.h:1261](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1261) · [event.h:1267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1267)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_714cab424469dae7"></a>
## `event_dispatch`

### Аргументы

Без аргументов.

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int event_dispatch ( void )
```

Цикл обработки событий.

Подобен event_base_dispatch(), но использует базу "current".

Постоянно ждите событий.  Выходим, только если не осталось событий.

**Нативный результат:** `int`.

устарела: эта function признана устаревшей, поскольку ее легко сбить с толку многократными вызовами event_init(), а также потому, что она небезопасна для многопоточного использования.  Замена — event_base_dispatch().

см.: event_base_dispatch(), event_init()

**Форма вызова [`event_dispatch`](../net.lm2#L15148):**

```lm2
net\event\libevent\dispatch()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [event.c:1823](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-1823)

Источник: [event.c:1818](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/event.c#L1818) · [event_compat.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event_compat.h#L77) · [event_compat.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event_compat.h#L89)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_efc3bbd289e3c4ab"></a>
## `event_enable_debug_logging`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `which` | `ev_uint32_t` | Управляет включением отладочных сообщений.  Эта опция пока не используется; для прямой совместимости необходимо передать константу "EVENT_DBG_ALL", чтобы включить журналы отладки, или "EVENT_DBG_NONE", чтобы отключить журналы отладки. |

```c
EVENT2_EXPORT_SYMBOL void event_enable_debug_logging ( ev_uint32_t which )
```

Включите журналы отладки и отправьте их обработчику журналов по умолчанию.

Это глобальная настройка; если вы собираетесь его вызывать, вы должны вызывать его перед любыми вызовами, создающими базу событий.  Вы должны вызвать его перед любым многопоточным использованием Libevent.

Журналы отладки содержат много информации.

**Нативный результат:** `void`.

**Форма вызова [`event_enable_debug_logging`](../net.lm2#L10393):**

```lm2
net\event\libevent\enable_debug_logging(input_which)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [log.c:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Flog.c&lang=ru#line-76)

Источник: [event.h:760](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L760) · [event.h:775](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L775)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_e9b803f2008e5ae7"></a>
## `event_enable_debug_mode`

### Аргументы

Без аргументов.

```c
EVENT2_EXPORT_SYMBOL void event_enable_debug_mode ( void )
```

Включите в Libevent некоторые относительно дорогостоящие проверки отладки, которые обычно отключаются. Как правило, эти проверки приводят к тому, что код, который в противном случае загадочным образом вышел бы из строя, раньше терпит неудачу с ошибкой утверждения. Обратите внимание, что этот method необходимо вызывать до создания каких-либо событий или event_bases.

В настоящее время режим отладки может обнаружить следующие ошибки:
Событие переназначается при его добавлении. Любая function вызывается по неназначенному событию.

Обратите внимание, что режим отладки использует memory для отслеживания каждого события, которое было инициализировано (через event_assign, event_set,  или event_new), но еще не выпущено (через event_free или event_debug_unassign).  Если вы хотите использовать режим отладки и у вас заканчивается memory, вам нужно будет использовать event_debug_unassign, чтобы явно прекратить отслеживание событий, которые больше не считаются настройкой.

**Нативный результат:** `void`.

см.: event_debug_unassign()

**Форма вызова [`event_enable_debug_mode`](../net.lm2#L15303):**

```lm2
net\event\libevent\enable_debug_mode()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [event.c:570](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-570)

Источник: [event.h:301](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L301) · [event.h:322](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L322)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_1f6439cc0eccf628"></a>
## `event_finalize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `uint` | Флаги режима завершения, определённые API libevent. † |
| `arg2` | `@struct_event` | Зарегистрированное событие с условиями срабатывания и состоянием обработчика. † |
| `arg3` | `event_finalize_callback_fn` | Обработчик, вызываемый после безопасного завершения события. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int event_finalize ( unsigned , struct event * , event_finalize_callback_fn )
```

**Нативный результат:** `int`.

**Форма вызова [`event_finalize`](../net.lm2#L15095):**

```lm2
net\event\libevent\finalize(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [event.c:2291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-2291)

Источник: [event.h:1179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1179) · [event.c:2291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/event.c#L2291)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_bc8d1f5cbcad48ff"></a>
## `event_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@struct_event` | Зарегистрированное событие с условиями срабатывания и состоянием обработчика. † |

```c
EVENT2_EXPORT_SYMBOL void event_free ( struct event * )
```

Освободить событие структуры, * возвращенное функцией event_new().

Если событие является ожидающим или активным, эта function сначала делает его не ожидающим и неактивным.

**Нативный результат:** `void`.

**Форма вызова [`event_free`](../net.lm2#L16128):**

```lm2
net\event\libevent\free(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [event.c:2237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-2237)

Источник: [event.h:1134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1134) · [event.h:1141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1141) · [event.c:2237](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/event.c#L2237)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_746a868276127e3e"></a>
## `event_free_finalize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `uint` | Флаги режима завершения, определённые API libevent. † |
| `arg2` | `@struct_event` | Зарегистрированное событие с условиями срабатывания и состоянием обработчика. † |
| `arg3` | `event_finalize_callback_fn` | Обработчик, вызываемый после безопасного завершения события. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int event_free_finalize ( unsigned , struct event * , event_finalize_callback_fn )
```

**Нативный результат:** `int`.

**Форма вызова [`event_free_finalize`](../net.lm2#L15102):**

```lm2
net\event\libevent\free_finalize(input_arg1 input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [event.c:2297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-2297)

Источник: [event.h:1181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1181) · [event.c:2297](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/event.c#L2297)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_b312bc72d410bb17"></a>
## `event_get_assignment`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `event` | `@const_struct_event` | Зарегистрированное событие с условиями срабатывания и состоянием обработчика. † |
| `base_out` | `@@struct_event_base` | Экземпляр цикла обработки зарегистрированных событий. † |
| `fd_out` | `@evutil_socket_t` | Принимает дескриптор сокета или сигнала, назначенный событию. † |
| `events_out` | `@short` | Принимает флаги регистрации события. † |
| `callback_out` | `@event_callback_fn` | Принимает обработчик, зарегистрированный для события. † |
| `arg_out` | `@@` | Принимает контекст приложения, зарегистрированный с обработчиком. † |

```c
EVENT2_EXPORT_SYMBOL void event_get_assignment ( const struct event * event , struct event_base * * base_out , evutil_socket_t * fd_out , short * events_out , event_callback_fn * callback_out , void * * arg_out )
```

Извлеките _all_ argument, данных для создания данного события. event_base копируется в *base_out, fd копируется в *fd_out и так далее.

Если какой-либо из argument "_out" равен NULL, он будет проигнорирован.

**Нативный результат:** `void`.

**Форма вызова [`event_get_assignment`](../net.lm2#L11712):**

```lm2
net\event\libevent\get_assignment(input_event input_base_out input_fd_out input_events_out input_callback_out input_arg_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [event.c:2433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-2433)

Источник: [event.h:1379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1379) · [event.h:1387](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1387)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_876d5ec66524be9a"></a>
## `event_get_base`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ev` | `@const_struct_event` | Зарегистрированное событие с условиями срабатывания и состоянием обработчика. † |

**Тип результата LMX:** `@struct_event_base`.

```c
EVENT2_EXPORT_SYMBOL struct event_base * event_get_base ( const struct event * ev )
```

Получите event_base, связанный с событием.

**Нативный результат:** `struct event_base *`.

**Форма вызова [`event_get_base`](../net.lm2#L15455):**

```lm2
net\event\libevent\get_base(input_ev)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [event.c:2463](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-2463)

Источник: [event.h:1348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1348) · [event.h:1352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1352)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_2754c559ffe777be"></a>
## `event_get_callback`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ev` | `@const_struct_event` | Зарегистрированное событие с условиями срабатывания и состоянием обработчика. † |

**Тип результата LMX:** `event_callback_fn`.

```c
EVENT2_EXPORT_SYMBOL event_callback_fn event_get_callback ( const struct event * ev )
```

Верните callback, назначенный событию.

**Нативный результат:** `event_callback_fn`.

**Форма вызова [`event_get_callback`](../net.lm2#L15408):**

```lm2
net\event\libevent\get_callback(input_ev)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [event.c:2477](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-2477)

Источник: [event.h:1360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1360) · [event.h:1364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1364)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_af6efc3fea85cb56"></a>
## `event_get_callback_arg`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ev` | `@const_struct_event` | Зарегистрированное событие с условиями срабатывания и состоянием обработчика. † |

**Тип результата LMX:** `@`.

```c
EVENT2_EXPORT_SYMBOL void * event_get_callback_arg ( const struct event * ev )
```

Верните argument callback, назначенный событию.

**Нативный результат:** `void *`.

**Форма вызова [`event_get_callback_arg`](../net.lm2#L15445):**

```lm2
net\event\libevent\get_callback_arg(input_ev)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [event.c:2484](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-2484)

Источник: [event.h:1366](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1366) · [event.h:1370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1370)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_04636c34fce4a57e"></a>
## `event_get_events`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ev` | `@const_struct_event` | Зарегистрированное событие с условиями срабатывания и состоянием обработчика. † |

**Тип результата LMX:** `short`.

```c
EVENT2_EXPORT_SYMBOL short event_get_events ( const struct event * ev )
```

Возвращает события (EV_READ, EV_WRITE, etc), назначенные событию.

**Нативный результат:** `short`.

**Форма вызова [`event_get_events`](../net.lm2#L15465):**

```lm2
net\event\libevent\get_events(input_ev)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [event.c:2470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-2470)

Источник: [event.h:1354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1354) · [event.h:1358](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1358)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_02b8e224202ffb03"></a>
## `event_get_fd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ev` | `@const_struct_event` | Зарегистрированное событие с условиями срабатывания и состоянием обработчика. † |

**Тип результата LMX:** `evutil_socket_t`.

```c
EVENT2_EXPORT_SYMBOL evutil_socket_t event_get_fd ( const struct event * ev )
```

Получите socket или сигнал, назначенный событию, или -1, если у события нет socket.

**Нативный результат:** `evutil_socket_t`.

**Форма вызова [`event_get_fd`](../net.lm2#L15418):**

```lm2
net\event\libevent\get_fd(input_ev)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [event.c:2456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-2456)

Источник: [event.h:1341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1341) · [event.h:1346](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1346)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_8de02d7f0609a3eb"></a>
## `event_get_method`

### Аргументы

Без аргументов.

**Тип результата LMX:** `const_char_ptr`.

```c
EVENT2_EXPORT_SYMBOL const char * event_get_method ( void )
```

Получите механизм уведомления о событиях ядра, используемый Libevent.

thread-safe интерфейс не требуется — информация должна быть одинаковой для всех thread.

**Нативный результат:** `const char *`.

устарела: эта function устарела и заменена на event_base_get_method(). Его использование устарело, поскольку оно основано на базе "current", настроенной с помощью event_init().

см.: event_base_get_method()

**Форма вызова [`event_get_method`](../net.lm2#L15112):**

```lm2
net\event\libevent\get_method()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [event.c:3487](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-3487)

Источник: [event.c:3481](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/event.c#L3481) · [event_compat.h:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event_compat.h#L151) · [event_compat.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event_compat.h#L161)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_eedf035434ef784a"></a>
## `event_get_priority`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ev` | `@const_struct_event` | Зарегистрированное событие с условиями срабатывания и состоянием обработчика. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int event_get_priority ( const struct event * ev )
```

Возвращает приоритет события.

**Нативный результат:** `int`.

см.: event_priority_init(), event_get_priority()

**Форма вызова [`event_get_priority`](../net.lm2#L15428):**

```lm2
net\event\libevent\get_priority(input_ev)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [event.c:2491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-2491)

Источник: [event.h:1372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1372) · [event.h:1377](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1377)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_ccce22e58de3d749"></a>
## `event_get_struct_event_size`

### Аргументы

Без аргументов.

**Тип результата LMX:** `size_t`.

```c
EVENT2_EXPORT_SYMBOL size_t event_get_struct_event_size ( void )
```

Возвращает размер события структуры, с которым была скомпилирована библиотека Libevent.

Это будет не GREATER, а sizeof(struct event), если вы используете ту же версию Libevent, с которой было создано ваше приложение, но в противном случае это может быть не так.

Обратите внимание, что это может быть SMALLER, а не sizeof(struct event), если какая-то будущая версия Libevent добавит дополнительное дополнение в конец события структуры.
Мы могли бы сделать это, чтобы обеспечить совместимость ABI между различными версиями Libevent.

**Нативный результат:** `size_t`.

**Форма вызова [`event_get_struct_event_size`](../net.lm2#L15293):**

```lm2
net\event\libevent\get_struct_event_size()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [event.c:2450](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-2450)

Источник: [event.h:1391](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1391) · [event.h:1405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1405)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_565dea319d22dc70"></a>
## `event_get_supported_methods`

### Аргументы

Без аргументов.

**Тип результата LMX:** `const_char_ptr_ptr`.

```c
EVENT2_EXPORT_SYMBOL const char * * event_get_supported_methods ( void )
```

Получает все механизмы уведомления о событиях, поддерживаемые Libevent.

Эта function возвращает механизм событий в порядке, предпочитаемом Libevent.  Обратите внимание, что этот список будет включать все серверные части, для которых Libevent скомпилировал поддержку, и не обязательно проверять ваш OS, чтобы узнать, имеет ли он необходимые ресурсы.

**Результат:** array с pointer на имена method поддержки.
Конец array обозначается pointer NULL.  При возникновении ошибки возвращается NULL.

**Форма вызова [`event_get_supported_methods`](../net.lm2#L15130):**

```lm2
net\event\libevent\get_supported_methods()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [event.c:1104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-1104)

Источник: [event.h:384](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L384) · [event.h:397](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L397)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_282483f696452efa"></a>
## `event_get_version`

### Аргументы

Без аргументов.

**Тип результата LMX:** `const_char_ptr`.

```c
EVENT2_EXPORT_SYMBOL const char * event_get_version ( void )
```

Получите версию Libevent.

Обратите внимание, что это даст вам версию библиотеки, с которой вы в данный момент связаны, а не версию заголовков, с которыми вы скомпилировали.

function для отладки

**Результат:** string, содержащая номер версии Libevent

**Форма вызова [`event_get_version`](../net.lm2#L15119):**

```lm2
net\event\libevent\get_version()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [event.c:3470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-3470)

Источник: [event.c:3467](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/event.c#L3467) · [event.h:1407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1407) · [event.h:1417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1417)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_b2418429c3610cc0"></a>
## `event_get_version_number`

### Аргументы

Без аргументов.

**Тип результата LMX:** `ev_uint32_t`.

```c
EVENT2_EXPORT_SYMBOL ev_uint32_t event_get_version_number ( void )
```

Возвращает числовое представление версии Либевента.

Обратите внимание, что это даст вам версию библиотеки, с которой вы сейчас связаны, а не версию заголовков, которые вы использовали для компиляции.

В этом format используется по одному byte для основной, дополнительной и исправленной частей номера версии.  Младший byte не используется.  Например, версия 2.0.1-alpha имеет числовое представление 0x02000100.

**Нативный результат:** `ev_uint32_t`.

**Форма вызова [`event_get_version_number`](../net.lm2#L15139):**

```lm2
net\event\libevent\get_version_number()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [event.c:3476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-3476)

Источник: [event.h:1419](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1419) · [event.h:1431](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1431)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_eee68f0be5c6c451"></a>
## `event_gettime_monotonic`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `base` | `@struct_event_base` | Экземпляр цикла обработки зарегистрированных событий. † |
| `tp` | `@struct_timeval` | Принимает текущее монотонное время в виде timeval. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int event_gettime_monotonic ( struct event_base * base , struct timeval * tp )
```

Запросите текущее монотонное время у таймера для структуры event_base.

Получите монотонное время для этого таймера event_base.

**Нативный результат:** `int`.

**Форма вызова [`event_gettime_monotonic`](../net.lm2#L13906):**

```lm2
net\event\libevent\gettime_monotonic(input_base input_tp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [event.c:1090](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-1090)

Источник: [event.c:1088](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/event.c#L1088) · [event.h:399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L399) · [event.h:403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L403)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_69f3cf2b2df44ac0"></a>
## `event_init`

### Аргументы

Без аргументов.

**Тип результата LMX:** `@struct_event_base`.

```c
EVENT2_EXPORT_SYMBOL struct event_base * event_init ( void )
```

Инициализируйте событие API.

Событие API необходимо инициализировать с помощью event_init(), прежде чем его можно будет использовать.  Устанавливает глобальную текущую базу, которая используется для событий, с которыми не связана никакая база.

**Нативный результат:** `struct event_base *`.

устарела: эта function устарела, поскольку она заменяет "current"
event_base,  и совершенно небезопасна для многопоточного использования.  Замена — event_base_new().

см.: event_base_set(), event_base_new()

**Форма вызова [`event_init`](../net.lm2#L15254):**

```lm2
net\event\libevent\init()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [event.c:505](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-505)

Источник: [event_compat.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event_compat.h#L61) · [event_compat.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event_compat.h#L75)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_9ac9ba8148ed8528"></a>
## `event_initialized`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ev` | `@const_struct_event` | structure событий для тестирования |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int event_initialized ( const struct event * ev )
```

Проверьте, может ли быть инициализирована structure событий.

function event_initialized() можно использовать для проверки инициализации события.

Предупреждение: эта function полезна только для того, чтобы отличить обнуленный участок memory от инициализированного события, ее легко можно спутать с неинициализированной memory.  Таким образом, его следует использовать только для того, чтобы отличить инициализированное событие от нуля.

**Результат:** 1, если structure может быть инициализирована, или 0, если она не была инициализирована.

**Форма вызова [`event_initialized`](../net.lm2#L15435):**

```lm2
net\event\libevent\initialized(input_ev)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [event.c:2424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-2424)

Источник: [event.h:1318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1318) · [event.h:1334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1334)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_b78a67b32c0d5076"></a>
## `event_loop`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `int` | Флаги запуска цикла событий, например одна итерация или неблокирующая диспетчеризация. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int event_loop ( int )
```

Обрабатывать события.

Эта function ведет себя как event_base_loop(), но использует базу "current".

не thread-safe

**Нативный результат:** `int`.

устарела: эта function признана устаревшей, поскольку она использует базу событий последнего вызова event_init и поэтому небезопасна для многопоточного использования.  Замена — event_base_loop().

см.: event_base_loop(), event_init()

**Форма вызова [`event_loop`](../net.lm2#L11114):**

```lm2
net\event\libevent\loop(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [event.c:1931](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-1931)

Источник: [event.c:1928](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/event.c#L1928) · [event_compat.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event_compat.h#L91) · [event_compat.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event_compat.h#L103) · [event.c:1931](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/event.c#L1931)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_c53d66998a1b17a8"></a>
## `event_loopbreak`

### Аргументы

Без аргументов.

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int event_loopbreak ( void )
```

Немедленно прервите активную функцию event_loop().

Эта function ведет себя как event_base_loopbreakt(), за исключением того, что она использует базу "current".

**Нативный результат:** `int`.

устарела: эта function признана устаревшей, поскольку она использует базу событий последнего вызова event_init и поэтому небезопасна для многопоточного использования.  Замена — event_base_loopbreak().

см.: event_base_loopbreak(), event_init()

**Форма вызова [`event_loopbreak`](../net.lm2#L15209):**

```lm2
net\event\libevent\loopbreak()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [event.c:1865](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-1865)

Источник: [event_compat.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event_compat.h#L122) · [event_compat.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event_compat.h#L135)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_3431ed0ada413295"></a>
## `event_loopexit`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@const_struct_timeval` | Задержка до выхода из цикла событий; отсутствие интервала запрашивает выход после текущих обработчиков. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int event_loopexit ( const struct timeval * )
```

Выйдите из event loop по истечении указанного времени.

Эта function ведет себя как event_base_loopexit(), за исключением того, что она использует базу "current".

**Нативный результат:** `int`.

устарела: эта function признана устаревшей, поскольку она использует базу событий последнего вызова event_init и поэтому небезопасна для многопоточного использования.  Замена — event_base_loopexit().

см.: event_init, event_base_loopexit()

**Форма вызова [`event_loopexit`](../net.lm2#L15635):**

```lm2
net\event\libevent\loopexit(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [event.c:1851](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-1851)

Источник: [event_compat.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event_compat.h#L106) · [event_compat.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event_compat.h#L119) · [event.c:1851](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/event.c#L1851)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_accc9cbe27e2fbae"></a>
## `event_new`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@struct_event_base` | Экземпляр цикла обработки зарегистрированных событий. † |
| `arg2` | `evutil_socket_t` | Дескриптор сокета или номер сигнала, наблюдаемый новым событием. † |
| `arg3` | `short` | Маска события для выбора чтения, записи, сигнала, постоянства и других флагов регистрации. † |
| `arg4` | `event_callback_fn` | Обработчик, вызываемый при активации события. † |
| `arg5` | `@` | Контекст приложения для обработчика события. † |

**Тип результата LMX:** `@struct_event`.

```c
EVENT2_EXPORT_SYMBOL struct event * event_new ( struct event_base * , evutil_socket_t , short , event_callback_fn , void * )
```

Выделите и назначьте новую structure событий, готовую к добавлению.

function event_new() возвращает новое событие, которое можно использовать в будущих вызовах event_add() и event_del().  argument fd и event определяют, какие условия вызовут событие; argument callback и callback_arg сообщают Libevent, что делать, когда событие становится активным.

Если события содержат один из EV_READ, EV_WRITE,  или EV_READ|EV_WRITE, , то fd — это file descriptor или socket, который должен отслеживаться на предмет готовности к чтению, готовности к записи или готовности к любой операции (соответственно).  Если события содержат EV_SIGNAL, то fd — это номер сигнала, которого следует ожидать.  Если события не содержат ни одного из этих flag, то событие может быть вызвано только timeout или ручной активацией с помощью event_active(): В этом случае fd должен быть -1.

flag EV_PERSIST также можно передать в argument событий: он делает event_add() постоянным до тех пор, пока не будет вызван event_del().

flag EV_ET совместим с EV_READ и EV_WRITE и поддерживается только некоторыми серверными модулями.  Он сообщает Libevent использовать события, запускаемые по фронту.

flag EV_TIMEOUT здесь не действует.

Это нормально, когда несколько событий прослушивают один и тот же fds; но они либо все должны запускаться по фронту, либо не все должны запускаться по фронту.

Когда событие станет активным, event loop запустит предоставленную callback с тремя argument.  Первым будет предоставленное значение fd.  Второе будет битовым полем событий, которые сработали:
EV_READ, EV_WRITE,  или EV_SIGNAL.  Здесь flag EV_TIMEOUT указывает на то, что произошел timeout, а EV_ET указывает на то, что произошло событие, инициированное фронтом.  Третьим событием будет предоставленный вами pointer callback_arg.

**Результат:** вновь выделенное событие структуры, которое позже должно быть освобождено с помощью event_free() или NULL, если произошла ошибка.

см.: event_free(), event_add(), event_del(), event_assign()

**Форма вызова [`event_new`](../net.lm2#L13681):**

```lm2
net\event\libevent\new(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [event.c:2222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-2222)

Источник: [event.h:1041](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1041) · [event.h:1090](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1090)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_f3a71d0a07fff951"></a>
## `event_once`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `evutil_socket_t` | Дескриптор сокета или номер сигнала, наблюдаемый событием. † |
| `arg2` | `short` | Регистрируемые флаги чтения, записи, сигнала и постоянства события. † |
| `arg3` | `event_once_arg3_callback` | Обработчик, вызываемый при активности зарегистрированного события. † |
| `arg4` | `@` | Контекст приложения для зарегистрированного обработчика события. † |
| `arg5` | `@const_struct_timeval` | Интервал тайм-аута однократного события. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int event_once ( evutil_socket_t , short , void ( * ) ( evutil_socket_t , short , void * ) , void * , const struct timeval * )
```

Запланируйте одноразовое событие.

не потокобезопасен, событие запланировано один раз.

**Нативный результат:** `int`.

устарела: эта function устарела и заменена на event_base_once(). Его использование устарело, поскольку оно основано на базе "current", настроенной с помощью event_init().

см.: event_base_once()

**Форма вызова [`event_once`](../net.lm2#L11461):**

```lm2
net\event\libevent\once(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [event.c:2056](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-2056)

Источник: [event.c:2054](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/event.c#L2054) · [event_compat.h:137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event_compat.h#L137) · [event_compat.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event_compat.h#L147) · [event.c:2056](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/event.c#L2056)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_3d029b55a8ce4e45"></a>
## `event_pending`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ev` | `@const_struct_event` | структура события, ранее переданная в event_add() |
| `events` | `short` | запрошенный type события; любой из EV_TIMEOUT\|EV_READ\| EV_WRITE\|EV_SIGNAL |
| `tv` | `@struct_timeval` | если это field не NULL и событие имеет timeout, в этом field указывается время истечения timeout. |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int event_pending ( const struct event * ev , short events , struct timeval * tv )
```

Проверяет, ожидается ли определенное событие или запланировано.

**Результат:** true, если событие ожидает какого-либо события в 'what' (то есть оно было добавлено) или 0, если событие не добавлено.

**Форма вызова [`event_pending`](../net.lm2#L11730):**

```lm2
net\event\libevent\pending(input_ev input_events input_tv)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [event.c:2389](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-2389)

Источник: [event.h:1293](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1293) · [event.h:1307](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1307)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_fce1877ea7d570ea"></a>
## `event_priority_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `int` | Число настраиваемых очередей приоритета событий. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int event_priority_init ( int )
```

Установите количество различных приоритетов событий.

**Нативный результат:** `int`.

устарела: эта function признана устаревшей, поскольку ее легко сбить с толку многократными вызовами event_init(), а также потому, что она небезопасна для многопоточного использования.  Замена — event_base_priority_init().

см.: event_base_priority_init()

**Форма вызова [`event_priority_init`](../net.lm2#L11120):**

```lm2
net\event\libevent\priority_init(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [event.c:1234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-1234)

Источник: [event_compat.h:164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event_compat.h#L164) · [event_compat.h:174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event_compat.h#L174) · [event.c:1234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/event.c#L1234)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_b4a6eecfbab6efc9"></a>
## `event_priority_set`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@struct_event` | Зарегистрированное событие с условиями срабатывания и состоянием обработчика. † |
| `arg2` | `int` | Индекс очереди приоритета, назначаемой событию. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int event_priority_set ( struct event * , int )
```

Назначьте приоритет событию.

Установите приоритет события. Если событие уже запланировано, изменить приоритет не получится.

**Результат:** 0 в случае успеха или -1 в случае ошибки.

см.: event_priority_init(), event_get_priority()

**Форма вызова [`event_priority_set`](../net.lm2#L14062):**

```lm2
net\event\libevent\priority_set(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [event.c:2370](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-2370)

Источник: [event.c:2364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/event.c#L2364) · [event.h:1481](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1481) · [event.h:1490](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1490) · [event.c:2370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/event.c#L2370)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_98430fd82ca93f36"></a>
## `event_reinit`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `base` | `@struct_event_base` | база событий, которую необходимо повторно инициализировать |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int event_reinit ( struct event_base * base )
```

Повторная инициализация базы событий после разветвления

Некоторые механизмы событий не сохраняются после разветвления.   Базу событий необходимо повторно инициализировать с помощью function event_reinit().

повторно инициализировать базу событий после разветвления

**Результат:** 0 в случае успеха или -1, если некоторые события не удалось добавить повторно.

см.: event_base_new()

**Форма вызова [`event_reinit`](../net.lm2#L16233):**

```lm2
net\event\libevent\reinit(input_base)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [event.c:981](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-981)

Источник: [event.c:979](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/event.c#L979) · [event.h:346](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L346) · [event.h:357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L357)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_49cb31e91471149a"></a>
## `event_remove_timer`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ev` | `@struct_event` | структура события, инициализированная с помощью event_assign() или event_new() |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int event_remove_timer ( struct event * ev )
```

Удалите таймер из ожидающего события, не удаляя само событие.

Если у события есть запланированный timeout, эта function отменяет его планирование, но в противном случае оставляет событие ожидающим.

**Результат:** 0 в случае успеха или -1 в случае ошибки.

**Форма вызова [`event_remove_timer`](../net.lm2#L16153):**

```lm2
net\event\libevent\remove_timer(input_ev)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [event.c:2588](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-2588)

Источник: [event.h:1235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1235) · [event.h:1245](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1245)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_0c0a9029fd0d6ad0"></a>
## `event_self_cbarg`

### Аргументы

Без аргументов.

**Тип результата LMX:** `@`.

```c
EVENT2_EXPORT_SYMBOL void * event_self_cbarg ( void )
```

Возвращает значение, используемое для указания того, что само событие должно использоваться в качестве argument callback.

function event_new() принимает argument callback, который передается callback события. Чтобы указать, что argument, передаваемый в callback, является событием, которое возвращает event_new(), передайте return value event_self_cbarg() в качестве argument callback для event_new().

Например:

struct event *ev = event_new(base, sock,events,callback,%event_self_cbarg());

Для совместимости с event_new() можно передать return value этой function в качестве argument callback для event_assign() — это дает тот же результат, что и прямая передача события.

**Результат:** значение, которое будет передано в качестве argument callback в event_new() или event_assign().

см.: event_new(), event_assign()

**Форма вызова [`event_self_cbarg`](../net.lm2#L15219):**

```lm2
net\event\libevent\self_cbarg()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [event.c:2202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-2202)

Источник: [event.h:1016](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1016) · [event.h:1039](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1039)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_f3df4d48eb089c26"></a>
## `event_set`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@struct_event` | Зарегистрированное событие с условиями срабатывания и состоянием обработчика. † |
| `arg2` | `evutil_socket_t` | Дескриптор сокета или номер сигнала, наблюдаемый событием. † |
| `arg3` | `short` | Регистрируемые флаги чтения, записи, сигнала и постоянства события. † |
| `arg4` | `event_set_arg4_callback` | Обработчик, вызываемый при активности зарегистрированного события. † |
| `arg5` | `@` | Контекст приложения для зарегистрированного обработчика события. † |

```c
EVENT2_EXPORT_SYMBOL void event_set ( struct event * , evutil_socket_t , short , void ( * ) ( evutil_socket_t , short , void * ) , void * )
```

Подготовьте structure события для добавления.

**Нативный результат:** `void`.

устарело: event_set() не рекомендуется для нового кода, поскольку в большинстве случаев для безопасности требуется последующий вызов event_base_set().
Вместо этого используйте event_assign() или event_new().

**Форма вызова [`event_set`](../net.lm2#L14048):**

```lm2
net\event\libevent\set(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [event.c:2193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-2193)

Источник: [event_compat.h:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event_compat.h#L176) · [event_compat.h:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event_compat.h#L184) · [event.c:2193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/event.c#L2193)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_13e00eb557254393"></a>
## `event_set_fatal_callback`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cb` | `event_fatal_cb` | Обработчик уведомления о фатальных ошибках libevent. † |

```c
EVENT2_EXPORT_SYMBOL void event_set_fatal_callback ( event_fatal_cb cb )
```

Переопределить поведение Libevent в случае фатальной внутренней ошибки.

По умолчанию Libevent вызовет выход (1), если ошибка программирования делает невозможным продолжение правильной работы.  Эта function позволяет вместо этого предоставить другой callback.  Обратите внимание: если function когда-либо вызывается, это означает, что что-то не так с вашей программой или с Libevent: любые последующие вызовы Libevent могут привести к неопределенному поведению.

Libevent (почти) всегда регистрирует сообщение EVENT_LOG_ERR перед вызовом этой function; посмотрите последнее сообщение журнала, чтобы узнать, почему Libevent умер.

**Нативный результат:** `void`.

**Форма вызова [`event_set_fatal_callback`](../net.lm2#L10608):**

```lm2
net\event\libevent\set_fatal_callback(input_cb)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [log.c:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Flog.c&lang=ru#line-84)

Источник: [event.h:742](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L742) · [event.h:755](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L755)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_5140adb135a0dd90"></a>
## `event_set_log_callback`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cb` | `event_log_cb` | function, принимающая два argument: integer между EVENT_LOG_DEBUG и EVENT_LOG_ERR и string.  Если cb — NULL, то используется журнал по умолчанию.  Примечание. Предоставляемая вами function *не должна* вызывать какие-либо другие function libevent.  Это может привести к неопределенному поведению. |

```c
EVENT2_EXPORT_SYMBOL void event_set_log_callback ( event_log_cb cb )
```

Перенаправить сообщения журнала Libevent.

**Нативный результат:** `void`.

**Форма вызова [`event_set_log_callback`](../net.lm2#L10640):**

```lm2
net\event\libevent\set_log_callback(input_cb)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [log.c:213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Flog.c&lang=ru#line-213)

Источник: [event.h:722](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L722) · [event.h:733](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L733)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_3581fd1e57f8cde2"></a>
## `event_set_mem_functions`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `malloc_fn` | `event_set_mem_functions_malloc_fn_callback` | Замена malloc. |
| `realloc_fn` | `event_set_mem_functions_realloc_fn_callback` | Замена Realloc |
| `free_fn` | `event_set_mem_functions_free_fn_callback` | Замена бесплатно. |

```c
EVENT2_EXPORT_SYMBOL void event_set_mem_functions ( void * ( * malloc_fn ) ( size_t sz ) , void * ( * realloc_fn ) ( void * ptr , size_t sz ) , void ( * free_fn ) ( void * ptr ) )
```

Переопределить function, которые Libevent использует для управления memory.

Обычно для выделения memory Libevent использует стандартные function libc malloc, realloc и free.  Передача замен этих function в event_set_mem_functions() отменяет это поведение.

Обратите внимание, что вся memory, возвращаемая из Libevent, будет выделена function замены, а не malloc() и realloc().  Таким образом, если вы заменили эти function, они не будут соответствовать memory free(), которую вы получаете от Libevent.  Вместо этого вы должны использовать предоставленную вами замену free_fn.

Также обратите внимание, что если вы собираетесь вызвать эту function, вам следует сделать это перед любым вызовом любой function Libevent, выполняющей распределение.
В противном случае эти function выделят свою memory с помощью malloc(), а затем освободит ее с помощью предоставленного вами free_fn.

**Нативный результат:** `void`.

**Форма вызова [`event_set_mem_functions`](../net.lm2#L11389):**

```lm2
net\event\libevent\set_mem_functions(input_malloc_fn input_realloc_fn input_free_fn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [event.c:3585](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-3585)

Источник: [event.h:1516](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1516) · [event.h:1539](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1539)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_5c55989ab83d6f48"></a>
## `evhttp_accept_socket`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `http` | `@struct_evhttp` | pointer на object evhttp |
| `fd` | `evutil_socket_t` | socket fd, готовый принимать соединения |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evhttp_accept_socket ( struct evhttp * http , evutil_socket_t fd )
```

Заставляет сервер HTTP принимать соединения через указанный socket.

Это может быть полезно для создания socket и последующего разветвления нескольких instance http-сервера или когда socket был передан через передачу file descriptor в ситуациях, когда http-серверы не имеют разрешений на привязку к порту с низким номером.

Может вызываться несколько раз, чтобы http-сервер прослушивал несколько разных socket.

**Результат:** 0 в случае успеха, -1 в случае неудачи.

см.: evhttp_bind_socket()

**Форма вызова [`evhttp_accept_socket`](../net.lm2#L14473):**

```lm2
net\event\libevent\evhttp_accept_socket(input_http input_fd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:3750](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-3750)

Источник: [http.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L117) · [http.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L134)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_5bb74b73b35094a2"></a>
## `evhttp_accept_socket_with_handle`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `http` | `@struct_evhttp` | pointer на object evhttp |
| `fd` | `evutil_socket_t` | socket fd, готовый принимать соединения |

**Тип результата LMX:** `@struct_evhttp_bound_socket`.

```c
EVENT2_EXPORT_SYMBOL struct evhttp_bound_socket * evhttp_accept_socket_with_handle ( struct evhttp * http , evutil_socket_t fd )
```

Подобен evhttp_accept_socket(), но возвращает handle для ссылки на socket.

Возвращенный pointer недействителен после освобождения `http`.

**Результат:** handle socket в случае успеха, NULL в случае неудачи.

см.: evhttp_accept_socket(), evhttp_del_accept_socket()

**Форма вызова [`evhttp_accept_socket_with_handle`](../net.lm2#L14486):**

```lm2
net\event\libevent\evhttp_accept_socket_with_handle(input_http input_fd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:3771](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-3771)

Источник: [http.h:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L136) · [http.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L147)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_a9bcb9001b826de8"></a>
## `evhttp_add_header`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `headers` | `@struct_evkeyvalq` | object evkeyvalq, к которому нужно добавить заголовок |
| `key` | `const_char_ptr` | название заголовка |
| `value` | `const_char_ptr` | значение, принадлежащее заголовку |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evhttp_add_header ( struct evkeyvalq * headers , const char * key , const char * value )
```

Добавляет заголовок в список существующих заголовков.

**Результат:** 0 в случае успеха, -1 в противном случае.

см.: evhttp_find_header(), evhttp_clear_headers()

**Форма вызова [`evhttp_add_header`](../net.lm2#L14841):**

```lm2
net\event\libevent\evhttp_add_header(input_headers input_key input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:2002](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-2002)

Источник: [http.h:877](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L877) · [http.h:887](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L887)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_2bd6e4f6532a56b5"></a>
## `evhttp_add_server_alias`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `http` | `@struct_evhttp` | object evhttp |
| `alias` | `const_char_ptr` | псевдоним, который нужно добавить |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evhttp_add_server_alias ( struct evhttp * http , const char * alias )
```

Добавьте псевдоним сервера к object http. object http может быть виртуальным хостом или основным сервером.

**Нативный результат:** `int`.

см.: evhttp_add_remove_alias()

**Форма вызова [`evhttp_add_server_alias`](../net.lm2#L14309):**

```lm2
net\event\libevent\evhttp_add_server_alias(input_http input_alias)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:3972](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-3972)

Источник: [http.h:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L338) · [http.h:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L347)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_bde3e99fb7c38eaa"></a>
## `evhttp_add_virtual_host`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `http` | `@struct_evhttp` | object evhttp, к которому нужно добавить виртуальный хост |
| `pattern` | `const_char_ptr` | шаблон glob, которому соответствует имя хоста. Сопоставление нечувствительно к регистру и в остальном соответствует обычному сопоставлению оболочки. |
| `vhost` | `@struct_evhttp` | виртуальный хост для добавления обычного http-сервера. |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evhttp_add_virtual_host ( struct evhttp * http , const char * pattern , struct evhttp * vhost )
```

Добавляет виртуальный хост на http-сервер.

Виртуальный хост — это недавно инициализированный object evhttp, для которого установлены callback запросов через evhttp_set_cb() или evhttp_set_gencb().  Большинство из них не имеют связанных с ним листинговых socket.

Если виртуальный хост не был удален к моменту вызова evhttp_free() на основном http-сервере, он также будет автоматически освобожден.

Возможно иметь иерархическую структуру виртуальных хостов.  Например: виртуальный хост с шаблоном *.example.com может иметь другие виртуальные хосты с шаблонами foo.example.com и bar.example.com, связанными с ним.

**Результат:** 0 в случае успеха, -1 в случае неудачи.

см.: evhttp_remove_virtual_host()

**Форма вызова [`evhttp_add_virtual_host`](../net.lm2#L14395):**

```lm2
net\event\libevent\evhttp_add_virtual_host(input_http input_pattern input_vhost)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:3940](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-3940)

Источник: [http.h:301](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L301) · [http.h:324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L324)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_eabf091a57387b23"></a>
## `evhttp_bind_listener`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `http` | `@struct_evhttp` | Экземпляр HTTP-сервера под управлением libevent. † |
| `listener` | `@struct_evconnlistener` | Объект прослушивания и приёма входящих сетевых соединений. † |

**Тип результата LMX:** `@struct_evhttp_bound_socket`.

```c
EVENT2_EXPORT_SYMBOL struct evhttp_bound_socket * evhttp_bind_listener ( struct evhttp * http , struct evconnlistener * listener )
```

Самый низкоуровневый method evhttp_bind/accept: принимает evconnlistener и возвращает evhttp_bound_socket. Слушатель будет освобожден, когда будет освобожден связанный socket.

**Нативный результат:** `struct evhttp_bound_socket *`.

**Форма вызова [`evhttp_bind_listener`](../net.lm2#L14552):**

```lm2
net\event\libevent\evhttp_bind_listener(input_http input_listener)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:3794](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-3794)

Источник: [http.h:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L149) · [http.h:155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L155)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_ca643d15856b170c"></a>
## `evhttp_bind_socket`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `http` | `@struct_evhttp` | pointer на object evhttp |
| `address` | `const_char_ptr` | string, содержащая адрес IP для прослушивания (2) |
| `port` | `ev_uint16_t` | номер порта для прослушивания |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evhttp_bind_socket ( struct evhttp * http , const char * address , ev_uint16_t port )
```

Привязывает сервер HTTP к указанному адресу и порту.

Может вызываться несколько раз для привязки одного и того же http-сервера к нескольким различным портам.

**Результат:** 0 в случае успеха, -1 в случае неудачи.

см.: evhttp_accept_socket()

**Форма вызова [`evhttp_bind_socket`](../net.lm2#L14344):**

```lm2
net\event\libevent\evhttp_bind_socket(input_http input_address input_port)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:3711](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-3711)

Источник: [http.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L88) · [http.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L101)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_a2a01e26d3708aa8"></a>
## `evhttp_bind_socket_with_handle`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `http` | `@struct_evhttp` | pointer на object evhttp |
| `address` | `const_char_ptr` | string, содержащая адрес IP для прослушивания (2) |
| `port` | `ev_uint16_t` | номер порта для прослушивания |

**Тип результата LMX:** `@struct_evhttp_bound_socket`.

```c
EVENT2_EXPORT_SYMBOL struct evhttp_bound_socket * evhttp_bind_socket_with_handle ( struct evhttp * http , const char * address , ev_uint16_t port )
```

Подобен evhttp_bind_socket(), но возвращает handle для ссылки на socket.

Возвращенный pointer недействителен после освобождения `http`.

**Результат:** handle socket в случае успеха, NULL в случае неудачи.

см.: evhttp_bind_socket(), evhttp_del_accept_socket()

**Форма вызова [`evhttp_bind_socket_with_handle`](../net.lm2#L14359):**

```lm2
net\event\libevent\evhttp_bind_socket_with_handle(input_http input_address input_port)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:3721](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-3721)

Источник: [http.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L103) · [http.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L115)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_d025311c594369c3"></a>
## `evhttp_bound_socket_get_fd`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bound_socket` | `@struct_evhttp_bound_socket` | handle, возвращаемый evhttp_{bind,accept}_socket_with_handle |

**Тип результата LMX:** `evutil_socket_t`.

```c
EVENT2_EXPORT_SYMBOL evutil_socket_t evhttp_bound_socket_get_fd ( struct evhttp_bound_socket * bound_socket )
```

Получите необработанный file descriptor, на который ссылается evhttp_bound_socket.

**Результат:** file descriptor, используемый привязанным socket

см.: evhttp_bind_socket_with_handle(), evhttp_accept_socket_with_handle()

**Форма вызова [`evhttp_bound_socket_get_fd`](../net.lm2#L16333):**

```lm2
net\event\libevent\evhttp_bound_socket_get_fd(input_bound_socket)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:3810](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-3810)

Источник: [http.h:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L197) · [http.h:205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L205)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_c2a93e7f95d112a7"></a>
## `evhttp_bound_socket_get_listener`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bound` | `@struct_evhttp_bound_socket` | Привязка HTTP-слушателя с привязанным сокетом и обработчиком соединений. † |

**Тип результата LMX:** `@struct_evconnlistener`.

```c
EVENT2_EXPORT_SYMBOL struct evconnlistener * evhttp_bound_socket_get_listener ( struct evhttp_bound_socket * bound )
```

Верните прослушиватель, используемый для реализации связанного socket.

**Нативный результат:** `struct evconnlistener *`.

**Форма вызова [`evhttp_bound_socket_get_listener`](../net.lm2#L16343):**

```lm2
net\event\libevent\evhttp_bound_socket_get_listener(input_bound)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:3816](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-3816)

Источник: [http.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L157) · [http.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L161)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_dd8499459c0f7981"></a>
## `evhttp_cancel_request`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `req` | `@struct_evhttp_request` | evhttp_request для отмены; req становится недействительным после этого вызова. |

```c
EVENT2_EXPORT_SYMBOL void evhttp_cancel_request ( struct evhttp_request * req )
```

Отменяет ожидающий запрос HTTP.

Отменяет текущий запрос HTTP.  callback, связанный с этим запросом, не выполняется, и object запроса освобождается.  Если запрос в настоящее время обрабатывается, например. это продолжается, соответствующий object evhttp_connection будет сброшен.

Запрос не может быть отменен, если его callback уже выполнен. Запрос может быть отменен повторно из его фрагментированного callback.

**Нативный результат:** `void`.

**Форма вызова [`evhttp_cancel_request`](../net.lm2#L16475):**

```lm2
net\event\libevent\evhttp_cancel_request(input_req)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:2870](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-2870)

Источник: [http.h:796](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L796) · [http.h:810](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L810)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_c8d397bf731d9387"></a>
## `evhttp_clear_headers`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `headers` | `@struct_evkeyvalq` | object evkeyvalq, из которого нужно удалить все заголовки |

```c
EVENT2_EXPORT_SYMBOL void evhttp_clear_headers ( struct evkeyvalq * headers )
```

Удаляет все заголовки из списка заголовков.

**Нативный результат:** `void`.

**Форма вызова [`evhttp_clear_headers`](../net.lm2#L16513):**

```lm2
net\event\libevent\evhttp_clear_headers(input_headers)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:1947](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-1947)

Источник: [http.h:889](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L889) · [http.h:895](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L895)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_93388c2d02ca7f83"></a>
## `evhttp_connection_base_bufferevent_new`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `base` | `@struct_event_base` | event_base, который будет использоваться для управления соединением. |
| `dnsbase` | `@struct_evdns_base` | dns_base, который будет использоваться для разрешения имен хостов; если не указано, разрешение имени хоста будет заблокировано. |
| `bev` | `@struct_bufferevent` | буферное событие, используемое для подключения к серверу; если NULL, будет создано событие буфера на основе socket.  Этот buffrevent будет освобожден при закрытии соединения.  На нем не должно быть установлено fd. |
| `address` | `const_char_ptr` | адрес, к которому можно подключиться |
| `port` | `ev_uint16_t` | порт для подключения |

**Тип результата LMX:** `@struct_evhttp_connection`.

```c
EVENT2_EXPORT_SYMBOL struct evhttp_connection * evhttp_connection_base_bufferevent_new ( struct event_base * base , struct evdns_base * dnsbase , struct bufferevent * bev , const char * address , ev_uint16_t port )
```

Создайте и верните object соединения, который можно использовать для выполнения запросов HTTP. object соединения пытается разрешить адрес и установить соединение, когда ему предоставляется object HTTP-запроса.

**Результат:** object evhttp_connection, который можно использовать для выполнения запросов, или NULL в случае ошибки

**Форма вызова [`evhttp_connection_base_bufferevent_new`](../net.lm2#L13879):**

```lm2
net\event\libevent\evhttp_connection_base_bufferevent_new(input_base input_dnsbase input_bev input_address input_port)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:2545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-2545)

Источник: [http.h:507](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L507) · [http.h:524](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L524)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_b1371f0f91385957"></a>
## `evhttp_connection_base_new`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `base` | `@struct_event_base` | event_base, который будет использоваться для управления соединением. |
| `dnsbase` | `@struct_evdns_base` | dns_base, который будет использоваться для разрешения имен хостов; если не указано, разрешение имени хоста будет заблокировано. |
| `address` | `const_char_ptr` | адрес, к которому можно подключиться |
| `port` | `ev_uint16_t` | порт для подключения |

**Тип результата LMX:** `@struct_evhttp_connection`.

```c
EVENT2_EXPORT_SYMBOL struct evhttp_connection * evhttp_connection_base_new ( struct event_base * base , struct evdns_base * dnsbase , const char * address , ev_uint16_t port )
```

Создайте и верните object соединения, который можно использовать для выполнения запросов HTTP. object соединения пытается разрешить адрес и установить соединение, когда ему предоставляется object HTTP-запроса.

**Результат:** object evhttp_connection, который можно использовать для выполнения запросов, или NULL в случае ошибки

**Форма вызова [`evhttp_connection_base_new`](../net.lm2#L13855):**

```lm2
net\event\libevent\evhttp_connection_base_new(input_base input_dnsbase input_address input_port)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:2621](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-2621)

Источник: [http.h:631](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L631) · [http.h:645](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L645)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_dfc597a067da642c"></a>
## `evhttp_connection_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `evcon` | `@struct_evhttp_connection` | HTTP-соединение под управлением libevent. † |

```c
EVENT2_EXPORT_SYMBOL void evhttp_connection_free ( struct evhttp_connection * evcon )
```

Освобождает http-соединение

Очистка object подключения

**Нативный результат:** `void`.

**Форма вызова [`evhttp_connection_free`](../net.lm2#L16385):**

```lm2
net\event\libevent\evhttp_connection_free(input_evcon)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:1230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-1230)

Источник: [http.c:1225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/http.c#L1225) · [http.h:712](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L712) · [http.h:714](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L714)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_6e39fed00f6fbf29"></a>
## `evhttp_connection_free_on_completion`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `evcon` | `@struct_evhttp_connection` | HTTP-соединение под управлением libevent. † |

```c
EVENT2_EXPORT_SYMBOL void evhttp_connection_free_on_completion ( struct evhttp_connection * evcon )
```

Отключает данный object соединения

Может использоваться, чтобы указать libevent освободить object соединения после завершения или сбоя последнего запроса.

**Нативный результат:** `void`.

**Форма вызова [`evhttp_connection_free_on_completion`](../net.lm2#L16391):**

```lm2
net\event\libevent\evhttp_connection_free_on_completion(input_evcon)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:1288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-1288)

Источник: [http.h:716](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L716) · [http.h:722](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L722)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_bea85a12ccce48b0"></a>
## `evhttp_connection_get_addr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `evcon` | `@struct_evhttp_connection` | HTTP-соединение под управлением libevent. † |

**Тип результата LMX:** `@const_struct_sockaddr`.

```c
EVENT2_EXPORT_SYMBOL const struct sockaddr * evhttp_connection_get_addr ( struct evhttp_connection * evcon )
```

Получите удаленный адрес, связанный с этим соединением. извлечено из getpeername() OR с сервера имен.

**Результат:** NULL, если getpeername() возвращает неудачный результат или соединение не установлено, в противном случае возвращается pointer на структуру sockaddr_storage.

**Форма вызова [`evhttp_connection_get_addr`](../net.lm2#L16356):**

```lm2
net\event\libevent\evhttp_connection_get_addr(input_evcon)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:2724](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-2724)

Источник: [http.h:768](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L768) · [http.h:776](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L776)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_b82018826c2951d6"></a>
## `evhttp_connection_get_base`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `req` | `@struct_evhttp_connection` | HTTP-соединение под управлением libevent. † |

**Тип результата LMX:** `@struct_event_base`.

```c
EVENT2_EXPORT_SYMBOL struct event_base * evhttp_connection_get_base ( struct evhttp_connection * req )
```

Возвращает базовый event_base для этого соединения.

**Нативный результат:** `struct event_base *`.

**Форма вызова [`evhttp_connection_get_base`](../net.lm2#L16401):**

```lm2
net\event\libevent\evhttp_connection_get_base(input_req)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:4247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-4247)

Источник: [http.h:698](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L698) · [http.h:702](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L702)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_7ee680783acce6ab"></a>
## `evhttp_connection_get_bufferevent`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `evcon` | `@struct_evhttp_connection` | HTTP-соединение под управлением libevent. † |

**Тип результата LMX:** `@struct_bufferevent`.

```c
EVENT2_EXPORT_SYMBOL struct bufferevent * evhttp_connection_get_bufferevent ( struct evhttp_connection * evcon )
```

Верните событие буфера, которое использует evhttp_connection.

**Нативный результат:** `struct bufferevent *`.

**Форма вызова [`evhttp_connection_get_bufferevent`](../net.lm2#L16366):**

```lm2
net\event\libevent\evhttp_connection_get_bufferevent(input_evcon)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:2609](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-2609)

Источник: [http.h:527](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L527) · [http.h:531](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L531)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_8aad19b3b26eaf43"></a>
## `evhttp_connection_get_peer`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `evcon` | `@struct_evhttp_connection` | HTTP-соединение под управлением libevent. † |
| `address` | `@@char` | Принимает строку адреса собеседника HTTP-соединения. † |
| `port` | `@ev_uint16_t` | Принимает TCP-порт собеседника HTTP-соединения. † |

```c
EVENT2_EXPORT_SYMBOL void evhttp_connection_get_peer ( struct evhttp_connection * evcon , char * * address , ev_uint16_t * port )
```

Получите удаленный адрес и порт, связанные с этим соединением.

**Нативный результат:** `void`.

**Форма вызова [`evhttp_connection_get_peer`](../net.lm2#L14253):**

```lm2
net\event\libevent\evhttp_connection_get_peer(input_evcon input_address input_port)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:2716](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-2716)

Источник: [http.h:763](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L763) · [http.h:765](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L765)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_002082a19f16e198"></a>
## `evhttp_connection_get_server`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `evcon` | `@struct_evhttp_connection` | HTTP-соединение под управлением libevent. † |

**Тип результата LMX:** `@struct_evhttp`.

```c
EVENT2_EXPORT_SYMBOL struct evhttp * evhttp_connection_get_server ( struct evhttp_connection * evcon )
```

Верните сервер HTTP, связанный с этим подключением, или NULL.

**Нативный результат:** `struct evhttp *`.

**Форма вызова [`evhttp_connection_get_server`](../net.lm2#L16376):**

```lm2
net\event\libevent\evhttp_connection_get_server(input_evcon)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:2615](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-2615)

Источник: [http.h:533](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L533) · [http.h:537](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L537)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_a226a6613f60cb53"></a>
## `evhttp_connection_new`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `address` | `const_char_ptr` | Удалённый узел или адрес HTTP-соединения. † |
| `port` | `ev_uint16_t` | Номер сетевого порта конечной точки. † |

**Тип результата LMX:** `@struct_evhttp_connection`.

```c
EVENT2_EXPORT_SYMBOL struct evhttp_connection * evhttp_connection_new ( const char * address , ev_uint16_t port )
```

object соединения, который можно использовать для выполнения запросов HTTP. object соединения пытается установить соединение, когда ему предоставляется object HTTP-запроса.

Создает соединение TCP с указанным портом и по завершении выполняет callback.  Неудача или успех обозначается переданным object соединения.

Хотя этот интерфейс принимает имя хоста, он предназначен для приема только числовых имен хостов, чтобы неблокирующее разрешение DNS могло происходить в другом месте.

**Нативный результат:** `struct evhttp_connection *`.

устарело: невозможно указать базу событий.

**Форма вызова [`evhttp_connection_new`](../net.lm2#L11249):**

```lm2
net\event\libevent\evhttp_connection_new(input_address input_port)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:2539](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-2539)

Источник: [http.c:2528](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/http.c#L2528) · [http_compat.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http_compat.h#L65) · [http_compat.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http_compat.h#L73)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_454bed15c66250e1"></a>
## `evhttp_connection_set_base`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `evcon` | `@struct_evhttp_connection` | HTTP-соединение под управлением libevent. † |
| `base` | `@struct_event_base` | Экземпляр цикла обработки зарегистрированных событий. † |

```c
EVENT2_EXPORT_SYMBOL void evhttp_connection_set_base ( struct evhttp_connection * evcon , struct event_base * base )
```

Связывает базу событий с соединением — может вызываться только для только что созданного object соединения, который еще не использовался.

**Нативный результат:** `void`.

устарел: XXXX Почему?

**Форма вызова [`evhttp_connection_set_base`](../net.lm2#L14266):**

```lm2
net\event\libevent\evhttp_connection_set_base(input_evcon input_base)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:2650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-2650)

Источник: [http_compat.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http_compat.h#L76) · [http_compat.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http_compat.h#L83)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_efeeccb38c2a0cf7"></a>
## `evhttp_connection_set_closecb`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `evcon` | `@struct_evhttp_connection` | HTTP-соединение под управлением libevent. † |
| `arg2` | `evhttp_connection_set_closecb_arg2_callback` | Обработчик уведомления о закрытии HTTP-соединения. † |
| `arg3` | `@` | Контекст приложения для обработчика закрытия HTTP-соединения. † |

```c
EVENT2_EXPORT_SYMBOL void evhttp_connection_set_closecb ( struct evhttp_connection * evcon , void ( * ) ( struct evhttp_connection * , void * ) , void * )
```

Установите callback для закрытия соединения.

**Нативный результат:** `void`.

**Форма вызова [`evhttp_connection_set_closecb`](../net.lm2#L14171):**

```lm2
net\event\libevent\evhttp_connection_set_closecb(input_evcon input_arg2 input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:2708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-2708)

Источник: [http.h:758](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L758) · [http.h:760](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L760) · [http.c:2708](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/http.c#L2708)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_895c80bc392058f9"></a>
## `evhttp_connection_set_family`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `evcon` | `@struct_evhttp_connection` | HTTP-соединение под управлением libevent. † |
| `family` | `int` | Семейство адресов для разрешения HTTP-соединения. † |

```c
EVENT2_EXPORT_SYMBOL void evhttp_connection_set_family ( struct evhttp_connection * evcon , int family )
```

Установите подсказку семейства для запросов DNS.

**Нативный результат:** `void`.

**Форма вызова [`evhttp_connection_set_family`](../net.lm2#L14183):**

```lm2
net\event\libevent\evhttp_connection_set_family(input_evcon input_family)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:2627](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-2627)

Источник: [http.h:649](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L649) · [http.h:653](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L653)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_b82ff23275d63f4c"></a>
## `evhttp_connection_set_flags`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `evcon` | `@struct_evhttp_connection` | HTTP-соединение под управлением libevent. † |
| `flags` | `int` | Флаги режима HTTP-сервера, соединения или URI для выбранной операции API. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evhttp_connection_set_flags ( struct evhttp_connection * evcon , int flags )
```

Установите flag подключения.

**Результат:** 0 в случае успеха, в противном случае не ноль (например, если flag не поддерживается).

см.: EVHTTP_CON_*

**Форма вызова [`evhttp_connection_set_flags`](../net.lm2#L14196):**

```lm2
net\event\libevent\evhttp_connection_set_flags(input_evcon input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:2633](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-2633)

Источник: [http.h:666](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L666) · [http.h:674](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L674)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_357fefcb26579f06"></a>
## `evhttp_connection_set_initial_retry_tv`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `evcon` | `@struct_evhttp_connection` | HTTP-соединение под управлением libevent. † |
| `tv` | `@const_struct_timeval` | Интервал timeval для тайм-аута соединения или начальной задержки повтора согласно этой операции. † |

```c
EVENT2_EXPORT_SYMBOL void evhttp_connection_set_initial_retry_tv ( struct evhttp_connection * evcon , const struct timeval * tv )
```

Устанавливает задержку перед повторной попыткой запросов по этому соединению. Это используется только в том случае, если evhttp_connection_set_retries используется для того, чтобы количество повторов было не меньше одной. Каждая повторная попытка после первой длится в два раза дольше, чем предыдущая.

**Нативный результат:** `void`.

**Форма вызова [`evhttp_connection_set_initial_retry_tv`](../net.lm2#L14232):**

```lm2
net\event\libevent\evhttp_connection_set_initial_retry_tv(input_evcon input_tv)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:2689](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-2689)

Источник: [http.h:745](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L745) · [http.h:750](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L750)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_35271eff872f1dc9"></a>
## `evhttp_connection_set_local_address`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `evcon` | `@struct_evhttp_connection` | HTTP-соединение под управлением libevent. † |
| `address` | `const_char_ptr` | Локальный адрес источника при открытии HTTP-соединения. † |

```c
EVENT2_EXPORT_SYMBOL void evhttp_connection_set_local_address ( struct evhttp_connection * evcon , const char * address )
```

устанавливает IP-адрес, с которого осуществляются http-соединения

**Нативный результат:** `void`.

**Форма вызова [`evhttp_connection_set_local_address`](../net.lm2#L14124):**

```lm2
net\event\libevent\evhttp_connection_set_local_address(input_evcon input_address)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:1293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-1293)

Источник: [http.h:724](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L724) · [http.h:726](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L726)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_0399a7df95b2ea8f"></a>
## `evhttp_connection_set_local_port`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `evcon` | `@struct_evhttp_connection` | HTTP-соединение под управлением libevent. † |
| `port` | `ev_uint16_t` | Номер сетевого порта конечной точки. † |

```c
EVENT2_EXPORT_SYMBOL void evhttp_connection_set_local_port ( struct evhttp_connection * evcon , ev_uint16_t port )
```

устанавливает локальный порт, с которого выполняются http-соединения

**Нативный результат:** `void`.

**Форма вызова [`evhttp_connection_set_local_port`](../net.lm2#L14157):**

```lm2
net\event\libevent\evhttp_connection_set_local_port(input_evcon input_port)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:1304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-1304)

Источник: [http.h:729](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L729) · [http.h:731](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L731)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_1d8a18a8801fe72a"></a>
## `evhttp_connection_set_max_body_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `evcon` | `@struct_evhttp_connection` | HTTP-соединение под управлением libevent. † |
| `new_max_body_size` | `ev_ssize_t` | Максимальный принимаемый размер тела HTTP-сообщения в байтах. † |

```c
EVENT2_EXPORT_SYMBOL void evhttp_connection_set_max_body_size ( struct evhttp_connection * evcon , ev_ssize_t new_max_body_size )
```

**Нативный результат:** `void`.

**Форма вызова [`evhttp_connection_set_max_body_size`](../net.lm2#L14135):**

```lm2
net\event\libevent\evhttp_connection_set_max_body_size(input_evcon input_new_max_body_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:652](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-652)

Источник: [http.h:709](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L709)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_ba1410d6e7124574"></a>
## `evhttp_connection_set_max_headers_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `evcon` | `@struct_evhttp_connection` | HTTP-соединение под управлением libevent. † |
| `new_max_headers_size` | `ev_ssize_t` | Максимальный принимаемый размер блока HTTP-заголовков в байтах. † |

```c
EVENT2_EXPORT_SYMBOL void evhttp_connection_set_max_headers_size ( struct evhttp_connection * evcon , ev_ssize_t new_max_headers_size )
```

**Нативный результат:** `void`.

**Форма вызова [`evhttp_connection_set_max_headers_size`](../net.lm2#L14145):**

```lm2
net\event\libevent\evhttp_connection_set_max_headers_size(input_evcon input_new_max_headers_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:643](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-643)

Источник: [http.h:705](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L705)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_0800f58d49cee447"></a>
## `evhttp_connection_set_retries`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `evcon` | `@struct_evhttp_connection` | HTTP-соединение под управлением libevent. † |
| `retry_max` | `int` | Максимальное число повторных попыток HTTP-соединения. † |

```c
EVENT2_EXPORT_SYMBOL void evhttp_connection_set_retries ( struct evhttp_connection * evcon , int retry_max )
```

Устанавливает лимит повторов для этого соединения — -1 повторяется бесконечно.

**Нативный результат:** `void`.

**Форма вызова [`evhttp_connection_set_retries`](../net.lm2#L14207):**

```lm2
net\event\libevent\evhttp_connection_set_retries(input_evcon input_retry_max)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:2701](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-2701)

Источник: [http.h:753](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L753) · [http.h:755](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L755)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_f92bcee24dbc9359"></a>
## `evhttp_connection_set_timeout`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `evcon` | `@struct_evhttp_connection` | HTTP-соединение под управлением libevent. † |
| `timeout_in_secs` | `int` | Тайм-аут HTTP-соединения в секундах. † |

```c
EVENT2_EXPORT_SYMBOL void evhttp_connection_set_timeout ( struct evhttp_connection * evcon , int timeout_in_secs )
```

Устанавливает timeout в секундах для событий, связанных с этим соединением

**Нативный результат:** `void`.

**Форма вызова [`evhttp_connection_set_timeout`](../net.lm2#L14218):**

```lm2
net\event\libevent\evhttp_connection_set_timeout(input_evcon input_timeout_in_secs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:2660](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-2660)

Источник: [http.h:734](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L734) · [http.h:736](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L736)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_dcb9ed19dc55d4f7"></a>
## `evhttp_connection_set_timeout_tv`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `evcon` | `@struct_evhttp_connection` | HTTP-соединение под управлением libevent. † |
| `tv` | `@const_struct_timeval` | Интервал timeval для тайм-аута соединения или начальной задержки повтора согласно этой операции. † |

```c
EVENT2_EXPORT_SYMBOL void evhttp_connection_set_timeout_tv ( struct evhttp_connection * evcon , const struct timeval * tv )
```

Устанавливает timeout для событий, связанных с этим соединением. Принимает структуру timeval.

**Нативный результат:** `void`.

**Форма вызова [`evhttp_connection_set_timeout_tv`](../net.lm2#L14239):**

```lm2
net\event\libevent\evhttp_connection_set_timeout_tv(input_evcon input_tv)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:2674](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-2674)

Источник: [http.h:739](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L739) · [http.h:742](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L742)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_aca1b0c41c18e394"></a>
## `evhttp_decode_uri`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `uri` | `const_char_ptr` | закодированный URI |

**Тип результата LMX:** `@char`.

```c
EVENT2_EXPORT_SYMBOL char * evhttp_decode_uri ( const char * uri )
```

Вспомогательная function для декодирования string, закодированной URI. В отличие от evhttp_uridecode, он декодирует все символы плюса, которые появляются как _after_ первым символом вопросительного знака, но не декодирует знаки плюса, которые встречаются перед ним. Это не лучший способ декодировать URI полностью или частично.

Возвращенная string должна быть освобождена вызывающей стороной

устарел

**Результат:** вновь выделенный незакодированный URI или NULL в случае сбоя

устарела: эта function устарела; вместо этого вы, вероятно, захотите использовать evhttp_uridecode.

**Форма вызова [`evhttp_decode_uri`](../net.lm2#L10061):**

```lm2
net\event\libevent\evhttp_decode_uri(input_uri)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:3371](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-3371)

Источник: [http.c:3369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/http.c#L3369) · [http.h:931](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L931) · [http.h:946](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L946)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_30afa1f6ae05543a"></a>
## `evhttp_del_accept_socket`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `http` | `@struct_evhttp` | pointer на object evhttp |
| `bound_socket` | `@struct_evhttp_bound_socket` | handle, возвращаемый evhttp_{bind,accept}_socket_with_handle |

```c
EVENT2_EXPORT_SYMBOL void evhttp_del_accept_socket ( struct evhttp * http , struct evhttp_bound_socket * bound_socket )
```

Заставляет сервер HTTP перестать принимать соединения на указанном socket.

Это может быть полезно, когда socket был отправлен посредством передачи file descriptor и больше не нужен текущему процессу.

Если вы создали этот связанный socket с помощью evhttp_bind_socket_with_handle или evhttp_accept_socket_with_handle, эта function закроет предоставленный вами fd.
Если вы создали этот связанный socket с помощью evhttp_bind_listener, эта function освобождает предоставленный вами прослушиватель.

bound_socket является недопустимым pointer после возврата этого вызова.

**Нативный результат:** `void`.

см.: evhttp_bind_socket_with_handle(), evhttp_accept_socket_with_handle()

**Форма вызова [`evhttp_del_accept_socket`](../net.lm2#L14564):**

```lm2
net\event\libevent\evhttp_del_accept_socket(input_http input_bound_socket)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:3822](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-3822)

Источник: [http.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L177) · [http.h:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L195)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_1f3cd0042ad3460d"></a>
## `evhttp_del_cb`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@struct_evhttp` | Экземпляр HTTP-сервера под управлением libevent. † |
| `arg2` | `const_char_ptr` | URI или URL ресурса, используемого операцией. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evhttp_del_cb ( struct evhttp * , const char * )
```

Удаляет callback для указанного URI.

**Нативный результат:** `int`.

**Форма вызова [`evhttp_del_cb`](../net.lm2#L14297):**

```lm2
net\event\libevent\evhttp_del_cb(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:4106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-4106)

Источник: [http.h:264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L264) · [http.h:266](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L266) · [http.c:4106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/http.c#L4106)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_7c8a493b0c15e0d6"></a>
## `evhttp_encode_uri`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `const_char_ptr` | незакодированная string |

**Тип результата LMX:** `@char`.

```c
EVENT2_EXPORT_SYMBOL char * evhttp_encode_uri ( const char * str )
```

Вспомогательная function для кодирования string для включения в URI. Все символы заменяются их шестнадцатеричными эквивалентами (%22), за исключением символов, явно не зарезервированных RFC3986, то есть буквенно-цифровых символов ASCII, дефиса, точки, подчеркивания и тильды.

Возвращенная string должна быть освобождена вызывающей стороной.

**Результат:** вновь выделенная string в кодировке URI или NULL в случае сбоя

**Форма вызова [`evhttp_encode_uri`](../net.lm2#L10048):**

```lm2
net\event\libevent\evhttp_encode_uri(input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:3326](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-3326)

Источник: [http.h:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L900) · [http.h:912](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L912)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_e69be39f4123204a"></a>
## `evhttp_find_header`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `headers` | `@const_struct_evkeyvalq` | object evkeyvalq, в котором можно найти заголовок |
| `key` | `const_char_ptr` | название заголовка, который нужно найти |

**Тип результата LMX:** `const_char_ptr`.

```c
EVENT2_EXPORT_SYMBOL const char * evhttp_find_header ( const struct evkeyvalq * headers , const char * key )
```

Находит значение, принадлежащее заголовку.

**Результат:** pointer на значение заголовка или NULL, если заголовок не найден.

см.: evhttp_add_header(), evhttp_remove_header()

**Форма вызова [`evhttp_find_header`](../net.lm2#L11744):**

```lm2
net\event\libevent\evhttp_find_header(input_headers input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:1908](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-1908)

Источник: [http.h:853](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L853) · [http.h:863](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L863)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_c26ff7340a8e52d5"></a>
## `evhttp_foreach_bound_socket`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `http` | `@struct_evhttp` | pointer на object evhttp |
| `function` | `@evhttp_bound_socket_foreach_fn` | function для применения к каждому связанному socket |
| `argument` | `@` | значение pointer, передаваемое в function для каждого итерированного socket |

```c
EVENT2_EXPORT_SYMBOL void evhttp_foreach_bound_socket ( struct evhttp * http , evhttp_bound_socket_foreach_fn * function , void * argument )
```

Применяет function, указанную в первом argument, ко всем evhttp_bound_sockets, связанным с "http". Пользователь не должен пытаться освободить или удалить какие-либо соединения, socket или прослушиватели в callback "function".

**Нативный результат:** `void`.

**Форма вызова [`evhttp_foreach_bound_socket`](../net.lm2#L14538):**

```lm2
net\event\libevent\evhttp_foreach_bound_socket(input_http input_function input_argument)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:3760](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-3760)

Источник: [http.h:164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L164) · [http.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L175)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_a1c4b0d22b097ff1"></a>
## `evhttp_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `http` | `@struct_evhttp` | object сервера evhttp, который нужно освободить |

```c
EVENT2_EXPORT_SYMBOL void evhttp_free ( struct evhttp * http )
```

Освободите ранее созданный сервер HTTP.

Работает только в том случае, если в данный момент не обслуживаются никакие запросы.

**Нативный результат:** `void`.

см.: evhttp_start()

**Форма вызова [`evhttp_free`](../net.lm2#L16297):**

```lm2
net\event\libevent\evhttp_free(input_http)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:3893](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-3893)

Источник: [http.h:207](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L207) · [http.h:216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L216)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_4ab9d71eac35d880"></a>
## `evhttp_htmlescape`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `html` | `const_char_ptr` | неэкранированная string HTML |

**Тип результата LMX:** `@char`.

```c
EVENT2_EXPORT_SYMBOL char * evhttp_htmlescape ( const char * html )
```

Экранируйте символы HTML в string.

Заменяет <, >, ", ' and & with <, >, ", ' и & соответственно.

Возвращаемая string должна быть освобождена вызывающей стороной.

Заменяет <, >, ", ' and & with <, >, ", ' и & соответственно.

Возвращаемая string должна быть освобождена вызывающей стороной.

**Результат:** экранированная string HTML или NULL в случае ошибки

**Форма вызова [`evhttp_htmlescape`](../net.lm2#L10001):**

```lm2
net\event\libevent\evhttp_htmlescape(input_html)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-270)

Источник: [http.c:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/http.c#L262) · [http.h:1009](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1009) · [http.h:1021](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1021)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_6955299b877232a1"></a>
## `evhttp_make_request`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `evcon` | `@struct_evhttp_connection` | object evhttp_connection, по которому следует отправить запрос |
| `req` | `@struct_evhttp_request` | ранее созданный и настроенный object запроса |
| `type` | `enum_evhttp_cmd_type` | type запроса EVHTTP_REQ_GET, EVHTTP_REQ_POST, etc. |
| `uri` | `const_char_ptr` | URI, связанный с запросом |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evhttp_make_request ( struct evhttp_connection * evcon , struct evhttp_request * req , enum evhttp_cmd_type type , const char * uri )
```

Сделайте запрос HTTP через указанное соединение.

Соединение получает право собственности на запрос.  В случае сбоя object запроса больше не действителен, поскольку он был освобожден.

Запускает запрос HTTP к предоставленному object evhttp_connection.
Если object подключения еще не подключен к веб-серверу, это запустит соединение.

**Результат:** 0 в случае успеха, -1 в случае неудачи.

см.: evhttp_cancel_request()

**Форма вызова [`evhttp_make_request`](../net.lm2#L14284):**

```lm2
net\event\libevent\evhttp_make_request(input_evcon input_req input_type input_uri)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:2814](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-2814)

Источник: [http.c:2807](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/http.c#L2807) · [http.h:778](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L778) · [http.h:792](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L792)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_572f1648d8ca40a0"></a>
## `evhttp_new`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `base` | `@struct_event_base` | (optional) — база событий для получения событий HTTP. |

**Тип результата LMX:** `@struct_evhttp`.

```c
EVENT2_EXPORT_SYMBOL struct evhttp * evhttp_new ( struct event_base * base )
```

Создайте новый сервер HTTP.

**Результат:** pointer на вновь инициализированную structure сервера evhttp или NULL в случае ошибки

см.: evhttp_free()

**Форма вызова [`evhttp_new`](../net.lm2#L16254):**

```lm2
net\event\libevent\evhttp_new(input_base)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:3860](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-3860)

Источник: [http.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L77) · [http.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L86)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_2f15a2a0fee8a0fd"></a>
## `evhttp_parse_query`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `uri` | `const_char_ptr` | запрос URI |
| `headers` | `@struct_evkeyvalq` | глава queue эвкейвала |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evhttp_parse_query ( const char * uri , struct evkeyvalq * headers )
```

Вспомогательная function для анализа argument в запросе.

Разбор типа URI

http://foo.com/?q=test&s=some+thing

приведет к появлению двух записей в queue значений ключей.

Первая запись: ключ="q", значение="test" Вторая запись: ключ="s", значение="some thing"

**Результат:** 0 в случае успеха, -1 в случае неудачи.

устарела: эта function устарела начиная с Libevent 2.0.9.  . Вместо нее используйте evhttp_uri_parse и evhttp_parse_query_str.

**Форма вызова [`evhttp_parse_query`](../net.lm2#L11322):**

```lm2
net\event\libevent\evhttp_parse_query(input_uri input_headers)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:3486](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-3486)

Источник: [http.h:967](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L967) · [http.h:987](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L987)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_f00fc103fd28b9a5"></a>
## `evhttp_parse_query_str`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `uri` | `const_char_ptr` | URI или URL ресурса, используемого операцией. † |
| `headers` | `@struct_evkeyvalq` | глава queue эвкейвала |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evhttp_parse_query_str ( const char * uri , struct evkeyvalq * headers )
```

Вспомогательная function для анализа argument из части запроса HTTP URI.

Анализ string запроса, например

q=тест&s=что-то+вещь

приведет к появлению двух записей в queue значений ключей.

Первая запись: ключ="q", значение="test" Вторая запись: ключ="s", значение="some thing"

**Результат:** 0 в случае успеха, -1 в случае неудачи.

**Форма вызова [`evhttp_parse_query_str`](../net.lm2#L11330):**

```lm2
net\event\libevent\evhttp_parse_query_str(input_uri input_headers)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:3491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-3491)

Источник: [http.h:989](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L989) · [http.h:1007](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1007)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_fb1a937be8260ae5"></a>
## `evhttp_remove_header`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `headers` | `@struct_evkeyvalq` | object evkeyvalq, из которого нужно удалить заголовок |
| `key` | `const_char_ptr` | имя заголовка, который нужно удалить |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evhttp_remove_header ( struct evkeyvalq * headers , const char * key )
```

Удаляет заголовок из списка существующих заголовков.

Возвращает 0, если заголовок был успешно удален.
Возвращает -1, если заголовок не найден.

**Результат:** 0, если заголовок был удален, -1 в противном случае.

см.: evhttp_find_header(), evhttp_add_header()

**Форма вызова [`evhttp_remove_header`](../net.lm2#L14825):**

```lm2
net\event\libevent\evhttp_remove_header(input_headers input_key)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:1967](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-1967)

Источник: [http.c:1961](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/http.c#L1961) · [http.h:866](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L866) · [http.h:875](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L875)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_f873a67c69bb23c7"></a>
## `evhttp_remove_server_alias`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `http` | `@struct_evhttp` | object evhttp |
| `alias` | `const_char_ptr` | псевдоним, который нужно удалить |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evhttp_remove_server_alias ( struct evhttp * http , const char * alias )
```

Удалите псевдоним сервера из object http.

**Нативный результат:** `int`.

см.: evhttp_add_server_alias()

**Форма вызова [`evhttp_remove_server_alias`](../net.lm2#L14316):**

```lm2
net\event\libevent\evhttp_remove_server_alias(input_http input_alias)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:3992](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-3992)

Источник: [http.h:349](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L349) · [http.h:357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L357)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_d307ed394366d75a"></a>
## `evhttp_remove_virtual_host`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `http` | `@struct_evhttp` | object evhttp, из которого нужно удалить виртуальный хост |
| `vhost` | `@struct_evhttp` | виртуальный хост, который нужно удалить с обычного http-сервера. |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evhttp_remove_virtual_host ( struct evhttp * http , struct evhttp * vhost )
```

Удаляет виртуальный хост с http-сервера.

**Результат:** 0 в случае успеха, -1 в случае неудачи.

см.: evhttp_add_virtual_host()

**Форма вызова [`evhttp_remove_virtual_host`](../net.lm2#L16310):**

```lm2
net\event\libevent\evhttp_remove_virtual_host(input_http input_vhost)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:3958](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-3958)

Источник: [http.h:327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L327) · [http.h:336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L336)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_01da5910a3d4e38f"></a>
## `evhttp_request_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `req` | `@struct_evhttp_request` | Объект обмена HTTP-запросом и ответом в libevent. † |

```c
EVENT2_EXPORT_SYMBOL void evhttp_request_free ( struct evhttp_request * req )
```

Освобождает object запроса и удаляет связанные события.

**Нативный результат:** `void`.

**Форма вызова [`evhttp_request_free`](../net.lm2#L16481):**

```lm2
net\event\libevent\evhttp_request_free(input_req)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:4195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-4195)

Источник: [http.h:627](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L627) · [http.h:629](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L629)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_43b8199b89b4be7e"></a>
## `evhttp_request_get_command`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `req` | `@const_struct_evhttp_request` | Объект обмена HTTP-запросом и ответом в libevent. † |

**Тип результата LMX:** `enum_evhttp_cmd_type`.

```c
EVENT2_EXPORT_SYMBOL enum evhttp_cmd_type evhttp_request_get_command ( const struct evhttp_request * req )
```

Возвращает команду запроса

**Нативный результат:** `enum evhttp_cmd_type`.

**Форма вызова [`evhttp_request_get_command`](../net.lm2#L15527):**

```lm2
net\event\libevent\evhttp_request_get_command(input_req)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:4339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-4339)

Источник: [http.h:823](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L823) · [http.h:825](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L825)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_01e221f9c5152015"></a>
## `evhttp_request_get_connection`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `req` | `@struct_evhttp_request` | Объект обмена HTTP-запросом и ответом в libevent. † |

**Тип результата LMX:** `@struct_evhttp_connection`.

```c
EVENT2_EXPORT_SYMBOL struct evhttp_connection * evhttp_request_get_connection ( struct evhttp_request * req )
```

Возвращает object соединения, связанный с запросом, или NULL.

Пользователю необходимо либо явно освободить запрос, либо вызвать evhttp_send_reply_end().

**Нативный результат:** `struct evhttp_connection *`.

**Форма вызова [`evhttp_request_get_connection`](../net.lm2#L16450):**

```lm2
net\event\libevent\evhttp_request_get_connection(input_req)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:4241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-4241)

Источник: [http.h:689](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L689) · [http.h:696](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L696)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_c29a56ba008f85b1"></a>
## `evhttp_request_get_evhttp_uri`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `req` | `@const_struct_evhttp_request` | Объект обмена HTTP-запросом и ответом в libevent. † |

**Тип результата LMX:** `@const_struct_evhttp_uri`.

```c
EVENT2_EXPORT_SYMBOL const struct evhttp_uri * evhttp_request_get_evhttp_uri ( const struct evhttp_request * req )
```

Возвращает запрос URI (проанализированный)

**Нативный результат:** `const struct evhttp_uri *`.

**Форма вызова [`evhttp_request_get_evhttp_uri`](../net.lm2#L15546):**

```lm2
net\event\libevent\evhttp_request_get_evhttp_uri(input_req)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:4293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-4293)

Источник: [http.h:820](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L820) · [http.h:822](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L822)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_cfb17dc50d213332"></a>
## `evhttp_request_get_host`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `req` | `@struct_evhttp_request` | Объект обмена HTTP-запросом и ответом в libevent. † |

**Тип результата LMX:** `const_char_ptr`.

```c
EVENT2_EXPORT_SYMBOL const char * evhttp_request_get_host ( struct evhttp_request * req )
```

Возвращает хост, связанный с запросом. Если клиент отправляет абсолютный URI, предпочтительна часть хоста. В противном случае во входных заголовках выполняется поиск заголовка Host:. NULL возвращается, если не указан абсолютный заголовок URI или Host:.

**Нативный результат:** `const char *`.

**Форма вызова [`evhttp_request_get_host`](../net.lm2#L16414):**

```lm2
net\event\libevent\evhttp_request_get_host(input_req)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:4301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-4301)

Источник: [http.h:844](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L844) · [http.h:849](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L849)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_4016acbccf745e1a"></a>
## `evhttp_request_get_input_buffer`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `req` | `@struct_evhttp_request` | Объект обмена HTTP-запросом и ответом в libevent. † |

**Тип результата LMX:** `@struct_evbuffer`.

```c
EVENT2_EXPORT_SYMBOL struct evbuffer * evhttp_request_get_input_buffer ( struct evhttp_request * req )
```

Возвращает input buffer

**Нативный результат:** `struct evbuffer *`.

**Форма вызова [`evhttp_request_get_input_buffer`](../net.lm2#L16434):**

```lm2
net\event\libevent\evhttp_request_get_input_buffer(input_req)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:4368](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-4368)

Источник: [http.c:4367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/http.c#L4367) · [http.h:838](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L838) · [http.h:840](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L840)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_70426f64163af811"></a>
## `evhttp_request_get_input_headers`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `req` | `@struct_evhttp_request` | Объект обмена HTTP-запросом и ответом в libevent. † |

**Тип результата LMX:** `@struct_evkeyvalq`.

```c
EVENT2_EXPORT_SYMBOL struct evkeyvalq * evhttp_request_get_input_headers ( struct evhttp_request * req )
```

Возвращает входные заголовки

**Нативный результат:** `struct evkeyvalq *`.

**Форма вызова [`evhttp_request_get_input_headers`](../net.lm2#L16460):**

```lm2
net\event\libevent\evhttp_request_get_input_headers(input_req)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:4356](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-4356)

Источник: [http.c:4355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/http.c#L4355) · [http.h:832](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L832) · [http.h:834](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L834)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_4e94d138804d657e"></a>
## `evhttp_request_get_output_buffer`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `req` | `@struct_evhttp_request` | Объект обмена HTTP-запросом и ответом в libevent. † |

**Тип результата LMX:** `@struct_evbuffer`.

```c
EVENT2_EXPORT_SYMBOL struct evbuffer * evhttp_request_get_output_buffer ( struct evhttp_request * req )
```

Возвращает output buffer

**Нативный результат:** `struct evbuffer *`.

**Форма вызова [`evhttp_request_get_output_buffer`](../net.lm2#L16440):**

```lm2
net\event\libevent\evhttp_request_get_output_buffer(input_req)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:4374](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-4374)

Источник: [http.c:4373](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/http.c#L4373) · [http.h:841](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L841) · [http.h:843](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L843)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_ea263fd03fca2bf0"></a>
## `evhttp_request_get_output_headers`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `req` | `@struct_evhttp_request` | Объект обмена HTTP-запросом и ответом в libevent. † |

**Тип результата LMX:** `@struct_evkeyvalq`.

```c
EVENT2_EXPORT_SYMBOL struct evkeyvalq * evhttp_request_get_output_headers ( struct evhttp_request * req )
```

Возвращает выходные заголовки

**Нативный результат:** `struct evkeyvalq *`.

**Форма вызова [`evhttp_request_get_output_headers`](../net.lm2#L16466):**

```lm2
net\event\libevent\evhttp_request_get_output_headers(input_req)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:4362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-4362)

Источник: [http.c:4361](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/http.c#L4361) · [http.h:835](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L835) · [http.h:837](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L837)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_f5b1db26f13cd9cc"></a>
## `evhttp_request_get_response_code`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `req` | `@const_struct_evhttp_request` | Объект обмена HTTP-запросом и ответом в libevent. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evhttp_request_get_response_code ( const struct evhttp_request * req )
```

**Нативный результат:** `int`.

**Форма вызова [`evhttp_request_get_response_code`](../net.lm2#L15536):**

```lm2
net\event\libevent\evhttp_request_get_response_code(input_req)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:4344](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-4344)

Источник: [http.h:828](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L828)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_152274f7869665cd"></a>
## `evhttp_request_get_response_code_line`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `req` | `@const_struct_evhttp_request` | Объект обмена HTTP-запросом и ответом в libevent. † |

**Тип результата LMX:** `const_char_ptr`.

```c
EVENT2_EXPORT_SYMBOL const char * evhttp_request_get_response_code_line ( const struct evhttp_request * req )
```

**Нативный результат:** `const char *`.

**Форма вызова [`evhttp_request_get_response_code_line`](../net.lm2#L15511):**

```lm2
net\event\libevent\evhttp_request_get_response_code_line(input_req)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:4350](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-4350)

Источник: [http.h:830](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L830)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_31fd7fe4a4d98f33"></a>
## `evhttp_request_get_uri`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `req` | `@const_struct_evhttp_request` | Объект обмена HTTP-запросом и ответом в libevent. † |

**Тип результата LMX:** `const_char_ptr`.

```c
EVENT2_EXPORT_SYMBOL const char * evhttp_request_get_uri ( const struct evhttp_request * req )
```

Возвращает запрос URI.

Позволяет проверить запрос URI

**Нативный результат:** `const char *`.

**Форма вызова [`evhttp_request_get_uri`](../net.lm2#L15517):**

```lm2
net\event\libevent\evhttp_request_get_uri(input_req)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:4286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-4286)

Источник: [http.c:4281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/http.c#L4281) · [http.h:817](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L817) · [http.h:819](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L819)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_eb45204751b91773"></a>
## `evhttp_request_is_owned`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `req` | `@struct_evhttp_request` | Объект обмена HTTP-запросом и ответом в libevent. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evhttp_request_is_owned ( struct evhttp_request * req )
```

Возвращает 1, если запрос принадлежит пользователю.

**Нативный результат:** `int`.

**Форма вызова [`evhttp_request_is_owned`](../net.lm2#L16424):**

```lm2
net\event\libevent\evhttp_request_is_owned(input_req)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:4235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-4235)

Источник: [http.h:685](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L685) · [http.h:687](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L687)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_eeac49bf6df4d820"></a>
## `evhttp_request_new`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cb` | `evhttp_request_new_cb_callback` | Обработчик завершения HTTP-запроса. † |
| `arg` | `@` | Контекст приложения для обработчика HTTP-запроса. † |

**Тип результата LMX:** `@struct_evhttp_request`.

```c
EVENT2_EXPORT_SYMBOL struct evhttp_request * evhttp_request_new ( void ( * cb ) ( struct evhttp_request * , void * ) , void * arg )
```

Создает новый object запроса, который необходимо заполнить parameter запроса. callback выполняется, когда запрос завершен или произошла ошибка.

Запросить связанные function

**Нативный результат:** `struct evhttp_request *`.

**Форма вызова [`evhttp_request_new`](../net.lm2#L11403):**

```lm2
net\event\libevent\evhttp_request_new(input_cb input_arg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:4145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-4145)

Источник: [http.c:4140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/http.c#L4140) · [http.h:539](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L539) · [http.h:545](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L545)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_2c53daff04bab4c5"></a>
## `evhttp_request_own`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `req` | `@struct_evhttp_request` | Объект обмена HTTP-запросом и ответом в libevent. † |

```c
EVENT2_EXPORT_SYMBOL void evhttp_request_own ( struct evhttp_request * req )
```

Становится владельцем object запроса

Может использоваться в callback запроса, чтобы сохранять запрос до тех пор, пока evhttp_request_free() не будет явно вызван пользователем.

**Нативный результат:** `void`.

**Форма вызова [`evhttp_request_own`](../net.lm2#L16487):**

```lm2
net\event\libevent\evhttp_request_own(input_req)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:4229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-4229)

Источник: [http.h:677](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L677) · [http.h:683](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L683)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_0664615b530cd24e"></a>
## `evhttp_request_set_chunked_cb`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@struct_evhttp_request` | Объект обмена HTTP-запросом и ответом в libevent. † |
| `cb` | `evhttp_request_set_chunked_cb_cb_callback` | будет вызываться после каждого чтения данных с тем же argument, что и callback завершения. Никогда не будет вызван по пустому ответу. Может истощить input buffer; при возвращении он будет слит автоматически. |

```c
EVENT2_EXPORT_SYMBOL void evhttp_request_set_chunked_cb ( struct evhttp_request * , void ( * cb ) ( struct evhttp_request * , void * ) )
```

Включить доставку фрагментов запрашивающей стороне.

**Нативный результат:** `void`.

**Форма вызова [`evhttp_request_set_chunked_cb`](../net.lm2#L14578):**

```lm2
net\event\libevent\evhttp_request_set_chunked_cb(input_arg1 input_cb)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:4253](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-4253)

Источник: [http.h:548](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L548) · [http.h:556](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L556) · [http.c:4253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/http.c#L4253)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_ec08f0282f0c5a54"></a>
## `evhttp_request_set_error_cb`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@struct_evhttp_request` | Объект обмена HTTP-запросом и ответом в libevent. † |
| `arg2` | `evhttp_request_set_error_cb_arg2_callback` | Обработчик причины ошибки HTTP-запроса. † |

```c
EVENT2_EXPORT_SYMBOL void evhttp_request_set_error_cb ( struct evhttp_request * , void ( * ) ( enum evhttp_request_error , void * ) )
```

Установите callback для ошибок

**Нативный результат:** `void`.

type ошибок см. в evhttp_request_error.

В случае ошибки будут вызваны как callback при ошибке, так и обычный callback, callback при ошибке вызывается перед обычным callback.

**Форма вызова [`evhttp_request_set_error_cb`](../net.lm2#L14590):**

```lm2
net\event\libevent\evhttp_request_set_error_cb(input_arg1 input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:4267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-4267)

Источник: [http.h:600](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L600) · [http.h:608](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L608) · [http.c:4267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/http.c#L4267)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_dde82ef222567dd0"></a>
## `evhttp_request_set_header_cb`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@struct_evhttp_request` | Объект обмена HTTP-запросом и ответом в libevent. † |
| `cb` | `evhttp_request_set_header_cb_cb_callback` | будет вызван после получения и анализа полного заголовка. Он позволяет проанализировать заголовок и, возможно, закрыть соединение, вернув значение < 0. |

```c
EVENT2_EXPORT_SYMBOL void evhttp_request_set_header_cb ( struct evhttp_request * , int ( * cb ) ( struct evhttp_request * , void * ) )
```

Зарегистрируйте callback для дополнительного анализа заголовков запросов.

**Нативный результат:** `void`.

**Форма вызова [`evhttp_request_set_header_cb`](../net.lm2#L14603):**

```lm2
net\event\libevent\evhttp_request_set_header_cb(input_arg1 input_cb)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:4260](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-4260)

Источник: [http.h:559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L559) · [http.h:566](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L566) · [http.c:4260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/http.c#L4260)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_01f61cd6724b1a3a"></a>
## `evhttp_request_set_on_complete_cb`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `req` | `@struct_evhttp_request` | object запроса |
| `cb` | `evhttp_request_set_on_complete_cb_cb_callback` | callback, которая будет вызываться после завершения запроса |
| `cb_arg` | `@` | дополнительный argument context для callback |

```c
EVENT2_EXPORT_SYMBOL void evhttp_request_set_on_complete_cb ( struct evhttp_request * req , void ( * cb ) ( struct evhttp_request * , void * ) , void * cb_arg )
```

Установите callback, который будет вызываться по завершении запроса function evhttp_send_*.

callback будет вызвана по завершении запроса после записи выходных данных и до уничтожения object evhttp_request. Это может быть полезно для отслеживания ресурсов, связанных с запросом (например, показателей времени).

**Нативный результат:** `void`.

**Форма вызова [`evhttp_request_set_on_complete_cb`](../net.lm2#L14618):**

```lm2
net\event\libevent\evhttp_request_set_on_complete_cb(input_req input_cb input_cb_arg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:4274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-4274)

Источник: [http.h:611](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L611) · [http.h:624](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L624)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_f7ca4e19496bb2a3"></a>
## `evhttp_send_error`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `req` | `@struct_evhttp_request` | object запроса |
| `error` | `int` | error code HTTP |
| `reason` | `const_char_ptr` | краткое объяснение ошибки.  Если это NULL, мы просто будем использовать стандартное значение error code. |

```c
EVENT2_EXPORT_SYMBOL void evhttp_send_error ( struct evhttp_request * req , int error , const char * reason )
```

Отправьте клиенту сообщение об ошибке HTML.

Возвращает страницу с ошибкой.

**Нативный результат:** `void`.

**Форма вызова [`evhttp_send_error`](../net.lm2#L14646):**

```lm2
net\event\libevent\evhttp_send_error(input_req input_error input_reason)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:2967](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-2967)

Источник: [http.c:2962](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/http.c#L2962) · [http.h:392](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L392) · [http.h:401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L401)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_ce9357ef813eeca1"></a>
## `evhttp_send_reply`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `req` | `@struct_evhttp_request` | object запроса |
| `code` | `int` | код ответа HTTP для отправки |
| `reason` | `const_char_ptr` | короткое сообщение для отправки с кодом ответа |
| `databuf` | `@struct_evbuffer` | тело ответа |

```c
EVENT2_EXPORT_SYMBOL void evhttp_send_reply ( struct evhttp_request * req , int code , const char * reason , struct evbuffer * databuf )
```

Отправьте клиенту ответ HTML.

Тело ответа состоит из данных в databuf.  После вызова evhttp_send_reply() databuf будет пустым, но buffer по-прежнему принадлежит вызывающей стороне и при необходимости должен быть освобожден вызывающей стороной.

**Нативный результат:** `void`.

**Форма вызова [`evhttp_send_reply`](../net.lm2#L14662):**

```lm2
net\event\libevent\evhttp_send_reply(input_req input_code input_reason input_databuf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:3024](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-3024)

Источник: [http.h:404](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L404) · [http.h:418](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L418)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_6b835b94b91ad8ca"></a>
## `evhttp_send_reply_chunk`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `req` | `@struct_evhttp_request` | object запроса |
| `databuf` | `@struct_evbuffer` | фрагмент данных для отправки как часть ответа. |

```c
EVENT2_EXPORT_SYMBOL void evhttp_send_reply_chunk ( struct evhttp_request * req , struct evbuffer * databuf )
```

Отправьте еще один фрагмент данных как часть текущего фрагментированного ответа.

Часть ответа состоит из данных в databuf.  После вызова evhttp_send_reply_chunk() databuf будет пустым, но buffer по-прежнему принадлежит вызывающей стороне и при необходимости должен быть освобожден вызывающей стороной.

**Нативный результат:** `void`.

**Форма вызова [`evhttp_send_reply_chunk`](../net.lm2#L14674):**

```lm2
net\event\libevent\evhttp_send_reply_chunk(input_req input_databuf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:3087](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-3087)

Источник: [http.h:441](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L441) · [http.h:453](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L453)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_d9e629ddcc3bd2c2"></a>
## `evhttp_send_reply_chunk_with_cb`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@struct_evhttp_request` | Объект обмена HTTP-запросом и ответом в libevent. † |
| `arg2` | `@struct_evbuffer` | Расширяемый байтовый буфер для сетевого ввода-вывода. † |
| `cb` | `evhttp_send_reply_chunk_with_cb_cb_callback` | callback |
| `arg` | `@` | Контекст приложения, передаваемый после отправки поставленной в очередь части HTTP-ответа. † |

```c
EVENT2_EXPORT_SYMBOL void evhttp_send_reply_chunk_with_cb ( struct evhttp_request * , struct evbuffer * , void ( * cb ) ( struct evhttp_connection * , void * ) , void * arg )
```

Отправьте еще один фрагмент данных как часть текущего фрагментированного ответа.

Часть ответа состоит из данных в databuf.  После вызова evhttp_send_reply_chunk() databuf будет пустым, но buffer по-прежнему принадлежит вызывающей стороне и при необходимости должен быть освобожден вызывающей стороной.

**Нативный результат:** `void`.

**Форма вызова [`evhttp_send_reply_chunk_with_cb`](../net.lm2#L14690):**

```lm2
net\event\libevent\evhttp_send_reply_chunk_with_cb(input_arg1 input_arg2 input_cb input_arg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:3060](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-3060)

Источник: [http.h:456](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L456) · [http.h:470](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L470) · [http.c:3060](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/http.c#L3060)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_cc453a7502d3306f"></a>
## `evhttp_send_reply_end`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `req` | `@struct_evhttp_request` | object запроса |

```c
EVENT2_EXPORT_SYMBOL void evhttp_send_reply_end ( struct evhttp_request * req )
```

Завершите фрагментированный ответ, освободив запрос при необходимости.

**Нативный результат:** `void`.

**Форма вызова [`evhttp_send_reply_end`](../net.lm2#L16493):**

```lm2
net\event\libevent\evhttp_send_reply_end(input_req)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:3092](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-3092)

Источник: [http.h:473](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L473) · [http.h:479](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L479)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_0b514b3eebfc27a8"></a>
## `evhttp_send_reply_start`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `req` | `@struct_evhttp_request` | object запроса |
| `code` | `int` | код ответа HTTP для отправки |
| `reason` | `const_char_ptr` | короткое сообщение для отправки с кодом ответа |

```c
EVENT2_EXPORT_SYMBOL void evhttp_send_reply_start ( struct evhttp_request * req , int code , const char * reason )
```

Инициировать ответ с использованием фрагментов Transfer-Encoding.

Это позволяет вызывающей стороне передавать ответ обратно клиенту и полезно, когда не все данные ответа доступны сразу или при отправке очень больших ответов.

Вызывающему необходимо передать фрагменты данных с помощью evhttp_send_reply_chunk() и завершить ответ, вызвав evhttp_send_reply_end().

**Нативный результат:** `void`.

**Форма вызова [`evhttp_send_reply_start`](../net.lm2#L14632):**

```lm2
net\event\libevent\evhttp_send_reply_start(input_req input_code input_reason)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:3033](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-3033)

Источник: [http.h:423](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L423) · [http.h:438](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L438)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_e82a6e52f1b029bd"></a>
## `evhttp_set_allowed_methods`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `http` | `@struct_evhttp` | http-сервер, на котором можно установить method |
| `methods` | `ev_uint16_t` | bitmask, построенная из значений evhttp_cmd_type |

```c
EVENT2_EXPORT_SYMBOL void evhttp_set_allowed_methods ( struct evhttp * http , ev_uint16_t methods )
```

Устанавливает, какие method HTTP поддерживаются в запросах, принимаемых этим сервером и передаваемых в callback пользователя.

Если они не поддерживаются, они сгенерируют ответ "405 Method not allowed".

По умолчанию сюда входят следующие method: GET, POST, HEAD, PUT, DELETE.

**Нативный результат:** `void`.

**Форма вызова [`evhttp_set_allowed_methods`](../net.lm2#L14430):**

```lm2
net\event\libevent\evhttp_set_allowed_methods(input_http input_methods)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:4070](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-4070)

Источник: [http.h:237](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L237) · [http.h:249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L249)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_a859ef4368d5f671"></a>
## `evhttp_set_bevcb`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `http` | `@struct_evhttp` | object сервера evhttp, для которого нужно установить callback |
| `cb` | `evhttp_set_bevcb_cb_callback` | callback для вызова входящих соединений |
| `arg` | `@` | argument context для callback |

```c
EVENT2_EXPORT_SYMBOL void evhttp_set_bevcb ( struct evhttp * http , struct bufferevent * ( * cb ) ( struct event_base * , void * ) , void * arg )
```

Установите callback, используемый для создания новых событий буфера для подключений к данному object evhttp.

Вы можете использовать это, чтобы переопределить type события буфера по умолчанию — например, чтобы этот object evhttp использовал события буфера SSL, а не незашифрованные.

Новые буферные события должны быть выделены без установленного для них fd.

**Нативный результат:** `void`.

**Форма вызова [`evhttp_set_bevcb`](../net.lm2#L14445):**

```lm2
net\event\libevent\evhttp_set_bevcb(input_http input_cb input_arg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:4133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-4133)

Источник: [http.h:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L283) · [http.h:298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L298)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_97eb7b36643214ec"></a>
## `evhttp_set_cb`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `http` | `@struct_evhttp` | HTTP-сервер, на котором можно установить callback |
| `path` | `const_char_ptr` | путь для вызова callback |
| `cb` | `evhttp_set_cb_cb_callback` | callback, которая вызывается при запросе пути |
| `cb_arg` | `@` | дополнительный argument context для callback |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evhttp_set_cb ( struct evhttp * http , const char * path , void ( * cb ) ( struct evhttp_request * , void * ) , void * cb_arg )
```

Установить callback для указанного URI

**Результат:** 0 в случае успеха, -1, если callback уже существовал, -2 в случае сбоя.

**Форма вызова [`evhttp_set_cb`](../net.lm2#L14378):**

```lm2
net\event\libevent\evhttp_set_cb(input_http input_path input_cb input_cb_arg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:4076](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-4076)

Источник: [http.h:251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L251) · [http.h:261](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L261)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_2d1f2062c011cdc9"></a>
## `evhttp_set_default_content_type`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `http` | `@struct_evhttp` | http-сервер, на котором можно установить type контента по умолчанию |
| `content_type` | `const_char_ptr` | значение заголовка Content-Type |

```c
EVENT2_EXPORT_SYMBOL void evhttp_set_default_content_type ( struct evhttp * http , const char * content_type )
```

Установите значение, которое будет использоваться для заголовка Content-Type, если он не указан. Если string type контента — NULL, заголовок Content-Type не будет добавлен автоматически.

**Нативный результат:** `void`.

**Форма вызова [`evhttp_set_default_content_type`](../net.lm2#L14328):**

```lm2
net\event\libevent\evhttp_set_default_content_type(input_http input_content_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:4064](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-4064)

Источник: [http.h:225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L225) · [http.h:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L234)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_5bee38a79ea80d33"></a>
## `evhttp_set_flags`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `http` | `@struct_evhttp` | Экземпляр HTTP-сервера под управлением libevent. † |
| `flags` | `int` | Флаги режима HTTP-сервера, соединения или URI для выбранной операции API. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evhttp_set_flags ( struct evhttp * http , int flags )
```

Установите flag подключения для сервера HTTP.

**Результат:** 0 в случае успеха, в противном случае не ноль (например, если flag не поддерживается).

см.: EVHTTP_SERVER_*

**Форма вызова [`evhttp_set_flags`](../net.lm2#L14500):**

```lm2
net\event\libevent\evhttp_set_flags(input_http input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:4031](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-4031)

Источник: [http.h:380](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L380) · [http.h:388](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L388)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_e09ff1a1d859d314"></a>
## `evhttp_set_gencb`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `http` | `@struct_evhttp` | object сервера evhttp, для которого нужно установить callback |
| `cb` | `evhttp_set_gencb_cb_callback` | callback для вызова любых несовпадающих запросов |
| `arg` | `@` | argument context для callback |

```c
EVENT2_EXPORT_SYMBOL void evhttp_set_gencb ( struct evhttp * http , void ( * cb ) ( struct evhttp_request * , void * ) , void * arg )
```

Установите callback для всех запросов, которые не перехватываются конкретными callback.

Вызывает указанный callback для всех запросов, которые не соответствуют ни одному из ранее указанных путей запроса.  Это обобщение для запросов, специально не настроенных с помощью evhttp_set_cb().

**Нативный результат:** `void`.

**Форма вызова [`evhttp_set_gencb`](../net.lm2#L14459):**

```lm2
net\event\libevent\evhttp_set_gencb(input_http input_cb input_arg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:4125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-4125)

Источник: [http.h:268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L268) · [http.h:280](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L280)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_e0a60e7e1a88893c"></a>
## `evhttp_set_max_body_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `http` | `@struct_evhttp` | Экземпляр HTTP-сервера под управлением libevent. † |
| `max_body_size` | `ev_ssize_t` | Максимальный принимаемый размер тела HTTP-сообщения в байтах. † |

```c
EVENT2_EXPORT_SYMBOL void evhttp_set_max_body_size ( struct evhttp * http , ev_ssize_t max_body_size )
```

Документ XXX.

**Нативный результат:** `void`.

**Форма вызова [`evhttp_set_max_body_size`](../net.lm2#L14407):**

```lm2
net\event\libevent\evhttp_set_max_body_size(input_http input_max_body_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:4055](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-4055)

Источник: [http.h:221](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L221) · [http.h:223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L223)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_0bd1651f57b30cb7"></a>
## `evhttp_set_max_headers_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `http` | `@struct_evhttp` | Экземпляр HTTP-сервера под управлением libevent. † |
| `max_headers_size` | `ev_ssize_t` | Максимальный принимаемый размер блока HTTP-заголовков в байтах. † |

```c
EVENT2_EXPORT_SYMBOL void evhttp_set_max_headers_size ( struct evhttp * http , ev_ssize_t max_headers_size )
```

Документ XXX.

**Нативный результат:** `void`.

**Форма вызова [`evhttp_set_max_headers_size`](../net.lm2#L14418):**

```lm2
net\event\libevent\evhttp_set_max_headers_size(input_http input_max_headers_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:4046](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-4046)

Источник: [http.h:218](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L218) · [http.h:220](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L220)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_65418e68c6f93782"></a>
## `evhttp_set_timeout`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `http` | `@struct_evhttp` | object evhttp |
| `timeout_in_secs` | `int` | timeout в секундах |

```c
EVENT2_EXPORT_SYMBOL void evhttp_set_timeout ( struct evhttp * http , int timeout_in_secs )
```

Установите timeout для запроса HTTP.

**Нативный результат:** `void`.

**Форма вызова [`evhttp_set_timeout`](../net.lm2#L14511):**

```lm2
net\event\libevent\evhttp_set_timeout(input_http input_timeout_in_secs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:4009](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-4009)

Источник: [http.h:359](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L359) · [http.h:366](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L366)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_41f9e215b852c997"></a>
## `evhttp_set_timeout_tv`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `http` | `@struct_evhttp` | object evhttp |
| `tv` | `@const_struct_timeval` | timeout или NULL |

```c
EVENT2_EXPORT_SYMBOL void evhttp_set_timeout_tv ( struct evhttp * http , const struct timeval * tv )
```

Установите timeout для запроса HTTP.

**Нативный результат:** `void`.

**Форма вызова [`evhttp_set_timeout_tv`](../net.lm2#L14523):**

```lm2
net\event\libevent\evhttp_set_timeout_tv(input_http input_tv)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:4022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-4022)

Источник: [http.h:368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L368) · [http.h:375](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L375)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_a77bb545a0e13832"></a>
## `evhttp_start`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `address` | `const_char_ptr` | адрес, к которому должен быть привязан сервер HTTP |
| `port` | `ev_uint16_t` | номер порта, который должен прослушивать сервер HTTP |

**Тип результата LMX:** `@struct_evhttp`.

```c
EVENT2_EXPORT_SYMBOL struct evhttp * evhttp_start ( const char * address , ev_uint16_t port )
```

Запустите сервер HTTP по указанному адресу и порту.

Запустите веб-сервер по указанному адресу и порту.

**Результат:** pointer на вновь инициализированную structure сервера evhttp или NULL в случае ошибки

устарело: невозможно указать базу событий.

**Форма вызова [`evhttp_start`](../net.lm2#L11236):**

```lm2
net\event\libevent\evhttp_start(input_address input_port)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:3877](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-3877)

Источник: [http.c:3872](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/http.c#L3872) · [http_compat.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http_compat.h#L52) · [http_compat.h:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http_compat.h#L63)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_d5b4aa672cefdbaa"></a>
## `evhttp_uri_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `uri` | `@struct_evhttp_uri` | контейнер с проанализированными данными |

```c
EVENT2_EXPORT_SYMBOL void evhttp_uri_free ( struct evhttp_uri * uri )
```

Освободить всю memory, выделенную для анализируемого URI. Используйте это только для URI, сгенерированных evhttp_uri_parse.

**Нативный результат:** `void`.

см.: evhttp_uri_parse()

**Форма вызова [`evhttp_uri_free`](../net.lm2#L16503):**

```lm2
net\event\libevent\evhttp_uri_free(input_uri)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:5093](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-5093)

Источник: [http.h:1162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1162) · [http.h:1170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1170)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_2945dc244802ed8d"></a>
## `evhttp_uri_get_fragment`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `uri` | `@const_struct_evhttp_uri` | Разобранный URI с полями его составных частей. † |

**Тип результата LMX:** `const_char_ptr`.

```c
EVENT2_EXPORT_SYMBOL const char * evhttp_uri_get_fragment ( const struct evhttp_uri * uri )
```

Возвращает часть фрагмента evhttp_uri (исключая начальный "#") или NULL, если для него не установлен фрагмент.

**Нативный результат:** `const char *`.

**Форма вызова [`evhttp_uri_get_fragment`](../net.lm2#L15557):**

```lm2
net\event\libevent\evhttp_uri_get_fragment(input_uri)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:5206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-5206)

Источник: [http.h:1070](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1070) · [http.h:1073](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1073)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_6dbd4c370c500b40"></a>
## `evhttp_uri_get_host`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `uri` | `@const_struct_evhttp_uri` | Разобранный URI с полями его составных частей. † |

**Тип результата LMX:** `const_char_ptr`.

```c
EVENT2_EXPORT_SYMBOL const char * evhttp_uri_get_host ( const struct evhttp_uri * uri )
```

Верните часть хоста evhttp_uri или NULL, если для него не установлен хост. Хост может быть либо обычным именем хоста (в соответствии с производством RFC 3986 "regname" ), либо адресом IPv4, либо пустой string, либо адресом IPv6 в квадратных скобках, либо адресом 'IP-Future' в квадратных скобках.

Обратите внимание: наличие хоста NULL означает, что у URI нет раздела полномочий, но наличие хоста с пустой string означает, что у URI есть раздел полномочий без части хоста.  Например, "mailto:user@example.com" имеет хост NULL, а "file:///etc/motd" имеет хост "".

**Нативный результат:** `const char *`.

**Форма вызова [`evhttp_uri_get_host`](../net.lm2#L15565):**

```lm2
net\event\libevent\evhttp_uri_get_host(input_uri)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:5186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-5186)

Источник: [http.h:1046](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1046) · [http.h:1059](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1059)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_8c22f772b9cd6324"></a>
## `evhttp_uri_get_path`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `uri` | `@const_struct_evhttp_uri` | Разобранный URI с полями его составных частей. † |

**Тип результата LMX:** `const_char_ptr`.

```c
EVENT2_EXPORT_SYMBOL const char * evhttp_uri_get_path ( const struct evhttp_uri * uri )
```

Возвращает часть пути evhttp_uri или NULL, если для него не установлен путь.

**Нативный результат:** `const char *`.

**Форма вызова [`evhttp_uri_get_path`](../net.lm2#L15571):**

```lm2
net\event\libevent\evhttp_uri_get_path(input_uri)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:5196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-5196)

Источник: [http.h:1063](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1063) · [http.h:1065](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1065)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_584bc9543b27f114"></a>
## `evhttp_uri_get_port`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `uri` | `@const_struct_evhttp_uri` | Разобранный URI с полями его составных частей. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evhttp_uri_get_port ( const struct evhttp_uri * uri )
```

Верните часть порта evhttp_uri или -1, если порт не установлен.

**Нативный результат:** `int`.

**Форма вызова [`evhttp_uri_get_port`](../net.lm2#L15600):**

```lm2
net\event\libevent\evhttp_uri_get_port(input_uri)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:5191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-5191)

Источник: [http.h:1060](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1060) · [http.h:1062](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1062)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_b9de77590c65db88"></a>
## `evhttp_uri_get_query`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `uri` | `@const_struct_evhttp_uri` | Разобранный URI с полями его составных частей. † |

**Тип результата LMX:** `const_char_ptr`.

```c
EVENT2_EXPORT_SYMBOL const char * evhttp_uri_get_query ( const struct evhttp_uri * uri )
```

Вернуть часть запроса evhttp_uri (исключая ведущий "?") или NULL, если у него нет набора запросов.

**Нативный результат:** `const char *`.

**Форма вызова [`evhttp_uri_get_query`](../net.lm2#L15577):**

```lm2
net\event\libevent\evhttp_uri_get_query(input_uri)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:5201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-5201)

Источник: [http.h:1066](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1066) · [http.h:1069](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1069)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_275ad9585942f592"></a>
## `evhttp_uri_get_scheme`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `uri` | `@const_struct_evhttp_uri` | Разобранный URI с полями его составных частей. † |

**Тип результата LMX:** `const_char_ptr`.

```c
EVENT2_EXPORT_SYMBOL const char * evhttp_uri_get_scheme ( const struct evhttp_uri * uri )
```

Верните схему evhttp_uri или NULL, если схема не установлена и evhttp_uri содержит Relative-Ref.

**Нативный результат:** `const char *`.

**Форма вызова [`evhttp_uri_get_scheme`](../net.lm2#L15584):**

```lm2
net\event\libevent\evhttp_uri_get_scheme(input_uri)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:5176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-5176)

Источник: [http.h:1036](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1036) · [http.h:1039](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1039)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_6b7d430b789b8bb9"></a>
## `evhttp_uri_get_userinfo`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `uri` | `@const_struct_evhttp_uri` | Разобранный URI с полями его составных частей. † |

**Тип результата LMX:** `const_char_ptr`.

```c
EVENT2_EXPORT_SYMBOL const char * evhttp_uri_get_userinfo ( const struct evhttp_uri * uri )
```

Верните часть информации о пользователе из evhttp_uri или NULL, если для него не установлена информация о пользователе.

**Нативный результат:** `const char *`.

**Форма вызова [`evhttp_uri_get_userinfo`](../net.lm2#L15590):**

```lm2
net\event\libevent\evhttp_uri_get_userinfo(input_uri)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:5181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-5181)

Источник: [http.h:1040](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1040) · [http.h:1045](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1045)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_11e6c46eaa259ebc"></a>
## `evhttp_uri_join`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `uri` | `@struct_evhttp_uri` | контейнер с проанализированными данными |
| `buf` | `@char` | buffer назначения |
| `limit` | `size_t` | размер buffer назначения |

**Тип результата LMX:** `@char`.

```c
EVENT2_EXPORT_SYMBOL char * evhttp_uri_join ( struct evhttp_uri * uri , char * buf , size_t limit )
```

Объедините части uri из проанализированных данных, чтобы сформировать ссылку URI.

Обратите внимание, что для member evhttp_uri не выполняется экранирование зарезервированных символов, поэтому сгенерированная string может быть недействительной URI, если сами member evhttp_uri не являются допустимыми.

**Результат:** объединенный uri в виде string или NULL в случае ошибки

см.: evhttp_uri_parse()

**Форма вызова [`evhttp_uri_join`](../net.lm2#L14799):**

```lm2
net\event\libevent\evhttp_uri_join(input_uri input_buf input_limit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:5112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-5112)

Источник: [http.h:1172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1172) · [http.h:1186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1186)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_c3055195b88196ac"></a>
## `evhttp_uri_new`

### Аргументы

Без аргументов.

**Тип результата LMX:** `@struct_evhttp_uri`.

```c
EVENT2_EXPORT_SYMBOL struct evhttp_uri * evhttp_uri_new ( void )
```

Верните новый пустой evhttp_uri без заданных field.

**Нативный результат:** `struct evhttp_uri *`.

**Форма вызова [`evhttp_uri_new`](../net.lm2#L15273):**

```lm2
net\event\libevent\evhttp_uri_new()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [http.c:4656](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-4656)

Источник: [http.h:1023](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1023) · [http.h:1027](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1027)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_9194d51498631c40"></a>
## `evhttp_uri_parse`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `source_uri` | `const_char_ptr` | Текст URI для разбора на компоненты. † |

**Тип результата LMX:** `@struct_evhttp_uri`.

```c
EVENT2_EXPORT_SYMBOL struct evhttp_uri * evhttp_uri_parse ( const char * source_uri )
```

Псевдоним для evhttp_uri_parse_with_flags(source_uri, 0)

**Нативный результат:** `struct evhttp_uri *`.

**Форма вызова [`evhttp_uri_parse`](../net.lm2#L10022):**

```lm2
net\event\libevent\evhttp_uri_parse(input_source_uri)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:4929](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-4929)

Источник: [http.h:1158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1158) · [http.h:1160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1160)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_3e8b8c34c2a5ef50"></a>
## `evhttp_uri_parse_with_flags`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `source_uri` | `const_char_ptr` | запрос URI |
| `flags` | `uint` | Ноль или более flag EVHTTP_URI_*, влияющих на поведение анализатора. |

**Тип результата LMX:** `@struct_evhttp_uri`.

```c
EVENT2_EXPORT_SYMBOL struct evhttp_uri * evhttp_uri_parse_with_flags ( const char * source_uri , unsigned flags )
```

Вспомогательная function для анализа ссылки URI, как указано в RFC3986.

Эта function соответствует продукции URI-Reference из RFC3986, которая включает в себя оба URI, например

схема://[[userinfo]@]foo.com[:порт]]/[путь][?запрос][#фрагмент]

и относительные ссылки, такие как

[путь][?запрос][#фрагмент]

Любые части дополнительных элементов, отсутствующие в исходном URI, в результирующем evhttp_uri остаются установленными на NULL.  Если порт не указан, устанавливается значение -1.

Обратите внимание, что для символов в string, экранированных процентами, декодирование не выполняется; если вы хотите их проанализировать, используйте evhttp_uridecode или evhttp_parse_query_str соответственно.

Также обратите внимание, что большинство схем URI будут иметь дополнительные ограничения, о которых эта function не знает и которые не может проверить.  Например,
mailto://www.example.com/cgi-bin/fortune.pl не является приемлемым URL-адресом mailto, http://www.example.com:99999/ не является приемлемым HTTP
URL,  и ftp:username@example.com не является приемлемым FTP URL.
. Тем не менее, все эти URL-адреса соответствуют RFC3986, и эта function принимает их все как действительный.

**Результат:** контейнер uri для хранения проанализированных данных или NULL, если есть ошибка

см.: evhttp_uri_free()

**Форма вызова [`evhttp_uri_parse_with_flags`](../net.lm2#L11375):**

```lm2
net\event\libevent\evhttp_uri_parse_with_flags(input_source_uri input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:4935](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-4935)

Источник: [http.h:1106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1106) · [http.h:1141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1141)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_95e8edce9deafbc9"></a>
## `evhttp_uri_set_flags`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `uri` | `@struct_evhttp_uri` | Разобранный URI с полями его составных частей. † |
| `flags` | `uint` | Флаги режима HTTP-сервера, соединения или URI для выбранной операции API. † |

```c
EVENT2_EXPORT_SYMBOL void evhttp_uri_set_flags ( struct evhttp_uri * uri , unsigned flags )
```

Изменяет flag, установленные для данного URI. Список flag см. в EVHTTP_URI_*.

**Нативный результат:** `void`.

**Форма вызова [`evhttp_uri_set_flags`](../net.lm2#L14811):**

```lm2
net\event\libevent\evhttp_uri_set_flags(input_uri input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:4665](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-4665)

Источник: [http.h:1029](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1029) · [http.h:1034](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1034)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_c8592880e75d0027"></a>
## `evhttp_uri_set_fragment`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `uri` | `@struct_evhttp_uri` | Разобранный URI с полями его составных частей. † |
| `fragment` | `const_char_ptr` | Компонент фрагмента для сохранения в URI. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evhttp_uri_set_fragment ( struct evhttp_uri * uri , const char * fragment )
```

Установите фрагмент evhttp_uri или очистите фрагмент, если фрагмент == NULL. Фрагмент не должен содержать начальный "#". Возвращает 0 в случае успеха, -1, если фрагмент имеет неправильный формат.

**Нативный результат:** `int`.

**Форма вызова [`evhttp_uri_set_fragment`](../net.lm2#L14704):**

```lm2
net\event\libevent\evhttp_uri_set_fragment(input_uri input_fragment)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:5286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-5286)

Источник: [http.h:1100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1100) · [http.h:1104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1104)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_32a14deeb59b959d"></a>
## `evhttp_uri_set_host`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `uri` | `@struct_evhttp_uri` | Разобранный URI с полями его составных частей. † |
| `host` | `const_char_ptr` | Имя узла или сетевой адрес другой стороны соединения. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evhttp_uri_set_host ( struct evhttp_uri * uri , const char * host )
```

Установите хост evhttp_uri или очистите хост, если хост == NULL. Возвращает 0 в случае успеха, -1, если хост сформирован неправильно.

**Нативный результат:** `int`.

**Форма вызова [`evhttp_uri_set_host`](../net.lm2#L14717):**

```lm2
net\event\libevent\evhttp_uri_set_host(input_uri input_host)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:5242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-5242)

Источник: [http.h:1083](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1083) · [http.h:1086](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1086)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_63284acaba0f8d5d"></a>
## `evhttp_uri_set_path`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `uri` | `@struct_evhttp_uri` | Разобранный URI с полями его составных частей. † |
| `path` | `const_char_ptr` | Компонент пути HTTP URI. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evhttp_uri_set_path ( struct evhttp_uri * uri , const char * path )
```

Задайте путь к evhttp_uri или очистите путь, если путь == NULL. Возвращает 0 в случае успеха, -1, если путь сформирован неправильно.

**Нативный результат:** `int`.

**Форма вызова [`evhttp_uri_set_path`](../net.lm2#L14730):**

```lm2
net\event\libevent\evhttp_uri_set_path(input_uri input_path)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:5269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-5269)

Источник: [http.h:1091](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1091) · [http.h:1094](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1094)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_0db2fd4182333b1e"></a>
## `evhttp_uri_set_port`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `uri` | `@struct_evhttp_uri` | Разобранный URI с полями его составных частей. † |
| `port` | `int` | Номер сетевого порта конечной точки. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evhttp_uri_set_port ( struct evhttp_uri * uri , int port )
```

Установите порт evhttp_uri или очистите порт, если порт == -1. Возвращает 0 в случае успеха, -1, если порт сформирован неправильно.

**Нативный результат:** `int`.

**Форма вызова [`evhttp_uri_set_port`](../net.lm2#L14783):**

```lm2
net\event\libevent\evhttp_uri_set_port(input_uri input_port)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:5258](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-5258)

Источник: [http.h:1087](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1087) · [http.h:1090](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1090)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_fe2099d9698240ab"></a>
## `evhttp_uri_set_query`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `uri` | `@struct_evhttp_uri` | Разобранный URI с полями его составных частей. † |
| `query` | `const_char_ptr` | Компонент запроса для сохранения в URI, без отделяющего вопросительного знака. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evhttp_uri_set_query ( struct evhttp_uri * uri , const char * query )
```

Установите запрос evhttp_uri или очистите запрос, если query== NULL. Запрос не должен включать начальный "?". Возвращает 0 в случае успеха и -1, если запрос сформирован неправильно.

**Нативный результат:** `int`.

**Форма вызова [`evhttp_uri_set_query`](../net.lm2#L14743):**

```lm2
net\event\libevent\evhttp_uri_set_query(input_uri input_query)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:5278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-5278)

Источник: [http.h:1095](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1095) · [http.h:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1099)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_913eed7aff7d782a"></a>
## `evhttp_uri_set_scheme`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `uri` | `@struct_evhttp_uri` | Разобранный URI с полями его составных частей. † |
| `scheme` | `const_char_ptr` | Имя схемы URI, например http или https. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evhttp_uri_set_scheme ( struct evhttp_uri * uri , const char * scheme )
```

Установите схему evhttp_uri или очистите схему, если схема == NULL. Возвращает 0 в случае успеха, -1, если схема сформирована неправильно.

**Нативный результат:** `int`.

**Форма вызова [`evhttp_uri_set_scheme`](../net.lm2#L14756):**

```lm2
net\event\libevent\evhttp_uri_set_scheme(input_uri input_scheme)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:5225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-5225)

Источник: [http.h:1075](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1075) · [http.h:1078](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1078)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_55ef37ee5d4da2b6"></a>
## `evhttp_uri_set_userinfo`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `uri` | `@struct_evhttp_uri` | Разобранный URI с полями его составных частей. † |
| `userinfo` | `const_char_ptr` | Компонент сведений о пользователе в authority URI. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evhttp_uri_set_userinfo ( struct evhttp_uri * uri , const char * userinfo )
```

Установите информацию о пользователе evhttp_uri или очистите информацию о пользователе, если userinfo == NULL. Возвращает 0 в случае успеха, -1, если информация о пользователе имеет неправильный формат.

**Нативный результат:** `int`.

**Форма вызова [`evhttp_uri_set_userinfo`](../net.lm2#L14769):**

```lm2
net\event\libevent\evhttp_uri_set_userinfo(input_uri input_userinfo)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:5234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-5234)

Источник: [http.h:1079](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1079) · [http.h:1082](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L1082)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_d3fad805c50bd30e"></a>
## `evhttp_uridecode`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `uri` | `const_char_ptr` | код URI, закодированный URI |
| `decode_plus` | `int` | определяет, конвертируем ли мы '+' в пробел. |
| `size_out` | `@size_t` | если size_out не NULL, *size_out , устанавливается размер возвращаемой string |

**Тип результата LMX:** `@char`.

```c
EVENT2_EXPORT_SYMBOL char * evhttp_uridecode ( const char * uri , int decode_plus , size_t * size_out )
```

Вспомогательная function для декодирования экранированной string URI или parameter HTTP.

Если 'decode_plus' — это 1, то мы декодируем string как значение parameter HTTP и преобразуем все символы плюс ('+') в пробелы.  Если 'decode_plus' — это 0, мы оставляем все символы плюс без изменений.

Возвращенная string должна быть освобождена вызывающей стороной.

**Результат:** вновь выделенный незакодированный URI или NULL в случае сбоя

**Форма вызова [`evhttp_uridecode`](../net.lm2#L11293):**

```lm2
net\event\libevent\evhttp_uridecode(input_uri input_decode_plus input_size_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:3388](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-3388)

Источник: [http.h:948](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L948) · [http.h:964](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L964)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_552fcee1a0970684"></a>
## `evhttp_uriencode`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `const_char_ptr` | незакодированная string |
| `size` | `ev_ssize_t` | длина кодируемой string или -1, если string заканчивается NUL |
| `space_to_plus` | `int` | если true, символы пробела в 'str' кодируются как +, а не %20. |

**Тип результата LMX:** `@char`.

```c
EVENT2_EXPORT_SYMBOL char * evhttp_uriencode ( const char * str , ev_ssize_t size , int space_to_plus )
```

Как evhttp_encode_uri, но если 'size' неотрицательен, обрабатывайте string как длину 'size' в byte. Это позволяет кодировать string, которые могут содержать byte со значением 0.

Возвращенная string должна быть освобождена вызывающей стороной.

Вспомогательные function для кодирования/декодирования string для включения в URI.
Возвращенная string должна быть освобождена вызывающей стороной.

**Результат:** вновь выделяемая string в кодировке URI или NULL в случае сбоя.

**Форма вызова [`evhttp_uriencode`](../net.lm2#L11222):**

```lm2
net\event\libevent\evhttp_uriencode(input_str input_size input_space_to_plus)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [http.c:3276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fhttp.c&lang=ru#line-3276)

Источник: [http.c:3271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/http.c#L3271) · [http.h:914](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L914) · [http.h:929](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/http.h#L929)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: HTTP](https://ru.wikipedia.org/wiki/HTTP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_9d054cbf265d8a77"></a>
## `evrpc_add_hook`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `vbase` | `@` | pointer на структуру evrpc_base или структуру evrpc_pool |
| `hook_type` | `enum_EVRPC_HOOK_TYPE` | либо INPUT, либо OUTPUT |
| `cb` | `evrpc_add_hook_cb_callback` | callback для вызова при активации перехватчика |
| `cb_arg` | `@` | дополнительный argument для callback |

**Тип результата LMX:** `@`.

```c
EVENT2_EXPORT_SYMBOL void * evrpc_add_hook ( void * vbase , enum EVRPC_HOOK_TYPE hook_type , int ( * cb ) ( void * , struct evhttp_request * , struct evbuffer * , void * ) , void * cb_arg )
```

добавляет перехватчик обработки либо в базу RPC, либо в пул RPC

Если перехватчик возвращает TERMINATE, обработка прерывается. На CONTINUE запрос обрабатывается сразу после возврата перехватчика.  Если перехватчик возвращает PAUSE, обработка запроса останавливается до тех пор, пока не будет вызван evrpc_resume_request().

function добавления возвращают handle, которые можно использовать для удаления перехватчиков.

**Результат:** ручка к крючку, чтобы его можно было снять позже

см.: evrpc_remove_hook()

**Форма вызова [`evrpc_add_hook`](../net.lm2#L11613):**

```lm2
net\event\libevent\evrpc_add_hook(input_vbase input_hook_type input_cb input_cb_arg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evrpc.c:120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=ru#line-120)

Источник: [rpc.h:496](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L496) · [rpc.h:513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L513)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_585cd8a103801b75"></a>
## `evrpc_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `base` | `@struct_evrpc_base` | object evrpc_base, который нужно освободить |

```c
EVENT2_EXPORT_SYMBOL void evrpc_free ( struct evrpc_base * base )
```

Освобождает базу evrpc

На данный момент вы несете ответственность за то, чтобы никакие повторные процедуры не выполнялись.

**Нативный результат:** `void`.

см.: evrpc_init

**Форма вызова [`evrpc_free`](../net.lm2#L16523):**

```lm2
net\event\libevent\evrpc_free(input_base)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evrpc.c:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=ru#line-93)

Источник: [rpc.h:303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L303) · [rpc.h:312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L312)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_24d17f6a1e1a7a52"></a>
## `evrpc_get_reply`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `req` | `@struct_evrpc_req_generic` | Объект активного RPC-запроса с декодированными данными запроса и состоянием ответа. † |

**Тип результата LMX:** `@`.

```c
EVENT2_EXPORT_SYMBOL void * evrpc_get_reply ( struct evrpc_req_generic * req )
```

**Нативный результат:** `void *`.

**Форма вызова [`evrpc_get_reply`](../net.lm2#L16543):**

```lm2
net\event\libevent\evrpc_get_reply(input_req)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evrpc.c:468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=ru#line-468)

Источник: [rpc.h:273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L273)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_9fdb7246cbb76adb"></a>
## `evrpc_get_request`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `req` | `@struct_evrpc_req_generic` | Объект активного RPC-запроса с декодированными данными запроса и состоянием ответа. † |

**Тип результата LMX:** `@`.

```c
EVENT2_EXPORT_SYMBOL void * evrpc_get_request ( struct evrpc_req_generic * req )
```

средства доступа для запроса и ответа

**Нативный результат:** `void *`.

**Форма вызова [`evrpc_get_request`](../net.lm2#L16549):**

```lm2
net\event\libevent\evrpc_get_request(input_req)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evrpc.c:462](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=ru#line-462)

Источник: [rpc.h:269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L269) · [rpc.h:271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L271)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_10bb1a18e32c800a"></a>
## `evrpc_hook_add_meta`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@` | context, предоставленный вызову ловушки |
| `key` | `const_char_ptr` | c-string, заканчивающаяся NUL |
| `data` | `const_void_ptr` | данные, которые будут связаны с ключом |
| `data_size` | `size_t` | размер данных |

```c
EVENT2_EXPORT_SYMBOL void evrpc_hook_add_meta ( void * ctx , const char * key , const void * data , size_t data_size )
```

добавляет метаданные в запрос

evrpc_hook_add_meta() позволяет перехватчикам добавлять метаданные в запрос. для клиентского запроса метаданные могут быть вставлены с помощью ловушки исходящего запроса и получены с помощью ловушки входящего запроса.

Добавляет метаданные

**Нативный результат:** `void`.

**Форма вызова [`evrpc_hook_add_meta`](../net.lm2#L11576):**

```lm2
net\event\libevent\evrpc_hook_add_meta(input_ctx input_key input_data input_data_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evrpc.c:1029](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=ru#line-1029)

Источник: [evrpc.c:1027](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evrpc.c#L1027) · [rpc.h:539](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L539) · [rpc.h:551](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L551)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_1f31252cafc16a73"></a>
## `evrpc_hook_find_meta`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@` | context, предоставленный вызову ловушки |
| `key` | `const_char_ptr` | c-string, заканчивающаяся NUL |
| `data` | `@@` | pointer на pointer данных, который будет содержать полученные данные |
| `data_size` | `@size_t` | pointer на размер данных |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evrpc_hook_find_meta ( void * ctx , const char * key , void * * data , size_t * data_size )
```

извлекает метаданные, ранее связанные

evrpc_hook_find_meta() можно использовать для получения метаданных, связанных с запросом предыдущего перехватчика.

**Результат:** 0 в случае успеха или -1 в случае неудачи.

**Форма вызова [`evrpc_hook_find_meta`](../net.lm2#L11594):**

```lm2
net\event\libevent\evrpc_hook_find_meta(input_ctx input_key input_data input_data_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evrpc.c:1052](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=ru#line-1052)

Источник: [rpc.h:554](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L554) · [rpc.h:565](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L565)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_a984b15c8d7cbf8d"></a>
## `evrpc_hook_get_connection`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@` | context, предоставленный вызову ловушки |

**Тип результата LMX:** `@struct_evhttp_connection`.

```c
EVENT2_EXPORT_SYMBOL struct evhttp_connection * evrpc_hook_get_connection ( void * ctx )
```

возвращает object соединения, связанный с запросом

**Результат:** pointer на object evhttp_connection или NULL, если произошла ошибка

**Форма вызова [`evrpc_hook_get_connection`](../net.lm2#L15347):**

```lm2
net\event\libevent\evrpc_hook_get_connection(input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evrpc.c:1072](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=ru#line-1072)

Источник: [rpc.h:568](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L568) · [rpc.h:576](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L576)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_6b81032c41204fcf"></a>
## `evrpc_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `server` | `@struct_evhttp` | pointer на существующий сервер HTTP |

**Тип результата LMX:** `@struct_evrpc_base`.

```c
EVENT2_EXPORT_SYMBOL struct evrpc_base * evrpc_init ( struct evhttp * server )
```

Создает новую базу RPC, из которой можно получать запросы RPC.

**Результат:** вновь выделенная структура evrpc_base или NULL, если произошла ошибка

см.: evrpc_free()

**Форма вызова [`evrpc_init`](../net.lm2#L16321):**

```lm2
net\event\libevent\evrpc_init(input_server)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evrpc.c:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=ru#line-72)

Источник: [rpc.h:294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L294) · [rpc.h:301](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L301)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_966dce0f7cbcc8fa"></a>
## `evrpc_make_request`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@struct_evrpc_request_wrapper` | context из EVRPC_MAKE_CTX() |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evrpc_make_request ( struct evrpc_request_wrapper * ctx )
```

Выполняет запрос RPC на основе предоставленного context.

Это function низкого уровня, и ее не следует использовать напрямую, если не предоставлен пользовательский object context.  Вместо этого используйте EVRPC_MAKE_REQUEST().

**Результат:** 0 в случае успеха, -1 в противном случае.

см.: EVRPC_MAKE_REQUEST(), EVRPC_MAKE_CTX()

**Форма вызова [`evrpc_make_request`](../net.lm2#L16570):**

```lm2
net\event\libevent\evrpc_make_request(input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evrpc.c:800](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=ru#line-800)

Источник: [rpc.h:390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L390) · [rpc.h:402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L402)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_74bfa353d112b583"></a>
## `evrpc_make_request_ctx`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pool` | `@struct_evrpc_pool` | Пул клиентских RPC-соединений для планирования и отправки исходящих запросов. † |
| `request` | `@` | Объект прикладного сообщения запроса для сериализации RPC-вызова. † |
| `reply` | `@` | Объект прикладного сообщения ответа, заполняемый декодером RPC-ответа. † |
| `rpcname` | `const_char_ptr` | Имя RPC-метода для диспетчеризации или регистрации. † |
| `req_marshal` | `evrpc_make_request_ctx_req_marshal_callback` | Обработчик сериализации объекта запроса в буфер событий. † |
| `rpl_clear` | `evrpc_make_request_ctx_rpl_clear_callback` | Обработчик сброса объекта ответа перед декодированием или после него. † |
| `rpl_unmarshal` | `evrpc_make_request_ctx_rpl_unmarshal_callback` | Обработчик декодирования байтов ответа в прикладной объект ответа. † |
| `cb` | `evrpc_make_request_ctx_cb_callback` | Обработчик RPC либо завершения, связанный с зарегистрированным или запрошенным методом. † |
| `cbarg` | `@` | Контекст приложения для обработчика RPC или завершения. † |

**Тип результата LMX:** `@struct_evrpc_request_wrapper`.

```c
EVENT2_EXPORT_SYMBOL struct evrpc_request_wrapper * evrpc_make_request_ctx ( struct evrpc_pool * pool , void * request , void * reply , const char * rpcname , void ( * req_marshal ) ( struct evbuffer * , void * ) , void ( * rpl_clear ) ( void * ) , int ( * rpl_unmarshal ) ( void * , struct evbuffer * ) , void ( * cb ) ( struct evrpc_status * , void * , void * , void * ) , void * cbarg )
```

вместо этого используйте EVRPC_GENERATE

**Нативный результат:** `struct evrpc_request_wrapper *`.

**Форма вызова [`evrpc_make_request_ctx`](../net.lm2#L14949):**

```lm2
net\event\libevent\evrpc_make_request_ctx(input_pool input_request input_reply input_rpcname input_req_marshal input_rpl_clear input_rpl_unmarshal input_cb input_cbarg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evrpc.c:823](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=ru#line-823)

Источник: [rpc.h:194](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L194) · [rpc.h:196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L196)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_7e3d8ed5f2a1b849"></a>
## `evrpc_pool_add_connection`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pool` | `@struct_evrpc_pool` | пул, в который добавить соединение |
| `evcon` | `@struct_evhttp_connection` | соединение для добавления в пул. |

```c
EVENT2_EXPORT_SYMBOL void evrpc_pool_add_connection ( struct evrpc_pool * pool , struct evhttp_connection * evcon )
```

Добавляет соединение, по которому RPC может быть отправлен в пул.

object соединения должен быть создан заново.

Добавьте подключение к пулу RPC.   Запрос, запланированный в пуле, может использовать любое доступное соединение.

**Нативный результат:** `void`.

**Форма вызова [`evrpc_pool_add_connection`](../net.lm2#L14988):**

```lm2
net\event\libevent\evrpc_pool_add_connection(input_pool input_evcon)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evrpc.c:580](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=ru#line-580)

Источник: [evrpc.c:574](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evrpc.c#L574) · [rpc.h:425](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L425) · [rpc.h:434](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L434)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_bbbedc411983d592"></a>
## `evrpc_pool_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pool` | `@struct_evrpc_pool` | pointer на evrpc_pool, выделенный с помощью evrpc_pool_new() |

```c
EVENT2_EXPORT_SYMBOL void evrpc_pool_free ( struct evrpc_pool * pool )
```

освобождает пул соединений RPC

**Нативный результат:** `void`.

см.: evrpc_pool_new()

**Форма вызова [`evrpc_pool_free`](../net.lm2#L16533):**

```lm2
net\event\libevent\evrpc_pool_free(input_pool)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evrpc.c:538](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=ru#line-538)

Источник: [rpc.h:417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L417) · [rpc.h:423](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L423)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_4ff2a7debf22c301"></a>
## `evrpc_pool_new`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `base` | `@struct_event_base` | pointer на object структуры event_based; в однопоточных приложениях можно оставить NULL |

**Тип результата LMX:** `@struct_evrpc_pool`.

```c
EVENT2_EXPORT_SYMBOL struct evrpc_pool * evrpc_pool_new ( struct event_base * base )
```

создает пул соединений RPC

с пулом связано несколько соединений.
Запросы RPC всегда выполняются через пул.

**Результат:** вновь выделенный object структуры evrpc_pool или NULL, если произошла ошибка

см.: evrpc_pool_free()

**Форма вызова [`evrpc_pool_new`](../net.lm2#L16266):**

```lm2
net\event\libevent\evrpc_pool_new(input_base)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evrpc.c:508](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=ru#line-508)

Источник: [rpc.h:404](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L404) · [rpc.h:416](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L416)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_b49e1c150cf6c452"></a>
## `evrpc_pool_remove_connection`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pool` | `@struct_evrpc_pool` | пул, из которого удалить соединение |
| `evcon` | `@struct_evhttp_connection` | соединение, которое нужно удалить из пула. |

```c
EVENT2_EXPORT_SYMBOL void evrpc_pool_remove_connection ( struct evrpc_pool * pool , struct evhttp_connection * evcon )
```

Удаляет соединение из пула.

object соединения должен быть создан заново.

**Нативный результат:** `void`.

**Форма вызова [`evrpc_pool_remove_connection`](../net.lm2#L14995):**

```lm2
net\event\libevent\evrpc_pool_remove_connection(input_pool input_evcon)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evrpc.c:613](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=ru#line-613)

Источник: [rpc.h:437](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L437) · [rpc.h:446](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L446)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_e49265ae8f42a141"></a>
## `evrpc_pool_set_timeout`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pool` | `@struct_evrpc_pool` | pointer на object структуры evrpc_pool |
| `timeout_in_secs` | `int` | количество секунд, по истечении которых запрос должен истечь и в callback будет возвращен сбой. |

```c
EVENT2_EXPORT_SYMBOL void evrpc_pool_set_timeout ( struct evrpc_pool * pool , int timeout_in_secs )
```

Устанавливает timeout в секундах, по истечении которого запрос должен быть выполнен. Выполнение RPC полностью прерывается, если оно не завершится к тому времени. Установка timeout на 0 означает, что он никогда не истекает по timeout и ​​может использоваться для реализации RPC type callback.

Любое соединение, уже находящееся в пуле, будет обновлено с использованием нового timeout.  Соединения, добавленные в пул после вызова set_timeout, получают timeout пула только в том случае, если для самого соединения не был установлен timeout.

**Нативный результат:** `void`.

**Форма вызова [`evrpc_pool_set_timeout`](../net.lm2#L14922):**

```lm2
net\event\libevent\evrpc_pool_set_timeout(input_pool input_timeout_in_secs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evrpc.c:620](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=ru#line-620)

Источник: [rpc.h:449](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L449) · [rpc.h:465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L465)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_0a99ff060da2fda4"></a>
## `evrpc_register_generic`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `base` | `@struct_evrpc_base` | Реестр RPC-сервера, сопоставляющий имена методов обработчикам запросов и сериализации. † |
| `name` | `const_char_ptr` | Имя RPC-метода для диспетчеризации или регистрации. † |
| `callback` | `evrpc_register_generic_callback_callback` | Обработчик RPC либо завершения, связанный с зарегистрированным или запрошенным методом. † |
| `cbarg` | `@` | Контекст приложения для обработчика RPC или завершения. † |
| `req_new` | `evrpc_register_generic_req_new_callback` | Обработчик выделения объекта сообщения запроса. † |
| `req_new_arg` | `@` | Контекст приложения для конструктора объекта запроса. † |
| `req_free` | `evrpc_register_generic_req_free_callback` | Обработчик освобождения объекта сообщения запроса. † |
| `req_unmarshal` | `evrpc_register_generic_req_unmarshal_callback` | Обработчик декодирования байтов запроса из буфера событий в объект запроса. † |
| `rpl_new` | `evrpc_register_generic_rpl_new_callback` | Обработчик выделения объекта сообщения ответа. † |
| `rpl_new_arg` | `@` | Контекст приложения для конструктора объекта ответа. † |
| `rpl_free` | `evrpc_register_generic_rpl_free_callback` | Обработчик освобождения объекта сообщения ответа. † |
| `rpl_complete` | `evrpc_register_generic_rpl_complete_callback` | Обработчик проверки наличия всех обязательных полей объекта ответа. † |
| `rpl_marshal` | `evrpc_register_generic_rpl_marshal_callback` | Обработчик сериализации объекта ответа в буфер событий. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evrpc_register_generic ( struct evrpc_base * base , const char * name , void ( * callback ) ( struct evrpc_req_generic * , void * ) , void * cbarg , void * ( * req_new ) ( void * ) , void * req_new_arg , void ( * req_free ) ( void * ) , int ( * req_unmarshal ) ( void * , struct evbuffer * ) , void * ( * rpl_new ) ( void * ) , void * rpl_new_arg , void ( * rpl_free ) ( void * ) , int ( * rpl_complete ) ( void * ) , void ( * rpl_marshal ) ( struct evbuffer * , void * ) )
```

function для регистрации универсального RPC с базой RPC.

Не вызывайте эту function напрямую, вместо этого используйте EVRPC_REGISTER().

**Нативный результат:** `int`.

см.: EVRPC_REGISTER()

**Форма вызова [`evrpc_register_generic`](../net.lm2#L14890):**

```lm2
net\event\libevent\evrpc_register_generic(input_base input_name input_callback input_cbarg input_req_new input_req_new_arg input_req_free input_req_unmarshal input_rpl_new input_rpl_new_arg input_rpl_free input_rpl_complete input_rpl_marshal)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evrpc.c:1132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=ru#line-1132)

Источник: [rpc.h:595](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L595) · [rpc.h:603](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L603)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_0d9a3d9aa3b672e9"></a>
## `evrpc_register_rpc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@struct_evrpc_base` | Реестр RPC-сервера, сопоставляющий имена методов обработчикам запросов и сериализации. † |
| `arg2` | `@struct_evrpc` | Регистрация RPC-метода с сериализаторами запросов и ответов и обработчиком. † |
| `arg3` | `evrpc_register_rpc_arg3_callback` | Обработчик RPC либо завершения, связанный с зарегистрированным или запрошенным методом. † |
| `arg4` | `@` | Контекст приложения для обработчика RPC или завершения. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evrpc_register_rpc ( struct evrpc_base * , struct evrpc * , void ( * ) ( struct evrpc_req_generic * , void * ) , void * )
```

function низкого уровня для регистрации RPC на сервере.

Вместо этого используйте EVRPC_REGISTER().

**Нативный результат:** `int`.

см.: EVRPC_REGISTER()

**Форма вызова [`evrpc_register_rpc`](../net.lm2#L14907):**

```lm2
net\event\libevent\evrpc_register_rpc(input_arg1 input_arg2 input_arg3 input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evrpc.c:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=ru#line-228)

Источник: [rpc.h:341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L341) · [rpc.h:349](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L349) · [evrpc.c:228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evrpc.c#L228)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_f0424a84af0bb09d"></a>
## `evrpc_remove_hook`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `vbase` | `@` | pointer на структуру evrpc_base или структуру evrpc_pool |
| `hook_type` | `enum_EVRPC_HOOK_TYPE` | либо INPUT, либо OUTPUT |
| `handle` | `@` | handle, возвращаемый evrpc_add_hook() |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evrpc_remove_hook ( void * vbase , enum EVRPC_HOOK_TYPE hook_type , void * handle )
```

удаляет ранее добавленный хук

удалите крючок, указанный в handle

**Результат:** 1 в случае успеха или 0 в случае неудачи.

см.: evrpc_add_hook()

**Форма вызова [`evrpc_remove_hook`](../net.lm2#L11629):**

```lm2
net\event\libevent\evrpc_remove_hook(input_vbase input_hook_type input_handle)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evrpc.c:169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=ru#line-169)

Источник: [evrpc.c:164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evrpc.c#L164) · [rpc.h:518](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L518) · [rpc.h:527](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L527)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_2b4cd00482f56b6d"></a>
## `evrpc_request_done`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `req` | `@struct_evrpc_req_generic` | Объект активного RPC-запроса с декодированными данными запроса и состоянием ответа. † |

```c
EVENT2_EXPORT_SYMBOL void evrpc_request_done ( struct evrpc_req_generic * req )
```

завершает ответ сервера на запрос RPC

**Нативный результат:** `void`.

**Форма вызова [`evrpc_request_done`](../net.lm2#L16558):**

```lm2
net\event\libevent\evrpc_request_done(input_req)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evrpc.c:404](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=ru#line-404)

Источник: [rpc.h:265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L265) · [rpc.h:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L267)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_dae3e0961d4f59c2"></a>
## `evrpc_request_get_pool`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@struct_evrpc_request_wrapper` | Контекст клиентского RPC-запроса с пулом соединений и обработчиком завершения. † |

**Тип результата LMX:** `@struct_evrpc_pool`.

```c
EVENT2_EXPORT_SYMBOL struct evrpc_pool * evrpc_request_get_pool ( struct evrpc_request_wrapper * ctx )
```

средства доступа для неясных и недокументированных функций

**Нативный результат:** `struct evrpc_pool *`.

**Форма вызова [`evrpc_request_get_pool`](../net.lm2#L16580):**

```lm2
net\event\libevent\evrpc_request_get_pool(input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evrpc.c:1152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=ru#line-1152)

Источник: [evrpc.c:1150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evrpc.c#L1150) · [rpc.h:611](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L611) · [rpc.h:613](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L613)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_0ce11ee461b67cb5"></a>
## `evrpc_request_set_cb`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@struct_evrpc_request_wrapper` | Контекст клиентского RPC-запроса с пулом соединений и обработчиком завершения. † |
| `cb` | `evrpc_request_set_cb_cb_callback` | Обработчик RPC либо завершения, связанный с зарегистрированным или запрошенным методом. † |
| `cb_arg` | `@` | Контекст приложения для обработчика RPC или завершения. † |

```c
EVENT2_EXPORT_SYMBOL void evrpc_request_set_cb ( struct evrpc_request_wrapper * ctx , void ( * cb ) ( struct evrpc_status * , void * request , void * reply , void * arg ) , void * cb_arg )
```

**Нативный результат:** `void`.

**Форма вызова [`evrpc_request_set_cb`](../net.lm2#L15008):**

```lm2
net\event\libevent\evrpc_request_set_cb(input_ctx input_cb input_cb_arg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evrpc.c:1165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=ru#line-1165)

Источник: [rpc.h:618](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L618)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_b4d6e230c82bc12f"></a>
## `evrpc_request_set_pool`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ctx` | `@struct_evrpc_request_wrapper` | Контекст клиентского RPC-запроса с пулом соединений и обработчиком завершения. † |
| `pool` | `@struct_evrpc_pool` | Пул клиентских RPC-соединений для планирования и отправки исходящих запросов. † |

```c
EVENT2_EXPORT_SYMBOL void evrpc_request_set_pool ( struct evrpc_request_wrapper * ctx , struct evrpc_pool * pool )
```

**Нативный результат:** `void`.

**Форма вызова [`evrpc_request_set_pool`](../net.lm2#L15019):**

```lm2
net\event\libevent\evrpc_request_set_pool(input_ctx input_pool)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evrpc.c:1158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=ru#line-1158)

Источник: [rpc.h:615](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L615)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_abc0d62a34f3ec1f"></a>
## `evrpc_resume_request`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `vbase` | `@` | pointer на структуру evrpc_base или структуру evrpc_pool |
| `ctx` | `@` | pointer context, предоставленный исходному вызову перехватчика |
| `res` | `enum_EVRPC_HOOK_RESULT` | Результат перехватчика, выбирающий продолжение приостановленного RPC-запроса. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evrpc_resume_request ( void * vbase , void * ctx , enum EVRPC_HOOK_RESULT res )
```

возобновить приостановленный запрос

**Нативный результат:** `int`.

**Форма вызова [`evrpc_resume_request`](../net.lm2#L11644):**

```lm2
net\event\libevent\evrpc_resume_request(input_vbase input_ctx input_res)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evrpc.c:779](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=ru#line-779)

Источник: [rpc.h:531](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L531) · [rpc.h:537](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L537)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_9acf5d0c583da2a9"></a>
## `evrpc_send_request_generic`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pool` | `@struct_evrpc_pool` | Пул клиентских RPC-соединений для планирования и отправки исходящих запросов. † |
| `request` | `@` | Объект прикладного сообщения запроса для сериализации RPC-вызова. † |
| `reply` | `@` | Объект прикладного сообщения ответа, заполняемый декодером RPC-ответа. † |
| `cb` | `evrpc_send_request_generic_cb_callback` | Обработчик RPC либо завершения, связанный с зарегистрированным или запрошенным методом. † |
| `cb_arg` | `@` | Контекст приложения для обработчика RPC или завершения. † |
| `rpcname` | `const_char_ptr` | Имя RPC-метода для диспетчеризации или регистрации. † |
| `req_marshal` | `evrpc_send_request_generic_req_marshal_callback` | Обработчик сериализации объекта запроса в буфер событий. † |
| `rpl_clear` | `evrpc_send_request_generic_rpl_clear_callback` | Обработчик сброса объекта ответа перед декодированием или после него. † |
| `rpl_unmarshal` | `evrpc_send_request_generic_rpl_unmarshal_callback` | Обработчик декодирования байтов ответа в прикладной объект ответа. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evrpc_send_request_generic ( struct evrpc_pool * pool , void * request , void * reply , void ( * cb ) ( struct evrpc_status * , void * , void * , void * ) , void * cb_arg , const char * rpcname , void ( * req_marshal ) ( struct evbuffer * , void * ) , void ( * rpl_clear ) ( void * ) , int ( * rpl_unmarshal ) ( void * , struct evbuffer * ) )
```

function для отправки общего запроса RPC.

Не вызывайте эту function напрямую, вместо этого используйте EVRPC_MAKE_REQUEST().

**Нативный результат:** `int`.

см.: EVRPC_MAKE_REQUEST()

**Форма вызова [`evrpc_send_request_generic`](../net.lm2#L14976):**

```lm2
net\event\libevent\evrpc_send_request_generic(input_pool input_request input_reply input_cb input_cb_arg input_rpcname input_req_marshal input_rpl_clear input_rpl_unmarshal)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evrpc.c:1079](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=ru#line-1079)

Источник: [rpc.h:578](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L578) · [rpc.h:586](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L586)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_f7ace042b9701c90"></a>
## `evrpc_unregister_rpc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `base` | `@struct_evrpc_base` | object evrpc_base, из которого можно отменить регистрацию RPC |
| `name` | `const_char_ptr` | имя RPC, регистрацию которого нужно отменить |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evrpc_unregister_rpc ( struct evrpc_base * base , const char * name )
```

Отменяет регистрацию уже зарегистрированного RPC.

**Результат:** -1 в случае ошибки или 0 в случае успеха.

см.: EVRPC_REGISTER()

**Форма вызова [`evrpc_unregister_rpc`](../net.lm2#L14855):**

```lm2
net\event\libevent\evrpc_unregister_rpc(input_base input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evrpc.c:250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevrpc.c&lang=ru#line-250)

Источник: [rpc.h:352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L352) · [rpc.h:363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/rpc.h#L363)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_a2cba449e9673969"></a>
## `evtag_consume`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `evbuf` | `@struct_evbuffer` | Расширяемый байтовый буфер для сетевого ввода-вывода. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evtag_consume ( struct evbuffer * evbuf )
```

**Нативный результат:** `int`.

**Форма вызова [`evtag_consume`](../net.lm2#L15938):**

```lm2
net\event\libevent\evtag_consume(input_evbuf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [event_tagging.c:459](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent_tagging.c&lang=ru#line-459)

Источник: [tag.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/tag.h#L123)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_b7cd4437c24492f5"></a>
## `evtag_encode_int`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `evbuf` | `@struct_evbuffer` | evbuffer для хранения закодированного числа |
| `number` | `ev_uint32_t` | 32-битное integer |

```c
EVENT2_EXPORT_SYMBOL void evtag_encode_int ( struct evbuffer * evbuf , ev_uint32_t number )
```

Закодируйте integer и сохраните его в evbuffer.

Мы кодируем integer с помощью полубайтов; первый полубайт содержит количество значимых полубайтов — 1;  это позволяет нам кодировать integer длиной до 64-bit.  Эта function не зависит от порядка byte.

**Нативный результат:** `void`.

**Форма вызова [`evtag_encode_int`](../net.lm2#L12441):**

```lm2
net\event\libevent\evtag_encode_int(input_evbuf input_number)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [event_tagging.c:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent_tagging.c&lang=ru#line-157)

Источник: [tag.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/tag.h#L83) · [tag.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/tag.h#L94)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_1b1a87f01fbe8f37"></a>
## `evtag_encode_int64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `evbuf` | `@struct_evbuffer` | Расширяемый байтовый буфер для сетевого ввода-вывода. † |
| `number` | `ev_uint64_t` | Беззнаковое целочисленное значение для кодирования. † |

```c
EVENT2_EXPORT_SYMBOL void evtag_encode_int64 ( struct evbuffer * evbuf , ev_uint64_t number )
```

**Нативный результат:** `void`.

**Форма вызова [`evtag_encode_int64`](../net.lm2#L12628):**

```lm2
net\event\libevent\evtag_encode_int64(input_evbuf input_number)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [event_tagging.c:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent_tagging.c&lang=ru#line-165)

Источник: [tag.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/tag.h#L96)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_a73f5289c9bd4bbe"></a>
## `evtag_init`

### Аргументы

Без аргументов.

```c
EVENT2_EXPORT_SYMBOL void evtag_init ( void )
```

Маршалинг тегированных данных. Мы предполагаем, что все теги вставляются в их числовом порядке, так что неизвестные теги всегда будут выше известных, и мы можем просто игнорировать конец buffer событий.

**Нативный результат:** `void`.

**Форма вызова [`evtag_init`](../net.lm2#L15316):**

```lm2
net\event\libevent\evtag_init()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [event_tagging.c:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent_tagging.c&lang=ru#line-106)

Источник: [tag.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/tag.h#L55) · [tag.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/tag.h#L62)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_9ffa2d161d62a649"></a>
## `evtag_marshal`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `evbuf` | `@struct_evbuffer` | Расширяемый байтовый буфер для сетевого ввода-вывода. † |
| `tag` | `ev_uint32_t` | Номер тега поля, записываемый перед сериализованным значением. † |
| `data` | `const_void_ptr` | Исходные байты полезных данных помеченного поля. † |
| `len` | `ev_uint32_t` | Длина кодируемых полезных данных в байтах. † |

```c
EVENT2_EXPORT_SYMBOL void evtag_marshal ( struct evbuffer * evbuf , ev_uint32_t tag , const void * data , ev_uint32_t len )
```

Маршалируйте datatype, общий format следующий:

номер тега: один byte; длина: переменная byte; payload: var byte

**Нативный результат:** `void`.

**Форма вызова [`evtag_marshal`](../net.lm2#L12470):**

```lm2
net\event\libevent\evtag_marshal(input_evbuf input_tag input_data input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [event_tagging.c:262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent_tagging.c&lang=ru#line-262)

Источник: [event_tagging.c:255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/event_tagging.c#L255) · [tag.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/tag.h#L77)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_405e2b7e9a581187"></a>
## `evtag_marshal_buffer`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `evbuf` | `@struct_evbuffer` | Расширяемый байтовый буфер для сетевого ввода-вывода. † |
| `tag` | `ev_uint32_t` | Номер тега поля, записываемый перед сериализованным значением. † |
| `data` | `@struct_evbuffer` | Расширяемый байтовый буфер для сетевого ввода-вывода. † |

```c
EVENT2_EXPORT_SYMBOL void evtag_marshal_buffer ( struct evbuffer * evbuf , ev_uint32_t tag , struct evbuffer * data )
```

**Нативный результат:** `void`.

**Форма вызова [`evtag_marshal_buffer`](../net.lm2#L12570):**

```lm2
net\event\libevent\evtag_marshal_buffer(input_evbuf input_tag input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [event_tagging.c:271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent_tagging.c&lang=ru#line-271)

Источник: [tag.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/tag.h#L80)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_205b92e1bfef11a5"></a>
## `evtag_marshal_int`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `evbuf` | `@struct_evbuffer` | Расширяемый байтовый буфер для сетевого ввода-вывода. † |
| `tag` | `ev_uint32_t` | Номер тега поля, записываемый перед сериализованным значением. † |
| `integer` | `ev_uint32_t` | Беззнаковое целочисленное значение для кодирования. † |

```c
EVENT2_EXPORT_SYMBOL void evtag_marshal_int ( struct evbuffer * evbuf , ev_uint32_t tag , ev_uint32_t integer )
```

Маршалинг для целых чисел

**Нативный результат:** `void`.

**Форма вызова [`evtag_marshal_int`](../net.lm2#L12484):**

```lm2
net\event\libevent\evtag_marshal_int(input_evbuf input_tag input_integer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [event_tagging.c:282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent_tagging.c&lang=ru#line-282)

Источник: [event_tagging.c:280](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/event_tagging.c#L280) · [tag.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/tag.h#L99)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_583aff84de5e9be8"></a>
## `evtag_marshal_int64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `evbuf` | `@struct_evbuffer` | Расширяемый байтовый буфер для сетевого ввода-вывода. † |
| `tag` | `ev_uint32_t` | Номер тега поля, записываемый перед сериализованным значением. † |
| `integer` | `ev_uint64_t` | Беззнаковое целочисленное значение для кодирования. † |

```c
EVENT2_EXPORT_SYMBOL void evtag_marshal_int64 ( struct evbuffer * evbuf , ev_uint32_t tag , ev_uint64_t integer )
```

**Нативный результат:** `void`.

**Форма вызова [`evtag_marshal_int64`](../net.lm2#L12497):**

```lm2
net\event\libevent\evtag_marshal_int64(input_evbuf input_tag input_integer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [event_tagging.c:293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent_tagging.c&lang=ru#line-293)

Источник: [tag.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/tag.h#L102)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_9c1736aaab7c3899"></a>
## `evtag_marshal_string`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `@struct_evbuffer` | Расширяемый байтовый буфер для сетевого ввода-вывода. † |
| `tag` | `ev_uint32_t` | Номер тега поля, записываемый перед сериализованным значением. † |
| `string` | `const_char_ptr` | Символьные данные, обрабатываемые текстовой операцией. † |

```c
EVENT2_EXPORT_SYMBOL void evtag_marshal_string ( struct evbuffer * buf , ev_uint32_t tag , const char * string )
```

**Нативный результат:** `void`.

**Форма вызова [`evtag_marshal_string`](../net.lm2#L12454):**

```lm2
net\event\libevent\evtag_marshal_string(input_buf input_tag input_string)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [event_tagging.c:305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent_tagging.c&lang=ru#line-305)

Источник: [tag.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/tag.h#L106)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_4f43af7f4265b792"></a>
## `evtag_marshal_timeval`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `evbuf` | `@struct_evbuffer` | Расширяемый байтовый буфер для сетевого ввода-вывода. † |
| `tag` | `ev_uint32_t` | Номер тега поля, записываемый перед сериализованным значением. † |
| `tv` | `@struct_timeval` | Пара секунд и микросекунд timeval для кодирования. † |

```c
EVENT2_EXPORT_SYMBOL void evtag_marshal_timeval ( struct evbuffer * evbuf , ev_uint32_t tag , struct timeval * tv )
```

**Нативный результат:** `void`.

**Форма вызова [`evtag_marshal_timeval`](../net.lm2#L12596):**

```lm2
net\event\libevent\evtag_marshal_timeval(input_evbuf input_tag input_tv)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [event_tagging.c:312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent_tagging.c&lang=ru#line-312)

Источник: [tag.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/tag.h#L110)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_396d7e2fcea19f09"></a>
## `evtag_payload_length`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `evbuf` | `@struct_evbuffer` | Расширяемый байтовый буфер для сетевого ввода-вывода. † |
| `plength` | `@ev_uint32_t` | Принимает длину закодированного поля или полезных данных. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evtag_payload_length ( struct evbuffer * evbuf , ev_uint32_t * plength )
```

**Нативный результат:** `int`.

**Форма вызова [`evtag_payload_length`](../net.lm2#L12855):**

```lm2
net\event\libevent\evtag_payload_length(input_evbuf input_plength)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [event_tagging.c:425](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent_tagging.c&lang=ru#line-425)

Источник: [tag.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/tag.h#L121)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_e67709c695dad17d"></a>
## `evtag_peek`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `evbuf` | `@struct_evbuffer` | Расширяемый байтовый буфер для сетевого ввода-вывода. † |
| `ptag` | `@ev_uint32_t` | Принимает номер тега поля, прочитанный из сериализованного буфера. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evtag_peek ( struct evbuffer * evbuf , ev_uint32_t * ptag )
```

**Нативный результат:** `int`.

**Форма вызова [`evtag_peek`](../net.lm2#L12872):**

```lm2
net\event\libevent\evtag_peek(input_evbuf input_ptag)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [event_tagging.c:401](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent_tagging.c&lang=ru#line-401)

Источник: [tag.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/tag.h#L117)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_ac889936f575ba73"></a>
## `evtag_peek_length`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `evbuf` | `@struct_evbuffer` | Расширяемый байтовый буфер для сетевого ввода-вывода. † |
| `plength` | `@ev_uint32_t` | Принимает длину закодированного поля или полезных данных. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evtag_peek_length ( struct evbuffer * evbuf , ev_uint32_t * plength )
```

**Нативный результат:** `int`.

**Форма вызова [`evtag_peek_length`](../net.lm2#L12861):**

```lm2
net\event\libevent\evtag_peek_length(input_evbuf input_plength)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [event_tagging.c:407](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent_tagging.c&lang=ru#line-407)

Источник: [tag.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/tag.h#L119)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_7ed65270cfd88c85"></a>
## `evtag_unmarshal`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src` | `@struct_evbuffer` | Расширяемый байтовый буфер для сетевого ввода-вывода. † |
| `ptag` | `@ev_uint32_t` | Принимает номер тега поля, прочитанный из сериализованного буфера. † |
| `dst` | `@struct_evbuffer` | Расширяемый байтовый буфер для сетевого ввода-вывода. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evtag_unmarshal ( struct evbuffer * src , ev_uint32_t * ptag , struct evbuffer * dst )
```

Считывает datatype из buffer событий.

**Нативный результат:** `int`.

**Форма вызова [`evtag_unmarshal`](../net.lm2#L12895):**

```lm2
net\event\libevent\evtag_unmarshal(input_src input_ptag input_dst)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [event_tagging.c:472](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent_tagging.c&lang=ru#line-472)

Источник: [event_tagging.c:469](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/event_tagging.c#L469) · [tag.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/tag.h#L114)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_aaa3fafd20049ab4"></a>
## `evtag_unmarshal_fixed`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src` | `@struct_evbuffer` | Расширяемый байтовый буфер для сетевого ввода-вывода. † |
| `need_tag` | `ev_uint32_t` | Ожидаемый номер тега поля для проверки декодируемого значения. † |
| `data` | `@` | Место записи декодированного поля фиксированного размера. † |
| `len` | `size_t` | Требуемая длина декодируемого фиксированного поля в байтах. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evtag_unmarshal_fixed ( struct evbuffer * src , ev_uint32_t need_tag , void * data , size_t len )
```

Демаршалирование тега фиксированной длины

**Нативный результат:** `int`.

**Форма вызова [`evtag_unmarshal_fixed`](../net.lm2#L12514):**

```lm2
net\event\libevent\evtag_unmarshal_fixed(input_src input_need_tag input_data input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [event_tagging.c:544](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent_tagging.c&lang=ru#line-544)

Источник: [event_tagging.c:541](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/event_tagging.c#L541) · [tag.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/tag.h#L133)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_6362a3562a053ec0"></a>
## `evtag_unmarshal_header`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `evbuf` | `@struct_evbuffer` | buffer, из которого можно демаршалировать данные |
| `ptag` | `@ev_uint32_t` | pointer, в котором хранится идентификатор тега |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evtag_unmarshal_header ( struct evbuffer * evbuf , ev_uint32_t * ptag )
```

Демаршалирует заголовок и возвращает длину payload.

Возвращает ошибку, если длина payload превышает INT_MAX.

просто демаршалирует заголовок и возвращает длину оставшихся данных

**Результат:** -1 в случае сбоя или количество byte в оставшейся payload.

**Форма вызова [`evtag_unmarshal_header`](../net.lm2#L12880):**

```lm2
net\event\libevent\evtag_unmarshal_header(input_evbuf input_ptag)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [event_tagging.c:443](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent_tagging.c&lang=ru#line-443)

Источник: [event_tagging.c:440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/event_tagging.c#L440) · [tag.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/tag.h#L64) · [tag.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/tag.h#L74)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_a2d7f8083964ed9e"></a>
## `evtag_unmarshal_int`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `evbuf` | `@struct_evbuffer` | Расширяемый байтовый буфер для сетевого ввода-вывода. † |
| `need_tag` | `ev_uint32_t` | Ожидаемый номер тега поля для проверки декодируемого значения. † |
| `pinteger` | `@ev_uint32_t` | Принимает декодированное беззнаковое целое. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evtag_unmarshal_int ( struct evbuffer * evbuf , ev_uint32_t need_tag , ev_uint32_t * pinteger )
```

Маршалинг для целых чисел

**Нативный результат:** `int`.

**Форма вызова [`evtag_unmarshal_int`](../net.lm2#L12529):**

```lm2
net\event\libevent\evtag_unmarshal_int(input_evbuf input_need_tag input_pinteger)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [event_tagging.c:490](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent_tagging.c&lang=ru#line-490)

Источник: [event_tagging.c:487](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/event_tagging.c#L487) · [tag.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/tag.h#L126)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_a43c772f8437fa95"></a>
## `evtag_unmarshal_int64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `evbuf` | `@struct_evbuffer` | Расширяемый байтовый буфер для сетевого ввода-вывода. † |
| `need_tag` | `ev_uint32_t` | Ожидаемый номер тега поля для проверки декодируемого значения. † |
| `pinteger` | `@ev_uint64_t` | Принимает декодированное беззнаковое целое. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evtag_unmarshal_int64 ( struct evbuffer * evbuf , ev_uint32_t need_tag , ev_uint64_t * pinteger )
```

**Нативный результат:** `int`.

**Форма вызова [`evtag_unmarshal_int64`](../net.lm2#L12543):**

```lm2
net\event\libevent\evtag_unmarshal_int64(input_evbuf input_need_tag input_pinteger)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [event_tagging.c:516](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent_tagging.c&lang=ru#line-516)

Источник: [tag.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/tag.h#L129)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_2abf4d6ab3cef78f"></a>
## `evtag_unmarshal_string`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `evbuf` | `@struct_evbuffer` | Расширяемый байтовый буфер для сетевого ввода-вывода. † |
| `need_tag` | `ev_uint32_t` | Ожидаемый номер тега поля для проверки декодируемого значения. † |
| `pstring` | `@@char` | Принимает декодированное строковое значение. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evtag_unmarshal_string ( struct evbuffer * evbuf , ev_uint32_t need_tag , char * * pstring )
```

**Нативный результат:** `int`.

**Форма вызова [`evtag_unmarshal_string`](../net.lm2#L12557):**

```lm2
net\event\libevent\evtag_unmarshal_string(input_evbuf input_need_tag input_pstring)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [event_tagging.c:563](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent_tagging.c&lang=ru#line-563)

Источник: [tag.h:137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/tag.h#L137)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_3cc3bd78dc3dd428"></a>
## `evtag_unmarshal_timeval`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `evbuf` | `@struct_evbuffer` | Расширяемый байтовый буфер для сетевого ввода-вывода. † |
| `need_tag` | `ev_uint32_t` | Ожидаемый номер тега поля для проверки декодируемого значения. † |
| `ptv` | `@struct_timeval` | Принимает декодированную пару секунд и микросекунд timeval. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evtag_unmarshal_timeval ( struct evbuffer * evbuf , ev_uint32_t need_tag , struct timeval * ptv )
```

**Нативный результат:** `int`.

**Форма вызова [`evtag_unmarshal_timeval`](../net.lm2#L12584):**

```lm2
net\event\libevent\evtag_unmarshal_timeval(input_evbuf input_need_tag input_ptv)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [event_tagging.c:585](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent_tagging.c&lang=ru#line-585)

Источник: [tag.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/tag.h#L141)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_8b61b0d604a29379"></a>
## `evthread_enable_lock_debugging`

### Аргументы

Без аргументов.

```c
EVENT2_EXPORT_SYMBOL void evthread_enable_lock_debugging ( void )
```

Включите отладочные оболочки вокруг текущих callback lock. Если Libevent совершает одну из нескольких распространенных ошибок lock, завершите работу с ошибкой утверждения.

Если вы собираетесь вызвать эту function, вы должны сделать это до того, как будут выделены какие-либо lock.

**Нативный результат:** `void`.

**Форма вызова [`evthread_enable_lock_debugging`](../net.lm2#L15323):**

```lm2
net\event\libevent\evthread_enable_lock_debugging()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [evthread.c:318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevthread.c&lang=ru#line-318)

Источник: [thread.h:221](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/thread.h#L221) · [thread.h:228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/thread.h#L228)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_47e9edb4d787db76"></a>
## `evthread_enable_lock_debuging`

### Аргументы

Без аргументов.

```c
EVENT2_EXPORT_SYMBOL void evthread_enable_lock_debuging ( void )
```

Старая версия (с ошибкой): она устарела; вместо этого используйте evthread_enable_log_debugging.

версия с ошибкой для обратной совместимости

**Нативный результат:** `void`.

**Форма вызова [`evthread_enable_lock_debuging`](../net.lm2#L15329):**

```lm2
net\event\libevent\evthread_enable_lock_debuging()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [evthread.c:312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevthread.c&lang=ru#line-312)

Источник: [evthread.c:310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evthread.c#L310) · [thread.h:230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/thread.h#L230) · [thread.h:233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/thread.h#L233)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_8fbd39dd6cbf1134"></a>
## `evthread_make_base_notifiable`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `base` | `@struct_event_base` | Экземпляр цикла обработки зарегистрированных событий. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evthread_make_base_notifiable ( struct event_base * base )
```

Убедитесь, что безопасно сообщить базе событий о необходимости пробуждения из другого thread или обработчика сигналов.

Вам не нужно вызывать это вручную; настройка базы с поддержкой thread должна быть необходимой и достаточной.

**Результат:** 0 в случае успеха, -1 в случае неудачи.

**Форма вызова [`evthread_make_base_notifiable`](../net.lm2#L16226):**

```lm2
net\event\libevent\evthread_make_base_notifiable(input_base)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [event.c:3632](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-3632)

Источник: [thread.h:238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/thread.h#L238) · [thread.h:247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/thread.h#L247)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_a556fca136a85654"></a>
## `evthread_set_condition_callbacks`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@const_struct_evthread_condition_callbacks` | Обработчики потокового бэкенда для выделения условных переменных, ожидания и сигнализации. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evthread_set_condition_callbacks ( const struct evthread_condition_callbacks * )
```

Устанавливает группу function, которые Libevent должен использовать для условных переменных. Полную информацию о требуемом callback API см. в документации для отдельных member evthread_condition_callbacks.

Обратите внимание: если вы используете Windows или библиотеку потоков Pthreads, вам, вероятно, не следует вызывать эту function; вместо этого используйте evthread_use_windows_threads() или evthread_use_pthreads(), если можете.

**Нативный результат:** `int`.

**Форма вызова [`evthread_set_condition_callbacks`](../net.lm2#L15612):**

```lm2
net\event\libevent\evthread_set_condition_callbacks(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evthread.c:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevthread.c&lang=ru#line-136)

Источник: [thread.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/thread.h#L172) · [thread.h:181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/thread.h#L181) · [evthread.c:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evthread.c#L136)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_709ef3674d9f9dea"></a>
## `evthread_set_id_callback`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `id_fn` | `evthread_set_id_callback_id_fn_callback` | function идентификации, которую Libevent должна вызвать, чтобы определить идентичность thread. |

```c
EVENT2_EXPORT_SYMBOL void evthread_set_id_callback ( unsigned long ( * id_fn ) ( void ) )
```

Устанавливает function для определения идентификатора thread.

**Нативный результат:** `void`.

**Форма вызова [`evthread_set_id_callback`](../net.lm2#L11021):**

```lm2
net\event\libevent\evthread_set_id_callback(input_id_fn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evthread.c:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevthread.c&lang=ru#line-72)

Источник: [thread.h:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/thread.h#L184) · [thread.h:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/thread.h#L192)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_2d81d102dbff6eb1"></a>
## `evthread_set_lock_callbacks`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@const_struct_evthread_lock_callbacks` | Обработчики потокового бэкенда для выделения, захвата, отпускания и очистки блокировок. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evthread_set_lock_callbacks ( const struct evthread_lock_callbacks * )
```

Устанавливает группу function, которые Libevent должен использовать для блокировки. Полную информацию о требуемом callback API см. в документации для отдельных member evthread_lock_callbacks.

Обратите внимание: если вы используете Windows или библиотеку потоков Pthreads, вам, вероятно, не следует вызывать эту function; вместо этого используйте evthread_use_windows_threads() или evthread_use_posix_threads(), если можете.

**Нативный результат:** `int`.

**Форма вызова [`evthread_set_lock_callbacks`](../net.lm2#L15624):**

```lm2
net\event\libevent\evthread_set_lock_callbacks(input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evthread.c:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevthread.c&lang=ru#line-93)

Источник: [thread.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/thread.h#L121) · [thread.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/thread.h#L130) · [evthread.c:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evthread.c#L93)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_092cf97bd2a20bdf"></a>
## `evthread_use_pthreads`

### Аргументы

Без аргументов.

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evthread_use_pthreads ( void )
```

Настраивает Libevent для использования с function блокировки Pthreads и thread ID. Недоступно, если Libevent не предназначен для использования с pthreads. Требуются библиотеки для связи с Libevent_pthreads, а также с Libevent.

**Результат:** 0 в случае успеха, -1 в случае неудачи.

**Форма вызова [`evthread_use_pthreads`](../net.lm2#L15189):**

```lm2
net\event\libevent\evthread_use_pthreads()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [evthread_pthread.c:164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevthread_pthread.c&lang=ru#line-164)

Источник: [thread.h:209](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/thread.h#L209) · [thread.h:215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/thread.h#L215)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_4dbe4e7338806cf5"></a>
## `evthread_use_windows_threads`

### Аргументы

Без аргументов.

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evthread_use_windows_threads ( void )
```

Настраивает Libevent для использования со встроенными function блокировки и thread Windows ID. Недоступно, если Libevent не создан для Windows.

**Результат:** 0 в случае успеха, -1 в случае неудачи.

**Форма вызова [`evthread_use_windows_threads`](../net.lm2#L15197):**

```lm2
net\event\libevent\evthread_use_windows_threads()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [evthread_win32.c:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevthread_win32.c&lang=ru#line-300)

Источник: [thread.h:196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/thread.h#L196) · [thread.h:201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/thread.h#L201)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_7a38afe9be0d1fcf"></a>
## `evutil_ascii_strcasecmp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str1` | `const_char_ptr` | Одна из строк ASCII для сравнения без различия регистра. † |
| `str2` | `const_char_ptr` | Одна из строк ASCII для сравнения без различия регистра. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evutil_ascii_strcasecmp ( const char * str1 , const char * str2 )
```

Как strcasecmp, но всегда сравнивает символы в независимом от локали ASCII. Это полезно, если вы обрабатываете данные в протоколах на основе ASCII.

**Нативный результат:** `int`.

**Форма вызова [`evutil_ascii_strcasecmp`](../net.lm2#L10035):**

```lm2
net\event\libevent\evutil_ascii_strcasecmp(input_str1 input_str2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evutil.c:2394](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil.c&lang=ru#line-2394)

Источник: [util.h:658](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L658) · [util.h:662](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L662)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_83d0fce86cd0ec42"></a>
## `evutil_ascii_strncasecmp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str1` | `const_char_ptr` | Одна из строк ASCII для сравнения без различия регистра. † |
| `str2` | `const_char_ptr` | Одна из строк ASCII для сравнения без различия регистра. † |
| `n` | `size_t` | Максимальное число сравниваемых байтов строк. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evutil_ascii_strncasecmp ( const char * str1 , const char * str2 , size_t n )
```

Как и strncasecmp, но всегда сравнивает символы в независимом от локали ASCII. Это полезно, если вы обрабатываете данные в протоколах на основе ASCII.

**Нативный результат:** `int`.

**Форма вызова [`evutil_ascii_strncasecmp`](../net.lm2#L11205):**

```lm2
net\event\libevent\evutil_ascii_strncasecmp(input_str1 input_str2 input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evutil.c:2408](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil.c&lang=ru#line-2408)

Источник: [util.h:663](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L663) · [util.h:667](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L667)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_685c0cf74515b762"></a>
## `evutil_closesocket`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sock` | `evutil_socket_t` | Розетка, которую нужно закрыть |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evutil_closesocket ( evutil_socket_t sock )
```

Выполните специфичный для платформы вызов, необходимый для закрытия socket, возвращаемого функциейocket() или Accept().

**Результат:** 0 в случае успеха (независимо от того, поддерживается операция или нет), -1 в случае сбоя

**Форма вызова [`evutil_closesocket`](../net.lm2#L11043):**

```lm2
net\event\libevent\evutil_closesocket(input_sock)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evutil.c:455](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil.c&lang=ru#line-455)

Источник: [util.h:447](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L447) · [util.h:455](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L455)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_bce747e11186a060"></a>
## `evutil_configure_monotonic_time`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `timer` | `@struct_evutil_monotonic_timer` | Состояние преобразования часов для получения монотонных временных меток цикла событий. † |
| `flags` | `int` | Флаги выбора реализации монотонных часов и правила точности. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evutil_configure_monotonic_time ( struct evutil_monotonic_timer * timer , int flags )
```

Настройте структуру evutil_monotonic_timer; flag могут включать EV_MONOT_PRECISE и EV_MONOT_FALLBACK.

Настройте структуру evutil_monotonic_timer для первоначального использования.

**Нативный результат:** `int`.

**Форма вызова [`evutil_configure_monotonic_time`](../net.lm2#L15032):**

```lm2
net\event\libevent\evutil_configure_monotonic_time(input_timer input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evutil_time.c:279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil_time.c&lang=ru#line-279)

Источник: [evutil_time.c:275](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evutil_time.c#L275) · [util.h:357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L357) · [util.h:361](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L361)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_91ea42019e662938"></a>
## `evutil_date_rfc1123`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `date` | `@char` | Место записи строки даты в формате RFC 1123. † |
| `datelen` | `const_size_t` | Длина или размер данных, на которые ссылается `date`. † |
| `tm` | `@const_struct_tm` | Разложенные на компоненты дата и время UTC для форматирования. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evutil_date_rfc1123 ( char * date , const size_t datelen , const struct tm * tm )
```

Отформатируйте string даты, используя format RFC 1123  (используется в HTTP). Если `tm` равен NULL, будет использоваться текущее системное время. Будет возвращено количество записанных символов. Следует проверить, меньше ли return value, чем `datelen`, чтобы проверить, усечен ли результат или нет.

**Нативный результат:** `int`.

**Форма вызова [`evutil_date_rfc1123`](../net.lm2#L11673):**

```lm2
net\event\libevent\evutil_date_rfc1123(input_date input_datelen input_tm)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evutil_time.c:184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil_time.c&lang=ru#line-184)

Источник: [util.h:334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L334) · [util.h:341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L341)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_ce9665dc2743099c"></a>
## `evutil_freeaddrinfo`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ai` | `@struct_evutil_addrinfo` | Освобождаемый список разрешённых адресов сокетов. † |

```c
EVENT2_EXPORT_SYMBOL void evutil_freeaddrinfo ( struct evutil_addrinfo * ai )
```

Освободите storage, выделенное evutil_getaddrinfo или evdns_getaddrinfo.

**Нативный результат:** `void`.

**Форма вызова [`evutil_freeaddrinfo`](../net.lm2#L16590):**

```lm2
net\event\libevent\evutil_freeaddrinfo(input_ai)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evutil.c:1577](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil.c&lang=ru#line-1577)

Источник: [util.h:811](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L811) · [util.h:813](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L813)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_6270ba290809579f"></a>
## `evutil_gai_strerror`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `err` | `int` | Код ошибки разрешения адресов или сокета, сообщение которой запрашивается. † |

**Тип результата LMX:** `const_char_ptr`.

```c
EVENT2_EXPORT_SYMBOL const char * evutil_gai_strerror ( int err )
```

**Нативный результат:** `const char *`.

**Форма вызова [`evutil_gai_strerror`](../net.lm2#L11136):**

```lm2
net\event\libevent\evutil_gai_strerror(input_err)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evutil.c:1640](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil.c&lang=ru#line-1640)

Источник: [util.h:816](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L816)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_3dea7e5af079b4e8"></a>
## `evutil_getaddrinfo`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `nodename` | `const_char_ptr` | Имя узла или текстовый адрес для разрешения. † |
| `servname` | `const_char_ptr` | Имя сервиса или текстовый номер порта для сочетания с разрешённым адресом. † |
| `hints_in` | `@const_struct_evutil_addrinfo` | Ограничения возвращаемых адресов: семейство, тип сокета, протокол и флаги поиска. † |
| `res` | `@@struct_evutil_addrinfo` | Принимает связанный список подходящих адресов сокетов и сведений о протоколе. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evutil_getaddrinfo ( const char * nodename , const char * servname , const struct evutil_addrinfo * hints_in , struct evutil_addrinfo * * res )
```

Эта function клонирует getaddrinfo для систем, в которых его нет. Полную информацию см. в разделе RFC 3493,  6.1.

Ограничения:
- Когда в системе нет getaddrinfo, мы возвращаемся к gethostbyname_r или gethostbyname со всеми вытекающими отсюда проблемами.
- flag AI_V4MAPPED и AI_ALL в настоящее время не реализованы.

Неблокирующий вариант см. в evdns_getaddrinfo.

**Нативный результат:** `int`.

**Форма вызова [`evutil_getaddrinfo`](../net.lm2#L11189):**

```lm2
net\event\libevent\evutil_getaddrinfo(input_nodename input_servname input_hints_in input_res)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evutil.c:1386](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil.c&lang=ru#line-1386)

Источник: [util.h:796](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L796) · [util.h:808](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L808)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: DNS](https://ru.wikipedia.org/wiki/DNS) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_c8096affd41de0e9"></a>
## `evutil_gettime_monotonic`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `timer` | `@struct_evutil_monotonic_timer` | Состояние преобразования часов для получения монотонных временных меток цикла событий. † |
| `tp` | `@struct_timeval` | Принимает текущее монотонное время в виде timeval. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evutil_gettime_monotonic ( struct evutil_monotonic_timer * timer , struct timeval * tp )
```

Запросите текущее монотонное время из структуры evutil_monotonic_timer, ранее настроенной с помощью evutil_configure_monotonic_time(). Монотонное время гарантированно никогда не течет в обратном направлении, но оно не обязательно основано на эпохе или относительно какой-либо другой определенной точки. Используйте его для надежных измерений времени, прошедшего между событиями, даже если системное время может быть изменено.

Небезопасно использовать эту функцию для одного и того же таймера из нескольких thread.

Запрос текущего монотонного времени

**Нативный результат:** `int`.

**Форма вызова [`evutil_gettime_monotonic`](../net.lm2#L15048):**

```lm2
net\event\libevent\evutil_gettime_monotonic(input_timer input_tp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evutil_time.c:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil_time.c&lang=ru#line-289)

Источник: [evutil_time.c:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evutil_time.c#L285) · [util.h:364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L364) · [util.h:375](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L375)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_c6c93794ab16fb9c"></a>
## `evutil_gettimeofday`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `tv` | `@struct_timeval` | Принимает текущее время часов реального времени в секундах и микросекундах. † |
| `tz` | `@struct_timezone` | Устаревшее поле часового пояса интерфейса совместимости gettimeofday. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evutil_gettimeofday ( struct timeval * tv , struct timezone * tz )
```

**Нативный результат:** `int`.

**Форма вызова [`evutil_gettimeofday`](../net.lm2#L15060):**

```lm2
net\event\libevent\evutil_gettimeofday(input_tv input_tz)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evutil_time.c:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil_time.c&lang=ru#line-72)

Источник: [util.h:590](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L590)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_83122e5f5e694a8f"></a>
## `evutil_inet_ntop`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `af` | `int` | Семейство адресов, определяющее представление IPv4 или IPv6. † |
| `src` | `const_void_ptr` | Двоичный сетевой адрес для текстового форматирования. † |
| `dst` | `@char` | Целевой буфер для текстового сетевого адреса. † |
| `len` | `size_t` | Вместимость целевого буфера текстового адреса в байтах. † |

**Тип результата LMX:** `const_char_ptr`.

```c
EVENT2_EXPORT_SYMBOL const char * evutil_inet_ntop ( int af , const void * src , char * dst , size_t len )
```

Замена inet_ntop для платформ, на которых он отсутствует.

**Нативный результат:** `const char *`.

**Форма вызова [`evutil_inet_ntop`](../net.lm2#L11524):**

```lm2
net\event\libevent\evutil_inet_ntop(input_af input_src input_dst input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evutil.c:1897](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil.c&lang=ru#line-1897)

Источник: [util.h:612](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L612) · [util.h:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L614)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_0f48d0187b6062ec"></a>
## `evutil_inet_pton`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `af` | `int` | Семейство адресов, определяющее представление IPv4 или IPv6. † |
| `src` | `const_char_ptr` | Текстовый адрес IPv4/IPv6 для разбора. † |
| `dst` | `@` | Место записи разобранного двоичного IP-адреса. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evutil_inet_pton ( int af , const char * src , void * dst )
```

Замена inet_pton для платформ, на которых он отсутствует.

**Нативный результат:** `int`.

**Форма вызова [`evutil_inet_pton`](../net.lm2#L11490):**

```lm2
net\event\libevent\evutil_inet_pton(input_af input_src input_dst)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evutil.c:2029](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil.c&lang=ru#line-2029)

Источник: [util.h:621](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L621) · [util.h:623](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L623)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_8b3421b0ba1e7d23"></a>
## `evutil_inet_pton_scope`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `af` | `int` | Семейство адресов, определяющее представление IPv4 или IPv6. † |
| `src` | `const_char_ptr` | Текстовый адрес IPv4/IPv6 для разбора. † |
| `dst` | `@` | Место записи разобранного двоичного IP-адреса. † |
| `indexp` | `@uint` | Принимает индекс интерфейса или области, разобранный из IPv6-адреса с областью. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evutil_inet_pton_scope ( int af , const char * src , void * dst , unsigned * indexp )
```

Вариант inet_pton, который также анализирует области IPv6. Публичный для модульных тестов. Нет причин звонить сюда напрямую.

**Нативный результат:** `int`.

**Форма вызова [`evutil_inet_pton_scope`](../net.lm2#L11507):**

```lm2
net\event\libevent\evutil_inet_pton_scope(input_af input_src input_dst input_indexp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evutil.c:1993](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil.c&lang=ru#line-1993)

Источник: [util.h:615](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L615) · [util.h:619](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L619)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_f8e9b44e47313b35"></a>
## `evutil_make_listen_socket_ipv6only`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sock` | `evutil_socket_t` | Socket, для которого нужно включить режим ipv6only |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evutil_make_listen_socket_ipv6only ( evutil_socket_t sock )
```

Установите параметр привязки socket только для ipv6, чтобы прослушиватель работал только в socket ipv6.

Согласно RFC3493 и большинству дистрибутивов Linux, значением по умолчанию для socket является работа в режиме отображения IPv4. В режиме сопоставления IPv4 невозможно связать один и тот же порт с разными обработчиками IPv4 и IPv6.

**Результат:** 0 в случае успеха, -1 в случае неудачи.

**Форма вызова [`evutil_make_listen_socket_ipv6only`](../net.lm2#L11050):**

```lm2
net\event\libevent\evutil_make_listen_socket_ipv6only(input_sock)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evutil.c:395](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil.c&lang=ru#line-395)

Источник: [util.h:426](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L426) · [util.h:436](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L436)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_9a64732187328f5b"></a>
## `evutil_make_listen_socket_reuseable`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sock` | `evutil_socket_t` | Розетку сделать многоразовой |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evutil_make_listen_socket_reuseable ( evutil_socket_t sock )
```

Выполняйте операции, специфичные для платформы, чтобы сделать socket прослушивателя многоразовым.

В частности, мы хотим быть уверены, что другая программа сможет связать этот адрес сразу после того, как мы закроем прослушиватель.

Это отличается от интерпретации "reusable" в Windows, которая позволяет нескольким прослушивателям одновременно привязывать один и тот же адрес.

**Результат:** 0 в случае успеха, -1 в случае неудачи.

**Форма вызова [`evutil_make_listen_socket_reuseable`](../net.lm2#L11057):**

```lm2
net\event\libevent\evutil_make_listen_socket_reuseable(input_sock)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evutil.c:366](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil.c&lang=ru#line-366)

Источник: [util.h:399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L399) · [util.h:411](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L411)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_a5bc77ff4ae69835"></a>
## `evutil_make_listen_socket_reuseable_port`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sock` | `evutil_socket_t` | Розетку сделать многоразовой |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evutil_make_listen_socket_reuseable_port ( evutil_socket_t sock )
```

Выполните операции, специфичные для платформы, чтобы сделать порт прослушивателя многоразовым.

В частности, мы хотим быть уверены, что несколько программ, которые также устанавливают один и тот же параметр socket, смогут связываться и прослушивать одновременно.

Эта функция доступна только для Linux 3.9+.

**Результат:** 0 в случае успеха, -1 в случае неудачи.

**Форма вызова [`evutil_make_listen_socket_reuseable_port`](../net.lm2#L11064):**

```lm2
net\event\libevent\evutil_make_listen_socket_reuseable_port(input_sock)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evutil.c:381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil.c&lang=ru#line-381)

Источник: [util.h:413](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L413) · [util.h:424](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L424)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_8fb5e6ab3f842be2"></a>
## `evutil_make_socket_closeonexec`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sock` | `evutil_socket_t` | Розетка, которую нужно закрыть |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evutil_make_socket_closeonexec ( evutil_socket_t sock )
```

Выполняйте операции, специфичные для платформы, по мере необходимости, чтобы закрыть socket после успешного выполнения одной из function exec*().

**Результат:** 0 в случае успеха, -1 в случае неудачи.

**Форма вызова [`evutil_make_socket_closeonexec`](../net.lm2#L11072):**

```lm2
net\event\libevent\evutil_make_socket_closeonexec(input_sock)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evutil.c:420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil.c&lang=ru#line-420)

Источник: [util.h:438](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L438) · [util.h:445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L445)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_43587dccae11997f"></a>
## `evutil_make_socket_nonblocking`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sock` | `evutil_socket_t` | socket сделать неблокирующим |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evutil_make_socket_nonblocking ( evutil_socket_t sock )
```

Выполняйте операции, специфичные для платформы, по мере необходимости, чтобы сделать socket неблокируемым.

**Результат:** 0 в случае успеха, -1 в случае неудачи.

**Форма вызова [`evutil_make_socket_nonblocking`](../net.lm2#L11079):**

```lm2
net\event\libevent\evutil_make_socket_nonblocking(input_sock)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evutil.c:319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil.c&lang=ru#line-319)

Источник: [util.h:391](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L391) · [util.h:397](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L397)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_3cad4869ac051a72"></a>
## `evutil_make_tcp_listen_socket_deferred`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sock` | `evutil_socket_t` | socket прослушивания для выполнения отложенного |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evutil_make_tcp_listen_socket_deferred ( evutil_socket_t sock )
```

Если возможно, выполняйте операции, специфичные для платформы, чтобы socket прослушивателя TCP откладывал вызовы Accept() до тех пор, пока не появятся данные для чтения.

Не все платформы поддерживают это.  Вы не хотите делать это для каждого socket прослушивателя: только те, которые реализуют протокол, по которому клиент передает данные до того, как серверу потребуется ответить.

**Результат:** 0 в случае успеха (независимо от того, поддерживается операция или нет), -1 в случае сбоя

**Форма вызова [`evutil_make_tcp_listen_socket_deferred`](../net.lm2#L11087):**

```lm2
net\event\libevent\evutil_make_tcp_listen_socket_deferred(input_sock)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evutil.c:406](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil.c&lang=ru#line-406)

Источник: [util.h:458](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L458) · [util.h:470](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L470)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: TCP](https://ru.wikipedia.org/wiki/TCP) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_6a2a7b1ac1a381df"></a>
## `evutil_monotonic_timer_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `timer` | `@struct_evutil_monotonic_timer` | Состояние преобразования часов для получения монотонных временных меток цикла событий. † |

```c
EVENT2_EXPORT_SYMBOL void evutil_monotonic_timer_free ( struct evutil_monotonic_timer * timer )
```

Освободите структуру evutil_monotonic_timer, выделенную с помощью evutil_monotonic_timer_new().

Освободите структуру evutil_monotonic_timer.

**Нативный результат:** `void`.

**Форма вызова [`evutil_monotonic_timer_free`](../net.lm2#L16600):**

```lm2
net\event\libevent\evutil_monotonic_timer_free(input_timer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evutil_time.c:268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil_time.c&lang=ru#line-268)

Источник: [evutil_time.c:264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evutil_time.c#L264) · [util.h:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L351) · [util.h:355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L355)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_398bde009c88750d"></a>
## `evutil_monotonic_timer_new`

### Аргументы

Без аргументов.

**Тип результата LMX:** `@struct_evutil_monotonic_timer`.

```c
EVENT2_EXPORT_SYMBOL struct evutil_monotonic_timer * evutil_monotonic_timer_new ( void )
```

Выделите новую структуру evutil_monotonic_timer для использования с function evutil_configure_monotonic_time() и evutil_gettime_monotonic(). Вы должны настроить таймер с помощью evutil_configure_monotonic_time() перед его использованием.

Выделите новую структуру evutil_monotonic_timer.

**Нативный результат:** `struct evutil_monotonic_timer *`.

**Форма вызова [`evutil_monotonic_timer_new`](../net.lm2#L15284):**

```lm2
net\event\libevent\evutil_monotonic_timer_new()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [evutil_time.c:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil_time.c&lang=ru#line-251)

Источник: [evutil_time.c:247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evutil_time.c#L247) · [util.h:343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L343) · [util.h:349](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L349)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_581fac0b0e0521b3"></a>
## `evutil_parse_sockaddr_port`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `const_char_ptr` | string для анализа. |
| `out` | `@struct_sockaddr` | Структура sockaddr для хранения результата.  Вероятно, это должна быть структура sockaddr_storage. |
| `outlen` | `@int` | pointer на число byte, которое буфер 'out' может безопасно вместить. При успехе по этому pointer записывается число byte, фактически использованных в 'out'. |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evutil_parse_sockaddr_port ( const char * str , struct sockaddr * out , int * outlen )
```

Анализируйте адрес IPv4 или IPv6 с необязательным портом из string.

Признанные format:
- [IPv6Address]:port
- [IPv6Address]
- IPv6Address
- IPv4Address:port
- IPv4Address

Если порт не указан, в выходных данных устанавливается порт 0.

**Результат:** -1, если адрес сформирован неправильно, если порт находится вне диапазона или если out недостаточно велик для хранения результата.  В противном случае в случае успеха возвращается 0.

**Форма вызова [`evutil_parse_sockaddr_port`](../net.lm2#L11349):**

```lm2
net\event\libevent\evutil_parse_sockaddr_port(input_str input_out input_outlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evutil.c:2141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil.c&lang=ru#line-2141)

Источник: [util.h:626](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L626) · [util.h:647](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L647)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_2d53deee1c94b84f"></a>
## `evutil_secure_rng_add_bytes`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dat` | `const_char_ptr` | buffer, полный мощного источника случайных чисел |
| `datlen` | `size_t` | количество byte, которые нужно прочитать из datlen |

```c
EVENT2_EXPORT_SYMBOL void evutil_secure_rng_add_bytes ( const char * dat , size_t datlen )
```

Заполните генератор случайных чисел дополнительными случайными byte.

Вам почти никогда не понадобится вызывать эту function; должно быть достаточно вызвать evutil_secure_rng_init() или позволить Libevent позаботиться о вызове evutil_secure_rng_init() самостоятельно.

Если вы вызываете эту function как _replacement_ для обычных источников энтропии, вам необходимо быть уверенным, что ваши входные данные содержат довольно большое количество сильной энтропии.  Сделать это чрезвычайно сложно: большинство людей, которые пытаются это сделать, ошибаются.  Берегись!

**Нативный результат:** `void`.

**Форма вызова [`evutil_secure_rng_add_bytes`](../net.lm2#L11361):**

```lm2
net\event\libevent\evutil_secure_rng_add_bytes(input_dat input_datlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evutil_rand.c:195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil_rand.c&lang=ru#line-195)

Источник: [util.h:866](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L866) · [util.h:881](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L881)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_7ea7fc027bff4e9c"></a>
## `evutil_secure_rng_get_bytes`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `@` | Место записи криптографически стойких случайных байтов. † |
| `n` | `size_t` | Число создаваемых случайных байтов. † |

```c
EVENT2_EXPORT_SYMBOL void evutil_secure_rng_get_bytes ( void * buf , size_t n )
```

Сгенерируйте n byte защищенных псевдослучайных данных и сохраните их в buf.

Текущие версии Libevent используют генератор случайных чисел на основе ARC4, задаваемый с использованием источника энтропии платформы (/dev/urandom в Unix-подобных системах; CryptGenRandom в Windows).  На самом деле это не так безопасно, как должно быть: ARC4 — довольно паршивый шифр, а текущая реализация обеспечивает лишь элементарную устойчивость к предсказанию и обратному отслеживанию.  Не используйте это для серьезных криптографических приложений.

**Нативный результат:** `void`.

**Форма вызова [`evutil_secure_rng_get_bytes`](../net.lm2#L11656):**

```lm2
net\event\libevent\evutil_secure_rng_get_bytes(input_buf input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evutil_rand.c:188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil_rand.c&lang=ru#line-188)

Источник: [util.h:818](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L818) · [util.h:828](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L828)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_6ce38afd1989eccb"></a>
## `evutil_secure_rng_init`

### Аргументы

Без аргументов.

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evutil_secure_rng_init ( void )
```

При необходимости заполните безопасный генератор случайных чисел и верните 0 в случае успеха или -1 в случае неудачи.

Эту function можно вызывать более одного раза; он все равно вернет 0, если RNG был успешно заполнен, и -1, если его невозможно заполнить.

Обычно вам не нужно вызывать эту function из вашего собственного кода; Libevent самостоятельно заполнит RNG, когда ему понадобятся хорошие случайные числа.  Вам нужно вызывать его только в том случае, если (а) вы хотите double-проверить, что один из method заполнения действительно удался, или (б) вы планируете удалить возможность заполнения (путем chrooting, удаления возможностей или чего-то еще), и вы хотите убедиться, что заполнение произойдет до того, как ваша программа потеряет возможность это делать.

**Нативный результат:** `int`.

**Форма вызова [`evutil_secure_rng_init`](../net.lm2#L15203):**

```lm2
net\event\libevent\evutil_secure_rng_init()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C — варианты исходников:** [evutil_rand.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil_rand.c&lang=ru#line-53) · [evutil_rand.c:169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil_rand.c&lang=ru#line-169)

Источник: [util.h:830](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L830) · [util.h:847](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L847)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_57a86b6e7f97c3ea"></a>
## `evutil_secure_rng_set_urandom_device_file`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `fname` | `@char` | Путь устройства случайных данных, используемого как источник энтропии. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evutil_secure_rng_set_urandom_device_file ( char * fname )
```

Задайте имя файла, которое будет использоваться вместо /dev/urandom для заполнения безопасного PRNG. Возвращает 0 в случае успеха и -1 в случае неудачи.

Вызовите эту function перед вызовом любой другой function инициализации или RNG.

(Эта string будет скопирована внутрь _NOT_. Не освобождайте ее, пока работает какой-либо пользователь защищенного RNG. Не передавайте сюда ничего, кроме реального файла /dev/...random устройства, иначе вы можете потерять безопасность.)

Этот API нестабильен и может измениться в будущей версии libevent.

Этот файл имеет наш безопасный код PRNG.  На платформах, где есть arc4random(), мы просто используем это.  В противном случае мы включаем arc4random.c как набор статических function и слегка оборачиваем его.  Мы не раскрываем API arc4random*(), потому что А) они не находятся в нашем namespace и Б) нехорошо называть свои API в честь их реализации.  Мы храним их в отдельном файле, чтобы другие люди могли вырвать их и использовать для чего угодно.

**Нативный результат:** `int`.

**Форма вызова [`evutil_secure_rng_set_urandom_device_file`](../net.lm2#L15358):**

```lm2
net\event\libevent\evutil_secure_rng_set_urandom_device_file(input_fname)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [evutil_rand.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil_rand.c&lang=ru#line-47) · [evutil_rand.c:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil_rand.c&lang=ru#line-158)

Источник: [evutil_rand.c:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evutil_rand.c#L27) · [util.h:849](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L849) · [util.h:863](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L863)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_ea967dcaf7a05d6e"></a>
## `evutil_snprintf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `@char` | Целевой буфер форматированного текста. † |
| `buflen` | `size_t` | Длина или размер данных, на которые ссылается `buf`. † |
| `format` | `const_char_ptr` | Строка формата, описывающая преобразование значений в текст или из текста. † |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evutil_snprintf ( char * buf , size_t buflen , const char * format , ... ) __attribute__ ( ( format ( printf , 3 , 4 ) ) )
```

Замена snprintf для обеспечения согласованного поведения на платформах, для которых return value snprintf не соответствует C99.

**Нативный результат:** `int`.

**Форма вызова `evutil_snprintf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [evutil.c:1859](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil.c&lang=ru#line-1859)

Источник: [util.h:593](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L593) · [util.h:597](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L597)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_24c991a7dcfeb968"></a>
## `evutil_sockaddr_cmp`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sa1` | `@const_struct_sockaddr` | Один из сравниваемых адресов сокетов. † |
| `sa2` | `@const_struct_sockaddr` | Один из сравниваемых адресов сокетов. † |
| `include_port` | `int` | Признак участия портов сокетов в сравнении адресов. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evutil_sockaddr_cmp ( const struct sockaddr * sa1 , const struct sockaddr * sa2 , int include_port )
```

Сравните два sockaddr; верните 0, если они равны, или меньше 0, если sa1 предшествует sa2, или больше 0, если sa1 следует за sa2. Если include_port соответствует истине, учитывайте не только address, но и порт. Реализовано только для address AF_INET и AF_INET6. Не гарантируется, что порядок будет оставаться одинаковым в разных версиях Libevent.

**Нативный результат:** `int`.

**Форма вызова [`evutil_sockaddr_cmp`](../net.lm2#L11797):**

```lm2
net\event\libevent\evutil_sockaddr_cmp(input_sa1 input_sa2 input_include_port)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evutil.c:2277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil.c&lang=ru#line-2277)

Источник: [util.h:649](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L649) · [util.h:655](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L655)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_104a259a0f8c50d3"></a>
## `evutil_socket_error_to_string`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `errcode` | `int` | Код ошибки разрешения адресов или сокета, сообщение которой запрашивается. † |

**Тип результата LMX:** `const_char_ptr`.

```c
EVENT2_EXPORT_SYMBOL const char * evutil_socket_error_to_string ( int errcode )
```

Преобразуйте ошибку socket в string.

Эквивалентно strerror, но для ошибок socket Windows.

**Нативный результат:** `const char *`.

**Форма вызова [`evutil_socket_error_to_string`](../net.lm2#L11146):**

```lm2
net\event\libevent\evutil_socket_error_to_string(input_errcode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evutil.c:1758](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil.c&lang=ru#line-1758)

Источник: [evutil.c:1756](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/evutil.c#L1756) · [util.h:481](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L481) · [util.h:483](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L483)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_6777fe67208c8787"></a>
## `evutil_socket_geterror`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `sock` | `evutil_socket_t` | Дескриптор сокета, над которым выполняется сетевая операция. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evutil_socket_geterror ( evutil_socket_t sock )
```

Возвращает самую последнюю ошибку socket, произошедшую при Sock.

**Нативный результат:** `int`.

**Форма вызова [`evutil_socket_geterror`](../net.lm2#L11093):**

```lm2
net\event\libevent\evutil_socket_geterror(input_sock)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evutil.c:526](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil.c&lang=ru#line-526)

Источник: [util.h:478](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L478) · [util.h:480](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L480)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_0bf5b85169b3abda"></a>
## `evutil_socketpair`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `d` | `int` | Семейство адресов соединённой пары сокетов. † |
| `type` | `int` | Запрошенный тип обмена пары сокетов. † |
| `protocol` | `int` | Номер протокола соединённой пары сокетов. † |
| `sv` | `evutil_socket_t_array_2` | Целевой массив из двух элементов для дескрипторов соединённых сокетов. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evutil_socketpair ( int d , int type , int protocol , evutil_socket_t sv [ 2 ] )
```

Создайте два новых socket, соединенных друг с другом.

В Unix это просто вызывает функцию socketpair().  В Windows используется сетевой интерфейс обратной связи на 127.0.0.1, , и поддерживается только AF_INET,SOCK_STREAM a.

(Это может привести к сбою на некоторых хостах Windows, где программное обеспечение брандмауэра хитро решило не дать 127.0.0.1  разговаривать самому с собой.)

parameter и return value такие же, как для сокетной пары().

**Нативный результат:** `int`.

**Форма вызова [`evutil_socketpair`](../net.lm2#L11560):**

```lm2
net\event\libevent\evutil_socketpair(input_d input_type input_protocol input_sv)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evutil.c:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil.c&lang=ru#line-203)

Источник: [util.h:378](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L378) · [util.h:390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L390)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_b0a116c36fc022a4"></a>
## `evutil_strtoll`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `const_char_ptr` | Текстовое целое для разбора. † |
| `endptr` | `@@char` | Принимает позицию после разобранного текста целого. † |
| `base` | `int` | Основание системы счисления текстового целого. † |

**Тип результата LMX:** `ev_int64_t`.

```c
EVENT2_EXPORT_SYMBOL ev_int64_t evutil_strtoll ( const char * s , char * * endptr , int base )
```

Анализируйте битовое значение 64 из string. argument такие же, как и для стртола.

**Нативный результат:** `ev_int64_t`.

**Форма вызова [`evutil_strtoll`](../net.lm2#L11308):**

```lm2
net\event\libevent\evutil_strtoll(input_s input_endptr input_base)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evutil.c:465](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil.c&lang=ru#line-465)

Источник: [util.h:580](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L580) · [util.h:582](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L582)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_b363b678e23e8c46"></a>
## `evutil_vsnprintf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buf` | `@char` | Целевой буфер форматированного текста. † |
| `buflen` | `size_t` | Длина или размер данных, на которые ссылается `buf`. † |
| `format` | `const_char_ptr` | Строка формата, описывающая преобразование значений в текст или из текста. † |
| `ap` | `va_list` | Нативный список аргументов переменной длины, используемый операцией. † |

**Тип результата LMX:** `int`.

```c
EVENT2_EXPORT_SYMBOL int evutil_vsnprintf ( char * buf , size_t buflen , const char * format , va_list ap ) __attribute__ ( ( format ( printf , 3 , 0 ) ) )
```

Замена vsnprintf для обеспечения согласованного поведения на платформах, для которых return value snprintf не соответствует C99.

**Нативный результат:** `int`.

**Форма вызова [`evutil_vsnprintf`](../net.lm2#L11691):**

```lm2
net\event\libevent\evutil_vsnprintf(input_buf input_buflen input_format input_ap)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [evutil.c:1870](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevutil.c&lang=ru#line-1870)

Источник: [util.h:602](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L602) · [util.h:606](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/util.h#L606)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)


<a id="method-capi_713545821f884f86"></a>
## `libevent_global_shutdown`

### Аргументы

Без аргументов.

```c
EVENT2_EXPORT_SYMBOL void libevent_global_shutdown ( void )
```

Освободите все глобально распределенные ресурсы, выделенные Libevent.

Эта function не освобождает ресурсы, контролируемые разработчиком, такие как event_bases, события, буферные события, прослушиватели и т. д.  Он освобождает только такие ресурсы, как глобальные lock, которые невозможно освободить другим способом.

На самом деле нет необходимости вызывать эту function перед выходом: каждый ресурс, который она освобождает, в любом случае будет освобожден при выходе.  В основном он существует для того, чтобы инструменты отладки утечки ресурсов не видели, что Libevent удерживает ресурсы на выходе.

Эту function следует вызывать только в том случае, если другие function Libevent вызываться не будут, например, при правильном выходе из программы.

**Нативный результат:** `void`.

**Форма вызова [`libevent_global_shutdown`](../net.lm2#L15335):**

```lm2
net\event\libevent\libevent_global_shutdown()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [event.c:3946](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibevent%2Fevent.c&lang=ru#line-3946)

Источник: [event.h:1651](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1651) · [event.h:1666](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libevent/include/event2/event.h#L1666)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Событийно-ориентированное программирование](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%B1%D1%8B%D1%82%D0%B8%D0%B9%D0%BD%D0%BE-%D0%BE%D1%80%D0%B8%D0%B5%D0%BD%D1%82%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: libevent](https://github.com/libevent/libevent)
