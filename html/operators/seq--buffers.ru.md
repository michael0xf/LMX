# Буферы и потоковые блоки

Буферы и потоковые блоки — библиотеки Apache APR-util и klib.

[Все группы операторов](../operators.ru.md) · [Последовательности](seq.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `seq`.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| klib | [Справка](../../docs/core_catalog/bindings/base_klib.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_klib.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/seq.lm2#L2471) | Контейнеры, хеш-таблицы, строки, сортировка и численные утилиты. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/seq.lm2#L807) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |

<a id="purpose-buffers"></a>
## Буферы и потоковые блоки

APR brigade связывает последовательность buckets. Bucket может представлять память, файл или поток; разбиение и копирование меняют структуру передачи, а flatten собирает доступные байты в один буфер.

### Последовательности блоков

| Аргументы | Назначение и использование |
| --- | --- |
| `b`, `bb`, `a`, `list` | Контейнер выбранного семейства: массив, таблица, очередь, список или brigade. Индексы и операции относятся к этому экземпляру. |
| `b`, `bb`, `len`, `e`, `bbIn`, `bbOut`, `point`, `after_point` | Brigade и bucket, граница разбиения или диапазон чтения. Maxbytes ограничивает передаваемые байты, block выбирает ожидание данных. |
| `flush`, `ctx`, `str`, `vec`, `nvec`, `fmt`, `varargs`, `va` | Данные для brigade, массив буферов или форматированный текст. Flush вызывается с ctx при необходимости вывести накопленные buckets. |

- [`seq\brigade_cleanup`](../../docs/core_catalog/bindings/seq.lm2#L1919)

  опустошить целую бригаду ведер. Это включает в себя уничтожение всех сегментов в списке задач бригады. Это похоже на apr_brigade_destroy(), за исключением того, что он не отменяет регистрацию function очистки пула бригады. Обычно вам следует использовать apr_brigade_destroy(). Эта function может быть полезна в ситуациях, когда у вас есть одна бригада, которую вы хотите использовать повторно много раз, уничтожая все сегменты в бригаде и добавляя в нее новые сегменты позже.

  **Форма вызова [`apr_brigade_cleanup`](../../docs/core_catalog/bindings/seq.lm2#L1919):**

  ```lm2
  seq\apr_util\brigade_cleanup(input_data)
  ```

  **Реализация C:** [apr_brigade.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=ru#line-37)

  Источник: [apr_buckets.h:670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-670) · [LMX adapter: seq.lm2:1910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1910) · [apr_buckets.h:681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-681) · [LMX adapter: seq.lm2:1910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1910)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_189a4962e07b8dbe).

  <a id="reading-method-capi_189a4962e07b8dbe"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`seq\brigade_create`](../../docs/core_catalog/bindings/seq.lm2#L1727)

  Создайте новую бригаду ведер. Ковшовая бригада изначально пуста.

  **Результат:** Бригада пустых ведер

  **Форма вызова [`apr_brigade_create`](../../docs/core_catalog/bindings/seq.lm2#L1727):**

  ```lm2
  seq\apr_util\brigade_create(input_p input_list)
  ```

  **Реализация C:** [apr_brigade.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=ru#line-56)

  Источник: [apr_buckets.h:653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-653) · [LMX adapter: seq.lm2:1717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1717) · [apr_buckets.h:660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-660) · [LMX adapter: seq.lm2:1717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1717)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_0617cc82c392d856).

  <a id="reading-method-capi_0617cc82c392d856"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`seq\brigade_destroy`](../../docs/core_catalog/bindings/seq.lm2#L2020)

  уничтожить целую бригаду ведер. Это включает в себя уничтожение всех сегментов в списке задач бригады.

  **Форма вызова [`apr_brigade_destroy`](../../docs/core_catalog/bindings/seq.lm2#L2020):**

  ```lm2
  seq\apr_util\brigade_destroy(input_b)
  ```

  **Реализация C:** [apr_brigade.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=ru#line-50)

  Источник: [apr_buckets.h:663](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-663) · [LMX adapter: seq.lm2:2013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2013) · [apr_buckets.h:668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-668) · [LMX adapter: seq.lm2:2013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2013)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_447e3fcca0986361).

  <a id="reading-method-capi_447e3fcca0986361"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`seq\brigade_flatten`](../../docs/core_catalog/bindings/seq.lm2#L1397)

  Возьмите бригаду ведра и сохраните данные в плоском char*.

  **Форма вызова [`apr_brigade_flatten`](../../docs/core_catalog/bindings/seq.lm2#L1397):**

  ```lm2
  seq\apr_util\brigade_flatten(input_bb input_c input_len)
  ```

  **Реализация C:** [apr_brigade.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=ru#line-223)

  Источник: [apr_buckets.h:744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-744) · [LMX adapter: seq.lm2:1386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1386) · [apr_buckets.h:751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-751) · [LMX adapter: seq.lm2:1386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1386)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_2e491dc485252c07).

  <a id="reading-method-capi_2e491dc485252c07"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`seq\brigade_insert_file`](../../docs/core_catalog/bindings/seq.lm2#L1381)

  Служебная function для вставки файла (или сегмента файла) в конец бригады. Файл разбивается на несколько сегментов, если он превышает максимальный размер, который может быть представлен одним блоком.

  **Результат:** последнее ведро вставлено

  **Форма вызова [`apr_brigade_insert_file`](../../docs/core_catalog/bindings/seq.lm2#L1381):**

  ```lm2
  seq\apr_util\brigade_insert_file(input_bb input_f input_start input_len input_p)
  ```

  **Реализация C:** [apr_brigade.c:717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=ru#line-717)

  Источник: [apr_buckets.h:914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-914) · [LMX adapter: seq.lm2:1366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1366) · [apr_buckets.h:926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-926) · [LMX adapter: seq.lm2:1366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1366)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_1bc42ae65b22cf34).

  <a id="reading-method-capi_1bc42ae65b22cf34"></a>

  [По теме: Как path, file handle и filesystem связывают имя с хранилищем](../read.html?doc=html/reading/files-paths.ru.md&lang=ru)

- [`seq\brigade_length`](../../docs/core_catalog/bindings/seq.lm2#L1310)

  Возвращает общую длину бригады.

  **Форма вызова [`apr_brigade_length`](../../docs/core_catalog/bindings/seq.lm2#L1310):**

  ```lm2
  seq\apr_util\brigade_length(input_bb input_read_all input_length)
  ```

  <a id="worked-capi_94d289b68256a79d"></a>
  **Пример на LMX · `apr_brigade_length`**

  Вызовем `brigade_length` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  observed :seq\apr_util\apr_status_t seq\apr_util\brigade_length(bb read_all length)
  matched :int (observed = expectedStatus)
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  **Реализация C:** [apr_brigade.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=ru#line-190)

  Источник: [apr_buckets.h:732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-732) · [LMX adapter: seq.lm2:1299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1299) · [apr_buckets.h:740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-740) · [LMX adapter: seq.lm2:1299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1299)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_94d289b68256a79d).

  <a id="reading-method-capi_94d289b68256a79d"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`seq\brigade_partition`](../../docs/core_catalog/bindings/seq.lm2#L1294)

  Разделить бригаду сегментов по заданному offset (в byte от начала бригады). Это полезно, когда фильтр хочет использовать известные диапазоны byte из бригады; диапазоны могут даже перекрываться. если возвращается APR_INCOMPLETE, `after_point` будет установлен в качестве часового бригады.

  **Результат:** APR_SUCCESS при успехе, APR_INCOMPLETE, если содержимое бригады было короче `point`, или error code.

  **Форма вызова [`apr_brigade_partition`](../../docs/core_catalog/bindings/seq.lm2#L1294):**

  ```lm2
  seq\apr_util\brigade_partition(input_b input_point input_after_point)
  ```

  **Реализация C:** [apr_brigade.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=ru#line-104)

  Источник: [apr_buckets.h:716](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-716) · [LMX adapter: seq.lm2:1280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1280) · [apr_buckets.h:728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-728) · [LMX adapter: seq.lm2:1280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1280)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_eef131b778bbf9bd).

  <a id="reading-method-capi_eef131b778bbf9bd"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`seq\brigade_pflatten`](../../docs/core_catalog/bindings/seq.lm2#L1414)

  Создает выделенную пулом string, представляющую бригаду с плоским сегментом.

  **Форма вызова [`apr_brigade_pflatten`](../../docs/core_catalog/bindings/seq.lm2#L1414):**

  ```lm2
  seq\apr_util\brigade_pflatten(input_bb input_c input_len input_pool)
  ```

  **Реализация C:** [apr_brigade.c:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=ru#line-270)

  Источник: [apr_buckets.h:755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-755) · [LMX adapter: seq.lm2:1402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1402) · [apr_buckets.h:762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-762) · [LMX adapter: seq.lm2:1402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1402)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_4017f4a198db6b8e).

  <a id="reading-method-capi_4017f4a198db6b8e"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`seq\brigade_printf`](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_14bed5b213762021)

  Вычислите printf и поместите полученную string в конец бригады сегментов. ... argument для заполнения format

  **Результат:** APR_SUCCESS или error code

  **Форма вызова `apr_brigade_printf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [apr_brigade.c:639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=ru#line-639)

  Источник: [apr_buckets.h:883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-883) · [Описание LMX: platform_extra_apr_util.lmx:161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_apr_util.lmx&lang=ru#line-161) · [apr_buckets.h:893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-893) · [Описание LMX: platform_extra_apr_util.lmx:161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_apr_util.lmx&lang=ru#line-161)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_14bed5b213762021).

  <a id="reading-method-capi_14bed5b213762021"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`seq\brigade_putc`](../../docs/core_catalog/bindings/seq.lm2#L1179)

  Эта function записывает символ в бригаду ведер.

  **Результат:** APR_SUCCESS или error code

  **Форма вызова [`apr_brigade_putc`](../../docs/core_catalog/bindings/seq.lm2#L1179):**

  ```lm2
  seq\apr_util\brigade_putc(input_b input_flush input_ctx input_c)
  ```

  **Реализация C:** [apr_brigade.c:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=ru#line-432)

  Источник: [apr_buckets.h:859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-859) · [LMX adapter: seq.lm2:1166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1166) · [apr_buckets.h:867](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-867) · [LMX adapter: seq.lm2:1166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1166)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_16d79b2ed9bfbb43).

  <a id="reading-method-capi_16d79b2ed9bfbb43"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`seq\brigade_puts`](../../docs/core_catalog/bindings/seq.lm2#L1197)

  Эта function записывает string в бригаду ведер.

  **Результат:** APR_SUCCESS или error code

  **Форма вызова [`apr_brigade_puts`](../../docs/core_catalog/bindings/seq.lm2#L1197):**

  ```lm2
  seq\apr_util\brigade_puts(input_bb input_flush input_ctx input_str)
  ```

  **Реализация C:** [apr_brigade.c:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=ru#line-619)

  Источник: [apr_buckets.h:847](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-847) · [LMX adapter: seq.lm2:1184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1184) · [apr_buckets.h:855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-855) · [LMX adapter: seq.lm2:1184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1184)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_29fbe6564f9a7346).

  <a id="reading-method-capi_29fbe6564f9a7346"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`seq\brigade_putstrs`](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_930c0b1f076e2e2e)

  Эта function записывает неопределенное количество string в бригаду ведер. ... string, которые нужно добавить

  **Результат:** APR_SUCCESS или error code

  **Форма вызова `apr_brigade_putstrs`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [apr_brigade.c:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=ru#line-626)

  Источник: [apr_buckets.h:871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-871) · [Описание LMX: platform_extra_apr_util.lmx:164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_apr_util.lmx&lang=ru#line-164) · [apr_buckets.h:879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-879) · [Описание LMX: platform_extra_apr_util.lmx:164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_apr_util.lmx&lang=ru#line-164)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_930c0b1f076e2e2e).

  <a id="reading-method-capi_930c0b1f076e2e2e"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`seq\brigade_split`](../../docs/core_catalog/bindings/seq.lm2#L1325)

  Создайте новую бригаду ведер и переместите ведра из хвостовой части существующей бригады в новую бригаду. Ведра от е до последнего ведра (включительно) бригады `b` перемещаются из `b` в возвращаемую бригаду.

  **Результат:** Новая бригада

  **Форма вызова [`apr_brigade_split`](../../docs/core_catalog/bindings/seq.lm2#L1325):**

  ```lm2
  seq\apr_util\brigade_split(input_b input_e)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: обратите внимание, что эта function всегда выделяет новую бригаду, поэтому следует тщательно учитывать потребление memory.

  </details>

  **Реализация C:** [apr_brigade.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=ru#line-98)

  Источник: [apr_buckets.h:702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-702) · [LMX adapter: seq.lm2:1315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1315) · [apr_buckets.h:713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-713) · [LMX adapter: seq.lm2:1315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1315)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_34b96fa0f5966f6f).

  <a id="reading-method-capi_34b96fa0f5966f6f"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`seq\brigade_split_ex`](../../docs/core_catalog/bindings/seq.lm2#L1361)

  Переместите ведра из хвостовой части существующей бригады `b` в бригаду `a.`. Если `a` равен NULL, создается новая бригада. Ведра из `e` в последний ведро (включительно) бригады `b` перемещаются из `b` в возвращаемую бригаду `a.`.

  **Результат:** Бригада поставлена в `a` или новая, если `a` был NULL.

  **Форма вызова [`apr_brigade_split_ex`](../../docs/core_catalog/bindings/seq.lm2#L1361):**

  ```lm2
  seq\apr_util\brigade_split_ex(input_b input_e input_a)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: обратите внимание, что эта function выделяет новую бригаду, если `a` равен NULL, поэтому следует тщательно учитывать потребление memory.

  </details>

  **Реализация C:** [apr_brigade.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=ru#line-71)

  Источник: [apr_buckets.h:683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-683) · [LMX adapter: seq.lm2:1347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1347) · [apr_buckets.h:698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-698) · [LMX adapter: seq.lm2:1347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1347)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_295c5b2a8dee77da).

  <a id="reading-method-capi_295c5b2a8dee77da"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`seq\brigade_split_line`](../../docs/core_catalog/bindings/seq.lm2#L1342)

  Разделите бригаду, чтобы она представляла одну линию LF.

  **Форма вызова [`apr_brigade_split_line`](../../docs/core_catalog/bindings/seq.lm2#L1342):**

  ```lm2
  seq\apr_util\brigade_split_line(input_bbOut input_bbIn input_block input_maxbytes)
  ```

  **Реализация C:** [apr_brigade.c:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=ru#line-306)

  Источник: [apr_buckets.h:767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-767) · [LMX adapter: seq.lm2:1330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1330) · [apr_buckets.h:775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-775) · [LMX adapter: seq.lm2:1330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1330)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_af1b891db5d65d5e).

  <a id="reading-method-capi_af1b891db5d65d5e"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`seq\brigade_to_iovec`](../../docs/core_catalog/bindings/seq.lm2#L1431)

  Создайте iovec элементов в bucket_brigade... и верните количество использованных элементов. Это полезно для эффективной записи в файл или в сеть.

  **Форма вызова [`apr_brigade_to_iovec`](../../docs/core_catalog/bindings/seq.lm2#L1431):**

  ```lm2
  seq\apr_util\brigade_to_iovec(input_b input_vec input_nvec)
  ```

  **Реализация C:** [apr_brigade.c:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=ru#line-364)

  Источник: [apr_buckets.h:780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-780) · [LMX adapter: seq.lm2:1419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1419) · [apr_buckets.h:789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-789) · [LMX adapter: seq.lm2:1419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1419)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_3a9458a92a269002).

  <a id="reading-method-capi_3a9458a92a269002"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`seq\brigade_vprintf`](../../docs/core_catalog/bindings/seq.lm2#L1237)

  Вычислите printf и поместите полученную string в конец бригады сегментов.

  **Результат:** APR_SUCCESS или error code

  **Форма вызова [`apr_brigade_vprintf`](../../docs/core_catalog/bindings/seq.lm2#L1237):**

  ```lm2
  seq\apr_util\brigade_vprintf(input_b input_flush input_ctx input_fmt input_va)
  ```

  **Реализация C:** [apr_brigade.c:687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=ru#line-687)

  Источник: [apr_buckets.h:899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-899) · [LMX adapter: seq.lm2:1222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1222) · [apr_buckets.h:909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-909) · [LMX adapter: seq.lm2:1222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1222)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_5e6e791eab13941b).

  <a id="reading-method-capi_5e6e791eab13941b"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`seq\brigade_vputstrs`](../../docs/core_catalog/bindings/seq.lm2#L1275)

  Эта function записывает список string в бригаду ведер.

  **Результат:** APR_SUCCESS или error code.

  **Форма вызова [`apr_brigade_vputstrs`](../../docs/core_catalog/bindings/seq.lm2#L1275):**

  ```lm2
  seq\apr_util\brigade_vputstrs(input_b input_flush input_ctx input_va)
  ```

  **Реализация C:** [apr_brigade.c:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=ru#line-399)

  Источник: [apr_buckets.h:792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-792) · [LMX adapter: seq.lm2:1262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1262) · [apr_buckets.h:800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-800) · [LMX adapter: seq.lm2:1262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1262)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_c258f019b916cec6).

  <a id="reading-method-capi_c258f019b916cec6"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`seq\brigade_write`](../../docs/core_catalog/bindings/seq.lm2#L1217)

  Эта function записывает string в бригаду ведер.

  **Результат:** APR_SUCCESS или error code

  **Форма вызова [`apr_brigade_write`](../../docs/core_catalog/bindings/seq.lm2#L1217):**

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

  Источник: [apr_buckets.h:805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-805) · [LMX adapter: seq.lm2:1202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1202) · [apr_buckets.h:828](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-828) · [LMX adapter: seq.lm2:1202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1202)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_5e51269f3b37d21a).

  <a id="reading-method-capi_5e51269f3b37d21a"></a>

  [По теме: Как path, file handle и filesystem связывают имя с хранилищем](../read.html?doc=html/reading/files-paths.ru.md&lang=ru)

- [`seq\brigade_writev`](../../docs/core_catalog/bindings/seq.lm2#L1257)

  Эта function записывает несколько string в бригаду ведер.

  **Результат:** APR_SUCCESS или error code

  **Форма вызова [`apr_brigade_writev`](../../docs/core_catalog/bindings/seq.lm2#L1257):**

  ```lm2
  seq\apr_util\brigade_writev(input_b input_flush input_ctx input_vec input_nvec)
  ```

  **Реализация C:** [apr_brigade.c:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=ru#line-498)

  Источник: [apr_buckets.h:832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-832) · [LMX adapter: seq.lm2:1242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1242) · [apr_buckets.h:841](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-841) · [LMX adapter: seq.lm2:1242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1242)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_4eb1f1773734938e).

  <a id="reading-method-capi_4eb1f1773734938e"></a>

  [По теме: Как path, file handle и filesystem связывают имя с хранилищем](../read.html?doc=html/reading/files-paths.ru.md&lang=ru)

### Типы и операции блоков

| Аргументы | Назначение и использование |
| --- | --- |
| `b`, `list`, `a` | Контейнер выбранного семейства: массив, таблица, очередь, список или brigade. Индексы и операции относятся к этому экземпляру. |
| `b`, `data`, `buf`, `nbyte`, `start`, `length`, `point`, `fd` | Bucket описывает память, файл, mmap, pipe или сокет. Смещение/длина выбирают диапазон, allocator/pool задаёт память и время жизни bucket. |

- [`seq\bucket_alloc`](../../docs/core_catalog/bindings/seq.lm2#L1029)

  Выделите memory для использования сегментами.

  **Форма вызова [`apr_bucket_alloc`](../../docs/core_catalog/bindings/seq.lm2#L1029):**

  ```lm2
  seq\apr_util\bucket_alloc(input_size input_list)
  ```

  **Реализация C:** [apr_buckets_alloc.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_alloc.c&lang=ru#line-156)

  Источник: [apr_buckets.h:978](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-978) · [LMX adapter: seq.lm2:1021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1021) · [apr_buckets.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-983) · [LMX adapter: seq.lm2:1021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1021)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_eaa38629d5d1b489).

  <a id="reading-method-capi_eaa38629d5d1b489"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`seq\bucket_alloc_aligned_floor`](../../docs/core_catalog/bindings/seq.lm2#L1108)

  Получите выровненный размер, соответствующий запрошенному размеру, но за вычетом накладных расходов allocator, чтобы выделение оставалось в той же границе.

  **Результат:** Соответствующий размер с выравниванием/настилом.

  **Форма вызова [`apr_bucket_alloc_aligned_floor`](../../docs/core_catalog/bindings/seq.lm2#L1108):**

  ```lm2
  seq\apr_util\bucket_alloc_aligned_floor(input_list input_size)
  ```

  **Реализация C:** [apr_buckets_alloc.c:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_alloc.c&lang=ru#line-125)

  Источник: [apr_buckets.h:966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-966) · [LMX adapter: seq.lm2:1098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1098) · [apr_buckets.h:974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-974) · [LMX adapter: seq.lm2:1098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1098)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_87c12bf88b69b8a5).

  <a id="reading-method-capi_87c12bf88b69b8a5"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`seq\bucket_alloc_create`](../../docs/core_catalog/bindings/seq.lm2#L2035)

  Создайте allocator сегментов. Причина, по которой allocator получает свою memory из пула apr_allocator_t, а не из самого пула, заключается в том, что allocator сегментов освобождает большие блоки memory обратно allocator, когда он закончит с ними, тем самым предотвращая рост объема memory, который произошел бы, если бы мы выделили memory из пула.

  **Форма вызова [`apr_bucket_alloc_create`](../../docs/core_catalog/bindings/seq.lm2#L2035):**

  ```lm2
  seq\apr_util\bucket_alloc_create(input_p)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: allocator никогда не должен использоваться более чем одним thread одновременно.

  </details>

  **Реализация C:** [apr_buckets_alloc.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_alloc.c&lang=ru#line-63)

  Источник: [apr_buckets.h:935](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-935) · [LMX adapter: seq.lm2:2025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2025) · [apr_buckets.h:948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-948) · [LMX adapter: seq.lm2:2025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2025)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_495c547084212257).

  <a id="reading-method-capi_495c547084212257"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`seq\bucket_alloc_create_ex`](../../docs/core_catalog/bindings/seq.lm2#L1957)

  Создайте allocator сегментов.

  **Форма вызова [`apr_bucket_alloc_create_ex`](../../docs/core_catalog/bindings/seq.lm2#L1957):**

  ```lm2
  seq\apr_util\bucket_alloc_create_ex(input_allocator)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: allocator никогда не должен использоваться более чем одним thread одновременно.

  </details>

  **Реализация C:** [apr_buckets_alloc.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_alloc.c&lang=ru#line-92)

  Источник: [apr_buckets.h:950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-950) · [LMX adapter: seq.lm2:1949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1949) · [apr_buckets.h:958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-958) · [LMX adapter: seq.lm2:1949](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1949)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_7fcd663738e803ff).

  <a id="reading-method-capi_7fcd663738e803ff"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`seq\bucket_alloc_destroy`](../../docs/core_catalog/bindings/seq.lm2#L2008)

  Уничтожить allocator сегментов.

  **Форма вызова [`apr_bucket_alloc_destroy`](../../docs/core_catalog/bindings/seq.lm2#L2008):**

  ```lm2
  seq\apr_util\bucket_alloc_destroy(input_list)
  ```

  **Реализация C:** [apr_buckets_alloc.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_alloc.c&lang=ru#line-112)

  Источник: [apr_buckets.h:960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-960) · [LMX adapter: seq.lm2:2003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2003) · [apr_buckets.h:964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-964) · [LMX adapter: seq.lm2:2003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2003)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_cbe29002b4e8233a).

  <a id="reading-method-capi_cbe29002b4e8233a"></a>

  [По теме: Как allocation и lifetime определяют работу с памятью](../read.html?doc=html/reading/memory.ru.md&lang=ru)

- [`seq\bucket_copy_notimpl`](../../docs/core_catalog/bindings/seq.lm2#L1656)

  function-заполнитель, которая означает, что function копирования не была реализована для этого сегмента.

  **Результат:** APR_ENOTIMPL

  **Форма вызова [`apr_bucket_copy_notimpl`](../../docs/core_catalog/bindings/seq.lm2#L1656):**

  ```lm2
  seq\apr_util\bucket_copy_notimpl(input_e input_c)
  ```

  **Реализация C:** [apr_buckets.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets.c&lang=ru#line-37)

  Источник: [apr_buckets.h:1152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1152) · [LMX adapter: seq.lm2:1647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1647) · [apr_buckets.h:1159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1159) · [LMX adapter: seq.lm2:1647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1647)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_465f71e3af48ea5c).

  <a id="reading-method-capi_465f71e3af48ea5c"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`seq\bucket_destroy_noop`](../../docs/core_catalog/bindings/seq.lm2#L1944)

  function-заполнитель, которая означает, что для уничтожения этого контейнера не нужно делать ничего особенного. Это касается только сегментов, которые либо не имеют данных (корзины метаданных), либо сегментов, pointer данных которых указывает на что-то, что не является structure, зависящей от type сегмента, как в случае с простыми сегментами, где данные указывают на string, и сегментами канала, где данные указывают непосредственно на apr_file_t.

  **Форма вызова [`apr_bucket_destroy_noop`](../../docs/core_catalog/bindings/seq.lm2#L1944):**

  ```lm2
  seq\apr_util\bucket_destroy_noop(input_data)
  ```

  **Реализация C:** [apr_buckets.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets.c&lang=ru#line-43)

  Источник: [apr_buckets.h:1162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1162) · [LMX adapter: seq.lm2:1936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1936) · [apr_buckets.h:1171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1171) · [LMX adapter: seq.lm2:1936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1936)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_c8accfc0286e9c2e).

  <a id="reading-method-capi_c8accfc0286e9c2e"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`seq\bucket_eos_create`](../../docs/core_catalog/bindings/seq.lm2#L1991)

  Создайте сегмент «Конец stream». Это указывает на то, что из stack фильтров больше не поступает данных. На этом этапе все фильтры должны быть промыты.

  **Результат:** Новый сегмент или NULL, если выделение не удалось.

  **Форма вызова [`apr_bucket_eos_create`](../../docs/core_catalog/bindings/seq.lm2#L1991):**

  ```lm2
  seq\apr_util\bucket_eos_create(input_list)
  ```

  **Реализация C:** [apr_buckets_eos.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_eos.c&lang=ru#line-37)

  Источник: [apr_buckets.h:1337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1337) · [LMX adapter: seq.lm2:1983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1983) · [apr_buckets.h:1343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1343) · [LMX adapter: seq.lm2:1983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1983)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_b809c9baf30197b2).

  <a id="reading-method-capi_b809c9baf30197b2"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`seq\bucket_eos_make`](../../docs/core_catalog/bindings/seq.lm2#L1970)

  Сделайте так, чтобы ведро перешло в ведро EOS. Это указывает на то, что из stack фильтров больше не поступает данных. На этом этапе все фильтры должны быть промыты.

  **Результат:** Новый сегмент или NULL, если выделение не удалось.

  **Форма вызова [`apr_bucket_eos_make`](../../docs/core_catalog/bindings/seq.lm2#L1970):**

  ```lm2
  seq\apr_util\bucket_eos_make(input_b)
  ```

  <a id="worked-capi_e6f00a40ef700cb3"></a>
  **Пример на LMX · `apr_bucket_eos_make`**

  Сохраним адрес, возвращённый `bucket_eos_make`, и проверим его перед обращением к данным.

  ```lm2
  address :@seq\apr_util\apr_bucket seq\apr_util\bucket_eos_make(b)
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [apr_buckets_eos.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_eos.c&lang=ru#line-27)

  Источник: [apr_buckets.h:1345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1345) · [LMX adapter: seq.lm2:1962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1962) · [apr_buckets.h:1352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1352) · [LMX adapter: seq.lm2:1962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1962)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_e6f00a40ef700cb3).

  <a id="reading-method-capi_e6f00a40ef700cb3"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`seq\bucket_file_create`](../../docs/core_catalog/bindings/seq.lm2#L1680)

  Создайте корзину, ссылаясь на файл. Если файл усечен так, что сегмент файла, на который ссылается корзина, больше не существует, попытка чтения из корзины завершится неудачей с APR_EOF. apr_brigade_insert_file() , как правило, следует использовать для вставки файлов в бригады, поскольку эта function может правильно обрабатывать большие проблемы с файлами.

  **Результат:** Новый сегмент или NULL, если выделение не удалось.

  **Форма вызова [`apr_bucket_file_create`](../../docs/core_catalog/bindings/seq.lm2#L1680):**

  ```lm2
  seq\apr_util\bucket_file_create(input_fd input_offset input_len input_p input_list)
  ```

  **Реализация C:** [apr_buckets_file.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_file.c&lang=ru#line-174)

  Источник: [apr_buckets.h:1537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1537) · [LMX adapter: seq.lm2:1661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1661) · [apr_buckets.h:1553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1553) · [LMX adapter: seq.lm2:1661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1661)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_0ef445fe02ca12a5).

  <a id="reading-method-capi_0ef445fe02ca12a5"></a>

  [По теме: Как path, file handle и filesystem связывают имя с хранилищем](../read.html?doc=html/reading/files-paths.ru.md&lang=ru)

- [`seq\bucket_file_enable_mmap`](../../docs/core_catalog/bindings/seq.lm2#L1507)

  Включить или отключить отображение memory для корзины FILE (по умолчанию включено)

  **Результат:** APR_SUCCESS в обычном режиме или error code, если операция не удалась.

  **Форма вызова [`apr_bucket_file_enable_mmap`](../../docs/core_catalog/bindings/seq.lm2#L1507):**

  ```lm2
  seq\apr_util\bucket_file_enable_mmap(input_b input_enabled)
  ```

  **Реализация C:** [apr_buckets_file.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_file.c&lang=ru#line-187)

  Источник: [apr_buckets.h:1573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1573) · [LMX adapter: seq.lm2:1498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1498) · [apr_buckets.h:1579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1579) · [LMX adapter: seq.lm2:1498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1498)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_958f6e27605bd115).

  <a id="reading-method-capi_958f6e27605bd115"></a>

  [По теме: Как path, file handle и filesystem связывают имя с хранилищем](../read.html?doc=html/reading/files-paths.ru.md&lang=ru)

- [`seq\bucket_file_make`](../../docs/core_catalog/bindings/seq.lm2#L1562)

  Сделать ведро, переданное в ведре, ссылкой на файл

  **Результат:** Новый сегмент или NULL, если выделение не удалось.

  **Форма вызова [`apr_bucket_file_make`](../../docs/core_catalog/bindings/seq.lm2#L1562):**

  ```lm2
  seq\apr_util\bucket_file_make(input_b input_fd input_offset input_len input_p)
  ```

  **Реализация C:** [apr_buckets_file.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_file.c&lang=ru#line-154)

  Источник: [apr_buckets.h:1559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1559) · [LMX adapter: seq.lm2:1546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1546) · [apr_buckets.h:1569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1569) · [LMX adapter: seq.lm2:1546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1546)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_8857cc632d12dd5e).

  <a id="reading-method-capi_8857cc632d12dd5e"></a>

  [По теме: Как path, file handle и filesystem связывают имя с хранилищем](../read.html?doc=html/reading/files-paths.ru.md&lang=ru)

- [`seq\bucket_flush_create`](../../docs/core_catalog/bindings/seq.lm2#L1999)

  Создайте сливное ведро. Это указывает на то, что фильтры должны очистить свои данные. Нет никакой гарантии, что его смоют, но это лучшее, что мы можем сделать.

  **Результат:** Новый сегмент или NULL, если выделение не удалось.

  **Форма вызова [`apr_bucket_flush_create`](../../docs/core_catalog/bindings/seq.lm2#L1999):**

  ```lm2
  seq\apr_util\bucket_flush_create(input_list)
  ```

  **Реализация C:** [apr_buckets_flush.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_flush.c&lang=ru#line-37)

  Источник: [apr_buckets.h:1354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1354) · [LMX adapter: seq.lm2:1983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1983) · [apr_buckets.h:1361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1361) · [LMX adapter: seq.lm2:1983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1983)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_16b38b973d744f16).

  <a id="reading-method-capi_16b38b973d744f16"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`seq\bucket_flush_make`](../../docs/core_catalog/bindings/seq.lm2#L1978)

  Сделайте так, чтобы ведро перешло в ведро FLUSH. Это указывает на то, что фильтры должны очистить свои данные. Нет никакой гарантии, что его смоют, но это лучшее, что мы можем сделать.

  **Результат:** Новый сегмент или NULL, если выделение не удалось.

  **Форма вызова [`apr_bucket_flush_make`](../../docs/core_catalog/bindings/seq.lm2#L1978):**

  ```lm2
  seq\apr_util\bucket_flush_make(input_b)
  ```

  **Реализация C:** [apr_buckets_flush.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_flush.c&lang=ru#line-27)

  Источник: [apr_buckets.h:1363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1363) · [LMX adapter: seq.lm2:1962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1962) · [apr_buckets.h:1370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1370) · [LMX adapter: seq.lm2:1962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1962)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_c852c4c74faf88dd).

  <a id="reading-method-capi_c852c4c74faf88dd"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`seq\bucket_free`](../../docs/core_catalog/bindings/seq.lm2#L1906)

  Свободная memory, ранее выделенная с помощью apr_bucket_alloc().

  **Форма вызова [`apr_bucket_free`](../../docs/core_catalog/bindings/seq.lm2#L1906):**

  ```lm2
  seq\apr_util\bucket_free(input_block)
  ```

  **Реализация C:** [apr_buckets_alloc.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_alloc.c&lang=ru#line-221)

  Источник: [apr_buckets.h:985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-985) · [LMX adapter: seq.lm2:1901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1901) · [apr_buckets.h:989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-989) · [LMX adapter: seq.lm2:1901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1901)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_bd5c5da21d4da640).

  <a id="reading-method-capi_bd5c5da21d4da640"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`seq\bucket_immortal_create`](../../docs/core_catalog/bindings/seq.lm2#L1066)

  Создайте сегмент, относящийся к долгоживущим данным.

  **Результат:** Новый сегмент или NULL, если выделение не удалось.

  **Форма вызова [`apr_bucket_immortal_create`](../../docs/core_catalog/bindings/seq.lm2#L1066):**

  ```lm2
  seq\apr_util\bucket_immortal_create(input_buf input_nbyte input_list)
  ```

  **Реализация C:** [apr_buckets_simple.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_simple.c&lang=ru#line-68)

  Источник: [apr_buckets.h:1372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1372) · [LMX adapter: seq.lm2:1055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1055) · [apr_buckets.h:1379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1379) · [LMX adapter: seq.lm2:1055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1055)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_d4bf645cd002b30f).

  <a id="reading-method-capi_d4bf645cd002b30f"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`seq\bucket_immortal_make`](../../docs/core_catalog/bindings/seq.lm2#L1447)

  Сделайте так, чтобы сегмент, передаваемый в контейнере, ссылался на долгоживущие данные.

  **Результат:** Новый сегмент или NULL, если выделение не удалось.

  **Форма вызова [`apr_bucket_immortal_make`](../../docs/core_catalog/bindings/seq.lm2#L1447):**

  ```lm2
  seq\apr_util\bucket_immortal_make(input_b input_buf input_nbyte)
  ```

  **Реализация C:** [apr_buckets_simple.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_simple.c&lang=ru#line-56)

  Источник: [apr_buckets.h:1383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1383) · [LMX adapter: seq.lm2:1436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1436) · [apr_buckets.h:1390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1390) · [LMX adapter: seq.lm2:1436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1436)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_4559eed0add1a882).

  <a id="reading-method-capi_4559eed0add1a882"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`seq\bucket_mmap_create`](../../docs/core_catalog/bindings/seq.lm2#L1712)

  Создайте сегмент, ссылающийся на memory, обработанную mmap().

  **Результат:** Новый сегмент или NULL, если выделение не удалось.

  **Форма вызова [`apr_bucket_mmap_create`](../../docs/core_catalog/bindings/seq.lm2#L1712):**

  ```lm2
  seq\apr_util\bucket_mmap_create(input_mm input_start input_length input_list)
  ```

  **Реализация C:** [apr_buckets_mmap.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_mmap.c&lang=ru#line-90)

  Источник: [apr_buckets.h:1474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1474) · [LMX adapter: seq.lm2:1699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1699) · [apr_buckets.h:1483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1483) · [LMX adapter: seq.lm2:1699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1699)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_fa53ccef35c61dcb).

  <a id="reading-method-capi_fa53ccef35c61dcb"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`seq\bucket_mmap_make`](../../docs/core_catalog/bindings/seq.lm2#L1580)

  Сделайте так, чтобы ведро, переданное в ведро, ссылалось на файл MMAP.

  **Результат:** Новый сегмент или NULL, если выделение не удалось.

  **Форма вызова [`apr_bucket_mmap_make`](../../docs/core_catalog/bindings/seq.lm2#L1580):**

  ```lm2
  seq\apr_util\bucket_mmap_make(input_b input_mm input_start input_length)
  ```

  **Реализация C:** [apr_buckets_mmap.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_mmap.c&lang=ru#line-71)

  Источник: [apr_buckets.h:1488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1488) · [LMX adapter: seq.lm2:1567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1567) · [apr_buckets.h:1497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1497) · [LMX adapter: seq.lm2:1567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1567)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_85dce27e290cab57).

  <a id="reading-method-capi_85dce27e290cab57"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`seq\bucket_pipe_create`](../../docs/core_catalog/bindings/seq.lm2#L1694)

  Создайте ведро, ссылаясь на трубу.

  **Результат:** Новый сегмент или NULL, если выделение не удалось.

  **Форма вызова [`apr_bucket_pipe_create`](../../docs/core_catalog/bindings/seq.lm2#L1694):**

  ```lm2
  seq\apr_util\bucket_pipe_create(input_thispipe input_list)
  ```

  **Реализация C:** [apr_buckets_pipe.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_pipe.c&lang=ru#line-101)

  Источник: [apr_buckets.h:1519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1519) · [LMX adapter: seq.lm2:1685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1685) · [apr_buckets.h:1525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1525) · [LMX adapter: seq.lm2:1685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1685)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_c6d57eff7fad9ada).

  <a id="reading-method-capi_c6d57eff7fad9ada"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`seq\bucket_pipe_make`](../../docs/core_catalog/bindings/seq.lm2#L1541)

  Сделать ведро, переданное в ведре, ссылкой на трубу

  **Результат:** Новый сегмент или NULL, если выделение не удалось.

  **Форма вызова [`apr_bucket_pipe_make`](../../docs/core_catalog/bindings/seq.lm2#L1541):**

  ```lm2
  seq\apr_util\bucket_pipe_make(input_b input_thispipe)
  ```

  **Реализация C:** [apr_buckets_pipe.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_pipe.c&lang=ru#line-78)

  Источник: [apr_buckets.h:1528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1528) · [LMX adapter: seq.lm2:1532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1532) · [apr_buckets.h:1534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1534) · [LMX adapter: seq.lm2:1532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1532)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_8f805a9c42a84db8).

  <a id="reading-method-capi_8f805a9c42a84db8"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`seq\bucket_setaside_noop`](../../docs/core_catalog/bindings/seq.lm2#L1596)

  Эта function просто возвращает APR_SUCCESS, чтобы указать, что сегмент не требует, чтобы что-либо происходило для его function setaside(). Это подходит для сегментов с данными "immortal" — данные будут жить как минимум столько же, сколько и сегмент.

  **Результат:** APR_SUCCESS

  **Форма вызова [`apr_bucket_setaside_noop`](../../docs/core_catalog/bindings/seq.lm2#L1596):**

  ```lm2
  seq\apr_util\bucket_setaside_noop(input_data input_pool)
  ```

  **Реализация C:** [apr_buckets.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets.c&lang=ru#line-19)

  Источник: [apr_buckets.h:1120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1120) · [LMX adapter: seq.lm2:1585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1585) · [apr_buckets.h:1129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1129) · [LMX adapter: seq.lm2:1585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1585)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_b3ee05dd7b792069).

  <a id="reading-method-capi_b3ee05dd7b792069"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`seq\bucket_setaside_notimpl`](../../docs/core_catalog/bindings/seq.lm2#L1604)

  function-заполнитель, которая означает, что function setaside не была реализована для этого сегмента.

  **Результат:** APR_ENOTIMPL

  **Форма вызова [`apr_bucket_setaside_notimpl`](../../docs/core_catalog/bindings/seq.lm2#L1604):**

  ```lm2
  seq\apr_util\bucket_setaside_notimpl(input_data input_pool)
  ```

  **Реализация C:** [apr_buckets.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets.c&lang=ru#line-25)

  Источник: [apr_buckets.h:1132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1132) · [LMX adapter: seq.lm2:1585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1585) · [apr_buckets.h:1139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1139) · [LMX adapter: seq.lm2:1585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1585)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_ce9b04c2a1a50a02).

  <a id="reading-method-capi_ce9b04c2a1a50a02"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`seq\bucket_shared_copy`](../../docs/core_catalog/bindings/seq.lm2#L1633)

  Скопируйте сегмент с пересчетом, увеличивая reference count. Большинство type сегментов с reference count смогут использовать эту function в качестве function копирования без какой-либо дополнительной обработки, специфичной для type.

  **Результат:** APR_ENOMEM, если выделение не удалось; или APR_SUCCESS

  **Форма вызова [`apr_bucket_shared_copy`](../../docs/core_catalog/bindings/seq.lm2#L1633):**

  ```lm2
  seq\apr_util\bucket_shared_copy(input_a input_b)
  ```

  **Реализация C:** [apr_buckets_refcount.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_refcount.c&lang=ru#line-33)

  Источник: [apr_buckets.h:1312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1312) · [LMX adapter: seq.lm2:1623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1623) · [apr_buckets.h:1321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1321) · [LMX adapter: seq.lm2:1623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1623)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_5faa19b502e2fb9e).

  <a id="reading-method-capi_5faa19b502e2fb9e"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`seq\bucket_shared_destroy`](../../docs/core_catalog/bindings/seq.lm2#L1932)

  Уменьшите счетчик ссылок данных в сегменте. Эту function следует вызывать только function уничтожения сегментов конкретного type.

  **Результат:** TRUE или FALSE; TRUE , если reference count теперь равен нулю, что указывает на то, что сам общий ресурс может быть уничтожен вызывающим объектом.

  **Форма вызова [`apr_bucket_shared_destroy`](../../docs/core_catalog/bindings/seq.lm2#L1932):**

  ```lm2
  seq\apr_util\bucket_shared_destroy(input_data)
  ```

  **Реализация C:** [apr_buckets_refcount.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_refcount.c&lang=ru#line-44)

  Источник: [apr_buckets.h:1288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1288) · [LMX adapter: seq.lm2:1923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1923) · [apr_buckets.h:1296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1296) · [LMX adapter: seq.lm2:1923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1923)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_a5966b2f9444a8d4).

  <a id="reading-method-capi_a5966b2f9444a8d4"></a>

  [По теме: Чем bytes, code points и graphemes отличаются в Unicode](../read.html?doc=html/reading/unicode-text.ru.md&lang=ru)

- [`seq\bucket_shared_make`](../../docs/core_catalog/bindings/seq.lm2#L1527)

  Инициализируйте сегмент, содержащий данные с подсчетом ссылок, которые могут быть разделены. Вызывающая сторона должна выделить сегмент, если необходимо, и инициализировать его field, зависящие от type, а также выделить и инициализировать свою собственную частную structure данных. Эту function следует вызывать только function создания сегментов конкретного type.

  **Результат:** Новый сегмент или NULL, если выделение не удалось.

  **Форма вызова [`apr_bucket_shared_make`](../../docs/core_catalog/bindings/seq.lm2#L1527):**

  ```lm2
  seq\apr_util\bucket_shared_make(input_b input_data input_start input_length)
  ```

  **Реализация C:** [apr_buckets_refcount.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_refcount.c&lang=ru#line-51)

  Источник: [apr_buckets.h:1270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1270) · [LMX adapter: seq.lm2:1512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1512) · [apr_buckets.h:1284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1284) · [LMX adapter: seq.lm2:1512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1512)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_c55598af80105969).

  <a id="reading-method-capi_c55598af80105969"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`seq\bucket_shared_split`](../../docs/core_catalog/bindings/seq.lm2#L1124)

  Разделите сегмент на две части в заданной точке и настройте счетчик ссылок на базовые данные. Большинство type сегментов подсчета ссылок смогут использовать эту function в качестве function разделения без какой-либо дополнительной обработки, специфичной для type.

  **Результат:** APR_EINVAL, если точка не находится внутри сегмента; APR_ENOMEM, если выделение не удалось; или APR_SUCCESS

  **Форма вызова [`apr_bucket_shared_split`](../../docs/core_catalog/bindings/seq.lm2#L1124):**

  ```lm2
  seq\apr_util\bucket_shared_split(input_b input_point)
  ```

  **Реализация C:** [apr_buckets_refcount.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_refcount.c&lang=ru#line-19)

  Источник: [apr_buckets.h:1298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1298) · [LMX adapter: seq.lm2:1113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1113) · [apr_buckets.h:1309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1309) · [LMX adapter: seq.lm2:1113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1113)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_e939898eca2903cd).

  <a id="reading-method-capi_e939898eca2903cd"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`seq\bucket_simple_copy`](../../docs/core_catalog/bindings/seq.lm2#L1643)

  Скопируйте простое ведро. Большинство сегментов без подсчета ссылок, которые допускают множественные ссылки на один и тот же блок данных (например, временные и бессмертные), будут использовать это в качестве function копирования без какой-либо дополнительной обработки, зависящей от type.

  **Результат:** APR_ENOMEM, если выделение не удалось; или APR_SUCCESS

  **Форма вызова [`apr_bucket_simple_copy`](../../docs/core_catalog/bindings/seq.lm2#L1643):**

  ```lm2
  seq\apr_util\bucket_simple_copy(input_a input_b)
  ```

  **Реализация C:** [apr_buckets_simple.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_simple.c&lang=ru#line-19)

  Источник: [apr_buckets.h:1254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1254) · [LMX adapter: seq.lm2:1623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1623) · [apr_buckets.h:1264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1264) · [LMX adapter: seq.lm2:1623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1623)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_fa64cb98902e85f4).

  <a id="reading-method-capi_fa64cb98902e85f4"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`seq\bucket_simple_split`](../../docs/core_catalog/bindings/seq.lm2#L1134)

  Разделите простое ведро на две части в заданной точке. Большинство сегментов без reference count, которые допускают множественные ссылки на один и тот же блок данных (например, временные и бессмертные), будут использовать это в качестве function разделения без какой-либо дополнительной обработки, зависящей от type.

  **Результат:** APR_EINVAL, если точка не находится внутри сегмента; APR_ENOMEM, если выделение не удалось; или APR_SUCCESS

  **Форма вызова [`apr_bucket_simple_split`](../../docs/core_catalog/bindings/seq.lm2#L1134):**

  ```lm2
  seq\apr_util\bucket_simple_split(input_b input_point)
  ```

  **Реализация C:** [apr_buckets_simple.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_simple.c&lang=ru#line-28)

  Источник: [apr_buckets.h:1240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1240) · [LMX adapter: seq.lm2:1113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1113) · [apr_buckets.h:1251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1251) · [LMX adapter: seq.lm2:1113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1113)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_1f341daac9b324bb).

  <a id="reading-method-capi_1f341daac9b324bb"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`seq\bucket_socket_create`](../../docs/core_catalog/bindings/seq.lm2#L1851)

  Создайте корзину, ссылаясь на socket.

  **Результат:** Новый сегмент или NULL, если выделение не удалось.

  **Форма вызова [`apr_bucket_socket_create`](../../docs/core_catalog/bindings/seq.lm2#L1851):**

  ```lm2
  seq\apr_util\bucket_socket_create(input_thissock input_list)
  ```

  **Реализация C:** [apr_buckets_socket.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_socket.c&lang=ru#line-96)

  Источник: [apr_buckets.h:1502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1502) · [LMX adapter: seq.lm2:1842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1842) · [apr_buckets.h:1508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1508) · [LMX adapter: seq.lm2:1842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1842)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_d1cf72281c1fbb59).

  <a id="reading-method-capi_d1cf72281c1fbb59"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`seq\bucket_socket_make`](../../docs/core_catalog/bindings/seq.lm2#L1618)

  Сделайте так, чтобы ведро, переданное в ведро, ссылалось на socket

  **Результат:** Новый сегмент или NULL, если выделение не удалось.

  **Форма вызова [`apr_bucket_socket_make`](../../docs/core_catalog/bindings/seq.lm2#L1618):**

  ```lm2
  seq\apr_util\bucket_socket_make(input_b input_thissock)
  ```

  **Реализация C:** [apr_buckets_socket.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_socket.c&lang=ru#line-78)

  Источник: [apr_buckets.h:1510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1510) · [LMX adapter: seq.lm2:1609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1609) · [apr_buckets.h:1516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1516) · [LMX adapter: seq.lm2:1609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1609)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_d462d986c1b01e75).

  <a id="reading-method-capi_d462d986c1b01e75"></a>

  [По теме: Как sockets, TCP streams и UDP datagrams передают данные](../read.html?doc=html/reading/sockets.ru.md&lang=ru)

- [`seq\bucket_split_notimpl`](../../docs/core_catalog/bindings/seq.lm2#L1161)

  function-заполнитель, которая означает, что function разделения не была реализована для этого сегмента.

  **Результат:** APR_ENOTIMPL

  **Форма вызова [`apr_bucket_split_notimpl`](../../docs/core_catalog/bindings/seq.lm2#L1161):**

  ```lm2
  seq\apr_util\bucket_split_notimpl(input_data input_point)
  ```

  **Реализация C:** [apr_buckets.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets.c&lang=ru#line-31)

  Источник: [apr_buckets.h:1142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1142) · [LMX adapter: seq.lm2:1152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1152) · [apr_buckets.h:1149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1149) · [LMX adapter: seq.lm2:1152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1152)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_817c715a5d5d94b8).

  <a id="reading-method-capi_817c715a5d5d94b8"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`seq\bucket_transient_create`](../../docs/core_catalog/bindings/seq.lm2#L1075)

  Создайте сегмент, ссылаясь на данные в stack.

  **Результат:** Новый сегмент или NULL, если выделение не удалось.

  **Форма вызова [`apr_bucket_transient_create`](../../docs/core_catalog/bindings/seq.lm2#L1075):**

  ```lm2
  seq\apr_util\bucket_transient_create(input_buf input_nbyte input_list)
  ```

  **Реализация C:** [apr_buckets_simple.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_simple.c&lang=ru#line-109)

  Источник: [apr_buckets.h:1394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1394) · [LMX adapter: seq.lm2:1055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1055) · [apr_buckets.h:1401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1401) · [LMX adapter: seq.lm2:1055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1055)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_335ccf2dc8107726).

  <a id="reading-method-capi_335ccf2dc8107726"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

- [`seq\bucket_transient_make`](../../docs/core_catalog/bindings/seq.lm2#L1456)

  Сделайте так, чтобы ведро, переданное в ведро, ссылалось на данные stack

  **Результат:** Новый сегмент или NULL, если выделение не удалось.

  **Форма вызова [`apr_bucket_transient_make`](../../docs/core_catalog/bindings/seq.lm2#L1456):**

  ```lm2
  seq\apr_util\bucket_transient_make(input_b input_buf input_nbyte)
  ```

  **Реализация C:** [apr_buckets_simple.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_simple.c&lang=ru#line-98)

  Источник: [apr_buckets.h:1405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1405) · [LMX adapter: seq.lm2:1436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1436) · [apr_buckets.h:1412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=ru#line-1412) · [LMX adapter: seq.lm2:1436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-1436)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_69ec586bff4816db).

  <a id="reading-method-capi_69ec586bff4816db"></a>

  [По теме: Что даёт C standard library и как переносить программу между системами](../read.html?doc=html/reading/portable-c.ru.md&lang=ru)

### Численный помощник

| Аргументы | Назначение и использование |
| --- | --- |
| `s`, `z` | В kf_gammap s — параметр формы, z — верхний предел интегрирования регуляризованной нижней неполной гамма-функции P(s, z). |

- [`seq\kf_gammap`](../../docs/core_catalog/bindings/seq.lm2#L2586)

  **Форма вызова [`kf_gammap`](../../docs/core_catalog/bindings/seq.lm2#L2586):**

  ```lm2
  seq\klib\kf_gammap(input_s input_z)
  ```

  <a id="worked-capi_488079c8de741d53"></a>
  **Пример на LMX · `kf_gammap`**

  Измерим отклонение результата `kf_gammap` от опорного значения `reference`.

  ```lm2
  double: observed := seq\klib\kf_gammap(s z), difference := observed - reference
  ```

  Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

  **Реализация C:** [kmath.c:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.c&lang=ru#line-364)

  Источник: [kmath.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.h&lang=ru#line-30) · [LMX adapter: seq.lm2:2580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=ru#line-2580)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_488079c8de741d53).

  <a id="reading-method-capi_488079c8de741d53"></a>

  [По теме: Как map и hash table находят value по key](../read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md) · [Последовательности](seq.ru.md)
