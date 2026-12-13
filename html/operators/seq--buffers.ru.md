# Буферы и потоковые блоки

Буферы и потоковые блоки — библиотеки Apache APR-util и klib.

[Все группы операторов](../operators.ru.md) · [Последовательности](seq.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `seq`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| klib | [Справка](../../docs/core_catalog/bindings/base_klib.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_klib.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/seq.lm2#L2488) | Контейнеры, хеш-таблицы, строки, сортировка и численные утилиты. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/seq.lm2#L812) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |

<a id="purpose-buffers"></a>
## Буферы и потоковые блоки

APR brigade связывает последовательность buckets. Bucket может представлять память, файл или поток; разбиение и копирование меняют структуру передачи, а flatten собирает доступные байты в один буфер.

### Последовательности блоков

| Аргументы | Назначение и использование |
| --- | --- |
| `b`, `bb`, `a`, `list` | Контейнер выбранного семейства: массив, таблица, очередь, список или brigade. Индексы и операции относятся к этому экземпляру. |
| `b`, `bb`, `len`, `e`, `bbIn`, `bbOut`, `point`, `after_point` | Brigade и bucket, граница разбиения или диапазон чтения. Maxbytes ограничивает передаваемые байты, block выбирает ожидание данных. |
| `flush`, `ctx`, `str`, `vec`, `nvec`, `fmt`, `varargs`, `va` | Данные для brigade, массив буферов или форматированный текст. Flush вызывается с ctx при необходимости вывести накопленные buckets. |

- [`seq\brigade_cleanup`](../../docs/core_catalog/bindings/seq.lm2#L1927)

  опустошить целую бригаду ведер. Это включает в себя уничтожение всех сегментов в списке задач бригады. Это похоже на apr_brigade_destroy(), за исключением того, что он не отменяет регистрацию function очистки пула бригады. Обычно вам следует использовать apr_brigade_destroy(). Эта function может быть полезна в ситуациях, когда у вас есть одна бригада, которую вы хотите использовать повторно много раз, уничтожая все сегменты в бригаде и добавляя в нее новые сегменты позже.

  **Форма вызова [`apr_brigade_cleanup`](../../docs/core_catalog/bindings/seq.lm2#L1927):**

  ```lm2
  seq\apr_util\brigade_cleanup(input_data)
  ```

  **Реализация C:** [apr_brigade.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=ru#line-37)

  Источник: [apr_buckets.h:670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-670) · [Адаптер LMX: seq.lm2:1918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1918) · [apr_buckets.h:681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-681) · [Адаптер LMX: seq.lm2:1918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1918)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_189a4962e07b8dbe).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\brigade_create`](../../docs/core_catalog/bindings/seq.lm2#L1733)

  Создайте новую бригаду ведер. Ковшовая бригада изначально пуста.

  **Результат:** Бригада пустых ведер

  **Форма вызова [`apr_brigade_create`](../../docs/core_catalog/bindings/seq.lm2#L1733):**

  ```lm2
  seq\apr_util\brigade_create(input_p input_list)
  ```

  **Реализация C:** [apr_brigade.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=ru#line-56)

  Источник: [apr_buckets.h:653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-653) · [Адаптер LMX: seq.lm2:1723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1723) · [apr_buckets.h:660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-660) · [Адаптер LMX: seq.lm2:1723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1723)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_0617cc82c392d856).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\brigade_destroy`](../../docs/core_catalog/bindings/seq.lm2#L2028)

  уничтожить целую бригаду ведер. Это включает в себя уничтожение всех сегментов в списке задач бригады.

  **Форма вызова [`apr_brigade_destroy`](../../docs/core_catalog/bindings/seq.lm2#L2028):**

  ```lm2
  seq\apr_util\brigade_destroy(input_b)
  ```

  **Реализация C:** [apr_brigade.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=ru#line-50)

  Источник: [apr_buckets.h:663](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-663) · [Адаптер LMX: seq.lm2:2021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2021) · [apr_buckets.h:668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-668) · [Адаптер LMX: seq.lm2:2021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2021)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_447e3fcca0986361).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\brigade_flatten`](../../docs/core_catalog/bindings/seq.lm2#L1403)

  Возьмите бригаду ведра и сохраните данные в плоском char*.

  **Форма вызова [`apr_brigade_flatten`](../../docs/core_catalog/bindings/seq.lm2#L1403):**

  ```lm2
  seq\apr_util\brigade_flatten(input_bb input_c input_len)
  ```

  **Реализация C:** [apr_brigade.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=ru#line-223)

  Источник: [apr_buckets.h:744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-744) · [Адаптер LMX: seq.lm2:1392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1392) · [apr_buckets.h:751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-751) · [Адаптер LMX: seq.lm2:1392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1392)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_2e491dc485252c07).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\brigade_insert_file`](../../docs/core_catalog/bindings/seq.lm2#L1387)

  Служебная function для вставки файла (или сегмента файла) в конец бригады. Файл разбивается на несколько сегментов, если он превышает максимальный размер, который может быть представлен одним блоком.

  **Результат:** последнее ведро вставлено

  **Форма вызова [`apr_brigade_insert_file`](../../docs/core_catalog/bindings/seq.lm2#L1387):**

  ```lm2
  seq\apr_util\brigade_insert_file(input_bb input_f input_start input_len input_p)
  ```

  **Реализация C:** [apr_brigade.c:717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=ru#line-717)

  Источник: [apr_buckets.h:914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-914) · [Адаптер LMX: seq.lm2:1371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1371) · [apr_buckets.h:926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-926) · [Адаптер LMX: seq.lm2:1371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1371)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_1bc42ae65b22cf34).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\brigade_length`](../../docs/core_catalog/bindings/seq.lm2#L1314)

  Возвращает общую длину бригады.

  **Форма вызова [`apr_brigade_length`](../../docs/core_catalog/bindings/seq.lm2#L1314):**

  ```lm2
  seq\apr_util\brigade_length(input_bb input_read_all input_length)
  ```

  <a id="worked-capi_94d289b68256a79d"></a>
  **Пример на LMX · `apr_brigade_length`**

  Вызовем `brigade_length` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  seq\apr_util\apr_status_t: observed := seq\apr_util\brigade_length(bb read_all length)
  int: matched := observed = expectedStatus
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  **Реализация C:** [apr_brigade.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=ru#line-190)

  Источник: [apr_buckets.h:732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-732) · [Адаптер LMX: seq.lm2:1303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1303) · [apr_buckets.h:740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-740) · [Адаптер LMX: seq.lm2:1303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1303)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_94d289b68256a79d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\brigade_partition`](../../docs/core_catalog/bindings/seq.lm2#L1298)

  Разделить бригаду сегментов по заданному offset (в byte от начала бригады). Это полезно, когда фильтр хочет использовать известные диапазоны byte из бригады; диапазоны могут даже перекрываться. если возвращается APR_INCOMPLETE, `after_point` будет установлен в качестве часового бригады.

  **Результат:** APR_SUCCESS при успехе, APR_INCOMPLETE, если содержимое бригады было короче `point`, или error code.

  **Форма вызова [`apr_brigade_partition`](../../docs/core_catalog/bindings/seq.lm2#L1298):**

  ```lm2
  seq\apr_util\brigade_partition(input_b input_point input_after_point)
  ```

  **Реализация C:** [apr_brigade.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=ru#line-104)

  Источник: [apr_buckets.h:716](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-716) · [Адаптер LMX: seq.lm2:1284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1284) · [apr_buckets.h:728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-728) · [Адаптер LMX: seq.lm2:1284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1284)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_eef131b778bbf9bd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\brigade_pflatten`](../../docs/core_catalog/bindings/seq.lm2#L1420)

  Создает выделенную пулом string, представляющую бригаду с плоским сегментом.

  **Форма вызова [`apr_brigade_pflatten`](../../docs/core_catalog/bindings/seq.lm2#L1420):**

  ```lm2
  seq\apr_util\brigade_pflatten(input_bb input_c input_len input_pool)
  ```

  **Реализация C:** [apr_brigade.c:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=ru#line-270)

  Источник: [apr_buckets.h:755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-755) · [Адаптер LMX: seq.lm2:1408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1408) · [apr_buckets.h:762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-762) · [Адаптер LMX: seq.lm2:1408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1408)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_4017f4a198db6b8e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\brigade_printf`](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_14bed5b213762021)

  Вычислите printf и поместите полученную string в конец бригады сегментов. ... argument для заполнения format

  **Результат:** APR_SUCCESS или error code

  **Форма вызова `apr_brigade_printf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [apr_brigade.c:639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=ru#line-639)

  Источник: [apr_buckets.h:883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-883) · [Описание LMX: platform_extra_apr_util.lmx:161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_apr_util.lmx&lang=ru#line-161) · [apr_buckets.h:893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-893) · [Описание LMX: platform_extra_apr_util.lmx:161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_apr_util.lmx&lang=ru#line-161)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_14bed5b213762021).

  **По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\brigade_putc`](../../docs/core_catalog/bindings/seq.lm2#L1183)

  Эта function записывает символ в бригаду ведер.

  **Результат:** APR_SUCCESS или error code

  **Форма вызова [`apr_brigade_putc`](../../docs/core_catalog/bindings/seq.lm2#L1183):**

  ```lm2
  seq\apr_util\brigade_putc(input_b input_flush input_ctx input_c)
  ```

  **Реализация C:** [apr_brigade.c:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=ru#line-432)

  Источник: [apr_buckets.h:859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-859) · [Адаптер LMX: seq.lm2:1170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1170) · [apr_buckets.h:867](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-867) · [Адаптер LMX: seq.lm2:1170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1170)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_16d79b2ed9bfbb43).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\brigade_puts`](../../docs/core_catalog/bindings/seq.lm2#L1201)

  Эта function записывает string в бригаду ведер.

  **Результат:** APR_SUCCESS или error code

  **Форма вызова [`apr_brigade_puts`](../../docs/core_catalog/bindings/seq.lm2#L1201):**

  ```lm2
  seq\apr_util\brigade_puts(input_bb input_flush input_ctx input_str)
  ```

  **Реализация C:** [apr_brigade.c:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=ru#line-619)

  Источник: [apr_buckets.h:847](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-847) · [Адаптер LMX: seq.lm2:1188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1188) · [apr_buckets.h:855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-855) · [Адаптер LMX: seq.lm2:1188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1188)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_29fbe6564f9a7346).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\brigade_putstrs`](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_930c0b1f076e2e2e)

  Эта function записывает неопределенное количество string в бригаду ведер. ... string, которые нужно добавить

  **Результат:** APR_SUCCESS или error code

  **Форма вызова `apr_brigade_putstrs`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [apr_brigade.c:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=ru#line-626)

  Источник: [apr_buckets.h:871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-871) · [Описание LMX: platform_extra_apr_util.lmx:164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_apr_util.lmx&lang=ru#line-164) · [apr_buckets.h:879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-879) · [Описание LMX: platform_extra_apr_util.lmx:164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_apr_util.lmx&lang=ru#line-164)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_930c0b1f076e2e2e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\brigade_split`](../../docs/core_catalog/bindings/seq.lm2#L1329)

  Создайте новую бригаду ведер и переместите ведра из хвостовой части существующей бригады в новую бригаду. Ведра от е до последнего ведра (включительно) бригады `b` перемещаются из `b` в возвращаемую бригаду.

  **Результат:** Новая бригада

  **Форма вызова [`apr_brigade_split`](../../docs/core_catalog/bindings/seq.lm2#L1329):**

  ```lm2
  seq\apr_util\brigade_split(input_b input_e)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: обратите внимание, что эта function всегда выделяет новую бригаду, поэтому следует тщательно учитывать потребление memory.

  </details>

  **Реализация C:** [apr_brigade.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=ru#line-98)

  Источник: [apr_buckets.h:702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-702) · [Адаптер LMX: seq.lm2:1319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1319) · [apr_buckets.h:713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-713) · [Адаптер LMX: seq.lm2:1319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1319)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_34b96fa0f5966f6f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\brigade_split_ex`](../../docs/core_catalog/bindings/seq.lm2#L1366)

  Переместите ведра из хвостовой части существующей бригады `b` в бригаду `a.`. Если `a` равен NULL, создается новая бригада. Ведра из `e` в последний ведро (включительно) бригады `b` перемещаются из `b` в возвращаемую бригаду `a.`.

  **Результат:** Бригада поставлена в `a` или новая, если `a` был NULL.

  **Форма вызова [`apr_brigade_split_ex`](../../docs/core_catalog/bindings/seq.lm2#L1366):**

  ```lm2
  seq\apr_util\brigade_split_ex(input_b input_e input_a)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: обратите внимание, что эта function выделяет новую бригаду, если `a` равен NULL, поэтому следует тщательно учитывать потребление memory.

  </details>

  **Реализация C:** [apr_brigade.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=ru#line-71)

  Источник: [apr_buckets.h:683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-683) · [Адаптер LMX: seq.lm2:1352](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1352) · [apr_buckets.h:698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-698) · [Адаптер LMX: seq.lm2:1352](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1352)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_295c5b2a8dee77da).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\brigade_split_line`](../../docs/core_catalog/bindings/seq.lm2#L1347)

  Разделите бригаду, чтобы она представляла одну линию LF.

  **Форма вызова [`apr_brigade_split_line`](../../docs/core_catalog/bindings/seq.lm2#L1347):**

  ```lm2
  seq\apr_util\brigade_split_line(input_bbOut input_bbIn input_block input_maxbytes)
  ```

  **Реализация C:** [apr_brigade.c:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=ru#line-306)

  Источник: [apr_buckets.h:767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-767) · [Адаптер LMX: seq.lm2:1334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1334) · [apr_buckets.h:775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-775) · [Адаптер LMX: seq.lm2:1334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1334)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_af1b891db5d65d5e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\brigade_to_iovec`](../../docs/core_catalog/bindings/seq.lm2#L1437)

  Создайте iovec элементов в bucket_brigade... и верните количество использованных элементов. Это полезно для эффективной записи в файл или в сеть.

  **Форма вызова [`apr_brigade_to_iovec`](../../docs/core_catalog/bindings/seq.lm2#L1437):**

  ```lm2
  seq\apr_util\brigade_to_iovec(input_b input_vec input_nvec)
  ```

  **Реализация C:** [apr_brigade.c:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=ru#line-364)

  Источник: [apr_buckets.h:780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-780) · [Адаптер LMX: seq.lm2:1425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1425) · [apr_buckets.h:789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-789) · [Адаптер LMX: seq.lm2:1425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1425)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_3a9458a92a269002).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\brigade_vprintf`](../../docs/core_catalog/bindings/seq.lm2#L1241)

  Вычислите printf и поместите полученную string в конец бригады сегментов.

  **Результат:** APR_SUCCESS или error code

  **Форма вызова [`apr_brigade_vprintf`](../../docs/core_catalog/bindings/seq.lm2#L1241):**

  ```lm2
  seq\apr_util\brigade_vprintf(input_b input_flush input_ctx input_fmt input_va)
  ```

  **Реализация C:** [apr_brigade.c:687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=ru#line-687)

  Источник: [apr_buckets.h:899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-899) · [Адаптер LMX: seq.lm2:1226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1226) · [apr_buckets.h:909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-909) · [Адаптер LMX: seq.lm2:1226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1226)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_5e6e791eab13941b).

  **По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\brigade_vputstrs`](../../docs/core_catalog/bindings/seq.lm2#L1279)

  Эта function записывает список string в бригаду ведер.

  **Результат:** APR_SUCCESS или error code.

  **Форма вызова [`apr_brigade_vputstrs`](../../docs/core_catalog/bindings/seq.lm2#L1279):**

  ```lm2
  seq\apr_util\brigade_vputstrs(input_b input_flush input_ctx input_va)
  ```

  **Реализация C:** [apr_brigade.c:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=ru#line-399)

  Источник: [apr_buckets.h:792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-792) · [Адаптер LMX: seq.lm2:1266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1266) · [apr_buckets.h:800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-800) · [Адаптер LMX: seq.lm2:1266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1266)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_c258f019b916cec6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\brigade_write`](../../docs/core_catalog/bindings/seq.lm2#L1221)

  Эта function записывает string в бригаду ведер.

  **Результат:** APR_SUCCESS или error code

  **Форма вызова [`apr_brigade_write`](../../docs/core_catalog/bindings/seq.lm2#L1221):**

  ```lm2
  seq\apr_util\brigade_write(input_b input_flush input_ctx input_str input_nbyte)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function apr_brigade_write пытается эффективно обрабатывать сегменты heap. Независимо от объема данных, хранящихся в сегменте heap, сегменты heap имеют фиксированный размер, что способствует их повторному использованию.

  Если предпринята попытка записать string в бригаду, которая уже заканчивается heap, эта function попытается упаковать string в оставшееся пространство в предыдущей heap, прежде чем выделить новую heap.

  Эта function всегда возвращает APR_SUCCESS, если только не передана function сброса, и в этом случае будет возвращено return value function сброса, если оно используется.

  </details>

  **Реализация C:** [apr_brigade.c:439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=ru#line-439)

  Источник: [apr_buckets.h:805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-805) · [Адаптер LMX: seq.lm2:1206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1206) · [apr_buckets.h:828](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-828) · [Адаптер LMX: seq.lm2:1206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1206)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_5e51269f3b37d21a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\brigade_writev`](../../docs/core_catalog/bindings/seq.lm2#L1261)

  Эта function записывает несколько string в бригаду ведер.

  **Результат:** APR_SUCCESS или error code

  **Форма вызова [`apr_brigade_writev`](../../docs/core_catalog/bindings/seq.lm2#L1261):**

  ```lm2
  seq\apr_util\brigade_writev(input_b input_flush input_ctx input_vec input_nvec)
  ```

  **Реализация C:** [apr_brigade.c:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=ru#line-498)

  Источник: [apr_buckets.h:832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-832) · [Адаптер LMX: seq.lm2:1246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1246) · [apr_buckets.h:841](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-841) · [Адаптер LMX: seq.lm2:1246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1246)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_4eb1f1773734938e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

### Типы и операции блоков

| Аргументы | Назначение и использование |
| --- | --- |
| `b`, `list`, `a` | Контейнер выбранного семейства: массив, таблица, очередь, список или brigade. Индексы и операции относятся к этому экземпляру. |
| `b`, `data`, `buf`, `nbyte`, `start`, `length`, `point`, `fd` | Bucket описывает память, файл, mmap, pipe или сокет. Смещение/длина выбирают диапазон, allocator/pool задаёт память и время жизни bucket. |

- [`seq\bucket_alloc`](../../docs/core_catalog/bindings/seq.lm2#L1033)

  Выделите memory для использования сегментами.

  **Форма вызова [`apr_bucket_alloc`](../../docs/core_catalog/bindings/seq.lm2#L1033):**

  ```lm2
  seq\apr_util\bucket_alloc(input_size input_list)
  ```

  **Реализация C:** [apr_buckets_alloc.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_alloc.c&lang=ru#line-156)

  Источник: [apr_buckets.h:978](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-978) · [Адаптер LMX: seq.lm2:1025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1025) · [apr_buckets.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-983) · [Адаптер LMX: seq.lm2:1025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1025)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_eaa38629d5d1b489).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_alloc_aligned_floor`](../../docs/core_catalog/bindings/seq.lm2#L1112)

  Получите выровненный размер, соответствующий запрошенному размеру, но за вычетом накладных расходов allocator, чтобы выделение оставалось в той же границе.

  **Результат:** Соответствующий размер с выравниванием/настилом.

  **Форма вызова [`apr_bucket_alloc_aligned_floor`](../../docs/core_catalog/bindings/seq.lm2#L1112):**

  ```lm2
  seq\apr_util\bucket_alloc_aligned_floor(input_list input_size)
  ```

  **Реализация C:** [apr_buckets_alloc.c:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_alloc.c&lang=ru#line-125)

  Источник: [apr_buckets.h:966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-966) · [Адаптер LMX: seq.lm2:1102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1102) · [apr_buckets.h:974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-974) · [Адаптер LMX: seq.lm2:1102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1102)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_87c12bf88b69b8a5).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_alloc_create`](../../docs/core_catalog/bindings/seq.lm2#L2043)

  Создайте allocator сегментов. Причина, по которой allocator получает свою memory из пула apr_allocator_t, а не из самого пула, заключается в том, что allocator сегментов освобождает большие блоки memory обратно allocator, когда он закончит с ними, тем самым предотвращая рост объема memory, который произошел бы, если бы мы выделили memory из пула.

  **Форма вызова [`apr_bucket_alloc_create`](../../docs/core_catalog/bindings/seq.lm2#L2043):**

  ```lm2
  seq\apr_util\bucket_alloc_create(input_p)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: allocator никогда не должен использоваться более чем одним thread одновременно.

  </details>

  **Реализация C:** [apr_buckets_alloc.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_alloc.c&lang=ru#line-63)

  Источник: [apr_buckets.h:935](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-935) · [Адаптер LMX: seq.lm2:2033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2033) · [apr_buckets.h:948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-948) · [Адаптер LMX: seq.lm2:2033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2033)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_495c547084212257).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_alloc_create_ex`](../../docs/core_catalog/bindings/seq.lm2#L1965)

  Создайте allocator сегментов.

  **Форма вызова [`apr_bucket_alloc_create_ex`](../../docs/core_catalog/bindings/seq.lm2#L1965):**

  ```lm2
  seq\apr_util\bucket_alloc_create_ex(input_allocator)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: allocator никогда не должен использоваться более чем одним thread одновременно.

  </details>

  **Реализация C:** [apr_buckets_alloc.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_alloc.c&lang=ru#line-92)

  Источник: [apr_buckets.h:950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-950) · [Адаптер LMX: seq.lm2:1957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1957) · [apr_buckets.h:958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-958) · [Адаптер LMX: seq.lm2:1957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1957)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_7fcd663738e803ff).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_alloc_destroy`](../../docs/core_catalog/bindings/seq.lm2#L2016)

  Уничтожить allocator сегментов.

  **Форма вызова [`apr_bucket_alloc_destroy`](../../docs/core_catalog/bindings/seq.lm2#L2016):**

  ```lm2
  seq\apr_util\bucket_alloc_destroy(input_list)
  ```

  **Реализация C:** [apr_buckets_alloc.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_alloc.c&lang=ru#line-112)

  Источник: [apr_buckets.h:960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-960) · [Адаптер LMX: seq.lm2:2011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2011) · [apr_buckets.h:964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-964) · [Адаптер LMX: seq.lm2:2011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2011)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_cbe29002b4e8233a).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_copy_notimpl`](../../docs/core_catalog/bindings/seq.lm2#L1662)

  function-заполнитель, которая означает, что function копирования не была реализована для этого сегмента.

  **Результат:** APR_ENOTIMPL

  **Форма вызова [`apr_bucket_copy_notimpl`](../../docs/core_catalog/bindings/seq.lm2#L1662):**

  ```lm2
  seq\apr_util\bucket_copy_notimpl(input_e input_c)
  ```

  **Реализация C:** [apr_buckets.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets.c&lang=ru#line-37)

  Источник: [apr_buckets.h:1152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1152) · [Адаптер LMX: seq.lm2:1653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1653) · [apr_buckets.h:1159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1159) · [Адаптер LMX: seq.lm2:1653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1653)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_465f71e3af48ea5c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_destroy_noop`](../../docs/core_catalog/bindings/seq.lm2#L1952)

  function-заполнитель, которая означает, что для уничтожения этого контейнера не нужно делать ничего особенного. Это касается только сегментов, которые либо не имеют данных (корзины метаданных), либо сегментов, pointer данных которых указывает на что-то, что не является structure, зависящей от type сегмента, как в случае с простыми сегментами, где данные указывают на string, и сегментами канала, где данные указывают непосредственно на apr_file_t.

  **Форма вызова [`apr_bucket_destroy_noop`](../../docs/core_catalog/bindings/seq.lm2#L1952):**

  ```lm2
  seq\apr_util\bucket_destroy_noop(input_data)
  ```

  **Реализация C:** [apr_buckets.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets.c&lang=ru#line-43)

  Источник: [apr_buckets.h:1162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1162) · [Адаптер LMX: seq.lm2:1944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1944) · [apr_buckets.h:1171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1171) · [Адаптер LMX: seq.lm2:1944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1944)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_c8accfc0286e9c2e).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_eos_create`](../../docs/core_catalog/bindings/seq.lm2#L1999)

  Создайте сегмент «Конец stream». Это указывает на то, что из stack фильтров больше не поступает данных. На этом этапе все фильтры должны быть промыты.

  **Результат:** Новый сегмент или NULL, если выделение не удалось.

  **Форма вызова [`apr_bucket_eos_create`](../../docs/core_catalog/bindings/seq.lm2#L1999):**

  ```lm2
  seq\apr_util\bucket_eos_create(input_list)
  ```

  **Реализация C:** [apr_buckets_eos.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_eos.c&lang=ru#line-37)

  Источник: [apr_buckets.h:1337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1337) · [Адаптер LMX: seq.lm2:1991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1991) · [apr_buckets.h:1343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1343) · [Адаптер LMX: seq.lm2:1991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1991)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_b809c9baf30197b2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_eos_make`](../../docs/core_catalog/bindings/seq.lm2#L1978)

  Сделайте так, чтобы ведро перешло в ведро EOS. Это указывает на то, что из stack фильтров больше не поступает данных. На этом этапе все фильтры должны быть промыты.

  **Результат:** Новый сегмент или NULL, если выделение не удалось.

  **Форма вызова [`apr_bucket_eos_make`](../../docs/core_catalog/bindings/seq.lm2#L1978):**

  ```lm2
  seq\apr_util\bucket_eos_make(input_b)
  ```

  <a id="worked-capi_e6f00a40ef700cb3"></a>
  **Пример на LMX · `apr_bucket_eos_make`**

  Сохраним адрес, возвращённый `bucket_eos_make`, и проверим его перед обращением к данным.

  ```lm2
  @seq\apr_util\apr_bucket: address := seq\apr_util\bucket_eos_make(b)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [apr_buckets_eos.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_eos.c&lang=ru#line-27)

  Источник: [apr_buckets.h:1345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1345) · [Адаптер LMX: seq.lm2:1970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1970) · [apr_buckets.h:1352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1352) · [Адаптер LMX: seq.lm2:1970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1970)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_e6f00a40ef700cb3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_file_create`](../../docs/core_catalog/bindings/seq.lm2#L1686)

  Создайте корзину, ссылаясь на файл. Если файл усечен так, что сегмент файла, на который ссылается корзина, больше не существует, попытка чтения из корзины завершится неудачей с APR_EOF. apr_brigade_insert_file() , как правило, следует использовать для вставки файлов в бригады, поскольку эта function может правильно обрабатывать большие проблемы с файлами.

  **Результат:** Новый сегмент или NULL, если выделение не удалось.

  **Форма вызова [`apr_bucket_file_create`](../../docs/core_catalog/bindings/seq.lm2#L1686):**

  ```lm2
  seq\apr_util\bucket_file_create(input_fd input_offset input_len input_p input_list)
  ```

  **Реализация C:** [apr_buckets_file.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_file.c&lang=ru#line-174)

  Источник: [apr_buckets.h:1537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1537) · [Адаптер LMX: seq.lm2:1667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1667) · [apr_buckets.h:1553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1553) · [Адаптер LMX: seq.lm2:1667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1667)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_0ef445fe02ca12a5).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_file_enable_mmap`](../../docs/core_catalog/bindings/seq.lm2#L1513)

  Включить или отключить отображение memory для корзины FILE (по умолчанию включено)

  **Результат:** APR_SUCCESS в обычном режиме или error code, если операция не удалась.

  **Форма вызова [`apr_bucket_file_enable_mmap`](../../docs/core_catalog/bindings/seq.lm2#L1513):**

  ```lm2
  seq\apr_util\bucket_file_enable_mmap(input_b input_enabled)
  ```

  **Реализация C:** [apr_buckets_file.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_file.c&lang=ru#line-187)

  Источник: [apr_buckets.h:1573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1573) · [Адаптер LMX: seq.lm2:1504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1504) · [apr_buckets.h:1579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1579) · [Адаптер LMX: seq.lm2:1504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1504)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_958f6e27605bd115).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_file_make`](../../docs/core_catalog/bindings/seq.lm2#L1568)

  Сделать ведро, переданное в ведре, ссылкой на файл

  **Результат:** Новый сегмент или NULL, если выделение не удалось.

  **Форма вызова [`apr_bucket_file_make`](../../docs/core_catalog/bindings/seq.lm2#L1568):**

  ```lm2
  seq\apr_util\bucket_file_make(input_b input_fd input_offset input_len input_p)
  ```

  **Реализация C:** [apr_buckets_file.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_file.c&lang=ru#line-154)

  Источник: [apr_buckets.h:1559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1559) · [Адаптер LMX: seq.lm2:1552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1552) · [apr_buckets.h:1569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1569) · [Адаптер LMX: seq.lm2:1552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1552)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_8857cc632d12dd5e).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_flush_create`](../../docs/core_catalog/bindings/seq.lm2#L2007)

  Создайте сливное ведро. Это указывает на то, что фильтры должны очистить свои данные. Нет никакой гарантии, что его смоют, но это лучшее, что мы можем сделать.

  **Результат:** Новый сегмент или NULL, если выделение не удалось.

  **Форма вызова [`apr_bucket_flush_create`](../../docs/core_catalog/bindings/seq.lm2#L2007):**

  ```lm2
  seq\apr_util\bucket_flush_create(input_list)
  ```

  **Реализация C:** [apr_buckets_flush.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_flush.c&lang=ru#line-37)

  Источник: [apr_buckets.h:1354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1354) · [Адаптер LMX: seq.lm2:1991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1991) · [apr_buckets.h:1361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1361) · [Адаптер LMX: seq.lm2:1991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1991)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_16b38b973d744f16).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_flush_make`](../../docs/core_catalog/bindings/seq.lm2#L1986)

  Сделайте так, чтобы ведро перешло в ведро FLUSH. Это указывает на то, что фильтры должны очистить свои данные. Нет никакой гарантии, что его смоют, но это лучшее, что мы можем сделать.

  **Результат:** Новый сегмент или NULL, если выделение не удалось.

  **Форма вызова [`apr_bucket_flush_make`](../../docs/core_catalog/bindings/seq.lm2#L1986):**

  ```lm2
  seq\apr_util\bucket_flush_make(input_b)
  ```

  **Реализация C:** [apr_buckets_flush.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_flush.c&lang=ru#line-27)

  Источник: [apr_buckets.h:1363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1363) · [Адаптер LMX: seq.lm2:1970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1970) · [apr_buckets.h:1370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1370) · [Адаптер LMX: seq.lm2:1970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1970)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_c852c4c74faf88dd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_free`](../../docs/core_catalog/bindings/seq.lm2#L1914)

  Свободная memory, ранее выделенная с помощью apr_bucket_alloc().

  **Форма вызова [`apr_bucket_free`](../../docs/core_catalog/bindings/seq.lm2#L1914):**

  ```lm2
  seq\apr_util\bucket_free(input_block)
  ```

  **Реализация C:** [apr_buckets_alloc.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_alloc.c&lang=ru#line-221)

  Источник: [apr_buckets.h:985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-985) · [Адаптер LMX: seq.lm2:1909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1909) · [apr_buckets.h:989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-989) · [Адаптер LMX: seq.lm2:1909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1909)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_bd5c5da21d4da640).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_immortal_create`](../../docs/core_catalog/bindings/seq.lm2#L1070)

  Создайте сегмент, относящийся к долгоживущим данным.

  **Результат:** Новый сегмент или NULL, если выделение не удалось.

  **Форма вызова [`apr_bucket_immortal_create`](../../docs/core_catalog/bindings/seq.lm2#L1070):**

  ```lm2
  seq\apr_util\bucket_immortal_create(input_buf input_nbyte input_list)
  ```

  **Реализация C:** [apr_buckets_simple.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_simple.c&lang=ru#line-68)

  Источник: [apr_buckets.h:1372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1372) · [Адаптер LMX: seq.lm2:1059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1059) · [apr_buckets.h:1379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1379) · [Адаптер LMX: seq.lm2:1059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1059)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_d4bf645cd002b30f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_immortal_make`](../../docs/core_catalog/bindings/seq.lm2#L1453)

  Сделайте так, чтобы сегмент, передаваемый в контейнере, ссылался на долгоживущие данные.

  **Результат:** Новый сегмент или NULL, если выделение не удалось.

  **Форма вызова [`apr_bucket_immortal_make`](../../docs/core_catalog/bindings/seq.lm2#L1453):**

  ```lm2
  seq\apr_util\bucket_immortal_make(input_b input_buf input_nbyte)
  ```

  **Реализация C:** [apr_buckets_simple.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_simple.c&lang=ru#line-56)

  Источник: [apr_buckets.h:1383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1383) · [Адаптер LMX: seq.lm2:1442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1442) · [apr_buckets.h:1390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1390) · [Адаптер LMX: seq.lm2:1442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1442)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_4559eed0add1a882).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_mmap_create`](../../docs/core_catalog/bindings/seq.lm2#L1718)

  Создайте сегмент, ссылающийся на memory, обработанную mmap().

  **Результат:** Новый сегмент или NULL, если выделение не удалось.

  **Форма вызова [`apr_bucket_mmap_create`](../../docs/core_catalog/bindings/seq.lm2#L1718):**

  ```lm2
  seq\apr_util\bucket_mmap_create(input_mm input_start input_length input_list)
  ```

  **Реализация C:** [apr_buckets_mmap.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_mmap.c&lang=ru#line-90)

  Источник: [apr_buckets.h:1474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1474) · [Адаптер LMX: seq.lm2:1705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1705) · [apr_buckets.h:1483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1483) · [Адаптер LMX: seq.lm2:1705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1705)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_fa53ccef35c61dcb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_mmap_make`](../../docs/core_catalog/bindings/seq.lm2#L1586)

  Сделайте так, чтобы ведро, переданное в ведро, ссылалось на файл MMAP.

  **Результат:** Новый сегмент или NULL, если выделение не удалось.

  **Форма вызова [`apr_bucket_mmap_make`](../../docs/core_catalog/bindings/seq.lm2#L1586):**

  ```lm2
  seq\apr_util\bucket_mmap_make(input_b input_mm input_start input_length)
  ```

  **Реализация C:** [apr_buckets_mmap.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_mmap.c&lang=ru#line-71)

  Источник: [apr_buckets.h:1488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1488) · [Адаптер LMX: seq.lm2:1573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1573) · [apr_buckets.h:1497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1497) · [Адаптер LMX: seq.lm2:1573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1573)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_85dce27e290cab57).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_pipe_create`](../../docs/core_catalog/bindings/seq.lm2#L1700)

  Создайте ведро, ссылаясь на трубу.

  **Результат:** Новый сегмент или NULL, если выделение не удалось.

  **Форма вызова [`apr_bucket_pipe_create`](../../docs/core_catalog/bindings/seq.lm2#L1700):**

  ```lm2
  seq\apr_util\bucket_pipe_create(input_thispipe input_list)
  ```

  **Реализация C:** [apr_buckets_pipe.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_pipe.c&lang=ru#line-101)

  Источник: [apr_buckets.h:1519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1519) · [Адаптер LMX: seq.lm2:1691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1691) · [apr_buckets.h:1525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1525) · [Адаптер LMX: seq.lm2:1691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1691)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_c6d57eff7fad9ada).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_pipe_make`](../../docs/core_catalog/bindings/seq.lm2#L1547)

  Сделать ведро, переданное в ведре, ссылкой на трубу

  **Результат:** Новый сегмент или NULL, если выделение не удалось.

  **Форма вызова [`apr_bucket_pipe_make`](../../docs/core_catalog/bindings/seq.lm2#L1547):**

  ```lm2
  seq\apr_util\bucket_pipe_make(input_b input_thispipe)
  ```

  **Реализация C:** [apr_buckets_pipe.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_pipe.c&lang=ru#line-78)

  Источник: [apr_buckets.h:1528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1528) · [Адаптер LMX: seq.lm2:1538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1538) · [apr_buckets.h:1534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1534) · [Адаптер LMX: seq.lm2:1538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1538)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_8f805a9c42a84db8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_setaside_noop`](../../docs/core_catalog/bindings/seq.lm2#L1602)

  Эта function просто возвращает APR_SUCCESS, чтобы указать, что сегмент не требует, чтобы что-либо происходило для его function setaside(). Это подходит для сегментов с данными "immortal" — данные будут жить как минимум столько же, сколько и сегмент.

  **Результат:** APR_SUCCESS

  **Форма вызова [`apr_bucket_setaside_noop`](../../docs/core_catalog/bindings/seq.lm2#L1602):**

  ```lm2
  seq\apr_util\bucket_setaside_noop(input_data input_pool)
  ```

  **Реализация C:** [apr_buckets.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets.c&lang=ru#line-19)

  Источник: [apr_buckets.h:1120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1120) · [Адаптер LMX: seq.lm2:1591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1591) · [apr_buckets.h:1129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1129) · [Адаптер LMX: seq.lm2:1591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1591)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_b3ee05dd7b792069).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_setaside_notimpl`](../../docs/core_catalog/bindings/seq.lm2#L1610)

  function-заполнитель, которая означает, что function setaside не была реализована для этого сегмента.

  **Результат:** APR_ENOTIMPL

  **Форма вызова [`apr_bucket_setaside_notimpl`](../../docs/core_catalog/bindings/seq.lm2#L1610):**

  ```lm2
  seq\apr_util\bucket_setaside_notimpl(input_data input_pool)
  ```

  **Реализация C:** [apr_buckets.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets.c&lang=ru#line-25)

  Источник: [apr_buckets.h:1132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1132) · [Адаптер LMX: seq.lm2:1591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1591) · [apr_buckets.h:1139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1139) · [Адаптер LMX: seq.lm2:1591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1591)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_ce9b04c2a1a50a02).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_shared_copy`](../../docs/core_catalog/bindings/seq.lm2#L1639)

  Скопируйте сегмент с пересчетом, увеличивая reference count. Большинство type сегментов с reference count смогут использовать эту function в качестве function копирования без какой-либо дополнительной обработки, специфичной для type.

  **Результат:** APR_ENOMEM, если выделение не удалось; или APR_SUCCESS

  **Форма вызова [`apr_bucket_shared_copy`](../../docs/core_catalog/bindings/seq.lm2#L1639):**

  ```lm2
  seq\apr_util\bucket_shared_copy(input_a input_b)
  ```

  **Реализация C:** [apr_buckets_refcount.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_refcount.c&lang=ru#line-33)

  Источник: [apr_buckets.h:1312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1312) · [Адаптер LMX: seq.lm2:1629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1629) · [apr_buckets.h:1321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1321) · [Адаптер LMX: seq.lm2:1629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1629)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_5faa19b502e2fb9e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_shared_destroy`](../../docs/core_catalog/bindings/seq.lm2#L1940)

  Уменьшите счетчик ссылок данных в сегменте. Эту function следует вызывать только function уничтожения сегментов конкретного type.

  **Результат:** TRUE или FALSE; TRUE , если reference count теперь равен нулю, что указывает на то, что сам общий ресурс может быть уничтожен вызывающим объектом.

  **Форма вызова [`apr_bucket_shared_destroy`](../../docs/core_catalog/bindings/seq.lm2#L1940):**

  ```lm2
  seq\apr_util\bucket_shared_destroy(input_data)
  ```

  **Реализация C:** [apr_buckets_refcount.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_refcount.c&lang=ru#line-44)

  Источник: [apr_buckets.h:1288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1288) · [Адаптер LMX: seq.lm2:1931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1931) · [apr_buckets.h:1296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1296) · [Адаптер LMX: seq.lm2:1931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1931)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_a5966b2f9444a8d4).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_shared_make`](../../docs/core_catalog/bindings/seq.lm2#L1533)

  Инициализируйте сегмент, содержащий данные с подсчетом ссылок, которые могут быть разделены. Вызывающая сторона должна выделить сегмент, если необходимо, и инициализировать его field, зависящие от type, а также выделить и инициализировать свою собственную частную structure данных. Эту function следует вызывать только function создания сегментов конкретного type.

  **Результат:** Новый сегмент или NULL, если выделение не удалось.

  **Форма вызова [`apr_bucket_shared_make`](../../docs/core_catalog/bindings/seq.lm2#L1533):**

  ```lm2
  seq\apr_util\bucket_shared_make(input_b input_data input_start input_length)
  ```

  **Реализация C:** [apr_buckets_refcount.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_refcount.c&lang=ru#line-51)

  Источник: [apr_buckets.h:1270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1270) · [Адаптер LMX: seq.lm2:1518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1518) · [apr_buckets.h:1284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1284) · [Адаптер LMX: seq.lm2:1518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1518)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_c55598af80105969).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_shared_split`](../../docs/core_catalog/bindings/seq.lm2#L1128)

  Разделите сегмент на две части в заданной точке и настройте счетчик ссылок на базовые данные. Большинство type сегментов подсчета ссылок смогут использовать эту function в качестве function разделения без какой-либо дополнительной обработки, специфичной для type.

  **Результат:** APR_EINVAL, если точка не находится внутри сегмента; APR_ENOMEM, если выделение не удалось; или APR_SUCCESS

  **Форма вызова [`apr_bucket_shared_split`](../../docs/core_catalog/bindings/seq.lm2#L1128):**

  ```lm2
  seq\apr_util\bucket_shared_split(input_b input_point)
  ```

  **Реализация C:** [apr_buckets_refcount.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_refcount.c&lang=ru#line-19)

  Источник: [apr_buckets.h:1298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1298) · [Адаптер LMX: seq.lm2:1117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1117) · [apr_buckets.h:1309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1309) · [Адаптер LMX: seq.lm2:1117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1117)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_e939898eca2903cd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_simple_copy`](../../docs/core_catalog/bindings/seq.lm2#L1649)

  Скопируйте простое ведро. Большинство сегментов без подсчета ссылок, которые допускают множественные ссылки на один и тот же блок данных (например, временные и бессмертные), будут использовать это в качестве function копирования без какой-либо дополнительной обработки, зависящей от type.

  **Результат:** APR_ENOMEM, если выделение не удалось; или APR_SUCCESS

  **Форма вызова [`apr_bucket_simple_copy`](../../docs/core_catalog/bindings/seq.lm2#L1649):**

  ```lm2
  seq\apr_util\bucket_simple_copy(input_a input_b)
  ```

  **Реализация C:** [apr_buckets_simple.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_simple.c&lang=ru#line-19)

  Источник: [apr_buckets.h:1254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1254) · [Адаптер LMX: seq.lm2:1629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1629) · [apr_buckets.h:1264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1264) · [Адаптер LMX: seq.lm2:1629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1629)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_fa64cb98902e85f4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_simple_split`](../../docs/core_catalog/bindings/seq.lm2#L1138)

  Разделите простое ведро на две части в заданной точке. Большинство сегментов без reference count, которые допускают множественные ссылки на один и тот же блок данных (например, временные и бессмертные), будут использовать это в качестве function разделения без какой-либо дополнительной обработки, зависящей от type.

  **Результат:** APR_EINVAL, если точка не находится внутри сегмента; APR_ENOMEM, если выделение не удалось; или APR_SUCCESS

  **Форма вызова [`apr_bucket_simple_split`](../../docs/core_catalog/bindings/seq.lm2#L1138):**

  ```lm2
  seq\apr_util\bucket_simple_split(input_b input_point)
  ```

  **Реализация C:** [apr_buckets_simple.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_simple.c&lang=ru#line-28)

  Источник: [apr_buckets.h:1240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1240) · [Адаптер LMX: seq.lm2:1117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1117) · [apr_buckets.h:1251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1251) · [Адаптер LMX: seq.lm2:1117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1117)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_1f341daac9b324bb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_socket_create`](../../docs/core_catalog/bindings/seq.lm2#L1857)

  Создайте корзину, ссылаясь на socket.

  **Результат:** Новый сегмент или NULL, если выделение не удалось.

  **Форма вызова [`apr_bucket_socket_create`](../../docs/core_catalog/bindings/seq.lm2#L1857):**

  ```lm2
  seq\apr_util\bucket_socket_create(input_thissock input_list)
  ```

  **Реализация C:** [apr_buckets_socket.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_socket.c&lang=ru#line-96)

  Источник: [apr_buckets.h:1502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1502) · [Адаптер LMX: seq.lm2:1848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1848) · [apr_buckets.h:1508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1508) · [Адаптер LMX: seq.lm2:1848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1848)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_d1cf72281c1fbb59).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_socket_make`](../../docs/core_catalog/bindings/seq.lm2#L1624)

  Сделайте так, чтобы ведро, переданное в ведро, ссылалось на socket

  **Результат:** Новый сегмент или NULL, если выделение не удалось.

  **Форма вызова [`apr_bucket_socket_make`](../../docs/core_catalog/bindings/seq.lm2#L1624):**

  ```lm2
  seq\apr_util\bucket_socket_make(input_b input_thissock)
  ```

  **Реализация C:** [apr_buckets_socket.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_socket.c&lang=ru#line-78)

  Источник: [apr_buckets.h:1510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1510) · [Адаптер LMX: seq.lm2:1615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1615) · [apr_buckets.h:1516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1516) · [Адаптер LMX: seq.lm2:1615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1615)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_d462d986c1b01e75).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_split_notimpl`](../../docs/core_catalog/bindings/seq.lm2#L1165)

  function-заполнитель, которая означает, что function разделения не была реализована для этого сегмента.

  **Результат:** APR_ENOTIMPL

  **Форма вызова [`apr_bucket_split_notimpl`](../../docs/core_catalog/bindings/seq.lm2#L1165):**

  ```lm2
  seq\apr_util\bucket_split_notimpl(input_data input_point)
  ```

  **Реализация C:** [apr_buckets.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets.c&lang=ru#line-31)

  Источник: [apr_buckets.h:1142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1142) · [Адаптер LMX: seq.lm2:1156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1156) · [apr_buckets.h:1149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1149) · [Адаптер LMX: seq.lm2:1156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1156)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_817c715a5d5d94b8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_transient_create`](../../docs/core_catalog/bindings/seq.lm2#L1079)

  Создайте сегмент, ссылаясь на данные в stack.

  **Результат:** Новый сегмент или NULL, если выделение не удалось.

  **Форма вызова [`apr_bucket_transient_create`](../../docs/core_catalog/bindings/seq.lm2#L1079):**

  ```lm2
  seq\apr_util\bucket_transient_create(input_buf input_nbyte input_list)
  ```

  **Реализация C:** [apr_buckets_simple.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_simple.c&lang=ru#line-109)

  Источник: [apr_buckets.h:1394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1394) · [Адаптер LMX: seq.lm2:1059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1059) · [apr_buckets.h:1401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1401) · [Адаптер LMX: seq.lm2:1059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1059)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_335ccf2dc8107726).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_transient_make`](../../docs/core_catalog/bindings/seq.lm2#L1462)

  Сделайте так, чтобы ведро, переданное в ведро, ссылалось на данные stack

  **Результат:** Новый сегмент или NULL, если выделение не удалось.

  **Форма вызова [`apr_bucket_transient_make`](../../docs/core_catalog/bindings/seq.lm2#L1462):**

  ```lm2
  seq\apr_util\bucket_transient_make(input_b input_buf input_nbyte)
  ```

  **Реализация C:** [apr_buckets_simple.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_simple.c&lang=ru#line-98)

  Источник: [apr_buckets.h:1405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1405) · [Адаптер LMX: seq.lm2:1442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1442) · [apr_buckets.h:1412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1412) · [Адаптер LMX: seq.lm2:1442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1442)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_69ec586bff4816db).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

### Численный помощник

| Аргументы | Назначение и использование |
| --- | --- |
| `s`, `z` | В kf_gammap s — параметр формы, z — верхний предел интегрирования регуляризованной нижней неполной гамма-функции P(s, z). |

- [`seq\kf_gammap`](../../docs/core_catalog/bindings/seq.lm2#L2607)

  **Форма вызова [`kf_gammap`](../../docs/core_catalog/bindings/seq.lm2#L2607):**

  ```lm2
  seq\klib\kf_gammap(input_s input_z)
  ```

  <a id="worked-capi_488079c8de741d53"></a>
  **Пример на LMX · `kf_gammap`**

  Измерим отклонение результата `kf_gammap` от опорного значения `reference`.

  ```lm2
  double: observed := seq\klib\kf_gammap(s z)
  double: difference := observed - reference
  ```

  Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

  **Реализация C:** [kmath.c:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.c&lang=ru#line-364)

  Источник: [kmath.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.h&lang=ru#line-30) · [Адаптер LMX: seq.lm2:2600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2600)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_488079c8de741d53).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

[Все группы операторов](../operators.ru.md) · [Последовательности](seq.ru.md)
