# Типы данных

Типы данных — библиотека HDF5.

[Все группы операторов](../operators.ru.md) · [Иерархические научные данные](document-hdf5.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\hdf5`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| HDF5 | [Справка](../../docs/core_catalog/bindings/scientific_formats_hdf5.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L40337) | Чтение и запись иерархических наборов данных, многомерных массивов и метаданных. |

<a id="purpose-datatypes"></a>
## Типы данных

Тип HDF5 описывает размер, порядок байтов и состав элемента: число, строку, массив или compound. Его можно построить, сравнить и использовать при передаче данных; изменяемый тип закрывают после работы.

### Параметры типов и синхронизация

| Аргументы | Назначение и использование |
| --- | --- |
| `type_id` | Идентификатор типа значения. Mem_type_id описывает представление в памяти, отдельно от типа хранения dataset. |
| `size`, `prec`, `offset`, `spos`, `epos`, `esize`, `mpos`, `msize` | Размер, точность и размещение полей типа: позиции/размеры знака, экспоненты и мантиссы, порядок байтов и параметры строк. Get читает параметр типа, set меняет его. |
| `lock_count`, `acquired`, `count`, `num_threads` | Состояние блокировки H5TS: число захватов, признак успешного получения и количество потоков. |

- [`document\hdf5\H5TSmutex_acquire`](../../docs/core_catalog/bindings/document.lm2#L59442)

  HDF5 процедуры lock глобальной библиотеки

  **Результат:** Неотрицательный в случае успеха / Отрицательный в случае неудачи

  --------------------------------------------------------------------------

  **Форма вызова [`H5TSmutex_acquire`](../../docs/core_catalog/bindings/document.lm2#L59442):**

  ```lm2
  document\hdf5\hdf5\H5TSmutex_acquire(input_lock_count input_acquired)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  --------------------------------------------------------------------------
  function: H5TSmutex_acquire

  Цель: попытка получить глобальную lock библиотеки HDF5. Должен предшествовать вызов H5TSmutex_release().

  parameter:
  lock_count; IN: Счетчик блокировок, которые удерживались во mutex до его освобождения; OUT: была ли получена глобальная lock библиотеки HDF5.

  </details>

  **Реализация C:** [H5TS.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5TS.c&lang=ru#line-89)

  Источник: [H5TS.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5TS.c&lang=ru#line-74) · [H5TSdevelop.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5TSdevelop.h&lang=ru#line-41) · [Адаптер LMX: document.lm2:59432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-59432)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_50460e24e50df682).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5TSmutex_get_attempt_count`](../../docs/core_catalog/bindings/document.lm2#L59775)

  ------------------------------------------------------------------------- function: H5TSmutex_get_attempt_count

  **Результат:** Неотрицательный в случае успеха / Отрицательный в случае неудачи

  Программист: Ходжун Тан Джун 24, 2019

  --------------------------------------------------------------------------

  **Форма вызова [`H5TSmutex_get_attempt_count`](../../docs/core_catalog/bindings/document.lm2#L59775):**

  ```lm2
  document\hdf5\hdf5\H5TSmutex_get_attempt_count(input_count)
  ```

  <a id="worked-capi_1b56109f4d003fe2"></a>
  **Пример на LMX · `H5TSmutex_get_attempt_count`**

  Проверим ответ HDF5 после `H5TSmutex_get_attempt_count`.

  ```lm2
  document\hdf5\hdf5\herr_t: status := document\hdf5\hdf5\H5TSmutex_get_attempt_count(count)
  int: failed := status < 0
  ```

  Отрицательный результат означает ошибку. Нулевой и положительный коды эту проверку проходят.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: Получить текущее количество попыток глобальной lock.

  </details>

  **Реализация C:** [H5TS.c:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5TS.c&lang=ru#line-116)

  Источник: [H5TS.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5TS.c&lang=ru#line-103) · [H5TSdevelop.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5TSdevelop.h&lang=ru#line-44) · [Адаптер LMX: document.lm2:59767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-59767)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_1b56109f4d003fe2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5TSmutex_release`](../../docs/core_catalog/bindings/document.lm2#L59787)

  ------------------------------------------------------------------------- function: H5TSmutex_release

  **Результат:** Неотрицательный в случае успеха / Отрицательный в случае неудачи
  --------------------------------------------------------------------------

  **Форма вызова [`H5TSmutex_release`](../../docs/core_catalog/bindings/document.lm2#L59787):**

  ```lm2
  document\hdf5\hdf5\H5TSmutex_release(input_lock_count)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: Снимает глобальную lock библиотеки HDF5. За этим должен следовать вызов H5TSmutex_acquire().

  Это должно использоваться приложениями для временного снятия lock, чтобы либо выполнить собственную многопоточную работу, либо передать управление другому thread с помощью HDF5. Значение, возвращаемое в lock_count, должно быть передано в H5TSmutex_acquire(), чтобы возобновить согласованное состояние библиотеки.

  parameter:
  lock_count; OUT: Текущий счетчик блокировок для вызывающего thread.

  </details>

  **Реализация C:** [H5TS.c:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5TS.c&lang=ru#line-144)

  Источник: [H5TS.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5TS.c&lang=ru#line-127) · [H5TSdevelop.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5TSdevelop.h&lang=ru#line-43) · [Адаптер LMX: document.lm2:59779](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-59779)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_47af2c3ad88d2863).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5TSset_internal_threads`](../../docs/core_catalog/bindings/document.lm2#L59869)

  H5TSset_internal_threads() направляет библиотеку HDF5 к нашим thread num_threads для ускорения распараллеливаемых операций.

  **Результат:** \herr_t

  Неотрицательный в случае успеха / Отрицательный в случае неудачи
  --------------------------------------------------------------------------

  **Форма вызова [`H5TSset_internal_threads`](../../docs/core_catalog/bindings/document.lm2#L59869):**

  ```lm2
  document\hdf5\hdf5\H5TSset_internal_threads(input_num_threads)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  В настоящее время это используется только для ускорения операций чтения для фрагментированных dataset, к которым либо применены фильтры данных, либо для которых фрагменты достаточно малы, чтобы поместиться в cache. В этом случае библиотека распараллеливает чтение с диска, операции фильтрации данных и операцию разброса memory. Однако все эти операции в настоящее время защищены mutex, поэтому прироста производительности не ожидается, и эта function является чисто экспериментальной. В будущем эти mutex будут ослаблены, чтобы обеспечить ускорение производительности.

  В настоящее время библиотека немедленно создаст thread `num_threads` и сохранит их до тех пор, пока эта function не будет вызвана снова. Вызов этой function с `num_threads`, установленным в `0` или `1`, завершит эти thread и отключит внутреннюю многопоточность.

  В настоящее время это используется только для ускорения чтения необработанных данных из фрагментированных dataset. Это произойдет при выполнении следующих условий:
  Эту function необходимо вызывать с помощью `num_threads` > `0` . H5Pset_io_threads() , ее нельзя вызывать с `threads_enabled`, установленным на `false`.

  Выбор ввода/вывода не должен использоваться. См. H5Pset_selection_io().

  По крайней мере один фрагмент должен существовать на диске и не кэшироваться cache фрагментов dataset. Для нефильтрованных dataset cache фрагментов должен быть достаточно большим, чтобы вместить хотя бы один фрагмент. См.

  H5Pset_chunk_cache(). Ни один фильтр данных не входит повторно в HDF5 API. . Все фильтры данных должны установить flag возможности `H5Z_FEAT_FILTER_NO_H5_CALLS`.

  Драйвер файла не должен повторно входить в HDF5 API. . Он должен установить flag возможности H5FD_FEAT_READWRITE_NO_H5_CALLS. Для одновременного выполнения фильтра данных этот фильтр должен быть thread-safe и сообщать об этой возможности с помощью flag возможности H5Z_FEAT_FILTER_THREADSAFE.

  В файле не должен использоваться файловый драйвер на основе MPI.

  --------------------------------------------------------------------------
  function: H5TSset_internal_threads

  Назначение: устанавливает количество thread, которые библиотека может использовать внутри себя для ускорения распараллеливаемых операций.
  Это число добавляется к main thread, который библиотека в настоящее время не использует для параллельного выполнения этого type.

  Создает глобальный thread pool для библиотеки HDF5, который будет использоваться для ускорения распараллеливаемых операций, или уничтожает его, если num_threads == 0.

  Эта function использует stack ошибок, поскольку она не предназначена для вызова в параллельном разделе.

  parameter:
  num_threads; IN: Количество thread, используемых для внутреннего параллельного выполнения.

  Примечание. Эта function присутствует только в том случае, если библиотека построена с поддержкой thread, т. е. когда определен `H5_HAVE_THREADS`.  Это обычный случай; исключениями являются сборки без пакета потоковой обработки и статических библиотек в Windows.

  Примечание. Использование этой function может увеличить использование memory во время параллельных операций из-за необходимости одновременного сохранения состояния каждого thread.

  предупреждение: ошибки, которые печатаются внутри области thread, например фильтрами данных, в настоящее время не учитывают настройки ошибок, отличные от настроек по умолчанию, за исключением того, что если ошибки отключены в родительском thread, например, с помощью #H5E_BEGIN_TRY или H5Epause_stack(), они также будут отключены в дочерних thread.

  с: 2.3.0

  </details>

  **Реализация C:** [H5TS.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5TS.c&lang=ru#line-183)

  Источник: [H5TS.c:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5TS.c&lang=ru#line-159) · [H5TSpublic.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5TSpublic.h&lang=ru#line-45) · [Адаптер LMX: document.lm2:59860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-59860)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_05b8e443f7e4c8ab).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tset_cset`](../../docs/core_catalog/bindings/document.lm2#L47501)

  H5Tset_cset() устанавливает набор символов, который будет использоваться в dataset со строковым или символьным datatype.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tset_cset`](../../docs/core_catalog/bindings/document.lm2#L47501):**

  ```lm2
  document\hdf5\hdf5\H5Tset_cset(input_type_id input_cset)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Допустимые значения для cset включают следующее:

  Например, если набор символов для datatype `type_id` установлен на #H5T_CSET_UTF8, строковые или символьные данные datatype dtype_id будут закодированы с использованием набора символов UTF-8 Unicode.

  ASCII и UTF-8 Unicode — единственные поддерживаемые в настоящее время кодировки символов. Расширенные кодировки ASCII (например, ISO 8859) a не поддерживаются. Эта политика кодирования не поддерживается библиотекой HDF5. Использование кодировок, отличных от ASCII и UTF-8 , может привести к проблемам совместимости и удобства использования.

  Обратите внимание, что H5Tset_cset() устанавливает набор символов для символьного или строкового datatype, а H5Pset_char_encoding() устанавливает набор символов, используемый для ссылки или имени атрибута HDF5.

  -------------------------------------------------------------------------
  function: H5Tset_cset

  Назначение: HDF5 умеет различать наборы символов разных национальностей и конвертировать между ними, насколько это возможно.

  с: 1.0.0

  </details>

  **Реализация C:** [H5Tcset.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcset.c&lang=ru#line-77)

  Источник: [H5Tcset.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcset.c&lang=ru#line-65) · [H5Tpublic.h:2969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=ru#line-2969) · [Адаптер LMX: document.lm2:47491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-47491)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_215755e41005b713).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tset_ebias`](../../docs/core_catalog/bindings/document.lm2#L56130)

  H5Tset_ebias() устанавливает смещение экспоненты для type с плавающей запятой.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tset_ebias`](../../docs/core_catalog/bindings/document.lm2#L56130):**

  ```lm2
  document\hdf5\hdf5\H5Tset_ebias(input_type_id input_ebias)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5Tset_ebias

  Назначение: устанавливает смещение экспоненты для type с плавающей запятой.

  с: 1.0.0

  </details>

  **Реализация C:** [H5Tfloat.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tfloat.c&lang=ru#line-177)

  Источник: [H5Tfloat.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tfloat.c&lang=ru#line-167) · [H5Tpublic.h:2914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=ru#line-2914) · [Адаптер LMX: document.lm2:56120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-56120)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_cbb0994cd6fcac71).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tset_fields`](../../docs/core_catalog/bindings/document.lm2#L56531)

  H5Tset_fields() устанавливает расположение и размеры различных битовых field с плавающей запятой. Позиции field представляют собой позиции bit в значимой области datatype. bit нумеруются, начиная с нулевого младшего bit.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tset_fields`](../../docs/core_catalog/bindings/document.lm2#L56531):**

  ```lm2
  document\hdf5\hdf5\H5Tset_fields(input_type_id input_spos input_epos input_esize input_mpos input_msize)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  field не могут выходить за пределы количества bit точности, а также не могут перекрываться друг с другом.

  -------------------------------------------------------------------------
  function: H5Tset_fields

  Цель: устанавливает расположение и размеры различных битовых field с плавающей запятой.  Позиции field представляют собой позиции bit в значимой области datatype.  bit нумеруются, начиная с нулевого младшего bit.

  field не могут выходить за пределы количества bit точности, а также не могут перекрываться друг с другом.

  Примечание. Размер и точность, а также любое offset для datatype с плавающей запятой обычно следует устанавливать соответствующим образом перед вызовом H5Tset_fields(). В противном случае H5Tset_fields() может дать сбой при проверке соответствия значений данному datatype.

  Однако если точность datatype с плавающей запятой будет уменьшена во время его создания с помощью вызова H5Tset_precision(), то вместо этого сначала следует вызвать H5Tset_fields(), чтобы установить соответствующие значения для `spos`, `epos`, `esize`, `mpos`
   и `msize`, прежде чем уменьшать точность datatype с помощью H5Tset_precision(). Это вызывает особую озабоченность, если в качестве отправной точки был скопирован другой datatype с плавающей запятой.

  с: 1.0.0

  </details>

  **Реализация C:** [H5Tfloat.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tfloat.c&lang=ru#line-91)

  Источник: [H5Tfloat.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tfloat.c&lang=ru#line-75) · [H5Tpublic.h:2876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=ru#line-2876) · [Адаптер LMX: document.lm2:56515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-56515)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_28b3da9970e88326).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tset_inpad`](../../docs/core_catalog/bindings/document.lm2#L47566)

  H5Tset_inpad() Если какие-либо внутренние bit type с плавающей запятой не используются (то есть те значащие bit, которые не являются частью знака, экспоненты или мантиссы), то H5Tset_inpad() будет заполнен в соответствии со значением свойства дополнения inpad. Допустимые type заполнения: это H5T_pad_t_snip.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tset_inpad`](../../docs/core_catalog/bindings/document.lm2#L47566):**

  ```lm2
  document\hdf5\hdf5\H5Tset_inpad(input_type_id input_pad)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5Tset_inpad

  Назначение: если какие-либо внутренние bit type с плавающей запятой не используются (то есть те значащие bit, которые не являются частью знака, экспоненты или мантиссы), то они будут заполнены в соответствии со значением этого свойства.

  с: 1.0.0

  </details>

  **Реализация C:** [H5Tfloat.c:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tfloat.c&lang=ru#line-323)

  Источник: [H5Tfloat.c:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tfloat.c&lang=ru#line-310) · [H5Tpublic.h:2948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=ru#line-2948) · [Адаптер LMX: document.lm2:47554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-47554)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_0faaa69725511b6b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tset_norm`](../../docs/core_catalog/bindings/document.lm2#L47532)

  H5Tset_norm() устанавливает нормализацию мантиссы datatype с плавающей запятой. Допустимые type нормализации: этот H5T_norm_t_snip.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tset_norm`](../../docs/core_catalog/bindings/document.lm2#L47532):**

  ```lm2
  document\hdf5\hdf5\H5Tset_norm(input_type_id input_norm)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5Tset_norm

  Назначение: устанавливает method нормализации мантиссы для datatype с плавающей запятой.

  с: 1.0.0

  </details>

  **Реализация C:** [H5Tfloat.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tfloat.c&lang=ru#line-247)

  Источник: [H5Tfloat.c:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tfloat.c&lang=ru#line-236) · [H5Tpublic.h:2930](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=ru#line-2930) · [Адаптер LMX: document.lm2:47521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-47521)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_9ecade3369b613cb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tset_offset`](../../docs/core_catalog/bindings/document.lm2#L56147)

  H5Tset_offset() устанавливает битовое offset первого значимого bit.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Пример из документации:**

  ```unparsed
           0:  [ pad]  [0x11]  [0x22]  [ pad]
           1:  [ pad]  [0x22]  [0x11]  [ pad]
           2:  [0x11]  [ pad]  [ pad]  [0x22]
           3:  [0x22]  [ pad]  [ pad]  [0x11]
  ```

  **Форма вызова [`H5Tset_offset`](../../docs/core_catalog/bindings/document.lm2#L56147):**

  ```lm2
  document\hdf5\hdf5\H5Tset_offset(input_type_id input_offset)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  H5Tset_offset() устанавливает битовое offset первого значимого bit. Значимые bit atomic данных могут быть смещены от начала memory для этих данных на величину заполнения. Свойство offset определяет количество bit заполнения, которые отображаются «справа» от значения. То есть, если у нас есть битовые данные 32 с bit точности 16, имеющими значение 0x1122, то они будут размещены в memory следующим образом (от address меньшего byte к address большего byte): Если offset увеличивается, то общий размер также увеличивается, если необходимо, чтобы предотвратить зависание значительных bit значения за границей datatype.

  offset #H5T_STRING не может быть установлено ни на что, кроме нуля.

  При вызове с datatype #H5T_COMPLEX H5Tset_offset() устанавливает offset для базового datatype type комплексного числа.

  -------------------------------------------------------------------------
  function: H5Tset_offset

  Назначение: Устанавливает битовое offset первого значимого bit.  Значимые bit atomic данных могут быть смещены от начала memory для этих данных на величину заполнения. Свойство offset определяет количество bit заполнения, которые появляются в значении "right of".  То есть, если у нас есть битовые данные 32 с bit точности 16, имеющими значение 0x1122, то они будут размещены в memory как (от address меньшего byte к address большего byte):

  Big Big Little Little Endian Endian Endian offset=0 offset=16 offset=0 offset=16

  0:  [ pad] [0x11] [0x22] [pad] 1: [pad] [0x22] [0x11] [pad] 2: [0x11] [pad] [pad] [0x22] 3: [0x22] [pad] [pad] [0x11]

  Если offset увеличивается, то при необходимости увеличивается и общий размер, чтобы предотвратить выступление значительных bit значения за границу datatype.

  offset H5T_STRING не может быть установлено ни на что, кроме нуля.

  с: 1.0.0

  </details>

  **Реализация C:** [H5Toffset.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Toffset.c&lang=ru#line-153)

  Источник: [H5Toffset.c:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Toffset.c&lang=ru#line-120) · [H5Tpublic.h:2803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=ru#line-2803) · [Адаптер LMX: document.lm2:56134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-56134)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_07109a604cd98d8f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tset_order`](../../docs/core_catalog/bindings/document.lm2#L47549)

  H5Tset_order() устанавливает byte order datatype.\n byte order в настоящее время может быть установлен на любое из следующих значений: это H5T_order_t_snip #H5T_ORDER_MIXED (3)  является допустимым значением для порядка только тогда, когда оно возвращается function H5Tget_order(); его нельзя установить с помощью H5Tset_order().

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tset_order`](../../docs/core_catalog/bindings/document.lm2#L47549):**

  ```lm2
  document\hdf5\hdf5\H5Tset_order(input_type_id input_order)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  #H5T_ORDER_NONE (4)  — допустимое значение для заказа, но оно не имеет никакого эффекта. Он действителен только для string фиксированной длины, а также ссылок на object и регионы и не указывает «особого порядка».

  byte order производного datatype изначально такой же, как и в родительском type, но его можно изменить с помощью H5Tset_order().

  Эту function нельзя использовать с datatype после его фиксации.

  datatype ENUM: byte order должен быть установлен до определения любого member в ENUM.
  Составные datatype: byte order устанавливается индивидуально для каждого member составного datatype; member составного datatype не обязательно должны иметь одинаковый byte order.
  Непрозрачные datatype: byte order можно установить, но это не имеет никакого эффекта.

  -------------------------------------------------------------------------
  function: H5Tset_order

  Назначение: устанавливает byte order для datatype.

  Примечания: Существуют некоторые ограничения на эту операцию:
  1. Для type перечисления member еще не должны быть определены.
  2. H5T_ORDER_NONE on работает только для ссылок и string фиксированной длины.
  3. Для непрозрачного type порядок будет игнорироваться.
  4. Для составного type все вышеперечисленные ограничения применяются к member.

  примечание: Особые соображения:
  с: 1.0.0

  </details>

  **Реализация C:** [H5Torder.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Torder.c&lang=ru#line-177)

  Источник: [H5Torder.c:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Torder.c&lang=ru#line-159) · [H5Tpublic.h:2731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=ru#line-2731) · [Адаптер LMX: document.lm2:47537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-47537)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_b424179bd754d289).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tset_pad`](../../docs/core_catalog/bindings/document.lm2#L47582)

  H5Tset_pad() устанавливает type заполнения младших и старших bit. Доступные значения: \padding_type.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tset_pad`](../../docs/core_catalog/bindings/document.lm2#L47582):**

  ```lm2
  document\hdf5\hdf5\H5Tset_pad(input_type_id input_lsb input_msb)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5Tset_pad

  Цель: Устанавливает type контактных площадок LSB и MSB.

  с: 1.2.0

  </details>

  **Реализация C:** [H5Tpad.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpad.c&lang=ru#line-72)

  Источник: [H5Tpad.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpad.c&lang=ru#line-62) · [H5Tpublic.h:2840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=ru#line-2840) · [Адаптер LMX: document.lm2:47571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-47571)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_492f7dc636809e9c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tset_precision`](../../docs/core_catalog/bindings/document.lm2#L56162)

  H5Tset_precision() устанавливает точность atomic datatype. Точность — это количество значащих bit, которое, если не присутствует дополнение, в 8 раз превышает значение, возвращаемое функцией H5Tget_size().

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tset_precision`](../../docs/core_catalog/bindings/document.lm2#L56162):**

  ```lm2
  document\hdf5\hdf5\H5Tset_precision(input_type_id input_prec)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  При увеличении precision сначала уменьшается offset,
  а затем увеличивается size, чтобы значащие bits не выходили
  за границу datatype ("hang over").

  Изменение precision для #H5T_STRING автоматически изменяет
  и size. Precision должна быть кратна 8.

  При уменьшении precision floating point type сначала задайте
  положение и размеры fields sign, mantissa и exponent.

  При call с datatype #H5T_COMPLEX function H5Tset_precision() задаёт
  точность базового datatype type комплексного числа.

  -------------------------------------------------------------------------
  function: H5Tset_precision

  Назначение: устанавливает точность datatype.  Точность — это количество значащих bit, которое, если не присутствует дополнение, в 8 раз превышает значение, возвращаемое function H5Tget_size().

  Если точность увеличивается, то offset уменьшается, а затем размер увеличивается, чтобы обеспечить значительную значимость.
  bit не "hang over" являются границей datatype.

  Свойство точности string доступно read-only.

  При уменьшении точности type с плавающей запятой сначала установите расположение и размеры field знака, мантиссы и экспоненты.

  с: 1.0.0

  </details>

  **Реализация C:** [H5Tprecis.c:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tprecis.c&lang=ru#line-120)

  Источник: [H5Tprecis.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tprecis.c&lang=ru#line-97) · [H5Tpublic.h:2770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=ru#line-2770) · [Адаптер LMX: document.lm2:56151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-56151)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_f6dbb04b9c86811c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tset_sign`](../../docs/core_catalog/bindings/document.lm2#L47597)

  H5Tset_sign() устанавливает свойство знака для integer type: \sign_prop

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tset_sign`](../../docs/core_catalog/bindings/document.lm2#L47597):**

  ```lm2
  document\hdf5\hdf5\H5Tset_sign(input_type_id input_sign)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5Tset_sign

  Назначение: устанавливает свойство знака для integer.

  с: 1.0.0

  </details>

  **Реализация C:** [H5Tfixed.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tfixed.c&lang=ru#line-98)

  Источник: [H5Tfixed.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tfixed.c&lang=ru#line-88) · [H5Tpublic.h:2859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=ru#line-2859) · [Адаптер LMX: document.lm2:47587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-47587)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_7f98079849508380).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tset_size`](../../docs/core_catalog/bindings/document.lm2#L56176)

  H5Tset_size() устанавливает общий размер `size` в byte для datatype.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tset_size`](../../docs/core_catalog/bindings/document.lm2#L56176):**

  ```lm2
  document\hdf5\hdf5\H5Tset_size(input_type_id input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  size должен быть положительным, кроме случая, когда передано #H5T_VARIABLE
  и datatype является string datatype.

  Numeric datatypes: если datatype является atomic и после уменьшения size
  его значащие bits выходят за новую границу, свойство offset уменьшается
  в сторону нуля. Если offset достиг нуля, а значащие bits всё ещё выходят
  за границу, уменьшается количество значащих bits.

  String или character datatypes: size для string datatype должен включать
  место для null-terminator character, иначе он не сохраняется на диск
  и не считывается с диска. Изменение size string автоматически устанавливает
  precision в `8*size.`

  Variable-length string datatypes: если `dtype_id` — variable-length string,
  size обычно задаётся как #H5T_VARIABLE. См. \ref_vlen_strings.

  Compound datatypes: function позволяет увеличивать и уменьшать size compound
  datatype. Если новый size не вмещает все member fields, function завершается
  ошибкой.

  Неподдерживаемые datatypes: function нельзя использовать для enumerated
  datatypes (#H5T_ENUM), array datatypes (#H5T_ARRAY), variable-length array
  datatypes (#H5T_VLEN), reference datatypes (#H5T_REFERENCE) и complex number
  datatypes (#H5T_COMPLEX).

  -------------------------------------------------------------------------
  Function:    H5Tset_size

  Назначение: задаёт общий size datatype в bytes. Для reference datatypes
  эта операция не разрешена. Если после уменьшения size значащие bits выходят
  за новую границу, свойство offset уменьшается в сторону нуля. Если offset
  достиг нуля, а значащие bits всё ещё выходят за границу, уменьшается их количество.

  Изменение size H5T_STRING автоматически устанавливает precision в 8*size.

  Все datatypes имеют положительный size.

  см.: H5Tget_size()

  с: 1.0.0

  </details>

  **Реализация C:** [H5T.c:3092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=ru#line-3092)

  Источник: [H5T.c:3070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=ru#line-3070) · [H5Tpublic.h:2683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=ru#line-2683) · [Адаптер LMX: document.lm2:56166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-56166)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_64f4825519d26d70).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tset_strpad`](../../docs/core_catalog/bindings/document.lm2#L47612)

  H5Tset_strpad() определяет type заполнения, используемый для строкового datatype.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tset_strpad`](../../docs/core_catalog/bindings/document.lm2#L47612):**

  ```lm2
  document\hdf5\hdf5\H5Tset_strpad(input_type_id input_strpad)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  method, используемый для хранения string символов, зависит от языка программирования.  C обычно завершает string нулем, в то время как Fortran выравнивает их по левому краю и дополняет string пробелами.

  Допустимые значения `strpad` следующие:
  \str_pad_type При преобразовании более длинной string в более короткую происходит следующее. Если более короткая string — #H5T_STR_NULLPAD или #H5T_STR_SPACEPAD, то string просто усекается. Если короткая string — #H5T_STR_NULLTERM, она усекается и добавляется нулевой знак завершения.

  При преобразовании более короткой string в более длинную более длинная string дополняется в конце добавлением нулей или пробелов.

  -------------------------------------------------------------------------
  function: H5Tset_strpad

  Цель: method, используемый для хранения string символов, различается в зависимости от языка программирования: C обычно завершает string нулем, а Фортран выравнивает их по левому краю и дополняет пробелами.	Это свойство определяет механизм хранения string.

  При преобразовании длинной string в короткую, если короткой string является H5T_STR_NULLPAD или H5T_STR_SPACEPAD, string просто усекается; в противном случае, если короткая string равна H5T_STR_NULLTERM, она будет усечена и добавлен нулевой терминатор.

  При преобразовании короткой string в длинную длинная string дополняется в конце добавлением нулей или пробелов.

  с: 1.0.0

  </details>

  **Реализация C:** [H5Tstrpad.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tstrpad.c&lang=ru#line-88)

  Источник: [H5Tstrpad.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tstrpad.c&lang=ru#line-65) · [H5Tpublic.h:3002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=ru#line-3002) · [Адаптер LMX: document.lm2:47602](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-47602)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_9c768ec7712a6fbb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tset_tag`](../../docs/core_catalog/bindings/document.lm2#L48421)

  H5Tset_tag() помечает непрозрачный datatype `type` описательным идентификатором ASCII, `tag.`.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tset_tag`](../../docs/core_catalog/bindings/document.lm2#L48421):**

  ```lm2
  document\hdf5\hdf5\H5Tset_tag(input_type input_tag)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  тег предназначен для предоставления краткого описания; максимальный размер жестко запрограммирован в библиотеке HDF5 как 256 byte (#H5T_OPAQUE_TAG_MAX).

  1.6.5 Макроконстанта #H5T_OPAQUE_TAG_MAX, определяющая максимальный размер тега непрозрачного datatype, была добавлена в H5Tpublic.h.

  -------------------------------------------------------------------------
  function: H5Tset_tag

  Цель: пометить непрозрачный datatype уникальным идентификатором ASCII.

  с: 1.2.0

  </details>

  **Реализация C:** [H5Topaque.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Topaque.c&lang=ru#line-36)

  Источник: [H5Topaque.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Topaque.c&lang=ru#line-26) · [H5Tpublic.h:2033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=ru#line-2033) · [Адаптер LMX: document.lm2:48411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-48411)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_77cce7978304ee44).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

### Создание, именование и преобразование типов

| Аргументы | Назначение и использование |
| --- | --- |
| `loc_id` | Идентификатор открытого объекта HDF5. Loc_id задаёт объект, относительно которого разрешается имя; остальные идентификаторы выбирают файл, dataset, атрибут или группу напрямую. |
| `name` | Имя объекта/атрибута или путь; src/dst и old/new различают исходное и новое имя. Имя задаётся относительно соответствующего loc_id. |
| `type_id`, `base_id`, `member_id` | Идентификатор типа значения. Mem_type_id описывает представление в памяти, отдельно от типа хранения dataset. |
| `lcpl_id`, `plist_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `func` | Callback обхода/преобразования и передаваемое ему пользовательское состояние. Callback получает сведения о текущем объекте по своему контракту. |
| `size`, `offset` | Размер, точность и размещение полей типа: позиции/размеры знака, экспоненты и мантиссы, порядок байтов и параметры строк. Get читает параметр типа, set меняет его. |
| `name`, `ndims`, `dim`, `member_id`, `parent_id`, `value` | Размерности array-типа, номер/имя поля compound либо имя и значение enum. Два type IDs задают сравниваемые типы. |
| `src_id`, `dst_id`, `pers`, `func`, `nelmts`, `buf`, `background`, `pcdata` | Исходный/целевой тип преобразования, число элементов и изменяемый буфер. Background предоставляет дополнительную память; func/pcdata задают зарегистрированный конвертер и его состояние. |

- [`document\hdf5\H5Tarray_create1`](../../docs/core_catalog/bindings/document.lm2#L52782)

  H5Tarray_create1() создает новый object datatype array.\n\n base_id — это datatype каждого элемента array, т. е. числа в каждой позиции array.

  **Результат:** \hid_t{datatype array}

  **Форма вызова [`H5Tarray_create1`](../../docs/core_catalog/bindings/document.lm2#L52782):**

  ```lm2
  document\hdf5\hdf5\H5Tarray_create1(input_base_id input_ndims input_dim input_perm)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ранг — это количество измерений, а размер каждого измерения указан в array dims. Значение ранга в настоящее время ограничено #H5S_MAX_RANK и должно быть больше 0 (ноль). Все размеры, указанные в размерах, должны быть больше 0 (ноль).

  array `perm` предназначен для хранения перестановок измерений, т. е. порядка array C и FORTRAN.   (parameter perm в настоящее время не используется и еще не реализован.)

  1.8.0 function H5Tarray_create() переименована в H5Tarray_create1() и устарела в этом выпуске.

  устарела: эта function была переименована в H5Tarray_create() и устарела в пользу макроса #H5Tarray_create или function H5Tarray_create2().

  с: 1.4.0

  </details>

  **Реализация C:** [H5Tarray.c:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tarray.c&lang=ru#line-309)

  Источник: [H5Tpublic.h:3230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=ru#line-3230) · [Адаптер LMX: document.lm2:52768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-52768) · [H5Tpublic.h:3265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=ru#line-3265) · [Адаптер LMX: document.lm2:52768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-52768)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_e6ce748c51d49c5d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tarray_create2`](../../docs/core_catalog/bindings/document.lm2#L57014)

  H5Tarray_create2() создает новый object datatype array.\n\n base_id — это datatype каждого элемента array, т. е. числа в каждой позиции array.

  **Результат:** \hid_t{datatype array}

  **Форма вызова [`H5Tarray_create2`](../../docs/core_catalog/bindings/document.lm2#L57014):**

  ```lm2
  document\hdf5\hdf5\H5Tarray_create2(input_base_id input_ndims input_dim)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ndims — это количество измерений, размер каждого измерения указан в array `dim.`. Значение `rank` в настоящее время ограничено #H5S_MAX_RANK и должно быть больше 0 (ноль). Все размеры, указанные в `dim`, должны быть больше 0 (ноль).

  с: 1.8.0

  </details>

  **Реализация C:** [H5Tarray.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tarray.c&lang=ru#line-81)

  Источник: [H5Tpublic.h:1944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=ru#line-1944) · [Адаптер LMX: document.lm2:57002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-57002) · [H5Tpublic.h:1968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=ru#line-1968) · [Адаптер LMX: document.lm2:57002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-57002)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_a77ce635069ed867).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tclose`](../../docs/core_catalog/bindings/document.lm2#L44178)

  ------------------------------------------------------------------------- function: H5Tclose

  **Результат:** Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tclose`](../../docs/core_catalog/bindings/document.lm2#L44178):**

  ```lm2
  document\hdf5\hdf5\H5Tclose(input_type_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: Освобождает datatype и всю связанную с ним memory.

  </details>

  **Реализация C:** [H5T.c:2671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=ru#line-2671)

  Источник: [H5T.c:2661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=ru#line-2661) · [H5Tpublic.h:1364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=ru#line-1364) · [Адаптер LMX: document.lm2:44170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-44170)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_f4001680d6069497).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tclose_async`](../../docs/core_catalog/bindings/document.lm2#L45924)

  ------------------------------------------------------------------------- function: H5Tclose_async

  **Результат:** Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tclose_async`](../../docs/core_catalog/bindings/document.lm2#L45924):**

  ```lm2
  document\hdf5\hdf5\H5Tclose_async(input_app_file input_app_func input_app_line input_type_id input_es_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Назначение: Асинхронная версия H5Tclose.

  </details>

  **Реализация C:** [H5T.c:2702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=ru#line-2702)

  Источник: [H5T.c:2692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=ru#line-2692) · [H5Tpublic.h:1381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=ru#line-1381) · [Адаптер LMX: document.lm2:45910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-45910)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_508b77be9f08a5ca).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tcommit1`](../../docs/core_catalog/bindings/document.lm2#L50206)

  H5Tcommit1() фиксирует временный datatype (не immutable) в файл, превращая его в именованный datatype.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tcommit1`](../../docs/core_catalog/bindings/document.lm2#L50206):**

  ```lm2
  document\hdf5\hdf5\H5Tcommit1(input_loc_id input_name input_type_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  datatype `dtype_id` фиксируется как именованный datatype по адресу `loc_id`, который является идентификатором файла или группы, с именем `name.`.

  имя может быть относительным путем, основанным на `loc_id`, или абсолютным путем от корня файла. Для использования этой function необходимо, чтобы все промежуточные группы, указанные в пути, уже существовали.

  Как и в случае с любым object в группе, длина имени именованного datatype не ограничена.

  См. H5Tcommit_anon() для обсуждения различий между H5Tcommit() и H5Tcommit_anon().

  Эта function не примет datatype, который фактически не может содержать данные. В настоящее время сюда входят составные datatype без field и перечисляемые datatype без member.

  1.8.7 function изменена в этом выпуске для отклонения datatype, которые не поддерживают фактические данные, например составного datatype без field или перечисляемого datatype без member.
  1.8.0 C function H5Tcommit() переименована в H5Tcommit1() и устарела в этом выпуске.

  -------------------------------------------------------------------------
  function: H5Tcommit1

  Цель: сохранить временный datatype в файл и превратить handle type в именованный immutable type.

  Примечание. Устарело в пользу H5Tcommit2.

  устарела: эта function была переименована из H5Tcommit() и устарела в пользу макроса #H5Tcommit или function H5Tcommit2().

  с: 1.2.0

  </details>

  **Реализация C:** [H5Tdeprec.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tdeprec.c&lang=ru#line-92)

  Источник: [H5Tdeprec.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tdeprec.c&lang=ru#line-79) · [H5Tpublic.h:3159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=ru#line-3159) · [Адаптер LMX: document.lm2:50194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-50194)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_144b479d3b59a469).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tcommit2`](../../docs/core_catalog/bindings/document.lm2#L50476)

  H5Tcommit2() сохраняет временный datatype как immutable зафиксированный datatype в файле. datatype, указанный `dtype_id`, фиксируется в файле с именем name в расположении, указанном `loc_id`, и со списками свойств создания и доступа к datatype `tcpl_id` и `tapl_id` соответственно.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tcommit2`](../../docs/core_catalog/bindings/document.lm2#L50476):**

  ```lm2
  document\hdf5\hdf5\H5Tcommit2(input_loc_id input_name input_type_id input_lcpl_id input_tcpl_id input_tapl_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  loc_id может быть идентификатором файла или идентификатором группы внутри этого файла. `name` может быть либо абсолютным путем в файле, либо относительным путем от `loc_id`, указывающим на вновь зафиксированный datatype.

  Список свойств создания ссылок, `lcpl_id`, управляет созданием ссылок, по которым осуществляется доступ к новому зафиксированному datatype, а также созданием любых промежуточных групп, которые могут отсутствовать.

  После фиксации этот datatype можно использовать для определения datatype любого другого dataset или атрибута в файле.

  Эта function не примет datatype, который фактически не может содержать информацию. В настоящее время сюда входят составные datatype без field и перечисляемые datatype без member.

  Зафиксированные datatype иногда называют именованными datatype.

  В этом выпуске function 1.8.7 Function изменена для отклонения datatype, которые не поддерживают фактические данные, например составного datatype без field или перечисляемого datatype без member.

  -------------------------------------------------------------------------
  function: H5Tcommit2

  Цель: сохранить временный datatype в файл и превратить handle type в immutable type "named".

  с: 1.8.0

  </details>

  **Реализация C:** [H5Tcommit.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcommit.c&lang=ru#line-160)

  Источник: [H5Tcommit.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcommit.c&lang=ru#line-149) · [H5Tpublic.h:1431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=ru#line-1431) · [Адаптер LMX: document.lm2:50457](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-50457)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_b3bf0e8f7a02355b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tcommit_anon`](../../docs/core_catalog/bindings/document.lm2#L43361)

  H5Tcommit_anon() явно включает списки свойств, что обеспечивает больший контроль над процессом создания и свойствами нового именованного datatype. H5Tcommit() всегда использует свойства по умолчанию. H5Tcommit_anon() не предоставляет имя нового именованного datatype и не связывает его с файловой structure HDF5; эти действия должны выполняться отдельно посредством вызова H5Olink(), который обеспечивает больший контроль над связыванием.

  **Результат:** Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tcommit_anon`](../../docs/core_catalog/bindings/document.lm2#L43361):**

  ```lm2
  document\hdf5\hdf5\H5Tcommit_anon(input_loc_id input_type_id input_tcpl_id input_tapl_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function не примет datatype, который фактически не может содержать данные. В настоящее время сюда входят составные datatype без field и перечисляемые datatype без member.

  1.8.7 function изменена в этом выпуске для отклонения datatype, которые не поддерживают фактические данные, например составного datatype без field или перечисляемого datatype без member.

  -------------------------------------------------------------------------
  function: H5Tcommit_anon

  Цель: сохранить временный datatype в файл и превратить handle type в immutable type "named".

  Полученный ID должен быть связан с файлом с помощью H5Olink, иначе он будет удален при закрытии.

  Примечание. Список свойств доступа к datatype в настоящее время не используется, но все равно проверяется на работоспособность.

  с: 1.2.0

  </details>

  **Реализация C:** [H5Tcommit.c:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcommit.c&lang=ru#line-309)

  Источник: [H5Tcommit.c:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcommit.c&lang=ru#line-292) · [H5Tpublic.h:1533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=ru#line-1533) · [Адаптер LMX: document.lm2:43347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-43347)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_5662eefbfbafdf04).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tcommit_async`](../../docs/core_catalog/bindings/document.lm2#L45308)

  ------------------------------------------------------------------------- function: H5Tcommit_async

  **Результат:** Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tcommit_async`](../../docs/core_catalog/bindings/document.lm2#L45308):**

  ```lm2
  document\hdf5\hdf5\H5Tcommit_async(input_app_file input_app_func input_app_line input_loc_id input_name input_type_id input_lcpl_id input_tcpl_id input_tapl_id input_es_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: Асинхронная версия H5Tcommit2.

  </details>

  **Реализация C:** [H5Tcommit.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcommit.c&lang=ru#line-185)

  Источник: [H5Tcommit.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcommit.c&lang=ru#line-175) · [H5Tpublic.h:1479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=ru#line-1479) · [Адаптер LMX: document.lm2:45287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-45287)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_022f5538c7d4ba7e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tcommitted`](../../docs/core_catalog/bindings/document.lm2#L44221)

  Добавлен 1.8.0 Фортран API.

  **Результат:** правда/ложь/отрицательно

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tcommitted`](../../docs/core_catalog/bindings/document.lm2#L44221):**

  ```lm2
  document\hdf5\hdf5\H5Tcommitted(input_type_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5Tcommitted

  Цель: определяет, зафиксирован ли datatype или нет.

  с: 1.0.0

  </details>

  **Реализация C:** [H5Tcommit.c:568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcommit.c&lang=ru#line-568)

  Источник: [H5Tcommit.c:558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcommit.c&lang=ru#line-558) · [H5Tpublic.h:1606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=ru#line-1606) · [Адаптер LMX: document.lm2:44214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-44214)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_484bdc346bc87c05).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tconvert`](../../docs/core_catalog/bindings/document.lm2#L52272)

  --------------------------------------------------------- H5Tconvert() преобразует элементы `nelmts` из исходного datatype, указанного `src_id`, в целевой datatype `dst_id.`. Исходные элементы упаковываются в `buf`, а при возврате целевые элементы будут упакованы в `buf.`. То есть преобразование выполняется в место.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tconvert`](../../docs/core_catalog/bindings/document.lm2#L52272):**

  ```lm2
  document\hdf5\hdf5\H5Tconvert(input_src_id input_dst_id input_nelmts input_buf input_background input_plist_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Дополнительный фоновый buffer предназначен для использования с составными datatype.
  Это array значений `nelmts` для целевого datatype, который затем можно объединить с преобразованными значениями для воссоздания составного datatype. Например, фон может представлять собой array структур с уже инициализированными field `a` и `b`, а преобразование buf предоставляет значения field `c` и `d`.

  parameter `plist_id` содержит идентификатор списка свойств передачи dataset, который передается function преобразования. Начиная с версии 1.2, этот parameter используется только для передачи информации о пользовательском распределении datatype переменной длины.

  1.6.3 `nelmts` type parameter изменен на size_t.
  1.4.0 `nelmts` type parameter изменен на hsize_t.

  -------------------------------------------------------------------------
  function: H5Tconvert

  Цель: Преобразовать элементы NELMTS из type SRC_ID в type DST_ID. Исходные элементы упаковываются в BUF, а при возврате пункт назначения будет упакован в BUF. То есть конвертация выполняется на месте.

  Необязательный фоновый buffer представляет собой array значений NELMTS целевого type, которые объединяются с преобразованными значениями для заполнения пробелов (например, BACKGROUND может представлять собой array структур с уже инициализированными field `a' and `b, а преобразование BUF предоставляет значения field `c' and `d). PLIST_ID — список свойств передачи dataset, который передается function преобразования.  (В настоящее время он используется только для передачи информации о пользовательском распределении datatype VL -QAK 7/1/99).

  примечание: H5Tconvert() не будет изменять размер buffer `buf`; он должен быть достаточно большим, чтобы вместить больший объем входных и выходных данных.

  с: 1.0.0

  </details>

  **Реализация C:** [H5T.c:3721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=ru#line-3721)

  Источник: [H5T.c:3700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=ru#line-3700) · [H5Tpublic.h:3035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=ru#line-3035) · [Адаптер LMX: document.lm2:52253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-52253)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_5aab4e8865f5d8fc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tcopy`](../../docs/core_catalog/bindings/document.lm2#L44069)

  ------------------------------------------------------------------------- function: H5Tcopy

  **Результат:** Успех: ID нового datatype.

  Ошибка: H5I_INVALID_HID.

  Примечание. Возвращаемый type всегда является временным и разблокированным. Если argument TYPE_ID представляет собой dataset, а не datatype, то эта function возвращает временный изменяемый datatype, который является копией datatype dataset.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tcopy`](../../docs/core_catalog/bindings/document.lm2#L44069):**

  ```lm2
  document\hdf5\hdf5\H5Tcopy(input_type_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: Копирует datatype.  Результирующий datatype не заблокирован.
  datatype должен быть закрыт, когда он больше не нужен, путем вызова H5Tclose().

  </details>

  **Реализация C:** [H5T.c:2575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=ru#line-2575)

  Источник: [H5T.c:2556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=ru#line-2556) · [H5Tpublic.h:1339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=ru#line-1339) · [Адаптер LMX: document.lm2:44059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-44059)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_472001ced27346b9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tcreate`](../../docs/core_catalog/bindings/document.lm2#L44541)

  H5Tcreate() создает новый datatype указанного class с указанным количеством byte. Эта function используется только со следующими class datatype: - #H5T_COMPOUND - #H5T_OPAQUE - #H5T_ENUM - #H5T_STRING

  **Результат:** \hid_t{datatype}

  Успех: новый идентификатор type.

  Неудача: отрицательная

  Ошибки:
  ARGS      BADVALUE    Неверный размер.
  DATATYPE  CANTINIT    Невозможно создать type.
  DATATYPE  CANTREGISTER    Невозможно зарегистрировать datatype ID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tcreate`](../../docs/core_catalog/bindings/document.lm2#L44541):**

  ```lm2
  document\hdf5\hdf5\H5Tcreate(input_type input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Другие datatype, включая integer datatype и datatype с плавающей запятой, обычно создаются с помощью H5Tcopy() для копирования и изменения предопределенного datatype.

  При создании строкового datatype переменной длины `size` должен быть #H5T_VARIABLE; см. \ref_vlen_strings.

  При создании строкового datatype фиксированной длины `size` будет длиной string в byte. Длина string в символах будет зависеть от используемой кодировки; увидеть
  #H5Pset_char_encoding.

  ENUM, созданные с помощью этой function, имеют signed native integer base datatype.  Используйте H5Tenum_create(), если требуется другой integer базовый datatype.

  Идентификатор datatype, возвращаемый этой function, должен быть освобожден с помощью H5Tclose, иначе произойдет утечка ресурсов.

  -------------------------------------------------------------------------
  function: H5Tcreate

  Цель: создать новый type и инициализировать его разумными значениями.
  type является member class type TYPE и имеет размер SIZE byte.

  см.: H5Tclose()

  с: 1.0.0

  </details>

  **Реализация C:** [H5T.c:2533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=ru#line-2533)

  Источник: [H5T.c:2515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=ru#line-2515) · [H5Tpublic.h:1296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=ru#line-1296) · [Адаптер LMX: document.lm2:44529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-44529)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_e448afc3841faee2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tenum_create`](../../docs/core_catalog/bindings/document.lm2#L42684)

  H5Tenum_create() создает новый datatype перечисления на основе указанного базового datatype dtype_id, который должен быть integer datatype.

  **Результат:** \hid_t{datatype перечисления}

  Успех: ID нового datatype перечисления.

  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tenum_create`](../../docs/core_catalog/bindings/document.lm2#L42684):**

  ```lm2
  document\hdf5\hdf5\H5Tenum_create(input_base_id)
  ```

  <a id="worked-capi_9bc7c4fba3113347"></a>
  **Пример на LMX · `H5Tenum_create`**

  Соберём входные данные для `H5Tenum_create` в одном описании метода.

  ```lm2
  ReadH5TenumCreate:
      document\hdf5\hdf5\hid_t: base_id
      return: document\hdf5\hdf5\hid_t
      run:
          return: document\hdf5\hdf5\H5Tenum_create(base_id)
  ```

  При вызове `run` получим значение типа `hid_t`. Его можно передать следующему методу с таким же типом входа.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если требуется определенный datatype архитектуры, например, datatype с прямым порядком байтов или с прямым порядком байтов, используйте собственный datatype в качестве базового datatype и используйте H5Tconvert() для значений, когда они считываются из dataset или записываются в него.

  -------------------------------------------------------------------------
  function: H5Tenum_create

  Цель: создать новый datatype перечисления на основе указанного TYPE, который должен быть integer type.

  с: 1.2.0

  </details>

  **Реализация C:** [H5Tenum.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tenum.c&lang=ru#line-43)

  Источник: [H5Tenum.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tenum.c&lang=ru#line-30) · [H5Tpublic.h:1798](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=ru#line-1798) · [Адаптер LMX: document.lm2:42675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-42675)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_9bc7c4fba3113347).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tenum_insert`](../../docs/core_catalog/bindings/document.lm2#L50047)

  H5Tenum_insert() вставляет новый элемент datatype перечисления в datatype перечисления.

  **Результат:** \herr_t

  Успех: неотрицательный

  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tenum_insert`](../../docs/core_catalog/bindings/document.lm2#L50047):**

  ```lm2
  document\hdf5\hdf5\H5Tenum_insert(input_type input_name input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  type_id — это идентификатор datatype для datatype перечисления, name — это имя нового member, а `value` указывает на значение нового member.

  имя и `value` должны быть уникальными в пределах `dtype_id.`.

  Значение указывает на данные, которые должны иметь базовый integer datatype, использованный при создании datatype перечисления. Если требуется определенный datatype архитектуры, например, datatype с прямым порядком байтов или с прямым порядком байтов, используйте собственный datatype в качестве базового datatype и используйте H5Tconvert() для значений, когда они считываются из dataset или записываются в него.

  -------------------------------------------------------------------------
  function: H5Tenum_insert

  Цель: вставить новый элемент datatype перечисления в type перечисления. TYPE — это type перечисления, NAME — имя нового member, а VALUE указывает на значение нового member.
  Оба NAME и VALUE должны быть уникальными в пределах TYPE. VALUE
  , указывая на данные, которые относятся к datatype, определенному при создании type перечисления.

  с: 1.2.0

  </details>

  **Реализация C:** [H5Tenum.c:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tenum.c&lang=ru#line-120)

  Источник: [H5Tenum.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tenum.c&lang=ru#line-103) · [H5Tpublic.h:1820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=ru#line-1820) · [Адаптер LMX: document.lm2:50035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-50035)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_2a28f77d5b4e27a5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tfind`](../../docs/core_catalog/bindings/document.lm2#L52248)

  H5Tfind() находит function преобразования, которая может обрабатывать преобразование type `src_id` в type `dst_id.`. argument `pcdata` — это pointer на pointer на данные преобразования type, который был создан и инициализирован function мягкого преобразования type этого пути, когда function преобразования была установлена на пути.

  **Результат:** Возвращает pointer на подходящую function преобразования в случае успеха.
  В противном случае возвращается NULL.

  **Форма вызова [`H5Tfind`](../../docs/core_catalog/bindings/document.lm2#L52248):**

  ```lm2
  document\hdf5\hdf5\H5Tfind(input_src_id input_dst_id input_pcdata)
  ```

  **Реализация C:** [H5T.c:3636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=ru#line-3636)

  Источник: [H5Tdevelop.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tdevelop.h&lang=ru#line-174) · [Адаптер LMX: document.lm2:52236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-52236) · [H5Tdevelop.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tdevelop.h&lang=ru#line-193) · [Адаптер LMX: document.lm2:52236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-52236)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_ef2f61dd6a89bff7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tinsert`](../../docs/core_catalog/bindings/document.lm2#L51367)

  H5Tinsert() добавляет еще один элемент к составному datatype, указанному type_id.

  **Результат:** \herr_t

  Успех: неотрицательный, составной datatype PARENT_ID изменяется, чтобы включить копию type элемента MEMBER_ID.

  Неудача: отрицательная

  Ошибки:

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tinsert`](../../docs/core_catalog/bindings/document.lm2#L51367):**

  ```lm2
  document\hdf5\hdf5\H5Tinsert(input_parent_id input_name input_offset input_member_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Новый member имеет `name`, который должен быть уникальным в пределах составного datatype. argument `offset` определяет начало элемента в instance составного datatype, а `member_id` — это идентификатор datatype нового member.

  -------------------------------------------------------------------------
  function: H5Tinsert

  Цель: Добавляет еще один элемент в составной datatype PARENT_ID.  Новый member имеет NAME, который должен быть уникальным в пределах составного datatype. argument OFFSET определяет начало member в instance составного datatype, а MEMBER_ID — это type нового member.

  примечание: member составного datatype не обязательно должны быть atomic datatype; составной datatype может иметь member, который является составным datatype.

  с: 1.0.0

  </details>

  **Реализация C:** [H5Tcompound.c:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcompound.c&lang=ru#line-317)

  Источник: [H5Tcompound.c:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcompound.c&lang=ru#line-297) · [H5Tpublic.h:1752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=ru#line-1752) · [Адаптер LMX: document.lm2:51352](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-51352)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_1904eaf9327c1d2f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tlock`](../../docs/core_catalog/bindings/document.lm2#L44194)

  ------------------------------------------------------------------------- function: H5Tlock

  **Результат:** Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tlock`](../../docs/core_catalog/bindings/document.lm2#L44194):**

  ```lm2
  document\hdf5\hdf5\H5Tlock(input_type_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Назначение: блокирует type, делая его доступным read-only и не подлежащим уничтожению.
  Обычно это делается библиотекой для предопределенных datatype, чтобы приложение случайно не изменило или не удалило предопределенный type.

  Если datatype заблокирован, его невозможно разблокировать, пока не будет закрыта вся библиотека.

  </details>

  **Реализация C:** [H5T.c:2799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=ru#line-2799)

  Источник: [H5T.c:2783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=ru#line-2783) · [H5Tpublic.h:1412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=ru#line-1412) · [Адаптер LMX: document.lm2:44170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-44170)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_3b24512258d1a5d4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Topen1`](../../docs/core_catalog/bindings/document.lm2#L48224)

  H5Topen1() открывает именованный datatype в месте, указанном loc_id, и возвращает идентификатор datatype. `loc_id` может быть идентификатором файла или группы. Идентификатор в конечном итоге должен быть закрыт путем вызова H5Tclose() для освобождения ресурсов.

  **Результат:** \herr_t

  Успех: object ID именованного datatype.

  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Topen1`](../../docs/core_catalog/bindings/document.lm2#L48224):**

  ```lm2
  document\hdf5\hdf5\H5Topen1(input_loc_id input_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  1.8.0 function H5Topen() переименована в H5Topen1() и устарела в этом выпуске.

  -------------------------------------------------------------------------
  function: H5Topen1

  Цель: открывает именованный datatype.

  Примечание. Устарело в пользу H5Topen2.

  устарела: эта function была переименована из H5Topen() и устарела в пользу макроса #H5Topen или function H5Topen2().

  с: 1.0.0

  </details>

  **Реализация C:** [H5Tdeprec.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tdeprec.c&lang=ru#line-154)

  Источник: [H5Tdeprec.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tdeprec.c&lang=ru#line-140) · [H5Tpublic.h:3204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=ru#line-3204) · [Адаптер LMX: document.lm2:48177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-48177)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_24e3dd1234dd282d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Topen2`](../../docs/core_catalog/bindings/document.lm2#L50190)

  ---------------------------------------------------------- H5Topen2() открывает зафиксированный datatype в месте, указанном `loc_id`, и возвращает идентификатор datatype. \p loc_id — это идентификатор файла или группы. Идентификатор в конечном итоге должен быть закрыт путем вызова H5Tclose() для освобождения ресурсов.

  **Результат:** \hid_t{datatype}

  Успех: object ID именованного datatype.

  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Topen2`](../../docs/core_catalog/bindings/document.lm2#L50190):**

  ```lm2
  document\hdf5\hdf5\H5Topen2(input_loc_id input_name input_tapl_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Зафиксированный datatype открывается со списком свойств доступа к datatype tapl_id.

  -------------------------------------------------------------------------
  function: H5Topen2

  Цель: открывает именованный datatype, используя список свойств доступа к datatype.

  с: 1.8.0

  </details>

  **Реализация C:** [H5Tcommit.c:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcommit.c&lang=ru#line-680)

  Источник: [H5Tcommit.c:667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcommit.c&lang=ru#line-667) · [H5Tpublic.h:1495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=ru#line-1495) · [Адаптер LMX: document.lm2:50175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-50175)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_d15abcf0ce33dd57).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Topen_async`](../../docs/core_catalog/bindings/document.lm2#L45518)

  ------------------------------------------------------------------------- function: H5Topen_async

  **Результат:** Успех: object ID именованного datatype.

  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Topen_async`](../../docs/core_catalog/bindings/document.lm2#L45518):**

  ```lm2
  document\hdf5\hdf5\H5Topen_async(input_app_file input_app_func input_app_line input_loc_id input_name input_tapl_id input_es_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Назначение: Асинхронная версия H5Topen2.

  </details>

  **Реализация C:** [H5Tcommit.c:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcommit.c&lang=ru#line-706)

  Источник: [H5Tcommit.c:694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcommit.c&lang=ru#line-694) · [H5Tpublic.h:1519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=ru#line-1519) · [Адаптер LMX: document.lm2:45500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-45500)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_63cd2072268c256e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tpack`](../../docs/core_catalog/bindings/document.lm2#L44202)

  ------------------------------------------------------------------------- function: H5Tpack

  **Результат:** Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tpack`](../../docs/core_catalog/bindings/document.lm2#L44202):**

  ```lm2
  document\hdf5\hdf5\H5Tpack(input_type_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: рекурсивно удаляет заполнение внутри составного datatype, чтобы сделать его более эффективным (с точки зрения пространства) для хранения этих данных.

  </details>

  **Реализация C:** [H5Tcompound.c:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcompound.c&lang=ru#line-357)

  Источник: [H5Tcompound.c:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcompound.c&lang=ru#line-346) · [H5Tpublic.h:1780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=ru#line-1780) · [Адаптер LMX: document.lm2:44170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-44170)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_f0b4ffc4b1f51a1f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tregister`](../../docs/core_catalog/bindings/document.lm2#L44565)

  H5Tregister() регистрирует function жесткого или мягкого преобразования для пути преобразования datatype. parameter `pers` указывает, является ли function преобразования жесткой (#H5T_PERS_HARD) или мягкой (#H5T_PERS_SOFT). Пользовательские function, использующие приведение compiler, обозначаются как \Emph{hard}; другие определяемые пользователем function преобразования, зарегистрированные в библиотеке HDF5 (с помощью H5Tregister() ), обозначаются как \Emph{soft}. Библиотека HDF5 также имеет собственные function аппаратного и программного преобразования.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tregister`](../../docs/core_catalog/bindings/document.lm2#L44565):**

  ```lm2
  document\hdf5\hdf5\H5Tregister(input_pers input_name input_src_id input_dst_id input_func)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Путь преобразования может иметь только одну жесткую function. Когда type
  #H5T_PERS_HARD, `func`  заменяет любую предыдущую аппаратную function.

  Если type #H5T_PERS_SOFT, H5Tregister() добавляет function в конец главного программного списка и заменяет программную function во всех применимых существующих путях преобразования. Мягкие function используются при определении того, какая function преобразования подходит для этого пути.

  `name` используется только для отладки и должен быть коротким идентификатором function.

  Путь указывается datatype источника и назначения \p src_id и `dst_id.`. Для function мягкого преобразования важен только class этих type.

  type pointer function преобразования объявляется как:
  это H5T_conv_t_snip

  `H5T_cdata_t` `struct`  заявлен как:
  это H5T_cdata_t_snip

  -------------------------------------------------------------------------
  function: H5Tregister

  Цель: зарегистрировать function жесткого или мягкого преобразования для пути преобразования datatype.  Путь указывается datatype источника и назначения SRC_ID и DST_ID (для программных function важен только class этих type). Если FUNC — жесткая function, она заменяет любой предыдущий путь; если это мягкая function, то она заменяет все существующие пути, к которым она применяется, и используется для любого нового пути, к которому она применяется, если этот путь не имеет жесткой function.

  с момента: 1.6.3  В function `H5T_conv_t` произошло следующее изменение:
  type parameter `nelmts` изменен на size_t.

  </details>

  **Реализация C:** [H5T.c:3459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=ru#line-3459)

  Источник: [H5T.c:3442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=ru#line-3442) · [H5Tdevelop.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tdevelop.h&lang=ru#line-91) · [Адаптер LMX: document.lm2:44546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-44546)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_b068f060dfbf4898).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tunregister`](../../docs/core_catalog/bindings/document.lm2#L44579)

  H5Tunregister() удаляет критерии соответствия function преобразования, такие как мягкое или жесткое преобразование, type источника и назначения, а также function преобразования.

  **Результат:** \herr_t

  Успех: неотрицательный

  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tunregister`](../../docs/core_catalog/bindings/document.lm2#L44579):**

  ```lm2
  document\hdf5\hdf5\H5Tunregister(input_pers input_name input_src_id input_dst_id input_func)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если пользователь пытается удалить зарегистрированную им function преобразования, можно использовать все parameter. Если он пытается удалить function преобразования библиотеки по умолчанию, нет никакой гарантии, что parameter `name` и func будут соответствовать выбранным пользователем значениям. Передача некоторых значений может привести к сбою этой function. Хорошей практикой является передача NULL в качестве их значений.

  Все parameter являются необязательными. Недостающие parameter будут использованы для обобщения критериев поиска.

  Объявление type pointer function преобразования описано в H5Tregister().

  1.6.3 В function `H5T_conv_t` произошло следующее изменение:
  type parameter `nelmts` изменен на size_t.

  -------------------------------------------------------------------------
  function: H5Tunregister

  Цель: Удаляет пути конверсии, соответствующие указанным критериям.
  Все argument являются необязательными. Отсутствующие argument являются подстановочными знаками.
  Специальный неактивный путь удалить невозможно.

  </details>

  **Реализация C:** [H5T.c:3600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=ru#line-3600)

  Источник: [H5T.c:3586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=ru#line-3586) · [H5Tdevelop.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tdevelop.h&lang=ru#line-139) · [Адаптер LMX: document.lm2:44546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-44546)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_f418269c2e6bc7cc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tvlen_create`](../../docs/core_catalog/bindings/document.lm2#L42692)

  ------------------------------------------------------------------------- function: H5Tvlen_create

  **Результат:** Успех: ID нового datatype VL.
  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tvlen_create`](../../docs/core_catalog/bindings/document.lm2#L42692):**

  ```lm2
  document\hdf5\hdf5\H5Tvlen_create(input_base_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: создать новый datatype переменной длины на основе указанного базового datatype ID.

  </details>

  **Реализация C:** [H5Tvlen.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tvlen.c&lang=ru#line-139)

  Источник: [H5Tvlen.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tvlen.c&lang=ru#line-127) · [H5Tpublic.h:1906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=ru#line-1906) · [Адаптер LMX: document.lm2:42675](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-42675)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_1463ac2e3791495a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

### Размер, состав и свойства типа

| Аргументы | Назначение и использование |
| --- | --- |
| `obj_id` | Идентификатор открытого объекта HDF5. Loc_id задаёт объект, относительно которого разрешается имя; остальные идентификаторы выбирают файл, dataset, атрибут или группу напрямую. |
| `name` | Имя объекта/атрибута или путь; src/dst и old/new различают исходное и новое имя. Имя задаётся относительно соответствующего loc_id. |
| `type_id` | Идентификатор типа значения. Mem_type_id описывает представление в памяти, отдельно от типа хранения dataset. |
| `dims`, `space_id` | Dataspace и выборка: rank/dims задают форму, start/stride/count/block — hyperslab. Mem_space_id и file_space_id сопоставляют выбранные элементы памяти и файла. |
| `plist_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `size`, `spos`, `epos`, `esize`, `mpos`, `msize` | Размер, точность и размещение полей типа: позиции/размеры знака, экспоненты и мантиссы, порядок байтов и параметры строк. Get читает параметр типа, set меняет его. |
| `membno`, `name`, `value`, `dims`, `type1_id`, `type2_id` | Размерности array-типа, номер/имя поля compound либо имя и значение enum. Два type IDs задают сравниваемые типы. |

- [`document\hdf5\H5Tcompiler_conv`](../../docs/core_catalog/bindings/document.lm2#L43920)

  ------------------------------------------------------------------------- function: H5Tcompiler_conv

  **Результат:** правда: жесткое преобразование.
  false: мягкое преобразование.
  FAIL: не удалось.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tcompiler_conv`](../../docs/core_catalog/bindings/document.lm2#L43920):**

  ```lm2
  document\hdf5\hdf5\H5Tcompiler_conv(input_src_id input_dst_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: Выясняет, является ли function преобразования библиотеки из type src_id в type dst_id преобразованием compiler (жестким).
  При жестком преобразовании используется преобразование compiler; мягкое преобразование использует собственную function преобразования библиотеки.

  </details>

  **Реализация C:** [H5T.c:3680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=ru#line-3680)

  Источник: [H5T.c:3665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=ru#line-3665) · [H5Tdevelop.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tdevelop.h&lang=ru#line-194) · [Адаптер LMX: document.lm2:43911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-43911)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_4f03f74fe27735cf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tcomplex_create`](../../docs/core_catalog/bindings/document.lm2#L42705)

  ------------------------------------------------------------------------- function: H5Tcomplex_create

  **Результат:** Успех: ID нового datatype комплексного числа.
  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tcomplex_create`](../../docs/core_catalog/bindings/document.lm2#L42705):**

  ```lm2
  document\hdf5\hdf5\H5Tcomplex_create(input_base_type_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: создать новый datatype комплексного числа на основе указанного базового datatype ID.

  </details>

  **Реализация C:** [H5Tcomplex.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcomplex.c&lang=ru#line-76)

  Источник: [H5Tcomplex.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcomplex.c&lang=ru#line-64) · [H5Tpublic.h:2006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=ru#line-2006) · [Адаптер LMX: document.lm2:42696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-42696)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_35547b0743645c3b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tdecode1`](../../docs/core_catalog/bindings/document.lm2#L42559)

  H5Tdecode1() Учитывая описание object datatype в двоичном виде в buffer, H5Tdecode() реконструирует object datatype HDF5 и возвращает для него новый handle object. Бинарное описание object кодируется с помощью H5Tencode(). Пользователь несет ответственность за передачу правильного buffer.

  **Результат:** \hid_t{datatype}

  Успех: datatype ID (неотрицательный).

  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tdecode1`](../../docs/core_catalog/bindings/document.lm2#L42559):**

  ```lm2
  document\hdf5\hdf5\H5Tdecode1(input_buf)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Идентификатор datatype, возвращаемый этой function, может быть освобожден с помощью H5Tclose(), когда идентификатор больше не нужен, чтобы не возникло утечек ресурсов.
  2.0.0 C function H5Tdecode() переименована в H5Tdecode1() и устарела в этом выпуске.

  -------------------------------------------------------------------------
  function: H5Tdecode1

  Цель: декодировать описание двоичного object и вернуть handle нового object.

  Примечание. Устарело в пользу H5Tdecode2.

  устарела: эта function была переименована из H5Tdecode() и устарела в пользу макроса #H5Tdecode или function H5Tdecode2().

  с: 1.8.0

  </details>

  **Реализация C:** [H5Tdeprec.c:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tdeprec.c&lang=ru#line-208)

  Источник: [H5Tdeprec.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tdeprec.c&lang=ru#line-193) · [H5Tpublic.h:3130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=ru#line-3130) · [Адаптер LMX: document.lm2:42529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-42529)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_8e31ee69049adc3f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tdecode2`](../../docs/core_catalog/bindings/document.lm2#L46673)

  H5Tdecode2() Учитывая описание object datatype в двоичном виде в buffer, H5Tdecode2() реконструирует object datatype HDF5 и возвращает для него новый handle object. Бинарное описание object кодируется с помощью H5Tencode(). Пользователь несет ответственность за передачу правильного buffer.

  **Результат:** \hid_t{datatype}

  Успех: datatype ID (неотрицательный).

  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tdecode2`](../../docs/core_catalog/bindings/document.lm2#L46673):**

  ```lm2
  document\hdf5\hdf5\H5Tdecode2(input_buf input_buf_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Идентификатор datatype, возвращаемый этой function, может быть освобожден с помощью H5Tclose(), когда идентификатор больше не нужен, чтобы не возникло утечек ресурсов.

  -------------------------------------------------------------------------
  function: H5Tdecode2

  Цель: декодировать описание двоичного object и вернуть handle нового object.

  с: 2.0.0

  </details>

  **Реализация C:** [H5T.c:3846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=ru#line-3846)

  Источник: [H5T.c:3833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=ru#line-3833) · [H5Tpublic.h:1663](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=ru#line-1663) · [Адаптер LMX: document.lm2:46661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-46661)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_48c6cf05e3aa95a9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tdetect_class`](../../docs/core_catalog/bindings/document.lm2#L47453)

  H5Tdetect_class() определяет, содержит ли datatype, указанный в type_id, какие-либо datatype class datatype, указанного в `dtype_class.`.

  **Результат:** \htri_t

  true (1) или false (0) в случае успеха/отрицательно в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tdetect_class`](../../docs/core_catalog/bindings/document.lm2#L47453):**

  ```lm2
  document\hdf5\hdf5\H5Tdetect_class(input_type_id input_cls)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function полезна в первую очередь при рекурсивном исследовании всех field и/или базовых type составных type, array и datatype переменной длины.

  Допустимые идентификаторы class, определенные в H5Tpublic.h:
  это H5T_class_t_snip

  -------------------------------------------------------------------------
  function: H5Tdetect_class

  Цель: проверить, содержит ли datatype (или является ли) определенный datatype.

  с: 1.6.0

  </details>

  **Реализация C:** [H5T.c:2895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=ru#line-2895)

  Источник: [H5T.c:2884](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=ru#line-2884) · [H5Tpublic.h:2127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=ru#line-2127) · [Адаптер LMX: document.lm2:47442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-47442)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_9c93efa6b341fa86).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tencode`](../../docs/core_catalog/bindings/document.lm2#L54003)

  H5Tencode() Учитывая идентификатор datatype, H5Tencode() преобразует описание datatype в двоичную форму в buffer. Используя эту двоичную форму в buffer, object datatype можно восстановить с помощью H5Tdecode(), чтобы вернуть новый handle object (`hid_t`) для этого datatype.

  **Результат:** \herr_t

  Успех: неотрицательный

  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tencode`](../../docs/core_catalog/bindings/document.lm2#L54003):**

  ```lm2
  document\hdf5\hdf5\H5Tencode(input_obj_id input_buf input_nalloc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если предоставленный buffer — NULL, через `nalloc.` возвращается только необходимый размер buffer.

  Можно выполнить предварительный вызов H5Tencode(), чтобы узнать размер необходимого buffer. Это значение возвращается как `nalloc.`. Это значение затем можно присвоить `nalloc` для второго вызова H5Tencode(), который получит фактически закодированный object.

  Если библиотека обнаруживает, что `nalloc` недостаточно велик для object, она просто возвращает размер необходимого buffer через
  nalloc без кодирования предоставленного buffer.

  -------------------------------------------------------------------------
  function: H5Tencode

  Назначение: Учитывая datatype ID, преобразует описание object в двоичный формат в buffer.

  с: 1.2.0

  </details>

  **Реализация C:** [H5T.c:3812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=ru#line-3812)

  Источник: [H5T.c:3799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=ru#line-3799) · [H5Tpublic.h:1629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=ru#line-1629) · [Адаптер LMX: document.lm2:53976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53976)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_358340569b5b59ae).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tenum_nameof`](../../docs/core_catalog/bindings/document.lm2#L51635)

  H5Tenum_nameof() находит имя символа, соответствующее указанному `value` datatype перечисления `type.`.

  **Результат:** Возвращает неотрицательное значение в случае успеха. В противном случае возвращает отрицательное значение

  **Форма вызова [`H5Tenum_nameof`](../../docs/core_catalog/bindings/document.lm2#L51635):**

  ```lm2
  document\hdf5\hdf5\H5Tenum_nameof(input_type input_value input_name input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  В buffer `name` копируется не более символов `size` символа `name`. Если все имя символа и нулевой терминатор не помещаются в buffer имени, то копируется максимально возможное количество символов (не завершающихся нулем), и function завершается с ошибкой.

  с: 1.2.0

  </details>

  **Реализация C:** [H5Tenum.c:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tenum.c&lang=ru#line-284)

  Источник: [H5Tpublic.h:1851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=ru#line-1851) · [Адаптер LMX: document.lm2:51621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-51621) · [H5Tpublic.h:1876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=ru#line-1876) · [Адаптер LMX: document.lm2:51621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-51621)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_092b29263296fde0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tenum_valueof`](../../docs/core_catalog/bindings/document.lm2#L50868)

  H5Tenum_valueof() находит значение, соответствующее указанному имени datatype перечисления `dtype_id.`.

  **Результат:** \herr_t

  **Форма вызова [`H5Tenum_valueof`](../../docs/core_catalog/bindings/document.lm2#L50868):**

  ```lm2
  document\hdf5\hdf5\H5Tenum_valueof(input_type input_name input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Значения, возвращаемые в `value`, будут относиться к базовому type перечислимого type, то есть к datatype, который использовался функцией H5Tenum_create() при создании перечислимого type.

  buffer `value` должен быть как минимум достаточно большим, чтобы хранить значение этого базового type. Если размер неизвестен, его можно определить с помощью H5Tget_size().

  с: 1.2.0

  </details>

  **Реализация C:** [H5Tenum.c:414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tenum.c&lang=ru#line-414)

  Источник: [H5Tpublic.h:1877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=ru#line-1877) · [Адаптер LMX: document.lm2:50857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-50857) · [H5Tpublic.h:1903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=ru#line-1903) · [Адаптер LMX: document.lm2:50857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-50857)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_3a391dfc89a81932).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tequal`](../../docs/core_catalog/bindings/document.lm2#L44055)

  ------------------------------------------------------------------------- function: H5Tequal

  **Результат:** Успех: true, если равно, false, если не равно

  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tequal`](../../docs/core_catalog/bindings/document.lm2#L44055):**

  ```lm2
  document\hdf5\hdf5\H5Tequal(input_type1_id input_type2_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: Определяет, равны ли два datatype.

  </details>

  **Реализация C:** [H5T.c:2763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=ru#line-2763)

  Источник: [H5T.c:2751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=ru#line-2751) · [H5Tpublic.h:1395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=ru#line-1395) · [Адаптер LMX: document.lm2:44046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-44046)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_4a13052c6caa1711).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tflush`](../../docs/core_catalog/bindings/document.lm2#L44186)

  type_id для немедленного сброса на диск без удаления данных из cache.

  **Результат:** \herr_t

  Неотрицательный в случае успеха, отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tflush`](../../docs/core_catalog/bindings/document.lm2#L44186):**

  ```lm2
  document\hdf5\hdf5\H5Tflush(input_type_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  HDF5 не обладает полным контролем над буферизацией.  H5Tflush() очищает внутренние buffer HDF5, а затем просит операционную систему (OS) очистить системные buffer для открытых файлов. После этого OS отвечает за то, чтобы данные действительно были сброшены на диск.

  -------------------------------------------------------------------------
  function: H5Tflush

  Цель: Сбрасывает на диск все buffer, связанные с именованным datatype.

  начиная с: 1.10.0

  см.: H5Dflush() H5Drefresh() H5Tflush() H5Grefresh() H5Oflush() H5Orefresh() H5Tflush() H5Trefresh() H5Fstart_swmr_write()
  H5Pget_append_flush()
  H5Pget_object_flush_cb()
  H5Pset_append_flush()
  H5Pset_object_flush_cb()

  </details>

  **Реализация C:** [H5Tcommit.c:818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcommit.c&lang=ru#line-818)

  Источник: [H5Tcommit.c:808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcommit.c&lang=ru#line-808) · [H5Tpublic.h:1689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=ru#line-1689) · [Адаптер LMX: document.lm2:44170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-44170)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_c20a3a088079b14d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_array_dims1`](../../docs/core_catalog/bindings/document.lm2#L52613)

  H5Tget_array_dims1() возвращает размеры измерений и перестановки измерений указанного object datatype array.

  **Результат:** Возвращает неотрицательное число измерений type array в случае успеха; в противном случае возвращает отрицательное значение.

  **Форма вызова [`H5Tget_array_dims1`](../../docs/core_catalog/bindings/document.lm2#L52613):**

  ```lm2
  document\hdf5\hdf5\H5Tget_array_dims1(input_type_id input_dims input_perm)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Размеры размеров возвращаются в array `dims.`

  1.8.0 . function H5Tarray_create() переименована в H5Tarray_create1() и устарела в этом выпуске.

  устарела: эта function была переименована в H5Tget_array_dims() и устарела в пользу макроса #H5Tget_array_dims или function H5Tget_array_dims2().

  с: 1.4.0

  </details>

  **Реализация C:** [H5Tarray.c:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tarray.c&lang=ru#line-357)

  Источник: [H5Tpublic.h:3267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=ru#line-3267) · [Адаптер LMX: document.lm2:52600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-52600) · [H5Tpublic.h:3294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=ru#line-3294) · [Адаптер LMX: document.lm2:52600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-52600)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_cb4dacd1105d9076).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_array_dims2`](../../docs/core_catalog/bindings/document.lm2#L52545)

  H5Tget_array_dims2() возвращает размеры указанного object datatype array в array `dims.`.

  **Результат:** Возвращает неотрицательное число измерений type array в случае успеха; в противном случае возвращает отрицательное значение.

  **Форма вызова [`H5Tget_array_dims2`](../../docs/core_catalog/bindings/document.lm2#L52545):**

  ```lm2
  document\hdf5\hdf5\H5Tget_array_dims2(input_type_id input_dims)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: 1.2.0

  </details>

  **Реализация C:** [H5Tarray.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tarray.c&lang=ru#line-240)

  Источник: [H5Tpublic.h:1986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=ru#line-1986) · [Адаптер LMX: document.lm2:52534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-52534) · [H5Tpublic.h:2003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=ru#line-2003) · [Адаптер LMX: document.lm2:52534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-52534)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_5c0ae1644858d651).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_array_ndims`](../../docs/core_catalog/bindings/document.lm2#L44242)

  ------------------------------------------------------------------------- function: H5Tget_array_ndims

  **Результат:** Успех: количество измерений datatype array.
  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tget_array_ndims`](../../docs/core_catalog/bindings/document.lm2#L44242):**

  ```lm2
  document\hdf5\hdf5\H5Tget_array_ndims(input_type_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: запрос количества измерений для datatype array.

  </details>

  **Реализация C:** [H5Tarray.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tarray.c&lang=ru#line-186)

  Источник: [H5Tarray.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tarray.c&lang=ru#line-175) · [H5Tpublic.h:1969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=ru#line-1969) · [Адаптер LMX: document.lm2:44234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-44234)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_bc115e02a1c53842).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_class`](../../docs/core_catalog/bindings/document.lm2#L44090)

  это H5T_class_t_snip

  **Результат:** Успех: одна из констант class неотрицательного datatype.

  Сбой: H5T_NO_CLASS (отрицательный)

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tget_class`](../../docs/core_catalog/bindings/document.lm2#L44090):**

  ```lm2
  document\hdf5\hdf5\H5Tget_class(input_type_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5Tget_class

  Назначение: Возвращает идентификатор class datatype для datatype TYPE_ID.

  Примечание. Библиотека возвращает #H5T_STRING как для string фиксированной, так и для string переменной длины.

  Примечание. Неподдерживаемый datatype: class datatype времени, #H5T_TIME, не поддерживается. Если используется #H5T_TIME, полученные данные будут доступны для чтения и изменения только на исходной вычислительной платформе; он не будет перенесен на другие платформы.

  с: 1.0.0

  </details>

  **Реализация C:** [H5T.c:2831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=ru#line-2831)

  Источник: [H5T.c:2819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=ru#line-2819) · [H5Tpublic.h:2102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=ru#line-2102) · [Адаптер LMX: document.lm2:44082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-44082)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_3b6feeda551dfd02).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_create_plist`](../../docs/core_catalog/bindings/document.lm2#L44078)

  ------------------------------------------------------------------------- function: H5Tget_create_plist

  **Результат:** Успех: ID для копии списка свойств создания datatype.  Список свойств ID следует освободить, вызвав H5Pclose().

  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tget_create_plist`](../../docs/core_catalog/bindings/document.lm2#L44078):**

  ```lm2
  document\hdf5\hdf5\H5Tget_create_plist(input_type_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Назначение: Возвращает копию списка свойств создания datatype.

  Примечание. В настоящее время нет свойств создания datatype, только свойства создания object.

  </details>

  **Реализация C:** [H5Tcommit.c:758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcommit.c&lang=ru#line-758)

  Источник: [H5Tcommit.c:741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcommit.c&lang=ru#line-741) · [H5Tpublic.h:1586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=ru#line-1586) · [Адаптер LMX: document.lm2:44059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-44059)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_edbce227a796797a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_cset`](../../docs/core_catalog/bindings/document.lm2#L44102)

  ------------------------------------------------------------------------- function: H5Tget_cset

  **Результат:** Успех: набор символов строкового type.

  Сбой: H5T_CSET_ERROR (отрицательный)

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tget_cset`](../../docs/core_catalog/bindings/document.lm2#L44102):**

  ```lm2
  document\hdf5\hdf5\H5Tget_cset(input_type_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Назначение: HDF5 умеет различать наборы символов разных национальностей и конвертировать между ними, насколько это возможно.

  с: 1.0.0

  </details>

  **Реализация C:** [H5Tcset.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcset.c&lang=ru#line-39)

  Источник: [H5Tcset.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcset.c&lang=ru#line-25) · [H5Tpublic.h:2551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=ru#line-2551) · [Адаптер LMX: document.lm2:44094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-44094)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_10146c137cd71b0c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_ebias`](../../docs/core_catalog/bindings/document.lm2#L44269)

  ------------------------------------------------------------------------- function: H5Tget_ebias

  **Результат:** Успех: предвзятость

  Ошибка: 0

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tget_ebias`](../../docs/core_catalog/bindings/document.lm2#L44269):**

  ```lm2
  document\hdf5\hdf5\H5Tget_ebias(input_type_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: Получает смещение экспоненты type с плавающей запятой.

  </details>

  **Реализация C:** [H5Tfloat.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tfloat.c&lang=ru#line-145)

  Источник: [H5Tfloat.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tfloat.c&lang=ru#line-133) · [H5Tpublic.h:2318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=ru#line-2318) · [Адаптер LMX: document.lm2:44262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-44262)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_85efabddef1e9438).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_fields`](../../docs/core_catalog/bindings/document.lm2#L55544)

  H5Tget_fields() извлекает информацию о местоположении различных битовых field datatype с плавающей запятой. Позиции field представляют собой позиции bit в значимой области datatype. bit нумеруются, начиная с нулевого младшего bit. Любой (или даже все) argument может быть null pointer.

  **Результат:** \herr_t

  **Форма вызова [`H5Tget_fields`](../../docs/core_catalog/bindings/document.lm2#L55544):**

  ```lm2
  document\hdf5\hdf5\H5Tget_fields(input_type_id input_spos input_epos input_esize input_mpos input_msize)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: 1.0.0

  </details>

  **Реализация C:** [H5Tfloat.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tfloat.c&lang=ru#line-43)

  Источник: [H5Tpublic.h:2293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=ru#line-2293) · [Адаптер LMX: document.lm2:55529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55529) · [H5Tpublic.h:2316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=ru#line-2316) · [Адаптер LMX: document.lm2:55529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55529)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_25a830f5de3c555a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_inpad`](../../docs/core_catalog/bindings/document.lm2#L44142)

  это H5T_pad_t_snip

  **Результат:** Успех: внутренний type заполнения.

  Сбой: H5T_PAD_ERROR (отрицательный)

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tget_inpad`](../../docs/core_catalog/bindings/document.lm2#L44142):**

  ```lm2
  document\hdf5\hdf5\H5Tget_inpad(input_type_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5Tget_inpad

  Назначение: если какие-либо внутренние bit type с плавающей запятой не используются (то есть те значащие bit, которые не являются частью знака, экспоненты или мантиссы), то они будут заполнены в соответствии со значением этого свойства.

  с: 1.0.0

  </details>

  **Реализация C:** [H5Tfloat.c:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tfloat.c&lang=ru#line-288)

  Источник: [H5Tfloat.c:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tfloat.c&lang=ru#line-273) · [H5Tpublic.h:2352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=ru#line-2352) · [Адаптер LMX: document.lm2:44134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-44134)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_5f61c220dbce8d78).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_member_class`](../../docs/core_catalog/bindings/document.lm2#L56863)

  Учитывая составной datatype, `dtype_id`, H5Tget_member_class()  возвращает class datatype элемента, указанного `member_no.`.

  **Результат:** Возвращает class datatype, неотрицательное значение, в случае успеха; в противном случае возвращает отрицательное значение.

  Успех: Неотрицательный

  Ошибка: H5T_NO_CLASS

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tget_member_class`](../../docs/core_catalog/bindings/document.lm2#L56863):**

  ```lm2
  document\hdf5\hdf5\H5Tget_member_class(input_type_id input_membno)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Допустимые идентификаторы class, определенные в H5Tpublic.h:
  это H5T_class_t_snip

  -------------------------------------------------------------------------
  function: H5Tget_member_class

  Назначение: Возвращает class datatype member составного datatype.

  с: 1.4.0

  </details>

  **Реализация C:** [H5Tcompound.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcompound.c&lang=ru#line-143)

  Источник: [H5Tcompound.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcompound.c&lang=ru#line-131) · [H5Tpublic.h:2482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=ru#line-2482) · [Адаптер LMX: document.lm2:56851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-56851)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_a04afbc51d55cdff).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_member_index`](../../docs/core_catalog/bindings/document.lm2#L48407)

  H5Tget_member_index() извлекает index field составного datatype или элемента datatype перечисления.

  **Результат:** \herr_t

  Успех: index member, если он существует.
  Ошибка: -1.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tget_member_index`](../../docs/core_catalog/bindings/document.lm2#L48407):**

  ```lm2
  document\hdf5\hdf5\H5Tget_member_index(input_type_id input_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Имя целевого field или элемента указывается `name.`.

  field хранятся в произвольном порядке со значениями index от 0 до N-1, где N — значение, возвращаемое function H5Tget_nmembers() .

  -------------------------------------------------------------------------
  function: H5Tget_member_index

  Назначение: Возвращает index member в составном или перечислимом datatype по заданному имени. member сохраняются в произвольном порядке с номерами от 0 до N-1, где N — значение, возвращаемое function H5Tget_nmembers().

  с: 1.4.0

  </details>

  **Реализация C:** [H5Tfields.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tfields.c&lang=ru#line-199)

  Источник: [H5Tfields.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tfields.c&lang=ru#line-185) · [H5Tpublic.h:2436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=ru#line-2436) · [Адаптер LMX: document.lm2:48396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-48396)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_9bf51447be4ce741).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_member_name`](../../docs/core_catalog/bindings/document.lm2#L56879)

  H5Tget_member_name() извлекает имя field составного datatype или элемента datatype перечисления.

  **Результат:** Возвращает действительный pointer на string, выделенную с помощью malloc(), в случае успеха; в противном случае возвращается NULL.

  Успех: Ptr для string, выделенной с помощью malloc().  Вызывающая сторона несет ответственность за освобождение string.

  Ошибка: NULL.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tget_member_name`](../../docs/core_catalog/bindings/document.lm2#L56879):**

  ```lm2
  document\hdf5\hdf5\H5Tget_member_name(input_type_id input_membno)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  index целевого field или элемента указан в \p member_no. field составных datatype и элементы datatype перечисления хранятся в произвольном порядке со значениями index от 0 до N-1, где N — значение, возвращаемое function H5Tget_nmembers().

  Библиотека HDF5 выделяет buffer для получения имени field. Вызывающая сторона должна впоследствии освободить buffer с помощью H5free_memory().

  -------------------------------------------------------------------------
  function: H5Tget_member_name

  Назначение: Возвращает имя member составного или перечислимого datatype. member хранятся в произвольном порядке с номерами от 0 до N-1, где N — значение, возвращаемое function H5Tget_nmembers().

  с: 1.0.0

  </details>

  **Реализация C:** [H5Tfields.c:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tfields.c&lang=ru#line-110)

  Источник: [H5Tfields.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tfields.c&lang=ru#line-94) · [H5Tpublic.h:2409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=ru#line-2409) · [Адаптер LMX: document.lm2:56867](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-56867)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_7935e1bc00c68861).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_member_offset`](../../docs/core_catalog/bindings/document.lm2#L56895)

  H5Tget_member_offset() извлекает offset в byte начала field внутри составного datatype относительно начала данных составного datatype.

  **Результат:** Возвращает offset byte field в случае успеха; в противном случае возвращается 0 (ноль).

  Успех: offset byte.

  Неудача: ноль. Ноль является допустимым offset, но эта function завершится ошибкой, только если вызов H5Tget_member_dims() завершится неудачно с теми же argument.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tget_member_offset`](../../docs/core_catalog/bindings/document.lm2#L56895):**

  ```lm2
  document\hdf5\hdf5\H5Tget_member_offset(input_type_id input_membno)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обратите внимание, что ноль является допустимым offset и что эта function завершится ошибкой, только если вызов H5Tget_member_class() завершится неудачно с теми же argument.

  1.6.4 `member_no` type parameter изменен на unsigned.

  -------------------------------------------------------------------------
  function: H5Tget_member_offset

  Назначение: Возвращает offset в byte начала элемента относительно начала данных составного datatype.

  с: 1.0.0

  </details>

  **Реализация C:** [H5Tcompound.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcompound.c&lang=ru#line-84)

  Источник: [H5Tcompound.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcompound.c&lang=ru#line-68) · [H5Tpublic.h:2458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=ru#line-2458) · [Адаптер LMX: document.lm2:56883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-56883)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_bda2dd8fda275ad5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_member_type`](../../docs/core_catalog/bindings/document.lm2#L56847)

  H5Tget_member_type() возвращает datatype указанного элемента. Вызывающий должен вызвать H5Tclose(), чтобы освободить ресурсы, связанные с type.

  **Результат:** Возвращает идентификатор копии datatype field в случае успеха; в противном случае возвращает отрицательное значение.

  Успех: OID копии datatype элемента; изменение возвращаемого datatype не приводит к изменению type member.

  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tget_member_type`](../../docs/core_catalog/bindings/document.lm2#L56847):**

  ```lm2
  document\hdf5\hdf5\H5Tget_member_type(input_type_id input_membno)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  1.6.4 `membno` type parameter изменен на unsigned.

  -------------------------------------------------------------------------
  function: H5Tget_member_type

  Цель: Возвращает datatype указанного member.	Вызывающий должен вызвать H5Tclose(), чтобы освободить ресурсы, связанные с type.

  с: 1.0.0

  </details>

  **Реализация C:** [H5Tcompound.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcompound.c&lang=ru#line-181)

  Источник: [H5Tcompound.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcompound.c&lang=ru#line-165) · [H5Tpublic.h:2503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=ru#line-2503) · [Адаптер LMX: document.lm2:56834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-56834)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_2b53131081b34ca8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_member_value`](../../docs/core_catalog/bindings/document.lm2#L57071)

  H5Tget_member_value() возвращает значение member datatype перечисления `member_no.`.

  **Результат:** \herr_t

  **Форма вызова [`H5Tget_member_value`](../../docs/core_catalog/bindings/document.lm2#L57071):**

  ```lm2
  document\hdf5\hdf5\H5Tget_member_value(input_type_id input_membno input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Значение member возвращается в предоставленный пользователем buffer, на который указывает `value.`. Значения, возвращаемые в `value`, будут относиться к базовому type перечисляемого type, то есть datatype, используемому H5Tenum_create() при создании перечисляемого type.

  buffer значений должен быть как минимум достаточно большим, чтобы вместить значение этого базового type. Если размер неизвестен, его можно определить с помощью H5Tget_size().

  с: 1.0.0

  </details>

  **Реализация C:** [H5Tenum.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tenum.c&lang=ru#line-218)

  Источник: [H5Tpublic.h:2524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=ru#line-2524) · [Адаптер LMX: document.lm2:57060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-57060) · [H5Tpublic.h:2550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=ru#line-2550) · [Адаптер LMX: document.lm2:57060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-57060)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_9075d49807c4f6fd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_native_type`](../../docs/core_catalog/bindings/document.lm2#L47516)

  H5Tget_native_type() возвращает эквивалентный идентификатор собственного datatype для datatype, указанного `type_id.`.

  **Результат:** \hid_t{собственный datatype}

  Успех: в случае успеха возвращает собственный datatype.

  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tget_native_type`](../../docs/core_catalog/bindings/document.lm2#L47516):**

  ```lm2
  document\hdf5\hdf5\H5Tget_native_type(input_type_id input_direction)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  H5Tget_native_type() предназначен в первую очередь для облегчения использования function H5Dread(), для которой в противном случае пользователи должны выполнить многоэтапный процесс для определения собственного datatype dataset перед его чтением в memory. Эту function можно использовать для следующих целей:

  Чтобы определить собственный datatype atomic datatype. Чтобы определить базовый datatype array, перечисляемого datatype или datatype переменной длины. Чтобы определить собственные atomic datatype отдельных компонентов составного datatype.

  Например, если `type_id` является составным datatype, возвращаемый идентификатор datatype будет для аналогичного составного datatype, при этом каждый элемент преобразуется в соответствующий собственный datatype; вложенные составные datatype будут раскручены. Если `type_id` является array, возвращаемый идентификатор datatype будет относиться к собственному datatype одного элемента array.

  H5Tget_native_type() выбирает первый соответствующий собственный datatype из следующего списка:

  #H5T_NATIVE_CHAR
  #H5T_NATIVE_SHORT
  #H5T_NATIVE_INT
  #H5T_NATIVE_LONG
  #H5T_NATIVE_LLONG

  #H5T_NATIVE_UCHAR
  #H5T_NATIVE_USHORT
  #H5T_NATIVE_UINT
  #H5T_NATIVE_ULONG
  #H5T_NATIVE_ULLONG

  #H5T_NATIVE_FLOAT16 (если имеется)
  #H5T_NATIVE_FLOAT
  #H5T_NATIVE_DOUBLE
  #H5T_NATIVE_LDOUBLE

  #H5T_NATIVE_FLOAT_COMPLEX (если имеется)
  #H5T_NATIVE_DOUBLE_COMPLEX (если имеется)
  #H5T_NATIVE_LDOUBLE_COMPLEX (если имеется)

  #H5T_NATIVE_B8
  #H5T_NATIVE_B16
  #H5T_NATIVE_B32
  #H5T_NATIVE_B64

  parameter направления указывает порядок, в котором библиотека ищет совпадение собственного datatype. Допустимые значения направления следующие:
  этот H5T_direction_t_snip

  H5Tget_native_type()  предназначен в первую очередь для использования с integer datatype, datatype с плавающей запятой и битовыми полями. Строковые, временные, непрозрачные и ссылочные datatype возвращаются как копия dtype_id. См. выше составные datatype, array, перечислимые datatype и datatype переменной длины.

  Идентификатор, возвращаемый function H5Tget_native_type(), в конечном итоге должен быть закрыт путем вызова H5Tclose() для освобождения ресурсов.

  -------------------------------------------------------------------------
  function: H5Tget_native_type

  Цель: API высокого уровня для возврата собственного type datatype.
  Собственный type выбирается путем сопоставления размера и class запрашиваемого datatype из следующего собственного примитива.
  datatype:
  H5T_NATIVE_CHAR         H5T_NATIVE_UCHAR
  H5T_NATIVE_SHORT        H5T_NATIVE_USHORT
  H5T_NATIVE_INT          H5T_NATIVE_UINT
  H5T_NATIVE_LONG         H5T_NATIVE_ULONG
  H5T_NATIVE_LLONG        H5T_NATIVE_ULLONG

  H5T_NATIVE_FLOAT16 (при наличии) H5T_NATIVE_FLOAT
  H5T_NATIVE_DOUBLE
  H5T_NATIVE_LDOUBLE

  H5T_NATIVE_FLOAT_COMPLEX (при наличии) H5T_NATIVE_DOUBLE_COMPLEX (при наличии) H5T_NATIVE_LDOUBLE_COMPLEX (при наличии)

  Составные type, type array, перечисления и VL выбирают среди этих type свои member.  type Time, Bitfield, Opaque, Reference предназначены только для копирования.

  Примечание. Обратите внимание, что datatype на самом деле является идентификатором object или handle, возвращаемым при открытии datatype. Он не является постоянным, и его значение может отличаться от одного сеанса HDF5 к другому.

  примечание: H5Tequal() можно использовать для сравнения datatype.

  Примечание. HDF5 API высокого уровня, которые также могут представлять интерес: H5LTdtype_to_text() создает текстовое описание datatype. H5LTtext_to_dtype() создает datatype HDF5 с текстовым описанием.

  с: 1.6.0

  </details>

  **Реализация C:** [H5Tnative.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tnative.c&lang=ru#line-71)

  Источник: [H5Tnative.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tnative.c&lang=ru#line-38) · [H5Tpublic.h:2592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=ru#line-2592) · [Адаптер LMX: document.lm2:47506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-47506)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_b01036661505c623).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_nmembers`](../../docs/core_catalog/bindings/document.lm2#L44250)

  ------------------------------------------------------------------------- function: H5Tget_nmembers

  **Результат:** Успех: количество member, определенных в datatype.

  Неудача: отрицательная

  Ошибки:

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tget_nmembers`](../../docs/core_catalog/bindings/document.lm2#L44250):**

  ```lm2
  document\hdf5\hdf5\H5Tget_nmembers(input_type_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: определяет количество member TYPE_ID.  type должен быть либо составным datatype, либо datatype перечисления.

  </details>

  **Реализация C:** [H5Tfields.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tfields.c&lang=ru#line-41)

  Источник: [H5Tfields.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tfields.c&lang=ru#line-26) · [H5Tpublic.h:2392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=ru#line-2392) · [Адаптер LMX: document.lm2:44234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-44234)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_b1176765c8b6a925).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_norm`](../../docs/core_catalog/bindings/document.lm2#L44114)

  ------------------------------------------------------------------------- function: H5Tget_norm

  **Результат:** Успех: нормализация ID

  Сбой: H5T_NORM_ERROR (отрицательный)

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tget_norm`](../../docs/core_catalog/bindings/document.lm2#L44114):**

  ```lm2
  document\hdf5\hdf5\H5Tget_norm(input_type_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Назначение: Возвращает нормализацию мантиссы datatype с плавающей запятой.

  </details>

  **Реализация C:** [H5Tfloat.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tfloat.c&lang=ru#line-214)

  Источник: [H5Tfloat.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tfloat.c&lang=ru#line-201) · [H5Tpublic.h:2351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=ru#line-2351) · [Адаптер LMX: document.lm2:44106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-44106)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_5e85b3995bb4d8af).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_offset`](../../docs/core_catalog/bindings/document.lm2#L44258)

  ------------------------------------------------------------------------- function: H5Tget_offset

  **Результат:** Успех: offset (неотрицательное).
  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Пример из документации:**

  ```unparsed
           0:  [ pad]  [0x11]  [0x22]  [ pad]
           1:  [ pad]  [0x22]  [0x11]  [ pad]
           2:  [0x11]  [ pad]  [ pad]  [0x22]
           3:  [0x22]  [ pad]  [ pad]  [0x11]
  ```

  **Форма вызова [`H5Tget_offset`](../../docs/core_catalog/bindings/document.lm2#L44258):**

  ```lm2
  document\hdf5\hdf5\H5Tget_offset(input_type_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: Получает битовое offset первого значимого bit.	Значимые bit atomic данных могут быть смещены от начала memory для этих данных на величину заполнения. Свойство offset определяет количество bit заполнения, которые появляются в значении "right of".  То есть, если у нас есть битовые данные 32 с bit точности 16, имеющими значение 0x1122, то они будут размещены в memory как (от address меньшего byte к address большего byte):

  Big Big Little Little Endian Endian Endian offset=0 offset=16 offset=0 offset=16

  0:  [ pad] [0x11] [0x22] [pad] 1: [pad] [0x22] [0x11] [pad] 2: [0x11] [pad] [pad] [0x22] 3: [0x22] [pad] [pad] [0x11]

  </details>

  **Реализация C:** [H5Toffset.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Toffset.c&lang=ru#line-55)

  Источник: [H5Toffset.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Toffset.c&lang=ru#line-28) · [H5Tpublic.h:2228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=ru#line-2228) · [Адаптер LMX: document.lm2:44234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-44234)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_1440fa20857b55e4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_order`](../../docs/core_catalog/bindings/document.lm2#L44130)

  это H5T_order_t_snip member составного datatype не обязательно должны иметь одинаковый byte order. Если member составного datatype имеют более одного byte order с прямым byte order, с прямым byte order или VAX, H5Tget_order() вернет #H5T_ORDER_MIXED для составного datatype. Однако byte order #H5T_ORDER_NONE будет игнорироваться; например, если один или несколько member составного datatype имеют byte order #H5T_ORDER_NONE, а все остальные member имеют byte order #H5T_ORDER_LE, H5Tget_order() , для составного datatype будет возвращен #H5T_ORDER_LE.

  **Результат:** Успех: константа byte order.  Если type является составным и его member имеют смешанный порядок, эта function возвращает H5T_ORDER_MIXED.
  Сбой: H5T_ORDER_ERROR (отрицательный)

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tget_order`](../../docs/core_catalog/bindings/document.lm2#L44130):**

  ```lm2
  document\hdf5\hdf5\H5Tget_order(input_type_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5Tget_order

  Назначение: Возвращает byte order datatype.

  с: 1.0.0

  </details>

  **Реализация C:** [H5Torder.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Torder.c&lang=ru#line-78)

  Источник: [H5Torder.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Torder.c&lang=ru#line-65) · [H5Tpublic.h:2182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=ru#line-2182) · [Адаптер LMX: document.lm2:44118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-44118)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_13854c1dd2f42d39).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_pad`](../../docs/core_catalog/bindings/document.lm2#L53933)

  H5Tget_pad() извлекает type заполнения для наименьшего и наиболее значимого bit заполнения. Допустимые type заполнения: это H5T_pad_t_snip.

  **Результат:** \herr_t

  **Форма вызова [`H5Tget_pad`](../../docs/core_catalog/bindings/document.lm2#L53933):**

  ```lm2
  document\hdf5\hdf5\H5Tget_pad(input_type_id input_lsb input_msb)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: 1.0.0

  </details>

  **Реализация C:** [H5Tpad.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpad.c&lang=ru#line-37)

  Источник: [H5Tpublic.h:2257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=ru#line-2257) · [Адаптер LMX: document.lm2:53922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53922) · [H5Tpublic.h:2275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=ru#line-2275) · [Адаптер LMX: document.lm2:53922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53922)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_53a9abaa45f079b4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_precision`](../../docs/core_catalog/bindings/document.lm2#L44277)

  ------------------------------------------------------------------------- function: H5Tget_precision

  **Результат:** Успех: количество значащих bit.

  Ошибка: 0 (все atomic type имеют хотя бы один значащий bit)

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tget_precision`](../../docs/core_catalog/bindings/document.lm2#L44277):**

  ```lm2
  document\hdf5\hdf5\H5Tget_precision(input_type_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: Получает точность datatype.  Точность — это количество значащих bit, которое, если не присутствует дополнение, в 8 раз превышает значение, возвращаемое функцией H5Tget_size().

  </details>

  **Реализация C:** [H5Tprecis.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tprecis.c&lang=ru#line-44)

  Источник: [H5Tprecis.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tprecis.c&lang=ru#line-28) · [H5Tpublic.h:2208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=ru#line-2208) · [Адаптер LMX: document.lm2:44262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-44262)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_d9f6b71d4198459e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_sign`](../../docs/core_catalog/bindings/document.lm2#L44154)

  это H5T_sign_t_snip

  **Результат:** Успех: type знака.
  Сбой: H5T_SGN_ERROR (отрицательный)

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tget_sign`](../../docs/core_catalog/bindings/document.lm2#L44154):**

  ```lm2
  document\hdf5\hdf5\H5Tget_sign(input_type_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5Tget_sign

  Цель: Получает type знака для integer type.

  с: 1.0.0

  </details>

  **Реализация C:** [H5Tfixed.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tfixed.c&lang=ru#line-36)

  Источник: [H5Tfixed.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tfixed.c&lang=ru#line-25) · [H5Tpublic.h:2276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=ru#line-2276) · [Адаптер LMX: document.lm2:44146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-44146)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_f3f9ed39c2c1cdee).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_size`](../../docs/core_catalog/bindings/document.lm2#L44289)

  Для atomic datatype, datatype array, составных datatype и других datatype постоянного размера возвращаемое значение — это размер фактического datatype в byte.

  **Результат:** Успех: Размер datatype в byte.     Размер datatype — это размер instance этого datatype.

  Ошибка: 0 (допустимые datatype никогда не имеют нулевого размера)

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tget_size`](../../docs/core_catalog/bindings/document.lm2#L44289):**

  ```lm2
  document\hdf5\hdf5\H5Tget_size(input_type_id)
  ```

  <a id="worked-capi_95c876bbc59e84bd"></a>
  **Пример на LMX · `H5Tget_size`**

  Сравним результат `H5Tget_size` с порогом 16, включая саму границу.

  ```lm2
  size_t: measured := document\hdf5\hdf5\H5Tget_size(type_id)
  int: atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Для atomic datatype, datatype array, составных datatype и других datatype постоянного размера возвращаемое значение — это размер фактического datatype в byte. Для строковых datatype переменной длины возвращаемое значение — это размер pointer на фактическую string или `sizeof`(\c char `*`). Эта function не возвращает размер фактических строковых данных переменной длины. Для datatype последовательности переменной длины (см. H5Tvlen_create()) возвращаемое значение — это размер структуры `hvl_t` или \c. sizeof(`hvl_t`) Структура `hvl_t` содержит pointer на фактические данные и значение размера. Эта function не возвращает размер фактических данных последовательности переменной длины.

  -------------------------------------------------------------------------
  function: H5Tget_size

  Цель: Определяет общий размер datatype в byte.

  см.: H5Tset_size()

  с: 1.0.0

  </details>

  **Реализация C:** [H5T.c:3052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=ru#line-3052)

  Источник: [H5T.c:3038](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=ru#line-3038) · [H5Tpublic.h:2153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=ru#line-2153) · [Адаптер LMX: document.lm2:44262](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-44262)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_95c876bbc59e84bd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_strpad`](../../docs/core_catalog/bindings/document.lm2#L44166)

  ------------------------------------------------------------------------- function: H5Tget_strpad

  **Результат:** Успех: набор символов строкового type.

  Сбой: H5T_STR_ERROR (отрицательный)

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tget_strpad`](../../docs/core_catalog/bindings/document.lm2#L44166):**

  ```lm2
  document\hdf5\hdf5\H5Tget_strpad(input_type_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: method, используемый для хранения string символов, различается в зависимости от языка программирования: C обычно завершает string нулем, а Фортран выравнивает их по левому краю и дополняет пробелами.	Это свойство определяет механизм хранения string.

  </details>

  **Реализация C:** [H5Tstrpad.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tstrpad.c&lang=ru#line-40)

  Источник: [H5Tstrpad.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tstrpad.c&lang=ru#line-25) · [H5Tpublic.h:2371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=ru#line-2371) · [Адаптер LMX: document.lm2:44158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-44158)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_20bba8a22f95efda).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_super`](../../docs/core_catalog/bindings/document.lm2#L44042)

  type_id является производным. В случае type перечисления return value является integer type.

  **Результат:** Успех: введите ID в качестве базового datatype.

  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tget_super`](../../docs/core_catalog/bindings/document.lm2#L44042):**

  ```lm2
  document\hdf5\hdf5\H5Tget_super(input_type)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Идентификатор datatype, возвращаемый этой function, должен быть освобожден с помощью H5Tclose(), когда идентификатор больше не нужен, чтобы не возникло утечек ресурсов.

  -------------------------------------------------------------------------
  function: H5Tget_super

  Назначение: Возвращает type, от которого получен TYPE. В случае type перечисления return value является integer type.

  с: 1.2.0

  </details>

  **Реализация C:** [H5T.c:3136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=ru#line-3136)

  Источник: [H5T.c:3123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=ru#line-3123) · [H5Tpublic.h:2081](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=ru#line-2081) · [Адаптер LMX: document.lm2:44034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-44034)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_8acd4fee6ada67e7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_tag`](../../docs/core_catalog/bindings/document.lm2#L44301)

  type.

  **Результат:** pointer на выделенную string. Вызывающая сторона должна освободить string. NULL возвращается при ошибках.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tget_tag`](../../docs/core_catalog/bindings/document.lm2#L44301):**

  ```lm2
  document\hdf5\hdf5\H5Tget_tag(input_type)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5Tget_tag

  Цель: получить тег, связанный с непрозрачным datatype.

  внимание: тег возвращается через pointer на выделенную string, которую вызывающая сторона должна освободить.

  с: 1.2.0

  </details>

  **Реализация C:** [H5Topaque.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Topaque.c&lang=ru#line-76)

  Источник: [H5Topaque.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Topaque.c&lang=ru#line-65) · [H5Tpublic.h:2059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=ru#line-2059) · [Адаптер LMX: document.lm2:44293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-44293)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_ca27e6028bfa70e0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tis_variable_str`](../../docs/core_catalog/bindings/document.lm2#L44230)

  положительное значение, если указанный datatype является string переменной длины. 0, если указанный datatype не является string переменной длины. Отрицательное значение, если function завершается с ошибкой.

  **Результат:** истина (1) или ложь (0) в случае успеха/отрицательность в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tis_variable_str`](../../docs/core_catalog/bindings/document.lm2#L44230):**

  ```lm2
  document\hdf5\hdf5\H5Tis_variable_str(input_type_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  H5Tis_variable_str() определяет, является ли datatype, определенный `dtype_id`, string переменной длины.

  Эту function можно использовать для различения строковых datatype фиксированной и переменной длины.

  -------------------------------------------------------------------------
  function: H5Tis_variable_str

  Цель: проверить, является ли datatype string переменной длины.

  с: 1.6.0

  </details>

  **Реализация C:** [H5T.c:3002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=ru#line-3002)

  Источник: [H5T.c:2992](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=ru#line-2992) · [H5Tpublic.h:2569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=ru#line-2569) · [Адаптер LMX: document.lm2:44214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-44214)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_be2e41bb736999dc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Treclaim`](../../docs/core_catalog/bindings/document.lm2#L52020)

  H5Treclaim() освобождает buffer memory, созданные для хранения datatype VL. Он освобождает только данные переменной длины в выделенном фрагменте, определенном в dataspace, указанном `space_id.`. Список свойств передачи dataset `plist_id` необходим для поиска правильного распределения и/или освобождения method для данных переменной длины в buffer.

  **Результат:** \herr_t

  Неотрицательный в случае успеха, отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Treclaim`](../../docs/core_catalog/bindings/document.lm2#L52020):**

  ```lm2
  document\hdf5\hdf5\H5Treclaim(input_type_id input_space_id input_plist_id input_buf)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5Treclaim

  Цель: Освобождает buffer, выделенные для хранения данных переменной длины в memory.  Освобождает только данные VL в выделенной области, определенной в dataspace.  Список свойств передачи dataset необходим для поиска правильных method выделения/освобождения данных VL в buffer.

  с: 1.12.0

  </details>

  **Реализация C:** [H5T.c:3765](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=ru#line-3765)

  Источник: [H5T.c:3752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=ru#line-3752) · [H5Tpublic.h:3079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=ru#line-3079) · [Адаптер LMX: document.lm2:52006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-52006)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_d3945f9c857017e3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Trefresh`](../../docs/core_catalog/bindings/document.lm2#L44210)

  ------------------------------------------------------------------------- function: H5Trefresh

  **Результат:** Неотрицательный в случае успеха, отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Trefresh`](../../docs/core_catalog/bindings/document.lm2#L44210):**

  ```lm2
  document\hdf5\hdf5\H5Trefresh(input_type_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: обновляет все buffer, связанные с именованным datatype.

  </details>

  **Реализация C:** [H5Tcommit.c:861](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcommit.c&lang=ru#line-861)

  Источник: [H5Tcommit.c:851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcommit.c&lang=ru#line-851) · [H5Tpublic.h:1728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpublic.h&lang=ru#line-1728) · [Адаптер LMX: document.lm2:44170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-44170)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_540f73d2656ec759).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

[Все группы операторов](../operators.ru.md) · [Иерархические научные данные](document-hdf5.ru.md)
