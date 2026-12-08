# Базы данных во flash-памяти

Базы данных во flash-памяти — библиотека FlashDB.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `db\flash`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| FlashDB | [Справка](../../docs/core_catalog/bindings/storage_extra_flashdb.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/db.lm2#L15927) | Встраиваемое хранилище ключ/значение и временных рядов с CRC-защитой сохранённых записей. |

## Содержание

- [Поиск и чтение записей](#purpose-read)
- [Запись и удаление](#purpose-write)
- [Открытие и параметры хранилища](#purpose-storage)

<a id="purpose-read"></a>
## Поиск и чтение записей

FlashDB предоставляет поиск значения по ключу и обход журнала временных записей. Для blob отдельно задают буфер и проверяют фактический размер прочитанных данных.

| Аргументы | Назначение и использование |
| --- | --- |
| `db`, `key`, `itr`, `blob`, `kv` | База FlashDB, ключ или текущая запись итератора. Blob описывает данные и доступный буфер для значения переменной длины. |
| `cb`, `cb_arg`, `from`, `to` | Обработчики обхода, блокировки и времени с пользовательскими данными. from/to задают диапазон временных меток, status — состояние журнальной записи; cmd/arg передают управляющий запрос. |

- [`db\flash\fdb_blob_read`](../../docs/core_catalog/bindings/db.lm2#L16153)

  Считайте object BLOB-object в базе данных.

  **Результат:** длина чтения

  **Форма вызова [`fdb_blob_read`](../../docs/core_catalog/bindings/db.lm2#L16153):**

  ```lm2
  db\flash\flashdb\fdb_blob_read(input_db input_blob)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fdb_utils.c:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_utils.c&lang=ru#line-237)

  Источник: [fdb_utils.c:229](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_utils.c#L229) · [flashdb.h:46](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L46)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_flashdb.ru.md#method-capi_3d736e02188a006b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Репозиторий: flashdb: fdb_blob_read](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L46)

- [`db\flash\fdb_kv_get`](../../docs/core_catalog/bindings/db.lm2#L16208)

  Получите значение KV по имени ключа.

  **Результат:** ценность

  **Форма вызова [`fdb_kv_get`](../../docs/core_catalog/bindings/db.lm2#L16208):**

  ```lm2
  db\flash\flashdb\fdb_kv_get(input_db input_key)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fdb_kvdb.c:792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=ru#line-792)

  Источник: [fdb_kvdb.c:781](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_kvdb.c#L781) · [flashdb.h:50](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L50)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_flashdb.ru.md#method-capi_3fc2f12d82f1df10).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Репозиторий: flashdb: fdb_kv_get](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L50)

- [`db\flash\fdb_kv_get_blob`](../../docs/core_catalog/bindings/db.lm2#L16275)

  Получите значение большого двоичного объекта KV по имени ключа.

  **Результат:** на самом деле получить размер при успешном

  **Форма вызова [`fdb_kv_get_blob`](../../docs/core_catalog/bindings/db.lm2#L16275):**

  ```lm2
  db\flash\flashdb\fdb_kv_get_blob(input_db input_key input_blob)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fdb_kvdb.c:761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=ru#line-761)

  Источник: [fdb_kvdb.c:752](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_kvdb.c#L752) · [flashdb.h:52](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L52)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_flashdb.ru.md#method-capi_1b5fc2e51410825f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Репозиторий: flashdb: fdb_kv_get_blob](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L52)

- [`db\flash\fdb_kv_get_obj`](../../docs/core_catalog/bindings/db.lm2#L16291)

  Получите object KV по имени ключа.

  **Результат:** object KV, если он не NULL

  **Форма вызова [`fdb_kv_get_obj`](../../docs/core_catalog/bindings/db.lm2#L16291):**

  ```lm2
  db\flash\flashdb\fdb_kv_get_obj(input_db input_key input_kv)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fdb_kvdb.c:715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=ru#line-715)

  Источник: [fdb_kvdb.c:706](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_kvdb.c#L706) · [flashdb.h:54](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L54)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_flashdb.ru.md#method-capi_35b1e5bc84f6024a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Репозиторий: flashdb: fdb_kv_get_obj](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L54)

- [`db\flash\fdb_kv_iterate`](../../docs/core_catalog/bindings/db.lm2#L16318)

  iterator базы данных KV.

  **Результат:** false, если итерация завершена, true, если итерация не завершена.

  **Форма вызова [`fdb_kv_iterate`](../../docs/core_catalog/bindings/db.lm2#L16318):**

  ```lm2
  db\flash\flashdb\fdb_kv_iterate(input_db input_itr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fdb_kvdb.c:1946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=ru#line-1946)

  Источник: [fdb_kvdb.c:1938](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_kvdb.c#L1938) · [flashdb.h:59](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L59)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_flashdb.ru.md#method-capi_2ad149b4b16779bc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Репозиторий: flashdb: fdb_kv_iterate](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L59)

- [`db\flash\fdb_kv_iterator_init`](../../docs/core_catalog/bindings/db.lm2#L16305)

  Инициализация базы данных KV.

  **Результат:** pointer на инициализированный iterator.

  **Форма вызова [`fdb_kv_iterator_init`](../../docs/core_catalog/bindings/db.lm2#L16305):**

  ```lm2
  db\flash\flashdb\fdb_kv_iterator_init(input_db input_itr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fdb_kvdb.c:1924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=ru#line-1924)

  Источник: [fdb_kvdb.c:1916](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_kvdb.c#L1916) · [flashdb.h:58](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L58)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_flashdb.ru.md#method-capi_815edbea5ceb9f87).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Репозиторий: flashdb: fdb_kv_iterator_init](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L58)

- [`db\flash\fdb_tsl_iter`](../../docs/core_catalog/bindings/db.lm2#L16434)

  iterator TSDB для каждого TSL.

  **Форма вызова [`fdb_tsl_iter`](../../docs/core_catalog/bindings/db.lm2#L16434):**

  ```lm2
  db\flash\flashdb\fdb_tsl_iter(input_db input_cb input_cb_arg)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fdb_tsdb.c:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=ru#line-556)

  Источник: [fdb_tsdb.c:549](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_tsdb.c#L549) · [flashdb.h:64](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L64)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_flashdb.ru.md#method-capi_6895792beda91572).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Репозиторий: flashdb: fdb_tsl_iter](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L64)

- [`db\flash\fdb_tsl_iter_by_time`](../../docs/core_catalog/bindings/db.lm2#L16403)

  iterator TSDB для каждого TSL по timestamp.

  **Форма вызова [`fdb_tsl_iter_by_time`](../../docs/core_catalog/bindings/db.lm2#L16403):**

  ```lm2
  db\flash\flashdb\fdb_tsl_iter_by_time(input_db input_from input_to input_cb input_cb_arg)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fdb_tsdb.c:691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=ru#line-691)

  Источник: [fdb_tsdb.c:682](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_tsdb.c#L682) · [flashdb.h:66](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L66)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_flashdb.ru.md#method-capi_7079b27bf2efbd99).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Репозиторий: flashdb: fdb_tsl_iter_by_time](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L66)

- [`db\flash\fdb_tsl_iter_reverse`](../../docs/core_catalog/bindings/db.lm2#L16442)

  iterator TSDB для каждого TSL.

  **Форма вызова [`fdb_tsl_iter_reverse`](../../docs/core_catalog/bindings/db.lm2#L16442):**

  ```lm2
  db\flash\flashdb\fdb_tsl_iter_reverse(input_db input_cb input_cb_arg)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fdb_tsdb.c:606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=ru#line-606)

  Источник: [fdb_tsdb.c:599](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_tsdb.c#L599) · [flashdb.h:65](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L65)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_flashdb.ru.md#method-capi_6eb072a33ab15218).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Репозиторий: flashdb: fdb_tsl_iter_reverse](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L65)

<a id="purpose-write"></a>
## Запись и удаление

Ключи обновляются значениями или blob. Журнальные записи имеют отдельный статус, который меняют после обработки; доступ к flash выполняют обработчики приложения.

| Аргументы | Назначение и использование |
| --- | --- |
| `db`, `key`, `tsl`, `blob` | База FlashDB, ключ или текущая запись итератора. Blob описывает данные и доступный буфер для значения переменной длины. |
| `value` | Значение и его буфер, начальные пары key/value либо имя и путь хранилища. max_len ограничивает длину записи TSDB. |
| `lock`, `unlock`, `status` | Обработчики обхода, блокировки и времени с пользовательскими данными. from/to задают диапазон временных меток, status — состояние журнальной записи; cmd/arg передают управляющий запрос. |

- [`db\flash\fdb_kv_set`](../../docs/core_catalog/bindings/db.lm2#L16224)

  Ключ-значение API как KV DB

  **Результат:** результат

  **Форма вызова [`fdb_kv_set`](../../docs/core_catalog/bindings/db.lm2#L16224):**

  ```lm2
  db\flash\flashdb\fdb_kv_set(input_db input_key input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fdb_kvdb.c:1431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=ru#line-1431)

  Источник: [fdb_kvdb.c:1421](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_kvdb.c#L1421) · [flashdb.h:48](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L48)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_flashdb.ru.md#method-capi_06c2c98d9b511577).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Репозиторий: flashdb: fdb_kv_set](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L49)

- [`db\flash\fdb_kv_set_blob`](../../docs/core_catalog/bindings/db.lm2#L16260)

  Установите большой двоичный объект KV. Если значение BLOB-объекта равно NULL, удалите его. Если не найдете его во флеше, то создайте.

  **Результат:** результат

  **Форма вызова [`fdb_kv_set_blob`](../../docs/core_catalog/bindings/db.lm2#L16260):**

  ```lm2
  db\flash\flashdb\fdb_kv_set_blob(input_db input_key input_blob)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fdb_kvdb.c:1401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=ru#line-1401)

  Источник: [fdb_kvdb.c:1391](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_kvdb.c#L1391) · [flashdb.h:51](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L51)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_flashdb.ru.md#method-capi_70bb472b684b63b9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Репозиторий: flashdb: fdb_kv_set_blob](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L51)

- [`db\flash\fdb_kv_set_default`](../../docs/core_catalog/bindings/db.lm2#L16007)

  восстановление всех KV по умолчанию.

  **Результат:** результат

  **Форма вызова [`fdb_kv_set_default`](../../docs/core_catalog/bindings/db.lm2#L16007):**

  ```lm2
  db\flash\flashdb\fdb_kv_set_default(input_db)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fdb_kvdb.c:1494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=ru#line-1494)

  Источник: [fdb_kvdb.c:1488](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_kvdb.c#L1488) · [flashdb.h:56](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L56)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_flashdb.ru.md#method-capi_628fca2eb651acab).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Репозиторий: flashdb: fdb_kv_set_default](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L56)

- [`db\flash\fdb_tsl_set_status`](../../docs/core_catalog/bindings/db.lm2#L16458)

  Установите статус TSL.

  **Результат:** результат

  **Форма вызова [`fdb_tsl_set_status`](../../docs/core_catalog/bindings/db.lm2#L16458):**

  ```lm2
  db\flash\flashdb\fdb_tsl_set_status(input_db input_tsl input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fdb_tsdb.c:838](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=ru#line-838)

  Источник: [fdb_tsdb.c:829](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_tsdb.c#L829) · [flashdb.h:69](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L69)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_flashdb.ru.md#method-capi_42139e95233cfaf0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Репозиторий: flashdb: fdb_tsl_set_status](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L69)

- [`db\flash\lmx_fdb_set_callbacks`](../../docs/core_catalog/bindings/db.lm2#L16167)

  Устанавливается перед инициализацией; используйте собственные типизированные field, а не void

  **Форма вызова [`lmx_fdb_set_callbacks`](../../docs/core_catalog/bindings/db.lm2#L16167):**

  ```lm2
  db\flash\flashdb\lmx_fdb_set_callbacks(input_db input_lock input_unlock)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [lmx_flashdb_callbacks.h:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fstorage_extra%2Fconfig%2Flmx_flashdb_callbacks.h&lang=ru#line-7)

  Источник: [lmx_flashdb_callbacks.h:6](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/storage_extra/config/lmx_flashdb_callbacks.h#L6) · [lmx_flashdb_callbacks.h:7](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/storage_extra/config/lmx_flashdb_callbacks.h#L7)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_flashdb.ru.md#method-capi_7623fd8e8d7d9abc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Репозиторий: flashdb](https://github.com/armink/FlashDB)

<a id="purpose-storage"></a>
## Открытие и параметры хранилища

KVDB хранит пары ключ–значение, TSDB — записи с временными метками. Каждое хранилище инициализируют с его настройками и завершают соответствующей операцией; CRC обслуживает сохранность записей.

| Аргументы | Назначение и использование |
| --- | --- |
| `db`, `blob`, `key`, `kv`, `tsl` | База FlashDB, ключ или текущая запись итератора. Blob описывает данные и доступный буфер для значения переменной длины. |
| `name`, `path`, `value_buf`, `buf_len`, `buf`, `size`, `default_kv`, `max_len` | Значение и его буфер, начальные пары key/value либо имя и путь хранилища. max_len ограничивает длину записи TSDB. |
| `user_data`, `cmd`, `arg`, `get_time`, `status`, `from`, `to`, `timestamp` | Обработчики обхода, блокировки и времени с пользовательскими данными. from/to задают диапазон временных меток, status — состояние журнальной записи; cmd/arg передают управляющий запрос. |

- [`db\flash\fdb_blob_make`](../../docs/core_catalog/bindings/db.lm2#L16139)

  капля API

  **Результат:** новый object BLOB-object

  **Форма вызова [`fdb_blob_make`](../../docs/core_catalog/bindings/db.lm2#L16139):**

  ```lm2
  db\flash\flashdb\fdb_blob_make(input_blob input_value_buf input_buf_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fdb_utils.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_utils.c&lang=ru#line-221)

  Источник: [fdb_utils.c:212](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_utils.c#L212) · [flashdb.h:44](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_flashdb.ru.md#method-capi_4a16a46d0f1341e9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Репозиторий: flashdb: fdb_blob_make](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L45)

- [`db\flash\fdb_calc_crc32`](../../docs/core_catalog/bindings/db.lm2#L16502)

  fdb_utils.c

  **Результат:** расчетное значение CRC32

  **Форма вызова [`fdb_calc_crc32`](../../docs/core_catalog/bindings/db.lm2#L16502):**

  ```lm2
  db\flash\flashdb\fdb_calc_crc32(input_crc input_buf input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fdb_utils.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_utils.c&lang=ru#line-77)

  Источник: [fdb_utils.c:68](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_utils.c#L68) · [flashdb.h:73](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L73)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_flashdb.ru.md#method-capi_53cb14645e095a52).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Репозиторий: flashdb: fdb_calc_crc32](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L74)

- [`db\flash\fdb_kv_del`](../../docs/core_catalog/bindings/db.lm2#L16195)

  Удалите KV.

  **Результат:** результат

  **Форма вызова [`fdb_kv_del`](../../docs/core_catalog/bindings/db.lm2#L16195):**

  ```lm2
  db\flash\flashdb\fdb_kv_del(input_db input_key)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fdb_kvdb.c:1337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=ru#line-1337)

  Источник: [fdb_kvdb.c:1329](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_kvdb.c#L1329) · [flashdb.h:53](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L53)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_flashdb.ru.md#method-capi_98e496e51cb69bb3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Репозиторий: flashdb: fdb_kv_del](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L53)

- [`db\flash\fdb_kv_print`](../../docs/core_catalog/bindings/db.lm2#L16030)

  Распечатайте все KV.

  **Форма вызова [`fdb_kv_print`](../../docs/core_catalog/bindings/db.lm2#L16030):**

  ```lm2
  db\flash\flashdb\fdb_kv_print(input_db)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fdb_kvdb.c:1553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=ru#line-1553)

  Источник: [fdb_kvdb.c:1548](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_kvdb.c#L1548) · [flashdb.h:57](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L57)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_flashdb.ru.md#method-capi_d2bff7ccd8c25c97).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Репозиторий: flashdb: fdb_kv_print](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L57)

- [`db\flash\fdb_kv_to_blob`](../../docs/core_catalog/bindings/db.lm2#L16181)

  Преобразуйте object KV в object blob.

  **Результат:** новый object BLOB-object

  **Форма вызова [`fdb_kv_to_blob`](../../docs/core_catalog/bindings/db.lm2#L16181):**

  ```lm2
  db\flash\flashdb\fdb_kv_to_blob(input_kv input_blob)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fdb_kvdb.c:743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=ru#line-743)

  Источник: [fdb_kvdb.c:735](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_kvdb.c#L735) · [flashdb.h:55](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L55)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_flashdb.ru.md#method-capi_c205c0f8b5997740).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Репозиторий: flashdb: fdb_kv_to_blob](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L55)

- [`db\flash\fdb_kvdb_check`](../../docs/core_catalog/bindings/db.lm2#L16014)

  Проверка целостности базы данных

  **Результат:** результат, FDB_NO_ERR: проверьте OK

  **Форма вызова [`fdb_kvdb_check`](../../docs/core_catalog/bindings/db.lm2#L16014):**

  ```lm2
  db\flash\flashdb\fdb_kvdb_check(input_db)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fdb_kvdb.c:2003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=ru#line-2003)

  Источник: [fdb_kvdb.c:1996](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_kvdb.c#L1996) · [flashdb.h:37](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L37)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_flashdb.ru.md#method-capi_779431ee1686438b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Репозиторий: flashdb: fdb_kvdb_check](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L37)

- [`db\flash\fdb_kvdb_control`](../../docs/core_catalog/bindings/db.lm2#L16332)

  Эта function получит или установит некоторые параметры базы данных.

  **Форма вызова [`fdb_kvdb_control`](../../docs/core_catalog/bindings/db.lm2#L16332):**

  ```lm2
  db\flash\flashdb\fdb_kvdb_control(input_db input_cmd input_arg)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fdb_kvdb.c:1743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=ru#line-1743)

  Источник: [fdb_kvdb.c:1736](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_kvdb.c#L1736) · [flashdb.h:36](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L36)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_flashdb.ru.md#method-capi_a5f7f34f4267829a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Репозиторий: flashdb: fdb_kvdb_control](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L36)

- [`db\flash\fdb_kvdb_deinit`](../../docs/core_catalog/bindings/db.lm2#L16021)

  Инициализация базы данных KV.

  **Результат:** результат

  **Форма вызова [`fdb_kvdb_deinit`](../../docs/core_catalog/bindings/db.lm2#L16021):**

  ```lm2
  db\flash\flashdb\fdb_kvdb_deinit(input_db)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fdb_kvdb.c:1906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=ru#line-1906)

  Источник: [fdb_kvdb.c:1899](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_kvdb.c#L1899) · [flashdb.h:38](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L38)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_flashdb.ru.md#method-capi_6806010c766cf349).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Репозиторий: flashdb: fdb_kvdb_deinit](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L38)

- [`db\flash\fdb_kvdb_init`](../../docs/core_catalog/bindings/db.lm2#L16244)

  База данных FlashDB API

  **Результат:** результат

  **Форма вызова [`fdb_kvdb_init`](../../docs/core_catalog/bindings/db.lm2#L16244):**

  ```lm2
  db\flash\flashdb\fdb_kvdb_init(input_db input_name input_path input_default_kv input_user_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fdb_kvdb.c:1811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=ru#line-1811)

  Источник: [fdb_kvdb.c:1800](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_kvdb.c#L1800) · [flashdb.h:33](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L33)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_flashdb.ru.md#method-capi_8a77e48d180e5fbd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Репозиторий: flashdb: fdb_kvdb_init](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L34)

- [`db\flash\fdb_tsdb_control`](../../docs/core_catalog/bindings/db.lm2#L16472)

  Эта function получит или установит некоторые параметры базы данных.

  **Форма вызова [`fdb_tsdb_control`](../../docs/core_catalog/bindings/db.lm2#L16472):**

  ```lm2
  db\flash\flashdb\fdb_tsdb_control(input_db input_cmd input_arg)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fdb_tsdb.c:940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=ru#line-940)

  Источник: [fdb_tsdb.c:933](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_tsdb.c#L933) · [flashdb.h:41](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L41)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_flashdb.ru.md#method-capi_53d690312f4cd225).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Репозиторий: flashdb: fdb_tsdb_control](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L41)

- [`db\flash\fdb_tsdb_deinit`](../../docs/core_catalog/bindings/db.lm2#L16062)

  Деинициализация базы данных временных рядов.

  **Результат:** результат

  **Форма вызова [`fdb_tsdb_deinit`](../../docs/core_catalog/bindings/db.lm2#L16062):**

  ```lm2
  db\flash\flashdb\fdb_tsdb_deinit(input_db)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fdb_tsdb.c:1114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=ru#line-1114)

  Источник: [fdb_tsdb.c:1107](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_tsdb.c#L1107) · [flashdb.h:42](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L42)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_flashdb.ru.md#method-capi_f2202867f1de65bf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Репозиторий: flashdb: fdb_tsdb_deinit](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L42)

- [`db\flash\fdb_tsdb_init`](../../docs/core_catalog/bindings/db.lm2#L16354)

  Инициализация базы данных временных рядов.

  **Результат:** результат

  **Форма вызова [`fdb_tsdb_init`](../../docs/core_catalog/bindings/db.lm2#L16354):**

  ```lm2
  db\flash\flashdb\fdb_tsdb_init(input_db input_name input_path input_get_time input_max_len input_user_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fdb_tsdb.c:1020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=ru#line-1020)

  Источник: [fdb_tsdb.c:1008](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_tsdb.c#L1008) · [flashdb.h:39](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L39)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_flashdb.ru.md#method-capi_ca803d6e3eef0857).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Репозиторий: flashdb: fdb_tsdb_init](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L39)

- [`db\flash\fdb_tsl_append`](../../docs/core_catalog/bindings/db.lm2#L16368)

  Журнал временных рядов API как TSDB

  **Результат:** результат

  **Форма вызова [`fdb_tsl_append`](../../docs/core_catalog/bindings/db.lm2#L16368):**

  ```lm2
  db\flash\flashdb\fdb_tsl_append(input_db input_blob)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fdb_tsdb.c:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=ru#line-509)

  Источник: [fdb_tsdb.c:501](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_tsdb.c#L501) · [flashdb.h:61](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L61)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_flashdb.ru.md#method-capi_623cac68d2242bb3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Репозиторий: flashdb: fdb_tsl_append](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L62)

- [`db\flash\fdb_tsl_append_with_ts`](../../docs/core_catalog/bindings/db.lm2#L16384)

  Добавьте новый журнал в TSDB с определенной отметкой времени.

  **Результат:** результат

  **Форма вызова [`fdb_tsl_append_with_ts`](../../docs/core_catalog/bindings/db.lm2#L16384):**

  ```lm2
  db\flash\flashdb\fdb_tsl_append_with_ts(input_db input_blob input_timestamp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fdb_tsdb.c:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=ru#line-533)

  Источник: [fdb_tsdb.c:525](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_tsdb.c#L525) · [flashdb.h:63](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L63)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_flashdb.ru.md#method-capi_6bd71d10c64285be).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Репозиторий: flashdb: fdb_tsl_append_with_ts](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L63)

- [`db\flash\fdb_tsl_clean`](../../docs/core_catalog/bindings/db.lm2#L16083)

  Очистите все данные в TSDB.

  **Форма вызова [`fdb_tsl_clean`](../../docs/core_catalog/bindings/db.lm2#L16083):**

  ```lm2
  db\flash\flashdb\fdb_tsl_clean(input_db)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fdb_tsdb.c:926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=ru#line-926)

  Источник: [fdb_tsdb.c:919](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_tsdb.c#L919) · [flashdb.h:70](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L70)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_flashdb.ru.md#method-capi_ab0d367b26e8894d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Репозиторий: flashdb: fdb_tsl_clean](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L70)

- [`db\flash\fdb_tsl_max_blob_count`](../../docs/core_catalog/bindings/db.lm2#L16074)

  Получите максимальное количество больших двоичных объектов, которые может содержать TSL, предполагая, что все большие двоичные объекты имеют номер max_len (или FDB_TSDB_FIXED_BLOB_SIZE, если определено).

  **Результат:** емкость базы данных

  **Форма вызова [`fdb_tsl_max_blob_count`](../../docs/core_catalog/bindings/db.lm2#L16074):**

  ```lm2
  db\flash\flashdb\fdb_tsl_max_blob_count(input_db)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fdb_tsdb.c:814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=ru#line-814)

  Источник: [fdb_tsdb.c:807](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_tsdb.c#L807) · [flashdb.h:68](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L68)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_flashdb.ru.md#method-capi_f546146fef060058).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Репозиторий: flashdb: fdb_tsl_max_blob_count](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L68)

- [`db\flash\fdb_tsl_query_count`](../../docs/core_catalog/bindings/db.lm2#L16420)

  Запросите количество TSL по timestamp и статусу.

  **Форма вызова [`fdb_tsl_query_count`](../../docs/core_catalog/bindings/db.lm2#L16420):**

  ```lm2
  db\flash\flashdb\fdb_tsl_query_count(input_db input_from input_to input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fdb_tsdb.c:790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=ru#line-790)

  Источник: [fdb_tsdb.c:782](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_tsdb.c#L782) · [flashdb.h:67](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L67)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_flashdb.ru.md#method-capi_bd98824c7c76f034).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Репозиторий: flashdb: fdb_tsl_query_count](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L67)

- [`db\flash\fdb_tsl_to_blob`](../../docs/core_catalog/bindings/db.lm2#L16486)

  Преобразуйте object TSL в object blob.

  **Результат:** новый object BLOB-object

  **Форма вызова [`fdb_tsl_to_blob`](../../docs/core_catalog/bindings/db.lm2#L16486):**

  ```lm2
  db\flash\flashdb\fdb_tsl_to_blob(input_tsl input_blob)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [fdb_tsdb.c:857](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=ru#line-857)

  Источник: [fdb_tsdb.c:849](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/src/fdb_tsdb.c#L849) · [flashdb.h:71](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L71)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_flashdb.ru.md#method-capi_b78d80e43a83c1f6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Репозиторий: flashdb: fdb_tsl_to_blob](https://github.com/armink/FlashDB/blob/6c722f169f27f99f96670ee00c27b2f59b1505e2/inc/flashdb.h#L71)

<a id="example-capi_53cb14645e095a52"></a>
### Шаблон вызова: `db\flash\fdb_calc_crc32`

Вычисление стандартной CRC-32 девяти ASCII-байтов 123456789 с начальным значением 0.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        uint32_t: crc
        const_void_ptr: buf
        size_t: size
        return: uint32_t
        run:
            return: db\flash\fdb_calc_crc32(crc buf size)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `crc` | `0` — Initial CRC value for the first call. |
| `buf` | An admitted readable nine-byte buffer containing ASCII 123456789. |
| `size` | `9` — Byte count excluding the source terminator. |

Условия этого примера:

- The input is borrowed read-only; CRC calculation does not open or change a FlashDB database.

Проверка ожидает нативный результат: `3421780262`.

[Пример LMX](../../docs/core_catalog/bindings/storage_extra_flashdb.help.lm2#L57) · [Проверка LMX](../../docs/core_catalog/bindings/storage_extra_flashdb.help.lm2#L72)

Статус исполнения проверок: `NOT_RUN`.
