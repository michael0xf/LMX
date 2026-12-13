# Базы данных во flash-памяти

Базы данных во flash-памяти — библиотека FlashDB.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `db\flash`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| FlashDB | [Справка](../../docs/core_catalog/bindings/storage_extra_flashdb.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/storage_extra_flashdb.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/db.lm2#L15612) | Встраиваемое хранилище ключ/значение и временных рядов с CRC-защитой сохранённых записей. |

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

- [`db\flash\fdb_blob_read`](../../docs/core_catalog/bindings/db.lm2#L15838)

  Считайте object BLOB-object в базе данных.

  **Результат:** длина чтения

  **Форма вызова [`fdb_blob_read`](../../docs/core_catalog/bindings/db.lm2#L15838):**

  ```lm2
  db\flash\flashdb\fdb_blob_read(input_db input_blob)
  ```

  **Реализация C:** [fdb_utils.c:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_utils.c&lang=ru#line-237)

  Источник: [fdb_utils.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_utils.c&lang=ru#line-229) · [flashdb.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-46) · [Адаптер LMX: db.lm2:15829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-15829)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_flashdb.ru.md#method-capi_3d736e02188a006b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Исходник C: flashdb.h:46 (flashdb: fdb_blob_read)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-46) · [Адаптер LMX: db.lm2:15829](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-15829)

- [`db\flash\fdb_kv_get`](../../docs/core_catalog/bindings/db.lm2#L15893)

  Получите значение KV по имени ключа.

  **Результат:** ценность

  **Форма вызова [`fdb_kv_get`](../../docs/core_catalog/bindings/db.lm2#L15893):**

  ```lm2
  db\flash\flashdb\fdb_kv_get(input_db input_key)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: эта function не поддерживается реентерабельно

  Примечание: эта function устарела

  </details>

  **Реализация C:** [fdb_kvdb.c:792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=ru#line-792)

  Источник: [fdb_kvdb.c:781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=ru#line-781) · [flashdb.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-50) · [Адаптер LMX: db.lm2:15884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-15884)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_flashdb.ru.md#method-capi_3fc2f12d82f1df10).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Исходник C: flashdb.h:50 (flashdb: fdb_kv_get)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-50) · [Адаптер LMX: db.lm2:15884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-15884)

- [`db\flash\fdb_kv_get_blob`](../../docs/core_catalog/bindings/db.lm2#L15960)

  Получите значение большого двоичного объекта KV по имени ключа.

  **Результат:** на самом деле получить размер при успешном

  **Форма вызова [`fdb_kv_get_blob`](../../docs/core_catalog/bindings/db.lm2#L15960):**

  ```lm2
  db\flash\flashdb\fdb_kv_get_blob(input_db input_key input_blob)
  ```

  **Реализация C:** [fdb_kvdb.c:761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=ru#line-761)

  Источник: [fdb_kvdb.c:752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=ru#line-752) · [flashdb.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-52) · [Адаптер LMX: db.lm2:15949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-15949)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_flashdb.ru.md#method-capi_1b5fc2e51410825f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Исходник C: flashdb.h:52 (flashdb: fdb_kv_get_blob)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-52) · [Адаптер LMX: db.lm2:15949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-15949)

- [`db\flash\fdb_kv_get_obj`](../../docs/core_catalog/bindings/db.lm2#L15976)

  Получите object KV по имени ключа.

  **Результат:** object KV, если он не NULL

  **Форма вызова [`fdb_kv_get_obj`](../../docs/core_catalog/bindings/db.lm2#L15976):**

  ```lm2
  db\flash\flashdb\fdb_kv_get_obj(input_db input_key input_kv)
  ```

  **Реализация C:** [fdb_kvdb.c:715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=ru#line-715)

  Источник: [fdb_kvdb.c:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=ru#line-706) · [flashdb.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-54) · [Адаптер LMX: db.lm2:15965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-15965)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_flashdb.ru.md#method-capi_35b1e5bc84f6024a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Исходник C: flashdb.h:54 (flashdb: fdb_kv_get_obj)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-54) · [Адаптер LMX: db.lm2:15965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-15965)

- [`db\flash\fdb_kv_iterate`](../../docs/core_catalog/bindings/db.lm2#L16003)

  iterator базы данных KV.

  **Результат:** false, если итерация завершена, true, если итерация не завершена.

  **Форма вызова [`fdb_kv_iterate`](../../docs/core_catalog/bindings/db.lm2#L16003):**

  ```lm2
  db\flash\flashdb\fdb_kv_iterate(input_db input_itr)
  ```

  <a id="worked-capi_2ad149b4b16779bc"></a>
  **Пример на LMX · `fdb_kv_iterate`**

  Обойдём записи базы с помощью заранее инициализированного итератора. На каждом шаге будем считать одну найденную запись.

  ```lm2
  size_t: count := 0
  while: db\flash\flashdb\fdb_kv_iterate(store iterator)
      count += 1
  ```

  Когда записи кончатся, функция вернёт ложь и цикл завершится. Для пустой базы счётчик останется нулевым.

  **Реализация C:** [fdb_kvdb.c:1946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=ru#line-1946)

  Источник: [fdb_kvdb.c:1938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=ru#line-1938) · [flashdb.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-59) · [Адаптер LMX: db.lm2:15994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-15994)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_flashdb.ru.md#method-capi_2ad149b4b16779bc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Исходник C: flashdb.h:59 (flashdb: fdb_kv_iterate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-59) · [Адаптер LMX: db.lm2:15994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-15994)

- [`db\flash\fdb_kv_iterator_init`](../../docs/core_catalog/bindings/db.lm2#L15990)

  Инициализация базы данных KV.

  **Результат:** pointer на инициализированный iterator.

  **Форма вызова [`fdb_kv_iterator_init`](../../docs/core_catalog/bindings/db.lm2#L15990):**

  ```lm2
  db\flash\flashdb\fdb_kv_iterator_init(input_db input_itr)
  ```

  **Реализация C:** [fdb_kvdb.c:1924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=ru#line-1924)

  Источник: [fdb_kvdb.c:1916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=ru#line-1916) · [flashdb.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-58) · [Адаптер LMX: db.lm2:15981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-15981)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_flashdb.ru.md#method-capi_815edbea5ceb9f87).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Исходник C: flashdb.h:58 (flashdb: fdb_kv_iterator_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-58) · [Адаптер LMX: db.lm2:15981](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-15981)

- [`db\flash\fdb_tsl_iter`](../../docs/core_catalog/bindings/db.lm2#L16120)

  iterator TSDB для каждого TSL.

  **Форма вызова [`fdb_tsl_iter`](../../docs/core_catalog/bindings/db.lm2#L16120):**

  ```lm2
  db\flash\flashdb\fdb_tsl_iter(input_db input_cb input_cb_arg)
  ```

  **Реализация C:** [fdb_tsdb.c:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=ru#line-556)

  Источник: [fdb_tsdb.c:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=ru#line-549) · [flashdb.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-64) · [Адаптер LMX: db.lm2:16111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16111)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_flashdb.ru.md#method-capi_6895792beda91572).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Исходник C: flashdb.h:64 (flashdb: fdb_tsl_iter)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-64) · [Адаптер LMX: db.lm2:16111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16111)

- [`db\flash\fdb_tsl_iter_by_time`](../../docs/core_catalog/bindings/db.lm2#L16089)

  iterator TSDB для каждого TSL по timestamp.

  **Форма вызова [`fdb_tsl_iter_by_time`](../../docs/core_catalog/bindings/db.lm2#L16089):**

  ```lm2
  db\flash\flashdb\fdb_tsl_iter_by_time(input_db input_from input_to input_cb input_cb_arg)
  ```

  **Реализация C:** [fdb_tsdb.c:691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=ru#line-691)

  Источник: [fdb_tsdb.c:682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=ru#line-682) · [flashdb.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-66) · [Адаптер LMX: db.lm2:16075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16075)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_flashdb.ru.md#method-capi_7079b27bf2efbd99).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Исходник C: flashdb.h:66 (flashdb: fdb_tsl_iter_by_time)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-66) · [Адаптер LMX: db.lm2:16075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16075)

- [`db\flash\fdb_tsl_iter_reverse`](../../docs/core_catalog/bindings/db.lm2#L16128)

  iterator TSDB для каждого TSL.

  **Форма вызова [`fdb_tsl_iter_reverse`](../../docs/core_catalog/bindings/db.lm2#L16128):**

  ```lm2
  db\flash\flashdb\fdb_tsl_iter_reverse(input_db input_cb input_cb_arg)
  ```

  **Реализация C:** [fdb_tsdb.c:606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=ru#line-606)

  Источник: [fdb_tsdb.c:599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=ru#line-599) · [flashdb.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-65) · [Адаптер LMX: db.lm2:16111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16111)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_flashdb.ru.md#method-capi_6eb072a33ab15218).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Исходник C: flashdb.h:65 (flashdb: fdb_tsl_iter_reverse)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-65) · [Адаптер LMX: db.lm2:16111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16111)

<a id="purpose-write"></a>
## Запись и удаление

Ключи обновляются значениями или blob. Журнальные записи имеют отдельный статус, который меняют после обработки; доступ к flash выполняют обработчики приложения.

| Аргументы | Назначение и использование |
| --- | --- |
| `db`, `key`, `tsl`, `blob` | База FlashDB, ключ или текущая запись итератора. Blob описывает данные и доступный буфер для значения переменной длины. |
| `value` | Значение и его буфер, начальные пары key/value либо имя и путь хранилища. max_len ограничивает длину записи TSDB. |
| `lock`, `unlock`, `status` | Обработчики обхода, блокировки и времени с пользовательскими данными. from/to задают диапазон временных меток, status — состояние журнальной записи; cmd/arg передают управляющий запрос. |

- [`db\flash\fdb_kv_set`](../../docs/core_catalog/bindings/db.lm2#L15909)

  Ключ-значение API как KV DB

  **Результат:** результат

  **Форма вызова [`fdb_kv_set`](../../docs/core_catalog/bindings/db.lm2#L15909):**

  ```lm2
  db\flash\flashdb\fdb_kv_set(input_db input_key input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Установите string KV. Если это значение NULL, удалите его.
  Если не найдете его во флеше, то создайте.

  </details>

  **Реализация C:** [fdb_kvdb.c:1431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=ru#line-1431)

  Источник: [fdb_kvdb.c:1421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=ru#line-1421) · [flashdb.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-48) · [Адаптер LMX: db.lm2:15898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-15898)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_flashdb.ru.md#method-capi_06c2c98d9b511577).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Исходник C: flashdb.h:49 (flashdb: fdb_kv_set)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-49) · [Адаптер LMX: db.lm2:15898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-15898)

  <a id="scenario-more_data_flashdb_key"></a>
  **Сохранить настройку FlashDB между открытиями**

  Включим файловый режим FlashDB с четырьмя секторами по 4096 байтов. Запишем строковую настройку mode=auto и закроем базу, чтобы повторное чтение проверило сохранённые данные.

  ```lm3
  include: "../bindings/db.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/storage_extra_flashdb.lm2"

  FlashdbKey:
      return: int
      run:
          FlashdbNative\Database: database
          db\flash\flashdb\struct_fdb_default_kv: defaults
          Standard\memset(@database, 0, sizeof(database))
          Standard\memset(@defaults, 0, sizeof(defaults))
          uint32_t: sectorSize := 4096
          uint32_t: maximumSize := 16384
          native_bool: fileMode := true
          db\flash\fdb_kvdb_control(@database, FlashdbNative\FDB_KVDB_CTRL_SET_SEC_SIZE(), @sectorSize)
          db\flash\fdb_kvdb_control(@database, FlashdbNative\FDB_KVDB_CTRL_SET_MAX_SIZE(), @maximumSize)
          db\flash\fdb_kvdb_control(@database, FlashdbNative\FDB_KVDB_CTRL_SET_FILE_MODE(), @fileMode)
          Standard\assert(db\flash\fdb_kvdb_init(@database, "example", ".", @defaults, 0) = FlashdbNative\FDB_NO_ERR())
          Standard\assert(db\flash\fdb_kv_set(@database, "mode", "auto") = FlashdbNative\FDB_NO_ERR())
          Standard\assert(db\flash\fdb_kvdb_deinit(@database) = FlashdbNative\FDB_NO_ERR())
          Standard\memset(@database, 0, sizeof(database))
          db\flash\fdb_kvdb_control(@database, FlashdbNative\FDB_KVDB_CTRL_SET_SEC_SIZE(), @sectorSize)
          db\flash\fdb_kvdb_control(@database, FlashdbNative\FDB_KVDB_CTRL_SET_MAX_SIZE(), @maximumSize)
          db\flash\fdb_kvdb_control(@database, FlashdbNative\FDB_KVDB_CTRL_SET_FILE_MODE(), @fileMode)
          Standard\assert(db\flash\fdb_kvdb_init(@database, "example", ".", @defaults, 0) = FlashdbNative\FDB_NO_ERR())
          const: @char: value := db\flash\fdb_kv_get(@database, "mode")
          Standard\assert(value != 0 && Standard\strcmp(value, "auto") = 0)
          Standard\assert(db\flash\fdb_kvdb_check(@database) = FlashdbNative\FDB_NO_ERR() && db\flash\fdb_kvdb_deinit(@database) = FlashdbNative\FDB_NO_ERR())
          [32]char: path
          int: i := 0
          while: i < 4
              Standard\assert(FlashdbNative\storageFileName(path, length(path), i) > 0)
              Standard\remove(@path[0])
              i := i + 1
          Standard\puts("FlashDB after reopen: mode=auto")
          return: 0
  ```

  После нового открытия mode по-прежнему равен auto, а проверка базы проходит. Полученная строка принадлежит базе; читаем её до закрытия и удаляем файлы учебного примера.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_flashdb_key.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_flashdb_key.lm3&lang=ru&ref=main#line-1)

- [`db\flash\fdb_kv_set_blob`](../../docs/core_catalog/bindings/db.lm2#L15945)

  Установите большой двоичный объект KV. Если значение BLOB-объекта равно NULL, удалите его. Если не найдете его во флеше, то создайте.

  **Результат:** результат

  **Форма вызова [`fdb_kv_set_blob`](../../docs/core_catalog/bindings/db.lm2#L15945):**

  ```lm2
  db\flash\flashdb\fdb_kv_set_blob(input_db input_key input_blob)
  ```

  **Реализация C:** [fdb_kvdb.c:1401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=ru#line-1401)

  Источник: [fdb_kvdb.c:1391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=ru#line-1391) · [flashdb.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-51) · [Адаптер LMX: db.lm2:15934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-15934)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_flashdb.ru.md#method-capi_70bb472b684b63b9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Исходник C: flashdb.h:51 (flashdb: fdb_kv_set_blob)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-51) · [Адаптер LMX: db.lm2:15934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-15934)

- [`db\flash\fdb_kv_set_default`](../../docs/core_catalog/bindings/db.lm2#L15692)

  восстановление всех KV по умолчанию.

  **Результат:** результат

  **Форма вызова [`fdb_kv_set_default`](../../docs/core_catalog/bindings/db.lm2#L15692):**

  ```lm2
  db\flash\flashdb\fdb_kv_set_default(input_db)
  ```

  <a id="worked-capi_628fca2eb651acab"></a>
  **Пример на LMX · `fdb_kv_set_default`**

  После проверки настроек восстановим исходные значения в тестовой базе. Эта операция заменяет сохранённые записи.

  ```lm2
  db\flash\flashdb\fdb_err_t: status := db\flash\flashdb\fdb_kv_set_default(testStore)
  int: restored := status = 0
  ```

  Код 0 означает, что восстановление удалось. Только тогда следующий тест может рассчитывать на исходные настройки.

  **Реализация C:** [fdb_kvdb.c:1494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=ru#line-1494)

  Источник: [fdb_kvdb.c:1488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=ru#line-1488) · [flashdb.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-56) · [Адаптер LMX: db.lm2:15685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-15685)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_flashdb.ru.md#method-capi_628fca2eb651acab).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Исходник C: flashdb.h:56 (flashdb: fdb_kv_set_default)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-56) · [Адаптер LMX: db.lm2:15685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-15685)

- [`db\flash\fdb_tsl_set_status`](../../docs/core_catalog/bindings/db.lm2#L16144)

  Установите статус TSL.

  **Результат:** результат

  **Форма вызова [`fdb_tsl_set_status`](../../docs/core_catalog/bindings/db.lm2#L16144):**

  ```lm2
  db\flash\flashdb\fdb_tsl_set_status(input_db input_tsl input_status)
  ```

  **Реализация C:** [fdb_tsdb.c:838](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=ru#line-838)

  Источник: [fdb_tsdb.c:829](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=ru#line-829) · [flashdb.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-69) · [Адаптер LMX: db.lm2:16133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16133)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_flashdb.ru.md#method-capi_42139e95233cfaf0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Исходник C: flashdb.h:69 (flashdb: fdb_tsl_set_status)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-69) · [Адаптер LMX: db.lm2:16133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16133)

- [`db\flash\lmx_fdb_set_callbacks`](../../docs/core_catalog/bindings/db.lm2#L15852)

  Устанавливается перед инициализацией; используйте собственные типизированные field, а не void

  **Форма вызова [`lmx_fdb_set_callbacks`](../../docs/core_catalog/bindings/db.lm2#L15852):**

  ```lm2
  db\flash\flashdb\lmx_fdb_set_callbacks(input_db input_lock input_unlock)
  ```

  **Реализация в заголовке:** [lmx_flashdb_callbacks.h:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fstorage_extra%2Fconfig%2Flmx_flashdb_callbacks.h&lang=ru#line-7) · [Адаптер LMX: db.lm2:15843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-15843)

  Источник: [lmx_flashdb_callbacks.h:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fstorage_extra%2Fconfig%2Flmx_flashdb_callbacks.h&lang=ru#line-6) · [Адаптер LMX: db.lm2:15843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-15843) · [lmx_flashdb_callbacks.h:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fstorage_extra%2Fconfig%2Flmx_flashdb_callbacks.h&lang=ru#line-7) · [Адаптер LMX: db.lm2:15843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-15843)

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

- [`db\flash\fdb_blob_make`](../../docs/core_catalog/bindings/db.lm2#L15824)

  капля API

  **Результат:** новый object BLOB-object

  **Форма вызова [`fdb_blob_make`](../../docs/core_catalog/bindings/db.lm2#L15824):**

  ```lm2
  db\flash\flashdb\fdb_blob_make(input_blob input_value_buf input_buf_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Создайте object blob.

  </details>

  **Реализация C:** [fdb_utils.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_utils.c&lang=ru#line-221)

  Источник: [fdb_utils.c:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_utils.c&lang=ru#line-212) · [flashdb.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-44) · [Адаптер LMX: db.lm2:15813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-15813)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_flashdb.ru.md#method-capi_4a16a46d0f1341e9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Исходник C: flashdb.h:45 (flashdb: fdb_blob_make)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-45) · [Адаптер LMX: db.lm2:15813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-15813)

- [`db\flash\fdb_calc_crc32`](../../docs/core_catalog/bindings/db.lm2#L16188)

  fdb_utils.c

  **Результат:** расчетное значение CRC32

  **Форма вызова [`fdb_calc_crc32`](../../docs/core_catalog/bindings/db.lm2#L16188):**

  ```lm2
  db\flash\flashdb\fdb_calc_crc32(input_crc input_buf input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вычислите значение CRC32 buffer memory.

  </details>

  **Реализация C:** [fdb_utils.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_utils.c&lang=ru#line-77)

  Источник: [fdb_utils.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_utils.c&lang=ru#line-68) · [flashdb.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-73) · [Адаптер LMX: db.lm2:16177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16177)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_flashdb.ru.md#method-capi_53cb14645e095a52).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Исходник C: flashdb.h:74 (flashdb: fdb_calc_crc32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-74) · [Адаптер LMX: db.lm2:16177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16177)

- [`db\flash\fdb_kv_del`](../../docs/core_catalog/bindings/db.lm2#L15880)

  Удалите KV.

  **Результат:** результат

  **Форма вызова [`fdb_kv_del`](../../docs/core_catalog/bindings/db.lm2#L15880):**

  ```lm2
  db\flash\flashdb\fdb_kv_del(input_db input_key)
  ```

  **Реализация C:** [fdb_kvdb.c:1337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=ru#line-1337)

  Источник: [fdb_kvdb.c:1329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=ru#line-1329) · [flashdb.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-53) · [Адаптер LMX: db.lm2:15871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-15871)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_flashdb.ru.md#method-capi_98e496e51cb69bb3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Исходник C: flashdb.h:53 (flashdb: fdb_kv_del)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-53) · [Адаптер LMX: db.lm2:15871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-15871)

- [`db\flash\fdb_kv_print`](../../docs/core_catalog/bindings/db.lm2#L15715)

  Распечатайте все KV.

  **Форма вызова [`fdb_kv_print`](../../docs/core_catalog/bindings/db.lm2#L15715):**

  ```lm2
  db\flash\flashdb\fdb_kv_print(input_db)
  ```

  **Реализация C:** [fdb_kvdb.c:1553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=ru#line-1553)

  Источник: [fdb_kvdb.c:1548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=ru#line-1548) · [flashdb.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-57) · [Адаптер LMX: db.lm2:15710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-15710)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_flashdb.ru.md#method-capi_d2bff7ccd8c25c97).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Исходник C: flashdb.h:57 (flashdb: fdb_kv_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-57) · [Адаптер LMX: db.lm2:15710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-15710)

- [`db\flash\fdb_kv_to_blob`](../../docs/core_catalog/bindings/db.lm2#L15866)

  Преобразуйте object KV в object blob.

  **Результат:** новый object BLOB-object

  **Форма вызова [`fdb_kv_to_blob`](../../docs/core_catalog/bindings/db.lm2#L15866):**

  ```lm2
  db\flash\flashdb\fdb_kv_to_blob(input_kv input_blob)
  ```

  **Реализация C:** [fdb_kvdb.c:743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=ru#line-743)

  Источник: [fdb_kvdb.c:735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=ru#line-735) · [flashdb.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-55) · [Адаптер LMX: db.lm2:15857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-15857)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_flashdb.ru.md#method-capi_c205c0f8b5997740).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Исходник C: flashdb.h:55 (flashdb: fdb_kv_to_blob)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-55) · [Адаптер LMX: db.lm2:15857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-15857)

- [`db\flash\fdb_kvdb_check`](../../docs/core_catalog/bindings/db.lm2#L15699)

  Проверка целостности базы данных

  **Результат:** результат, FDB_NO_ERR: проверьте OK

  **Форма вызова [`fdb_kvdb_check`](../../docs/core_catalog/bindings/db.lm2#L15699):**

  ```lm2
  db\flash\flashdb\fdb_kvdb_check(input_db)
  ```

  **Реализация C:** [fdb_kvdb.c:2003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=ru#line-2003)

  Источник: [fdb_kvdb.c:1996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=ru#line-1996) · [flashdb.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-37) · [Адаптер LMX: db.lm2:15685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-15685)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_flashdb.ru.md#method-capi_779431ee1686438b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Исходник C: flashdb.h:37 (flashdb: fdb_kvdb_check)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-37) · [Адаптер LMX: db.lm2:15685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-15685)

- [`db\flash\fdb_kvdb_control`](../../docs/core_catalog/bindings/db.lm2#L16017)

  Эта function получит или установит некоторые параметры базы данных.

  **Форма вызова [`fdb_kvdb_control`](../../docs/core_catalog/bindings/db.lm2#L16017):**

  ```lm2
  db\flash\flashdb\fdb_kvdb_control(input_db input_cmd input_arg)
  ```

  **Реализация C:** [fdb_kvdb.c:1743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=ru#line-1743)

  Источник: [fdb_kvdb.c:1736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=ru#line-1736) · [flashdb.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-36) · [Адаптер LMX: db.lm2:16008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16008)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_flashdb.ru.md#method-capi_a5f7f34f4267829a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Исходник C: flashdb.h:36 (flashdb: fdb_kvdb_control)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-36) · [Адаптер LMX: db.lm2:16008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16008)

- [`db\flash\fdb_kvdb_deinit`](../../docs/core_catalog/bindings/db.lm2#L15706)

  Инициализация базы данных KV.

  **Результат:** результат

  **Форма вызова [`fdb_kvdb_deinit`](../../docs/core_catalog/bindings/db.lm2#L15706):**

  ```lm2
  db\flash\flashdb\fdb_kvdb_deinit(input_db)
  ```

  **Реализация C:** [fdb_kvdb.c:1906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=ru#line-1906)

  Источник: [fdb_kvdb.c:1899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=ru#line-1899) · [flashdb.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-38) · [Адаптер LMX: db.lm2:15685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-15685)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_flashdb.ru.md#method-capi_6806010c766cf349).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Исходник C: flashdb.h:38 (flashdb: fdb_kvdb_deinit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-38) · [Адаптер LMX: db.lm2:15685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-15685)

- [`db\flash\fdb_kvdb_init`](../../docs/core_catalog/bindings/db.lm2#L15929)

  База данных FlashDB API

  **Результат:** результат

  **Форма вызова [`fdb_kvdb_init`](../../docs/core_catalog/bindings/db.lm2#L15929):**

  ```lm2
  db\flash\flashdb\fdb_kvdb_init(input_db input_name input_path input_default_kv input_user_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Инициализация базы данных KV.

  </details>

  **Реализация C:** [fdb_kvdb.c:1811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=ru#line-1811)

  Источник: [fdb_kvdb.c:1800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_kvdb.c&lang=ru#line-1800) · [flashdb.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-33) · [Адаптер LMX: db.lm2:15914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-15914)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_flashdb.ru.md#method-capi_8a77e48d180e5fbd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Исходник C: flashdb.h:34 (flashdb: fdb_kvdb_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-34) · [Адаптер LMX: db.lm2:15914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-15914)

- [`db\flash\fdb_tsdb_control`](../../docs/core_catalog/bindings/db.lm2#L16158)

  Эта function получит или установит некоторые параметры базы данных.

  **Форма вызова [`fdb_tsdb_control`](../../docs/core_catalog/bindings/db.lm2#L16158):**

  ```lm2
  db\flash\flashdb\fdb_tsdb_control(input_db input_cmd input_arg)
  ```

  **Реализация C:** [fdb_tsdb.c:940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=ru#line-940)

  Источник: [fdb_tsdb.c:933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=ru#line-933) · [flashdb.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-41) · [Адаптер LMX: db.lm2:16149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16149)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_flashdb.ru.md#method-capi_53d690312f4cd225).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Исходник C: flashdb.h:41 (flashdb: fdb_tsdb_control)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-41) · [Адаптер LMX: db.lm2:16149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16149)

- [`db\flash\fdb_tsdb_deinit`](../../docs/core_catalog/bindings/db.lm2#L15747)

  Деинициализация базы данных временных рядов.

  **Результат:** результат

  **Форма вызова [`fdb_tsdb_deinit`](../../docs/core_catalog/bindings/db.lm2#L15747):**

  ```lm2
  db\flash\flashdb\fdb_tsdb_deinit(input_db)
  ```

  **Реализация C:** [fdb_tsdb.c:1114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=ru#line-1114)

  Источник: [fdb_tsdb.c:1107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=ru#line-1107) · [flashdb.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-42) · [Адаптер LMX: db.lm2:15740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-15740)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_flashdb.ru.md#method-capi_f2202867f1de65bf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Исходник C: flashdb.h:42 (flashdb: fdb_tsdb_deinit)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-42) · [Адаптер LMX: db.lm2:15740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-15740)

- [`db\flash\fdb_tsdb_init`](../../docs/core_catalog/bindings/db.lm2#L16039)

  Инициализация базы данных временных рядов.

  **Результат:** результат

  **Форма вызова [`fdb_tsdb_init`](../../docs/core_catalog/bindings/db.lm2#L16039):**

  ```lm2
  db\flash\flashdb\fdb_tsdb_init(input_db input_name input_path input_get_time input_max_len input_user_data)
  ```

  **Реализация C:** [fdb_tsdb.c:1020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=ru#line-1020)

  Источник: [fdb_tsdb.c:1008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=ru#line-1008) · [flashdb.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-39) · [Адаптер LMX: db.lm2:16022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16022)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_flashdb.ru.md#method-capi_ca803d6e3eef0857).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Исходник C: flashdb.h:39 (flashdb: fdb_tsdb_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-39) · [Адаптер LMX: db.lm2:16022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16022)

- [`db\flash\fdb_tsl_append`](../../docs/core_catalog/bindings/db.lm2#L16053)

  Журнал временных рядов API как TSDB

  **Результат:** результат

  **Форма вызова [`fdb_tsl_append`](../../docs/core_catalog/bindings/db.lm2#L16053):**

  ```lm2
  db\flash\flashdb\fdb_tsl_append(input_db input_blob)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Добавьте новый журнал в TSDB.

  </details>

  **Реализация C:** [fdb_tsdb.c:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=ru#line-509)

  Источник: [fdb_tsdb.c:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=ru#line-501) · [flashdb.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-61) · [Адаптер LMX: db.lm2:16044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16044)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_flashdb.ru.md#method-capi_623cac68d2242bb3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Исходник C: flashdb.h:62 (flashdb: fdb_tsl_append)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-62) · [Адаптер LMX: db.lm2:16044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16044)

- [`db\flash\fdb_tsl_append_with_ts`](../../docs/core_catalog/bindings/db.lm2#L16070)

  Добавьте новый журнал в TSDB с определенной отметкой времени.

  **Результат:** результат

  **Форма вызова [`fdb_tsl_append_with_ts`](../../docs/core_catalog/bindings/db.lm2#L16070):**

  ```lm2
  db\flash\flashdb\fdb_tsl_append_with_ts(input_db input_blob input_timestamp)
  ```

  **Реализация C:** [fdb_tsdb.c:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=ru#line-533)

  Источник: [fdb_tsdb.c:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=ru#line-525) · [flashdb.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-63) · [Адаптер LMX: db.lm2:16058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16058)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_flashdb.ru.md#method-capi_6bd71d10c64285be).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Исходник C: flashdb.h:63 (flashdb: fdb_tsl_append_with_ts)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-63) · [Адаптер LMX: db.lm2:16058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16058)

- [`db\flash\fdb_tsl_clean`](../../docs/core_catalog/bindings/db.lm2#L15768)

  Очистите все данные в TSDB.

  **Форма вызова [`fdb_tsl_clean`](../../docs/core_catalog/bindings/db.lm2#L15768):**

  ```lm2
  db\flash\flashdb\fdb_tsl_clean(input_db)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: это DANGEROUS. Эта операция необратима.

  </details>

  **Реализация C:** [fdb_tsdb.c:926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=ru#line-926)

  Источник: [fdb_tsdb.c:919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=ru#line-919) · [flashdb.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-70) · [Адаптер LMX: db.lm2:15763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-15763)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_flashdb.ru.md#method-capi_ab0d367b26e8894d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Исходник C: flashdb.h:70 (flashdb: fdb_tsl_clean)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-70) · [Адаптер LMX: db.lm2:15763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-15763)

- [`db\flash\fdb_tsl_max_blob_count`](../../docs/core_catalog/bindings/db.lm2#L15759)

  Получите максимальное количество больших двоичных объектов, которые может содержать TSL, предполагая, что все большие двоичные объекты имеют номер max_len (или FDB_TSDB_FIXED_BLOB_SIZE, если определено).

  **Результат:** емкость базы данных

  **Форма вызова [`fdb_tsl_max_blob_count`](../../docs/core_catalog/bindings/db.lm2#L15759):**

  ```lm2
  db\flash\flashdb\fdb_tsl_max_blob_count(input_db)
  ```

  <a id="worked-capi_f546146fef060058"></a>
  **Пример на LMX · `fdb_tsl_max_blob_count`**

  Журнал получает одно измерение в минуту. Узнаем, хватит ли его ёмкости на сутки, если каждое измерение займёт максимально допустимое место.

  ```lm2
  size_t: minutes := 1440
  size_t: capacity := db\flash\flashdb\fdb_tsl_max_blob_count(logStore)
  int: fullDay := capacity >= minutes
  ```

  Для суток нужно 1440 записей. `capacity` показывает расчётную ёмкость всего журнала, включая уже занятые места.

  **Реализация C:** [fdb_tsdb.c:814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=ru#line-814)

  Источник: [fdb_tsdb.c:807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=ru#line-807) · [flashdb.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-68) · [Адаптер LMX: db.lm2:15751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-15751)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_flashdb.ru.md#method-capi_f546146fef060058).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Исходник C: flashdb.h:68 (flashdb: fdb_tsl_max_blob_count)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-68) · [Адаптер LMX: db.lm2:15751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-15751)

- [`db\flash\fdb_tsl_query_count`](../../docs/core_catalog/bindings/db.lm2#L16106)

  Запросите количество TSL по timestamp и статусу.

  **Форма вызова [`fdb_tsl_query_count`](../../docs/core_catalog/bindings/db.lm2#L16106):**

  ```lm2
  db\flash\flashdb\fdb_tsl_query_count(input_db input_from input_to input_status)
  ```

  **Реализация C:** [fdb_tsdb.c:790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=ru#line-790)

  Источник: [fdb_tsdb.c:782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=ru#line-782) · [flashdb.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-67) · [Адаптер LMX: db.lm2:16094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16094)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_flashdb.ru.md#method-capi_bd98824c7c76f034).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Исходник C: flashdb.h:67 (flashdb: fdb_tsl_query_count)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-67) · [Адаптер LMX: db.lm2:16094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16094)

- [`db\flash\fdb_tsl_to_blob`](../../docs/core_catalog/bindings/db.lm2#L16172)

  Преобразуйте object TSL в object blob.

  **Результат:** новый object BLOB-object

  **Форма вызова [`fdb_tsl_to_blob`](../../docs/core_catalog/bindings/db.lm2#L16172):**

  ```lm2
  db\flash\flashdb\fdb_tsl_to_blob(input_tsl input_blob)
  ```

  **Реализация C:** [fdb_tsdb.c:857](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=ru#line-857)

  Источник: [fdb_tsdb.c:849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Fsrc%2Ffdb_tsdb.c&lang=ru#line-849) · [flashdb.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-71) · [Адаптер LMX: db.lm2:16163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16163)

  [Полная справка](../../docs/core_catalog/bindings/help/storage_extra_flashdb.ru.md#method-capi_b78d80e43a83c1f6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: База данных «ключ — значение»](https://ru.wikipedia.org/wiki/%D0%91%D0%B0%D0%B7%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85_%C2%AB%D0%BA%D0%BB%D1%8E%D1%87_%E2%80%94_%D0%B7%D0%BD%D0%B0%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%C2%BB) · [Исходник C: flashdb.h:71 (flashdb: fdb_tsl_to_blob)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fflashdb%2Finc%2Fflashdb.h&lang=ru#line-71) · [Адаптер LMX: db.lm2:16163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=ru#line-16163)

<a id="example-capi_53cb14645e095a52"></a>
### Пример на LMX · `fdb_calc_crc32`

Проверим контрольную сумму записи FlashDB из девяти байтов ASCII `123456789`. Для новой записи начнём с нуля.

```lm2
RecordChecksum:
    const: @: bytes
    return: uint32_t
    run:
        uint32_t: initial := 0
        size_t: count := 9
        return: db\flash\flashdb\fdb_calc_crc32(initial bytes count)
```

Получим `0xCBF43926`. Для сравнения после чтения важно взять те же девять байтов.

[`fdb_calc_crc32`](../../docs/core_catalog/bindings/help/storage_extra_flashdb.ru.md#method-capi_53cb14645e095a52) · [Исходные данные](../../docs/core_catalog/bindings/storage_extra_flashdb.help.lm2#L57) · [Проверка вызова](../../docs/core_catalog/bindings/storage_extra_flashdb.help.lm2#L72)

**Практические примеры**

- [Сохранить настройку FlashDB между открытиями](../../docs/core_catalog/bindings/help/storage_extra_flashdb.ru.md#scenario-more_data_flashdb_key)
