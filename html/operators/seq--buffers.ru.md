# Буферы и потоковые блоки

Буферы и потоковые блоки — библиотеки Apache APR-util и klib.

[Все группы операторов](../operators.ru.md) · [Последовательности](seq.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `seq`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| klib | [Справка](../../docs/core_catalog/bindings/base_klib.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/seq.lm2#L2522) | Контейнеры, хеш-таблицы, строки, сортировка и численные утилиты. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/seq.lm2#L841) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |

<a id="purpose-buffers"></a>
## Буферы и потоковые блоки

APR brigade связывает последовательность buckets. Bucket может представлять память, файл или поток; разбиение и копирование меняют структуру передачи, а flatten собирает доступные байты в один буфер.

### Последовательности блоков

| Аргументы | Назначение и использование |
| --- | --- |
| `b`, `bb`, `a`, `list` | Контейнер выбранного семейства: массив, таблица, очередь, список или brigade. Индексы и операции относятся к этому экземпляру. |
| `b`, `bb`, `len`, `e`, `bbIn`, `bbOut`, `point`, `after_point` | Brigade и bucket, граница разбиения или диапазон чтения. Maxbytes ограничивает передаваемые байты, block выбирает ожидание данных. |
| `flush`, `ctx`, `str`, `vec`, `nvec`, `fmt`, `varargs`, `va` | Данные для brigade, массив буферов или форматированный текст. Flush вызывается с ctx при необходимости вывести накопленные buckets. |

- [`seq\brigade_cleanup`](../../docs/core_catalog/bindings/seq.lm2#L1966)

  опустошить целую бригаду ведер. Это включает в себя уничтожение всех сегментов в списке задач бригады. Это похоже на apr_brigade_destroy(), за исключением того, что он не отменяет регистрацию function очистки пула бригады. Обычно вам следует использовать apr_brigade_destroy(). Эта function может быть полезна в ситуациях, когда у вас есть одна бригада, которую вы хотите использовать повторно много раз, уничтожая все сегменты в бригаде и добавляя в нее новые сегменты позже.

  **Форма вызова [`apr_brigade_cleanup`](../../docs/core_catalog/bindings/seq.lm2#L1966):**

  ```lm2
  seq\apr_util\brigade_cleanup(input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_brigade.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=ru#line-37)

  Источник: [apr_buckets.h:670](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L670) · [apr_buckets.h:681](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L681)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_189a4962e07b8dbe).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\brigade_create`](../../docs/core_catalog/bindings/seq.lm2#L1772)

  Создайте новую бригаду ведер. Ковшовая бригада изначально пуста.

  **Результат:** Бригада пустых ведер

  **Форма вызова [`apr_brigade_create`](../../docs/core_catalog/bindings/seq.lm2#L1772):**

  ```lm2
  seq\apr_util\brigade_create(input_p input_list)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_brigade.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=ru#line-56)

  Источник: [apr_buckets.h:653](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L653) · [apr_buckets.h:660](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L660)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_0617cc82c392d856).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\brigade_destroy`](../../docs/core_catalog/bindings/seq.lm2#L2067)

  уничтожить целую бригаду ведер. Это включает в себя уничтожение всех сегментов в списке задач бригады.

  **Форма вызова [`apr_brigade_destroy`](../../docs/core_catalog/bindings/seq.lm2#L2067):**

  ```lm2
  seq\apr_util\brigade_destroy(input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_brigade.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=ru#line-50)

  Источник: [apr_buckets.h:663](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L663) · [apr_buckets.h:668](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L668)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_447e3fcca0986361).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\brigade_flatten`](../../docs/core_catalog/bindings/seq.lm2#L1442)

  Возьмите бригаду ведра и сохраните данные в плоском char*.

  **Форма вызова [`apr_brigade_flatten`](../../docs/core_catalog/bindings/seq.lm2#L1442):**

  ```lm2
  seq\apr_util\brigade_flatten(input_bb input_c input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_brigade.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=ru#line-223)

  Источник: [apr_buckets.h:744](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L744) · [apr_buckets.h:751](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L751)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_2e491dc485252c07).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\brigade_insert_file`](../../docs/core_catalog/bindings/seq.lm2#L1426)

  Служебная function для вставки файла (или сегмента файла) в конец бригады. Файл разбивается на несколько сегментов, если он превышает максимальный размер, который может быть представлен одним блоком.

  **Результат:** последнее ведро вставлено

  **Форма вызова [`apr_brigade_insert_file`](../../docs/core_catalog/bindings/seq.lm2#L1426):**

  ```lm2
  seq\apr_util\brigade_insert_file(input_bb input_f input_start input_len input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_brigade.c:717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=ru#line-717)

  Источник: [apr_buckets.h:914](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L914) · [apr_buckets.h:926](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L926)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_1bc42ae65b22cf34).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\brigade_length`](../../docs/core_catalog/bindings/seq.lm2#L1353)

  Возвращает общую длину бригады.

  **Форма вызова [`apr_brigade_length`](../../docs/core_catalog/bindings/seq.lm2#L1353):**

  ```lm2
  seq\apr_util\brigade_length(input_bb input_read_all input_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_brigade.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=ru#line-190)

  Источник: [apr_buckets.h:732](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L732) · [apr_buckets.h:740](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L740)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_94d289b68256a79d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\brigade_partition`](../../docs/core_catalog/bindings/seq.lm2#L1337)

  Разделить бригаду сегментов по заданному offset (в byte от начала бригады). Это полезно, когда фильтр хочет использовать известные диапазоны byte из бригады; диапазоны могут даже перекрываться. если возвращается APR_INCOMPLETE, `after_point` будет установлен в качестве часового бригады.

  **Результат:** APR_SUCCESS при успехе, APR_INCOMPLETE, если содержимое бригады было короче `point`, или error code.

  **Форма вызова [`apr_brigade_partition`](../../docs/core_catalog/bindings/seq.lm2#L1337):**

  ```lm2
  seq\apr_util\brigade_partition(input_b input_point input_after_point)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_brigade.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=ru#line-104)

  Источник: [apr_buckets.h:716](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L716) · [apr_buckets.h:728](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L728)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_eef131b778bbf9bd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\brigade_pflatten`](../../docs/core_catalog/bindings/seq.lm2#L1459)

  Создает выделенную пулом string, представляющую бригаду с плоским сегментом.

  **Форма вызова [`apr_brigade_pflatten`](../../docs/core_catalog/bindings/seq.lm2#L1459):**

  ```lm2
  seq\apr_util\brigade_pflatten(input_bb input_c input_len input_pool)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_brigade.c:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=ru#line-270)

  Источник: [apr_buckets.h:755](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L755) · [apr_buckets.h:762](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L762)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_4017f4a198db6b8e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\brigade_printf`](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_14bed5b213762021)

  Вычислите printf и поместите полученную string в конец бригады сегментов. ... argument для заполнения format

  **Результат:** APR_SUCCESS или error code

  **Форма вызова `apr_brigade_printf`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [apr_brigade.c:639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=ru#line-639)

  Источник: [apr_buckets.h:883](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L883) · [apr_buckets.h:893](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L893)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_14bed5b213762021).

  **По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\brigade_putc`](../../docs/core_catalog/bindings/seq.lm2#L1222)

  Эта function записывает символ в бригаду ведер.

  **Результат:** APR_SUCCESS или error code

  **Форма вызова [`apr_brigade_putc`](../../docs/core_catalog/bindings/seq.lm2#L1222):**

  ```lm2
  seq\apr_util\brigade_putc(input_b input_flush input_ctx input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_brigade.c:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=ru#line-432)

  Источник: [apr_buckets.h:859](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L859) · [apr_buckets.h:867](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L867)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_16d79b2ed9bfbb43).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\brigade_puts`](../../docs/core_catalog/bindings/seq.lm2#L1240)

  Эта function записывает string в бригаду ведер.

  **Результат:** APR_SUCCESS или error code

  **Форма вызова [`apr_brigade_puts`](../../docs/core_catalog/bindings/seq.lm2#L1240):**

  ```lm2
  seq\apr_util\brigade_puts(input_bb input_flush input_ctx input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_brigade.c:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=ru#line-619)

  Источник: [apr_buckets.h:847](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L847) · [apr_buckets.h:855](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L855)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_29fbe6564f9a7346).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\brigade_putstrs`](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_930c0b1f076e2e2e)

  Эта function записывает неопределенное количество string в бригаду ведер. ... string, которые нужно добавить

  **Результат:** APR_SUCCESS или error code

  **Форма вызова `apr_brigade_putstrs`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [apr_brigade.c:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=ru#line-626)

  Источник: [apr_buckets.h:871](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L871) · [apr_buckets.h:879](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L879)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_930c0b1f076e2e2e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\brigade_split`](../../docs/core_catalog/bindings/seq.lm2#L1368)

  Создайте новую бригаду ведер и переместите ведра из хвостовой части существующей бригады в новую бригаду. Ведра от е до последнего ведра (включительно) бригады `b` перемещаются из `b` в возвращаемую бригаду.

  **Результат:** Новая бригада

  **Форма вызова [`apr_brigade_split`](../../docs/core_catalog/bindings/seq.lm2#L1368):**

  ```lm2
  seq\apr_util\brigade_split(input_b input_e)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_brigade.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=ru#line-98)

  Источник: [apr_buckets.h:702](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L702) · [apr_buckets.h:713](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L713)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_34b96fa0f5966f6f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\brigade_split_ex`](../../docs/core_catalog/bindings/seq.lm2#L1405)

  Переместите ведра из хвостовой части существующей бригады `b` в бригаду `a.`. Если `a` равен NULL, создается новая бригада. Ведра из `e` в последний ведро (включительно) бригады `b` перемещаются из `b` в возвращаемую бригаду `a.`.

  **Результат:** Бригада поставлена в `a` или новая, если `a` был NULL.

  **Форма вызова [`apr_brigade_split_ex`](../../docs/core_catalog/bindings/seq.lm2#L1405):**

  ```lm2
  seq\apr_util\brigade_split_ex(input_b input_e input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_brigade.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=ru#line-71)

  Источник: [apr_buckets.h:683](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L683) · [apr_buckets.h:698](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L698)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_295c5b2a8dee77da).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\brigade_split_line`](../../docs/core_catalog/bindings/seq.lm2#L1386)

  Разделите бригаду, чтобы она представляла одну линию LF.

  **Форма вызова [`apr_brigade_split_line`](../../docs/core_catalog/bindings/seq.lm2#L1386):**

  ```lm2
  seq\apr_util\brigade_split_line(input_bbOut input_bbIn input_block input_maxbytes)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_brigade.c:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=ru#line-306)

  Источник: [apr_buckets.h:767](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L767) · [apr_buckets.h:775](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L775)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_af1b891db5d65d5e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\brigade_to_iovec`](../../docs/core_catalog/bindings/seq.lm2#L1476)

  Создайте iovec элементов в bucket_brigade... и верните количество использованных элементов. Это полезно для эффективной записи в файл или в сеть.

  **Форма вызова [`apr_brigade_to_iovec`](../../docs/core_catalog/bindings/seq.lm2#L1476):**

  ```lm2
  seq\apr_util\brigade_to_iovec(input_b input_vec input_nvec)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_brigade.c:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=ru#line-364)

  Источник: [apr_buckets.h:780](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L780) · [apr_buckets.h:789](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L789)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_3a9458a92a269002).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\brigade_vprintf`](../../docs/core_catalog/bindings/seq.lm2#L1280)

  Вычислите printf и поместите полученную string в конец бригады сегментов.

  **Результат:** APR_SUCCESS или error code

  **Форма вызова [`apr_brigade_vprintf`](../../docs/core_catalog/bindings/seq.lm2#L1280):**

  ```lm2
  seq\apr_util\brigade_vprintf(input_b input_flush input_ctx input_fmt input_va)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_brigade.c:687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=ru#line-687)

  Источник: [apr_buckets.h:899](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L899) · [apr_buckets.h:909](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L909)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_5e6e791eab13941b).

  **По теме:** [DevDocs: Форматированный вывод C: по теме](https://devdocs.io/c/io/fprintf) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\brigade_vputstrs`](../../docs/core_catalog/bindings/seq.lm2#L1318)

  Эта function записывает список string в бригаду ведер.

  **Результат:** APR_SUCCESS или error code.

  **Форма вызова [`apr_brigade_vputstrs`](../../docs/core_catalog/bindings/seq.lm2#L1318):**

  ```lm2
  seq\apr_util\brigade_vputstrs(input_b input_flush input_ctx input_va)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_brigade.c:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=ru#line-399)

  Источник: [apr_buckets.h:792](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L792) · [apr_buckets.h:800](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L800)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_c258f019b916cec6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\brigade_write`](../../docs/core_catalog/bindings/seq.lm2#L1260)

  Эта function записывает string в бригаду ведер.

  **Результат:** APR_SUCCESS или error code

  **Форма вызова [`apr_brigade_write`](../../docs/core_catalog/bindings/seq.lm2#L1260):**

  ```lm2
  seq\apr_util\brigade_write(input_b input_flush input_ctx input_str input_nbyte)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_brigade.c:439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=ru#line-439)

  Источник: [apr_buckets.h:805](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L805) · [apr_buckets.h:828](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L828)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_5e51269f3b37d21a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\brigade_writev`](../../docs/core_catalog/bindings/seq.lm2#L1300)

  Эта function записывает несколько string в бригаду ведер.

  **Результат:** APR_SUCCESS или error code

  **Форма вызова [`apr_brigade_writev`](../../docs/core_catalog/bindings/seq.lm2#L1300):**

  ```lm2
  seq\apr_util\brigade_writev(input_b input_flush input_ctx input_vec input_nvec)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_brigade.c:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=ru#line-498)

  Источник: [apr_buckets.h:832](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L832) · [apr_buckets.h:841](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L841)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_4eb1f1773734938e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

### Типы и операции блоков

| Аргументы | Назначение и использование |
| --- | --- |
| `b`, `list`, `a` | Контейнер выбранного семейства: массив, таблица, очередь, список или brigade. Индексы и операции относятся к этому экземпляру. |
| `b`, `data`, `buf`, `nbyte`, `start`, `length`, `point`, `fd` | Bucket описывает память, файл, mmap, pipe или сокет. Смещение/длина выбирают диапазон, allocator/pool задаёт память и время жизни bucket. |

- [`seq\bucket_alloc`](../../docs/core_catalog/bindings/seq.lm2#L1072)

  Выделите memory для использования сегментами.

  **Форма вызова [`apr_bucket_alloc`](../../docs/core_catalog/bindings/seq.lm2#L1072):**

  ```lm2
  seq\apr_util\bucket_alloc(input_size input_list)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_buckets_alloc.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_alloc.c&lang=ru#line-156)

  Источник: [apr_buckets.h:978](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L978) · [apr_buckets.h:983](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L983)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_eaa38629d5d1b489).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_alloc_aligned_floor`](../../docs/core_catalog/bindings/seq.lm2#L1151)

  Получите выровненный размер, соответствующий запрошенному размеру, но за вычетом накладных расходов allocator, чтобы выделение оставалось в той же границе.

  **Результат:** Соответствующий размер с выравниванием/настилом.

  **Форма вызова [`apr_bucket_alloc_aligned_floor`](../../docs/core_catalog/bindings/seq.lm2#L1151):**

  ```lm2
  seq\apr_util\bucket_alloc_aligned_floor(input_list input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_buckets_alloc.c:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_alloc.c&lang=ru#line-125)

  Источник: [apr_buckets.h:966](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L966) · [apr_buckets.h:974](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L974)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_87c12bf88b69b8a5).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_alloc_create`](../../docs/core_catalog/bindings/seq.lm2#L2082)

  Создайте allocator сегментов. Причина, по которой allocator получает свою memory из пула apr_allocator_t, а не из самого пула, заключается в том, что allocator сегментов освобождает большие блоки memory обратно allocator, когда он закончит с ними, тем самым предотвращая рост объема memory, который произошел бы, если бы мы выделили memory из пула.

  **Форма вызова [`apr_bucket_alloc_create`](../../docs/core_catalog/bindings/seq.lm2#L2082):**

  ```lm2
  seq\apr_util\bucket_alloc_create(input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_buckets_alloc.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_alloc.c&lang=ru#line-63)

  Источник: [apr_buckets.h:935](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L935) · [apr_buckets.h:948](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L948)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_495c547084212257).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_alloc_create_ex`](../../docs/core_catalog/bindings/seq.lm2#L2004)

  Создайте allocator сегментов.

  **Форма вызова [`apr_bucket_alloc_create_ex`](../../docs/core_catalog/bindings/seq.lm2#L2004):**

  ```lm2
  seq\apr_util\bucket_alloc_create_ex(input_allocator)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_buckets_alloc.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_alloc.c&lang=ru#line-92)

  Источник: [apr_buckets.h:950](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L950) · [apr_buckets.h:958](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L958)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_7fcd663738e803ff).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_alloc_destroy`](../../docs/core_catalog/bindings/seq.lm2#L2055)

  Уничтожить allocator сегментов.

  **Форма вызова [`apr_bucket_alloc_destroy`](../../docs/core_catalog/bindings/seq.lm2#L2055):**

  ```lm2
  seq\apr_util\bucket_alloc_destroy(input_list)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_buckets_alloc.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_alloc.c&lang=ru#line-112)

  Источник: [apr_buckets.h:960](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L960) · [apr_buckets.h:964](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L964)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_cbe29002b4e8233a).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Менеджер памяти](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D0%BD%D0%B5%D0%B4%D0%B6%D0%B5%D1%80_%D0%BF%D0%B0%D0%BC%D1%8F%D1%82%D0%B8) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_copy_notimpl`](../../docs/core_catalog/bindings/seq.lm2#L1701)

  function-заполнитель, которая означает, что function копирования не была реализована для этого сегмента.

  **Результат:** APR_ENOTIMPL

  **Форма вызова [`apr_bucket_copy_notimpl`](../../docs/core_catalog/bindings/seq.lm2#L1701):**

  ```lm2
  seq\apr_util\bucket_copy_notimpl(input_e input_c)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_buckets.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets.c&lang=ru#line-37)

  Источник: [apr_buckets.h:1152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1152) · [apr_buckets.h:1159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1159)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_465f71e3af48ea5c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_destroy_noop`](../../docs/core_catalog/bindings/seq.lm2#L1991)

  function-заполнитель, которая означает, что для уничтожения этого контейнера не нужно делать ничего особенного. Это касается только сегментов, которые либо не имеют данных (корзины метаданных), либо сегментов, pointer данных которых указывает на что-то, что не является structure, зависящей от type сегмента, как в случае с простыми сегментами, где данные указывают на string, и сегментами канала, где данные указывают непосредственно на apr_file_t.

  **Форма вызова [`apr_bucket_destroy_noop`](../../docs/core_catalog/bindings/seq.lm2#L1991):**

  ```lm2
  seq\apr_util\bucket_destroy_noop(input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_buckets.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets.c&lang=ru#line-43)

  Источник: [apr_buckets.h:1162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1162) · [apr_buckets.h:1171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1171)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_c8accfc0286e9c2e).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_eos_create`](../../docs/core_catalog/bindings/seq.lm2#L2038)

  Создайте сегмент «Конец stream». Это указывает на то, что из stack фильтров больше не поступает данных. На этом этапе все фильтры должны быть промыты.

  **Результат:** Новый сегмент или NULL, если выделение не удалось.

  **Форма вызова [`apr_bucket_eos_create`](../../docs/core_catalog/bindings/seq.lm2#L2038):**

  ```lm2
  seq\apr_util\bucket_eos_create(input_list)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_buckets_eos.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_eos.c&lang=ru#line-37)

  Источник: [apr_buckets.h:1337](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1337) · [apr_buckets.h:1343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1343)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_b809c9baf30197b2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_eos_make`](../../docs/core_catalog/bindings/seq.lm2#L2017)

  Сделайте так, чтобы ведро перешло в ведро EOS. Это указывает на то, что из stack фильтров больше не поступает данных. На этом этапе все фильтры должны быть промыты.

  **Результат:** Новый сегмент или NULL, если выделение не удалось.

  **Форма вызова [`apr_bucket_eos_make`](../../docs/core_catalog/bindings/seq.lm2#L2017):**

  ```lm2
  seq\apr_util\bucket_eos_make(input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_buckets_eos.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_eos.c&lang=ru#line-27)

  Источник: [apr_buckets.h:1345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1345) · [apr_buckets.h:1352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1352)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_e6f00a40ef700cb3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_file_create`](../../docs/core_catalog/bindings/seq.lm2#L1725)

  Создайте корзину, ссылаясь на файл. Если файл усечен так, что сегмент файла, на который ссылается корзина, больше не существует, попытка чтения из корзины завершится неудачей с APR_EOF. apr_brigade_insert_file() , как правило, следует использовать для вставки файлов в бригады, поскольку эта function может правильно обрабатывать большие проблемы с файлами.

  **Результат:** Новый сегмент или NULL, если выделение не удалось.

  **Форма вызова [`apr_bucket_file_create`](../../docs/core_catalog/bindings/seq.lm2#L1725):**

  ```lm2
  seq\apr_util\bucket_file_create(input_fd input_offset input_len input_p input_list)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_buckets_file.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_file.c&lang=ru#line-174)

  Источник: [apr_buckets.h:1537](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1537) · [apr_buckets.h:1553](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1553)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_0ef445fe02ca12a5).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_file_enable_mmap`](../../docs/core_catalog/bindings/seq.lm2#L1552)

  Включить или отключить отображение memory для корзины FILE (по умолчанию включено)

  **Результат:** APR_SUCCESS в обычном режиме или error code, если операция не удалась.

  **Форма вызова [`apr_bucket_file_enable_mmap`](../../docs/core_catalog/bindings/seq.lm2#L1552):**

  ```lm2
  seq\apr_util\bucket_file_enable_mmap(input_b input_enabled)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_buckets_file.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_file.c&lang=ru#line-187)

  Источник: [apr_buckets.h:1573](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1573) · [apr_buckets.h:1579](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1579)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_958f6e27605bd115).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_file_make`](../../docs/core_catalog/bindings/seq.lm2#L1607)

  Сделать ведро, переданное в ведре, ссылкой на файл

  **Результат:** Новый сегмент или NULL, если выделение не удалось.

  **Форма вызова [`apr_bucket_file_make`](../../docs/core_catalog/bindings/seq.lm2#L1607):**

  ```lm2
  seq\apr_util\bucket_file_make(input_b input_fd input_offset input_len input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_buckets_file.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_file.c&lang=ru#line-154)

  Источник: [apr_buckets.h:1559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1559) · [apr_buckets.h:1569](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1569)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_8857cc632d12dd5e).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Файл](https://ru.wikipedia.org/wiki/%D0%A4%D0%B0%D0%B9%D0%BB) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_flush_create`](../../docs/core_catalog/bindings/seq.lm2#L2046)

  Создайте сливное ведро. Это указывает на то, что фильтры должны очистить свои данные. Нет никакой гарантии, что его смоют, но это лучшее, что мы можем сделать.

  **Результат:** Новый сегмент или NULL, если выделение не удалось.

  **Форма вызова [`apr_bucket_flush_create`](../../docs/core_catalog/bindings/seq.lm2#L2046):**

  ```lm2
  seq\apr_util\bucket_flush_create(input_list)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_buckets_flush.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_flush.c&lang=ru#line-37)

  Источник: [apr_buckets.h:1354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1354) · [apr_buckets.h:1361](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1361)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_16b38b973d744f16).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_flush_make`](../../docs/core_catalog/bindings/seq.lm2#L2025)

  Сделайте так, чтобы ведро перешло в ведро FLUSH. Это указывает на то, что фильтры должны очистить свои данные. Нет никакой гарантии, что его смоют, но это лучшее, что мы можем сделать.

  **Результат:** Новый сегмент или NULL, если выделение не удалось.

  **Форма вызова [`apr_bucket_flush_make`](../../docs/core_catalog/bindings/seq.lm2#L2025):**

  ```lm2
  seq\apr_util\bucket_flush_make(input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_buckets_flush.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_flush.c&lang=ru#line-27)

  Источник: [apr_buckets.h:1363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1363) · [apr_buckets.h:1370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1370)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_c852c4c74faf88dd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_free`](../../docs/core_catalog/bindings/seq.lm2#L1953)

  Свободная memory, ранее выделенная с помощью apr_bucket_alloc().

  **Форма вызова [`apr_bucket_free`](../../docs/core_catalog/bindings/seq.lm2#L1953):**

  ```lm2
  seq\apr_util\bucket_free(input_block)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_buckets_alloc.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_alloc.c&lang=ru#line-221)

  Источник: [apr_buckets.h:985](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L985) · [apr_buckets.h:989](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L989)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_bd5c5da21d4da640).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_immortal_create`](../../docs/core_catalog/bindings/seq.lm2#L1109)

  Создайте сегмент, относящийся к долгоживущим данным.

  **Результат:** Новый сегмент или NULL, если выделение не удалось.

  **Форма вызова [`apr_bucket_immortal_create`](../../docs/core_catalog/bindings/seq.lm2#L1109):**

  ```lm2
  seq\apr_util\bucket_immortal_create(input_buf input_nbyte input_list)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_buckets_simple.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_simple.c&lang=ru#line-68)

  Источник: [apr_buckets.h:1372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1372) · [apr_buckets.h:1379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1379)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_d4bf645cd002b30f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_immortal_make`](../../docs/core_catalog/bindings/seq.lm2#L1492)

  Сделайте так, чтобы сегмент, передаваемый в контейнере, ссылался на долгоживущие данные.

  **Результат:** Новый сегмент или NULL, если выделение не удалось.

  **Форма вызова [`apr_bucket_immortal_make`](../../docs/core_catalog/bindings/seq.lm2#L1492):**

  ```lm2
  seq\apr_util\bucket_immortal_make(input_b input_buf input_nbyte)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_buckets_simple.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_simple.c&lang=ru#line-56)

  Источник: [apr_buckets.h:1383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1383) · [apr_buckets.h:1390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1390)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_4559eed0add1a882).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_mmap_create`](../../docs/core_catalog/bindings/seq.lm2#L1757)

  Создайте сегмент, ссылающийся на memory, обработанную mmap().

  **Результат:** Новый сегмент или NULL, если выделение не удалось.

  **Форма вызова [`apr_bucket_mmap_create`](../../docs/core_catalog/bindings/seq.lm2#L1757):**

  ```lm2
  seq\apr_util\bucket_mmap_create(input_mm input_start input_length input_list)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_buckets_mmap.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_mmap.c&lang=ru#line-90)

  Источник: [apr_buckets.h:1474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1474) · [apr_buckets.h:1483](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1483)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_fa53ccef35c61dcb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_mmap_make`](../../docs/core_catalog/bindings/seq.lm2#L1625)

  Сделайте так, чтобы ведро, переданное в ведро, ссылалось на файл MMAP.

  **Результат:** Новый сегмент или NULL, если выделение не удалось.

  **Форма вызова [`apr_bucket_mmap_make`](../../docs/core_catalog/bindings/seq.lm2#L1625):**

  ```lm2
  seq\apr_util\bucket_mmap_make(input_b input_mm input_start input_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_buckets_mmap.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_mmap.c&lang=ru#line-71)

  Источник: [apr_buckets.h:1488](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1488) · [apr_buckets.h:1497](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1497)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_85dce27e290cab57).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_pipe_create`](../../docs/core_catalog/bindings/seq.lm2#L1739)

  Создайте ведро, ссылаясь на трубу.

  **Результат:** Новый сегмент или NULL, если выделение не удалось.

  **Форма вызова [`apr_bucket_pipe_create`](../../docs/core_catalog/bindings/seq.lm2#L1739):**

  ```lm2
  seq\apr_util\bucket_pipe_create(input_thispipe input_list)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_buckets_pipe.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_pipe.c&lang=ru#line-101)

  Источник: [apr_buckets.h:1519](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1519) · [apr_buckets.h:1525](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1525)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_c6d57eff7fad9ada).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_pipe_make`](../../docs/core_catalog/bindings/seq.lm2#L1586)

  Сделать ведро, переданное в ведре, ссылкой на трубу

  **Результат:** Новый сегмент или NULL, если выделение не удалось.

  **Форма вызова [`apr_bucket_pipe_make`](../../docs/core_catalog/bindings/seq.lm2#L1586):**

  ```lm2
  seq\apr_util\bucket_pipe_make(input_b input_thispipe)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_buckets_pipe.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_pipe.c&lang=ru#line-78)

  Источник: [apr_buckets.h:1528](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1528) · [apr_buckets.h:1534](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1534)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_8f805a9c42a84db8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_setaside_noop`](../../docs/core_catalog/bindings/seq.lm2#L1641)

  Эта function просто возвращает APR_SUCCESS, чтобы указать, что сегмент не требует, чтобы что-либо происходило для его function setaside(). Это подходит для сегментов с данными "immortal" — данные будут жить как минимум столько же, сколько и сегмент.

  **Результат:** APR_SUCCESS

  **Форма вызова [`apr_bucket_setaside_noop`](../../docs/core_catalog/bindings/seq.lm2#L1641):**

  ```lm2
  seq\apr_util\bucket_setaside_noop(input_data input_pool)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_buckets.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets.c&lang=ru#line-19)

  Источник: [apr_buckets.h:1120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1120) · [apr_buckets.h:1129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1129)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_b3ee05dd7b792069).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_setaside_notimpl`](../../docs/core_catalog/bindings/seq.lm2#L1649)

  function-заполнитель, которая означает, что function setaside не была реализована для этого сегмента.

  **Результат:** APR_ENOTIMPL

  **Форма вызова [`apr_bucket_setaside_notimpl`](../../docs/core_catalog/bindings/seq.lm2#L1649):**

  ```lm2
  seq\apr_util\bucket_setaside_notimpl(input_data input_pool)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_buckets.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets.c&lang=ru#line-25)

  Источник: [apr_buckets.h:1132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1132) · [apr_buckets.h:1139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1139)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_ce9b04c2a1a50a02).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_shared_copy`](../../docs/core_catalog/bindings/seq.lm2#L1678)

  Скопируйте сегмент с пересчетом, увеличивая reference count. Большинство type сегментов с reference count смогут использовать эту function в качестве function копирования без какой-либо дополнительной обработки, специфичной для type.

  **Результат:** APR_ENOMEM, если выделение не удалось; или APR_SUCCESS

  **Форма вызова [`apr_bucket_shared_copy`](../../docs/core_catalog/bindings/seq.lm2#L1678):**

  ```lm2
  seq\apr_util\bucket_shared_copy(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_buckets_refcount.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_refcount.c&lang=ru#line-33)

  Источник: [apr_buckets.h:1312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1312) · [apr_buckets.h:1321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1321)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_5faa19b502e2fb9e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_shared_destroy`](../../docs/core_catalog/bindings/seq.lm2#L1979)

  Уменьшите счетчик ссылок данных в сегменте. Эту function следует вызывать только function уничтожения сегментов конкретного type.

  **Результат:** TRUE или FALSE; TRUE , если reference count теперь равен нулю, что указывает на то, что сам общий ресурс может быть уничтожен вызывающим объектом.

  **Форма вызова [`apr_bucket_shared_destroy`](../../docs/core_catalog/bindings/seq.lm2#L1979):**

  ```lm2
  seq\apr_util\bucket_shared_destroy(input_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_buckets_refcount.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_refcount.c&lang=ru#line-44)

  Источник: [apr_buckets.h:1288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1288) · [apr_buckets.h:1296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1296)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_a5966b2f9444a8d4).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Строковый тип](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D0%BE%D0%BA%D0%BE%D0%B2%D1%8B%D0%B9_%D1%82%D0%B8%D0%BF) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_shared_make`](../../docs/core_catalog/bindings/seq.lm2#L1572)

  Инициализируйте сегмент, содержащий данные с подсчетом ссылок, которые могут быть разделены. Вызывающая сторона должна выделить сегмент, если необходимо, и инициализировать его field, зависящие от type, а также выделить и инициализировать свою собственную частную structure данных. Эту function следует вызывать только function создания сегментов конкретного type.

  **Результат:** Новый сегмент или NULL, если выделение не удалось.

  **Форма вызова [`apr_bucket_shared_make`](../../docs/core_catalog/bindings/seq.lm2#L1572):**

  ```lm2
  seq\apr_util\bucket_shared_make(input_b input_data input_start input_length)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_buckets_refcount.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_refcount.c&lang=ru#line-51)

  Источник: [apr_buckets.h:1270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1270) · [apr_buckets.h:1284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1284)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_c55598af80105969).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_shared_split`](../../docs/core_catalog/bindings/seq.lm2#L1167)

  Разделите сегмент на две части в заданной точке и настройте счетчик ссылок на базовые данные. Большинство type сегментов подсчета ссылок смогут использовать эту function в качестве function разделения без какой-либо дополнительной обработки, специфичной для type.

  **Результат:** APR_EINVAL, если точка не находится внутри сегмента; APR_ENOMEM, если выделение не удалось; или APR_SUCCESS

  **Форма вызова [`apr_bucket_shared_split`](../../docs/core_catalog/bindings/seq.lm2#L1167):**

  ```lm2
  seq\apr_util\bucket_shared_split(input_b input_point)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_buckets_refcount.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_refcount.c&lang=ru#line-19)

  Источник: [apr_buckets.h:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1298) · [apr_buckets.h:1309](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1309)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_e939898eca2903cd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_simple_copy`](../../docs/core_catalog/bindings/seq.lm2#L1688)

  Скопируйте простое ведро. Большинство сегментов без подсчета ссылок, которые допускают множественные ссылки на один и тот же блок данных (например, временные и бессмертные), будут использовать это в качестве function копирования без какой-либо дополнительной обработки, зависящей от type.

  **Результат:** APR_ENOMEM, если выделение не удалось; или APR_SUCCESS

  **Форма вызова [`apr_bucket_simple_copy`](../../docs/core_catalog/bindings/seq.lm2#L1688):**

  ```lm2
  seq\apr_util\bucket_simple_copy(input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_buckets_simple.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_simple.c&lang=ru#line-19)

  Источник: [apr_buckets.h:1254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1254) · [apr_buckets.h:1264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1264)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_fa64cb98902e85f4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_simple_split`](../../docs/core_catalog/bindings/seq.lm2#L1177)

  Разделите простое ведро на две части в заданной точке. Большинство сегментов без reference count, которые допускают множественные ссылки на один и тот же блок данных (например, временные и бессмертные), будут использовать это в качестве function разделения без какой-либо дополнительной обработки, зависящей от type.

  **Результат:** APR_EINVAL, если точка не находится внутри сегмента; APR_ENOMEM, если выделение не удалось; или APR_SUCCESS

  **Форма вызова [`apr_bucket_simple_split`](../../docs/core_catalog/bindings/seq.lm2#L1177):**

  ```lm2
  seq\apr_util\bucket_simple_split(input_b input_point)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_buckets_simple.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_simple.c&lang=ru#line-28)

  Источник: [apr_buckets.h:1240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1240) · [apr_buckets.h:1251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1251)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_1f341daac9b324bb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_socket_create`](../../docs/core_catalog/bindings/seq.lm2#L1896)

  Создайте корзину, ссылаясь на socket.

  **Результат:** Новый сегмент или NULL, если выделение не удалось.

  **Форма вызова [`apr_bucket_socket_create`](../../docs/core_catalog/bindings/seq.lm2#L1896):**

  ```lm2
  seq\apr_util\bucket_socket_create(input_thissock input_list)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_buckets_socket.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_socket.c&lang=ru#line-96)

  Источник: [apr_buckets.h:1502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1502) · [apr_buckets.h:1508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1508)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_d1cf72281c1fbb59).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_socket_make`](../../docs/core_catalog/bindings/seq.lm2#L1663)

  Сделайте так, чтобы ведро, переданное в ведро, ссылалось на socket

  **Результат:** Новый сегмент или NULL, если выделение не удалось.

  **Форма вызова [`apr_bucket_socket_make`](../../docs/core_catalog/bindings/seq.lm2#L1663):**

  ```lm2
  seq\apr_util\bucket_socket_make(input_b input_thissock)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_buckets_socket.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_socket.c&lang=ru#line-78)

  Источник: [apr_buckets.h:1510](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1510) · [apr_buckets.h:1516](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1516)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_d462d986c1b01e75).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сокет (программный интерфейс)](https://ru.wikipedia.org/wiki/%D0%A1%D0%BE%D0%BA%D0%B5%D1%82_%28%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D0%BD%D1%8B%D0%B9_%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%29) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_split_notimpl`](../../docs/core_catalog/bindings/seq.lm2#L1204)

  function-заполнитель, которая означает, что function разделения не была реализована для этого сегмента.

  **Результат:** APR_ENOTIMPL

  **Форма вызова [`apr_bucket_split_notimpl`](../../docs/core_catalog/bindings/seq.lm2#L1204):**

  ```lm2
  seq\apr_util\bucket_split_notimpl(input_data input_point)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_buckets.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets.c&lang=ru#line-31)

  Источник: [apr_buckets.h:1142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1142) · [apr_buckets.h:1149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1149)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_817c715a5d5d94b8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_transient_create`](../../docs/core_catalog/bindings/seq.lm2#L1118)

  Создайте сегмент, ссылаясь на данные в stack.

  **Результат:** Новый сегмент или NULL, если выделение не удалось.

  **Форма вызова [`apr_bucket_transient_create`](../../docs/core_catalog/bindings/seq.lm2#L1118):**

  ```lm2
  seq\apr_util\bucket_transient_create(input_buf input_nbyte input_list)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_buckets_simple.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_simple.c&lang=ru#line-109)

  Источник: [apr_buckets.h:1394](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1394) · [apr_buckets.h:1401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1401)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_335ccf2dc8107726).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_transient_make`](../../docs/core_catalog/bindings/seq.lm2#L1501)

  Сделайте так, чтобы ведро, переданное в ведро, ссылалось на данные stack

  **Результат:** Новый сегмент или NULL, если выделение не удалось.

  **Форма вызова [`apr_bucket_transient_make`](../../docs/core_catalog/bindings/seq.lm2#L1501):**

  ```lm2
  seq\apr_util\bucket_transient_make(input_b input_buf input_nbyte)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [apr_buckets_simple.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_simple.c&lang=ru#line-98)

  Источник: [apr_buckets.h:1405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1405) · [apr_buckets.h:1412](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1412)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_69ec586bff4816db).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

### Численный помощник

| Аргументы | Назначение и использование |
| --- | --- |
| `s`, `z` | В kf_gammap s — параметр формы, z — верхний предел интегрирования регуляризованной нижней неполной гамма-функции P(s, z). |

- [`seq\kf_gammap`](../../docs/core_catalog/bindings/seq.lm2#L2720)

  **Форма вызова [`kf_gammap`](../../docs/core_catalog/bindings/seq.lm2#L2720):**

  ```lm2
  seq\klib\kf_gammap(input_s input_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [kmath.c:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.c&lang=ru#line-364)

  Источник: [kmath.h:30](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmath.h#L30)

  [Полная справка](../../docs/core_catalog/bindings/help/base_klib.ru.md#method-capi_488079c8de741d53).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Хеш-таблица](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0) · [Википедия: Структура данных](https://ru.wikipedia.org/wiki/%D0%A1%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B0_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Репозиторий: klib](https://github.com/attractivechaos/klib)

[Все группы операторов](../operators.ru.md) · [Последовательности](seq.ru.md)
