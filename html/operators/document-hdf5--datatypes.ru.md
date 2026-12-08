# Типы данных

Типы данных — библиотека HDF5.

[Все группы операторов](../operators.ru.md) · [Иерархические научные данные](document-hdf5.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\hdf5`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| HDF5 | [Справка](../../docs/core_catalog/bindings/scientific_formats_hdf5.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L39436) | Чтение и запись иерархических наборов данных, многомерных массивов и метаданных. |

<a id="purpose-datatypes"></a>
## Типы данных

Тип HDF5 описывает размер, порядок байтов и состав элемента: число, строку, массив или compound. Его можно построить, сравнить и использовать при передаче данных; изменяемый тип закрывают после работы.

### Параметры типов и синхронизация

| Аргументы | Назначение и использование |
| --- | --- |
| `type_id` | Идентификатор типа значения. Mem_type_id описывает представление в памяти, отдельно от типа хранения dataset. |
| `size`, `prec`, `offset`, `spos`, `epos`, `esize`, `mpos`, `msize` | Размер, точность и размещение полей типа: позиции/размеры знака, экспоненты и мантиссы, порядок байтов и параметры строк. Get читает параметр типа, set меняет его. |
| `lock_count`, `acquired`, `count`, `num_threads` | Состояние блокировки H5TS: число захватов, признак успешного получения и количество потоков. |

- [`document\hdf5\H5TSmutex_acquire`](../../docs/core_catalog/bindings/document.lm2#L58769)

  HDF5 процедуры lock глобальной библиотеки

  **Результат:** Неотрицательный в случае успеха / Отрицательный в случае неудачи

  --------------------------------------------------------------------------

  **Форма вызова [`H5TSmutex_acquire`](../../docs/core_catalog/bindings/document.lm2#L58769):**

  ```lm2
  document\hdf5\hdf5\H5TSmutex_acquire(input_lock_count input_acquired)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5TS.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5TS.c&lang=ru#line-89)

  Источник: [H5TS.c:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5TS.c#L74) · [H5TSdevelop.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5TSdevelop.h#L41)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_50460e24e50df682).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5TSmutex_get_attempt_count`](../../docs/core_catalog/bindings/document.lm2#L59106)

  ------------------------------------------------------------------------- function: H5TSmutex_get_attempt_count

  **Результат:** Неотрицательный в случае успеха / Отрицательный в случае неудачи

  Программист: Ходжун Тан Джун 24, 2019

  --------------------------------------------------------------------------

  **Форма вызова [`H5TSmutex_get_attempt_count`](../../docs/core_catalog/bindings/document.lm2#L59106):**

  ```lm2
  document\hdf5\hdf5\H5TSmutex_get_attempt_count(input_count)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5TS.c:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5TS.c&lang=ru#line-116)

  Источник: [H5TS.c:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5TS.c#L103) · [H5TSdevelop.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5TSdevelop.h#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_1b56109f4d003fe2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5TSmutex_release`](../../docs/core_catalog/bindings/document.lm2#L59118)

  ------------------------------------------------------------------------- function: H5TSmutex_release

  **Результат:** Неотрицательный в случае успеха / Отрицательный в случае неудачи
  --------------------------------------------------------------------------

  **Форма вызова [`H5TSmutex_release`](../../docs/core_catalog/bindings/document.lm2#L59118):**

  ```lm2
  document\hdf5\hdf5\H5TSmutex_release(input_lock_count)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5TS.c:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5TS.c&lang=ru#line-144)

  Источник: [H5TS.c:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5TS.c#L127) · [H5TSdevelop.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5TSdevelop.h#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_47af2c3ad88d2863).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5TSset_internal_threads`](../../docs/core_catalog/bindings/document.lm2#L59204)

  H5TSset_internal_threads() направляет библиотеку HDF5 к нашим thread num_threads для ускорения распараллеливаемых операций.

  **Результат:** \herr_t

  Неотрицательный в случае успеха / Отрицательный в случае неудачи
  --------------------------------------------------------------------------

  **Форма вызова [`H5TSset_internal_threads`](../../docs/core_catalog/bindings/document.lm2#L59204):**

  ```lm2
  document\hdf5\hdf5\H5TSset_internal_threads(input_num_threads)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5TS.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5TS.c&lang=ru#line-183)

  Источник: [H5TS.c:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5TS.c#L159) · [H5TSpublic.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5TSpublic.h#L45)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_05b8e443f7e4c8ab).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tset_cset`](../../docs/core_catalog/bindings/document.lm2#L46633)

  H5Tset_cset() устанавливает набор символов, который будет использоваться в dataset со строковым или символьным datatype.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tset_cset`](../../docs/core_catalog/bindings/document.lm2#L46633):**

  ```lm2
  document\hdf5\hdf5\H5Tset_cset(input_type_id input_cset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Tcset.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcset.c&lang=ru#line-77)

  Источник: [H5Tcset.c:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tcset.c#L65) · [H5Tpublic.h:2969](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2969)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_215755e41005b713).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tset_ebias`](../../docs/core_catalog/bindings/document.lm2#L55433)

  H5Tset_ebias() устанавливает смещение экспоненты для type с плавающей запятой.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tset_ebias`](../../docs/core_catalog/bindings/document.lm2#L55433):**

  ```lm2
  document\hdf5\hdf5\H5Tset_ebias(input_type_id input_ebias)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Tfloat.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tfloat.c&lang=ru#line-177)

  Источник: [H5Tfloat.c:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tfloat.c#L167) · [H5Tpublic.h:2914](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2914)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_cbb0994cd6fcac71).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tset_fields`](../../docs/core_catalog/bindings/document.lm2#L55847)

  H5Tset_fields() устанавливает расположение и размеры различных битовых field с плавающей запятой. Позиции field представляют собой позиции bit в значимой области datatype. bit нумеруются, начиная с нулевого младшего bit.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tset_fields`](../../docs/core_catalog/bindings/document.lm2#L55847):**

  ```lm2
  document\hdf5\hdf5\H5Tset_fields(input_type_id input_spos input_epos input_esize input_mpos input_msize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Tfloat.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tfloat.c&lang=ru#line-91)

  Источник: [H5Tfloat.c:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tfloat.c#L75) · [H5Tpublic.h:2876](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2876)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_28b3da9970e88326).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tset_inpad`](../../docs/core_catalog/bindings/document.lm2#L46698)

  H5Tset_inpad() Если какие-либо внутренние bit type с плавающей запятой не используются (то есть те значащие bit, которые не являются частью знака, экспоненты или мантиссы), то H5Tset_inpad() будет заполнен в соответствии со значением свойства дополнения inpad. Допустимые type заполнения: это H5T_pad_t_snip.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tset_inpad`](../../docs/core_catalog/bindings/document.lm2#L46698):**

  ```lm2
  document\hdf5\hdf5\H5Tset_inpad(input_type_id input_pad)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Tfloat.c:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tfloat.c&lang=ru#line-323)

  Источник: [H5Tfloat.c:310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tfloat.c#L310) · [H5Tpublic.h:2948](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2948)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_0faaa69725511b6b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tset_norm`](../../docs/core_catalog/bindings/document.lm2#L46664)

  H5Tset_norm() устанавливает нормализацию мантиссы datatype с плавающей запятой. Допустимые type нормализации: этот H5T_norm_t_snip.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tset_norm`](../../docs/core_catalog/bindings/document.lm2#L46664):**

  ```lm2
  document\hdf5\hdf5\H5Tset_norm(input_type_id input_norm)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Tfloat.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tfloat.c&lang=ru#line-247)

  Источник: [H5Tfloat.c:236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tfloat.c#L236) · [H5Tpublic.h:2930](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2930)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_9ecade3369b613cb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tset_offset`](../../docs/core_catalog/bindings/document.lm2#L55450)

  H5Tset_offset() устанавливает битовое offset первого значимого bit. Значимые bit atomic данных могут быть смещены от начала memory для этих данных на величину заполнения. Свойство offset определяет количество bit заполнения, которые отображаются «справа» от значения. То есть, если у нас есть битовые данные 32 с bit точности 16, имеющими значение 0x1122, то они будут размещены в memory следующим образом (от address меньшего byte к address большего byte): Если offset увеличивается, то общий размер также увеличивается, если необходимо, чтобы предотвратить зависание значительных bit значения за границей datatype.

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

  Пример из документации закреплённой версии исходников; здесь не запускался.

  **Форма вызова [`H5Tset_offset`](../../docs/core_catalog/bindings/document.lm2#L55450):**

  ```lm2
  document\hdf5\hdf5\H5Tset_offset(input_type_id input_offset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Toffset.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Toffset.c&lang=ru#line-153)

  Источник: [H5Toffset.c:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Toffset.c#L120) · [H5Tpublic.h:2803](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2803)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_07109a604cd98d8f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tset_order`](../../docs/core_catalog/bindings/document.lm2#L46681)

  H5Tset_order() устанавливает byte order datatype.\n byte order в настоящее время может быть установлен на любое из следующих значений: это H5T_order_t_snip #H5T_ORDER_MIXED (3)  является допустимым значением для порядка только тогда, когда оно возвращается function H5Tget_order(); его нельзя установить с помощью H5Tset_order().

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tset_order`](../../docs/core_catalog/bindings/document.lm2#L46681):**

  ```lm2
  document\hdf5\hdf5\H5Tset_order(input_type_id input_order)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Torder.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Torder.c&lang=ru#line-177)

  Источник: [H5Torder.c:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Torder.c#L159) · [H5Tpublic.h:2731](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2731)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_b424179bd754d289).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tset_pad`](../../docs/core_catalog/bindings/document.lm2#L46715)

  H5Tset_pad() устанавливает type заполнения младших и старших bit. Доступные значения: \padding_type.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tset_pad`](../../docs/core_catalog/bindings/document.lm2#L46715):**

  ```lm2
  document\hdf5\hdf5\H5Tset_pad(input_type_id input_lsb input_msb)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Tpad.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpad.c&lang=ru#line-72)

  Источник: [H5Tpad.c:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpad.c#L62) · [H5Tpublic.h:2840](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2840)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_492f7dc636809e9c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tset_precision`](../../docs/core_catalog/bindings/document.lm2#L55465)

  H5Tset_precision() устанавливает точность atomic datatype. Точность — это количество значащих bit, которое, если не присутствует дополнение, в 8 раз превышает значение, возвращаемое функцией H5Tget_size().

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tset_precision`](../../docs/core_catalog/bindings/document.lm2#L55465):**

  ```lm2
  document\hdf5\hdf5\H5Tset_precision(input_type_id input_prec)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Tprecis.c:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tprecis.c&lang=ru#line-120)

  Источник: [H5Tprecis.c:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tprecis.c#L97) · [H5Tpublic.h:2770](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2770)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_f6dbb04b9c86811c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tset_sign`](../../docs/core_catalog/bindings/document.lm2#L46730)

  H5Tset_sign() устанавливает свойство знака для integer type: \sign_prop

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tset_sign`](../../docs/core_catalog/bindings/document.lm2#L46730):**

  ```lm2
  document\hdf5\hdf5\H5Tset_sign(input_type_id input_sign)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Tfixed.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tfixed.c&lang=ru#line-98)

  Источник: [H5Tfixed.c:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tfixed.c#L88) · [H5Tpublic.h:2859](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2859)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_7f98079849508380).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tset_size`](../../docs/core_catalog/bindings/document.lm2#L55479)

  H5Tset_size() устанавливает общий размер `size` в byte для datatype.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tset_size`](../../docs/core_catalog/bindings/document.lm2#L55479):**

  ```lm2
  document\hdf5\hdf5\H5Tset_size(input_type_id input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5T.c:3092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=ru#line-3092)

  Источник: [H5T.c:3070](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5T.c#L3070) · [H5Tpublic.h:2683](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2683)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_64f4825519d26d70).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tset_strpad`](../../docs/core_catalog/bindings/document.lm2#L46745)

  H5Tset_strpad() определяет type заполнения, используемый для строкового datatype.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tset_strpad`](../../docs/core_catalog/bindings/document.lm2#L46745):**

  ```lm2
  document\hdf5\hdf5\H5Tset_strpad(input_type_id input_strpad)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Tstrpad.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tstrpad.c&lang=ru#line-88)

  Источник: [H5Tstrpad.c:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tstrpad.c#L65) · [H5Tpublic.h:3002](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L3002)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_9c768ec7712a6fbb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tset_tag`](../../docs/core_catalog/bindings/document.lm2#L47554)

  H5Tset_tag() помечает непрозрачный datatype `type` описательным идентификатором ASCII, `tag.`.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tset_tag`](../../docs/core_catalog/bindings/document.lm2#L47554):**

  ```lm2
  document\hdf5\hdf5\H5Tset_tag(input_type input_tag)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Topaque.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Topaque.c&lang=ru#line-36)

  Источник: [H5Topaque.c:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Topaque.c#L26) · [H5Tpublic.h:2033](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2033)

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

- [`document\hdf5\H5Tarray_create1`](../../docs/core_catalog/bindings/document.lm2#L52050)

  H5Tarray_create1() создает новый object datatype array.\n\n base_id — это datatype каждого элемента array, т. е. числа в каждой позиции array.

  **Результат:** \hid_t{datatype array}

  **Форма вызова [`H5Tarray_create1`](../../docs/core_catalog/bindings/document.lm2#L52050):**

  ```lm2
  document\hdf5\hdf5\H5Tarray_create1(input_base_id input_ndims input_dim input_perm)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Tarray.c:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tarray.c&lang=ru#line-309)

  Источник: [H5Tpublic.h:3230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L3230) · [H5Tpublic.h:3265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L3265)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_e6ce748c51d49c5d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tarray_create2`](../../docs/core_catalog/bindings/document.lm2#L56338)

  H5Tarray_create2() создает новый object datatype array.\n\n base_id — это datatype каждого элемента array, т. е. числа в каждой позиции array.

  **Результат:** \hid_t{datatype array}

  **Форма вызова [`H5Tarray_create2`](../../docs/core_catalog/bindings/document.lm2#L56338):**

  ```lm2
  document\hdf5\hdf5\H5Tarray_create2(input_base_id input_ndims input_dim)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Tarray.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tarray.c&lang=ru#line-81)

  Источник: [H5Tpublic.h:1944](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L1944) · [H5Tpublic.h:1968](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L1968)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_a77ce635069ed867).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tclose`](../../docs/core_catalog/bindings/document.lm2#L43129)

  ------------------------------------------------------------------------- function: H5Tclose

  **Результат:** Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tclose`](../../docs/core_catalog/bindings/document.lm2#L43129):**

  ```lm2
  document\hdf5\hdf5\H5Tclose(input_type_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5T.c:2671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=ru#line-2671)

  Источник: [H5T.c:2661](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5T.c#L2661) · [H5Tpublic.h:1364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L1364)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_f4001680d6069497).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tclose_async`](../../docs/core_catalog/bindings/document.lm2#L45014)

  ------------------------------------------------------------------------- function: H5Tclose_async

  **Результат:** Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tclose_async`](../../docs/core_catalog/bindings/document.lm2#L45014):**

  ```lm2
  document\hdf5\hdf5\H5Tclose_async(input_app_file input_app_func input_app_line input_type_id input_es_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5T.c:2702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=ru#line-2702)

  Источник: [H5T.c:2692](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5T.c#L2692) · [H5Tpublic.h:1381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L1381)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_508b77be9f08a5ca).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tcommit1`](../../docs/core_catalog/bindings/document.lm2#L49390)

  H5Tcommit1() фиксирует временный datatype (не immutable) в файл, превращая его в именованный datatype.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tcommit1`](../../docs/core_catalog/bindings/document.lm2#L49390):**

  ```lm2
  document\hdf5\hdf5\H5Tcommit1(input_loc_id input_name input_type_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Tdeprec.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tdeprec.c&lang=ru#line-92)

  Источник: [H5Tdeprec.c:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tdeprec.c#L79) · [H5Tpublic.h:3159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L3159)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_144b479d3b59a469).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tcommit2`](../../docs/core_catalog/bindings/document.lm2#L49676)

  H5Tcommit2() сохраняет временный datatype как immutable зафиксированный datatype в файле. datatype, указанный `dtype_id`, фиксируется в файле с именем name в расположении, указанном `loc_id`, и со списками свойств создания и доступа к datatype `tcpl_id` и `tapl_id` соответственно.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tcommit2`](../../docs/core_catalog/bindings/document.lm2#L49676):**

  ```lm2
  document\hdf5\hdf5\H5Tcommit2(input_loc_id input_name input_type_id input_lcpl_id input_tcpl_id input_tapl_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Tcommit.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcommit.c&lang=ru#line-160)

  Источник: [H5Tcommit.c:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tcommit.c#L149) · [H5Tpublic.h:1431](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L1431)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_b3bf0e8f7a02355b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tcommit_anon`](../../docs/core_catalog/bindings/document.lm2#L42305)

  H5Tcommit_anon() явно включает списки свойств, что обеспечивает больший контроль над процессом создания и свойствами нового именованного datatype. H5Tcommit() всегда использует свойства по умолчанию. H5Tcommit_anon() не предоставляет имя нового именованного datatype и не связывает его с файловой structure HDF5; эти действия должны выполняться отдельно посредством вызова H5Olink(), который обеспечивает больший контроль над связыванием.

  **Результат:** Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tcommit_anon`](../../docs/core_catalog/bindings/document.lm2#L42305):**

  ```lm2
  document\hdf5\hdf5\H5Tcommit_anon(input_loc_id input_type_id input_tcpl_id input_tapl_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Tcommit.c:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcommit.c&lang=ru#line-309)

  Источник: [H5Tcommit.c:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tcommit.c#L292) · [H5Tpublic.h:1533](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L1533)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_5662eefbfbafdf04).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tcommit_async`](../../docs/core_catalog/bindings/document.lm2#L44344)

  ------------------------------------------------------------------------- function: H5Tcommit_async

  **Результат:** Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tcommit_async`](../../docs/core_catalog/bindings/document.lm2#L44344):**

  ```lm2
  document\hdf5\hdf5\H5Tcommit_async(input_app_file input_app_func input_app_line input_loc_id input_name input_type_id input_lcpl_id input_tcpl_id input_tapl_id input_es_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Tcommit.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcommit.c&lang=ru#line-185)

  Источник: [H5Tcommit.c:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tcommit.c#L175) · [H5Tpublic.h:1479](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L1479)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_022f5538c7d4ba7e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tcommitted`](../../docs/core_catalog/bindings/document.lm2#L43172)

  Добавлен 1.8.0 Фортран API.

  **Результат:** правда/ложь/отрицательно

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tcommitted`](../../docs/core_catalog/bindings/document.lm2#L43172):**

  ```lm2
  document\hdf5\hdf5\H5Tcommitted(input_type_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Tcommit.c:568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcommit.c&lang=ru#line-568)

  Источник: [H5Tcommit.c:558](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tcommit.c#L558) · [H5Tpublic.h:1606](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L1606)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_484bdc346bc87c05).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tconvert`](../../docs/core_catalog/bindings/document.lm2#L51526)

  --------------------------------------------------------- H5Tconvert() преобразует элементы `nelmts` из исходного datatype, указанного `src_id`, в целевой datatype `dst_id.`. Исходные элементы упаковываются в `buf`, а при возврате целевые элементы будут упакованы в `buf.`. То есть преобразование выполняется в место.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tconvert`](../../docs/core_catalog/bindings/document.lm2#L51526):**

  ```lm2
  document\hdf5\hdf5\H5Tconvert(input_src_id input_dst_id input_nelmts input_buf input_background input_plist_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5T.c:3721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=ru#line-3721)

  Источник: [H5T.c:3700](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5T.c#L3700) · [H5Tpublic.h:3035](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L3035)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_5aab4e8865f5d8fc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tcopy`](../../docs/core_catalog/bindings/document.lm2#L43020)

  ------------------------------------------------------------------------- function: H5Tcopy

  **Результат:** Успех: ID нового datatype.

  Ошибка: H5I_INVALID_HID.

  Примечание. Возвращаемый type всегда является временным и разблокированным. Если argument TYPE_ID представляет собой dataset, а не datatype, то эта function возвращает временный изменяемый datatype, который является копией datatype dataset.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tcopy`](../../docs/core_catalog/bindings/document.lm2#L43020):**

  ```lm2
  document\hdf5\hdf5\H5Tcopy(input_type_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5T.c:2575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=ru#line-2575)

  Источник: [H5T.c:2556](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5T.c#L2556) · [H5Tpublic.h:1339](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L1339)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_472001ced27346b9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tcreate`](../../docs/core_catalog/bindings/document.lm2#L43512)

  H5Tcreate() создает новый datatype указанного class с указанным количеством byte. Эта function используется только со следующими class datatype: - #H5T_COMPOUND - #H5T_OPAQUE - #H5T_ENUM - #H5T_STRING

  **Результат:** \hid_t{datatype}

  Успех: новый идентификатор type.

  Неудача: отрицательная

  Ошибки:
  ARGS      BADVALUE    Неверный размер.
  DATATYPE  CANTINIT    Невозможно создать type.
  DATATYPE  CANTREGISTER    Невозможно зарегистрировать datatype ID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tcreate`](../../docs/core_catalog/bindings/document.lm2#L43512):**

  ```lm2
  document\hdf5\hdf5\H5Tcreate(input_type input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5T.c:2533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=ru#line-2533)

  Источник: [H5T.c:2515](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5T.c#L2515) · [H5Tpublic.h:1296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L1296)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_e448afc3841faee2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tenum_create`](../../docs/core_catalog/bindings/document.lm2#L41611)

  H5Tenum_create() создает новый datatype перечисления на основе указанного базового datatype dtype_id, который должен быть integer datatype.

  **Результат:** \hid_t{datatype перечисления}

  Успех: ID нового datatype перечисления.

  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tenum_create`](../../docs/core_catalog/bindings/document.lm2#L41611):**

  ```lm2
  document\hdf5\hdf5\H5Tenum_create(input_base_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Tenum.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tenum.c&lang=ru#line-43)

  Источник: [H5Tenum.c:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tenum.c#L30) · [H5Tpublic.h:1798](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L1798)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_9bc7c4fba3113347).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tenum_insert`](../../docs/core_catalog/bindings/document.lm2#L49231)

  H5Tenum_insert() вставляет новый элемент datatype перечисления в datatype перечисления.

  **Результат:** \herr_t

  Успех: неотрицательный

  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tenum_insert`](../../docs/core_catalog/bindings/document.lm2#L49231):**

  ```lm2
  document\hdf5\hdf5\H5Tenum_insert(input_type input_name input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Tenum.c:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tenum.c&lang=ru#line-120)

  Источник: [H5Tenum.c:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tenum.c#L103) · [H5Tpublic.h:1820](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L1820)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_2a28f77d5b4e27a5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tfind`](../../docs/core_catalog/bindings/document.lm2#L51500)

  H5Tfind() находит function преобразования, которая может обрабатывать преобразование type `src_id` в type `dst_id.`. argument `pcdata` — это pointer на pointer на данные преобразования type, который был создан и инициализирован function мягкого преобразования type этого пути, когда function преобразования была установлена на пути.

  **Результат:** Возвращает pointer на подходящую function преобразования в случае успеха.
  В противном случае возвращается NULL.

  **Форма вызова [`H5Tfind`](../../docs/core_catalog/bindings/document.lm2#L51500):**

  ```lm2
  document\hdf5\hdf5\H5Tfind(input_src_id input_dst_id input_pcdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5T.c:3636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=ru#line-3636)

  Источник: [H5Tdevelop.h:174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tdevelop.h#L174) · [H5Tdevelop.h:193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tdevelop.h#L193)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_ef2f61dd6a89bff7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tinsert`](../../docs/core_catalog/bindings/document.lm2#L50577)

  H5Tinsert() добавляет еще один элемент к составному datatype, указанному type_id.

  **Результат:** \herr_t

  Успех: неотрицательный, составной datatype PARENT_ID изменяется, чтобы включить копию type элемента MEMBER_ID.

  Неудача: отрицательная

  Ошибки:

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tinsert`](../../docs/core_catalog/bindings/document.lm2#L50577):**

  ```lm2
  document\hdf5\hdf5\H5Tinsert(input_parent_id input_name input_offset input_member_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Tcompound.c:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcompound.c&lang=ru#line-317)

  Источник: [H5Tcompound.c:297](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tcompound.c#L297) · [H5Tpublic.h:1752](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L1752)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_1904eaf9327c1d2f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tlock`](../../docs/core_catalog/bindings/document.lm2#L43145)

  ------------------------------------------------------------------------- function: H5Tlock

  **Результат:** Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tlock`](../../docs/core_catalog/bindings/document.lm2#L43145):**

  ```lm2
  document\hdf5\hdf5\H5Tlock(input_type_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5T.c:2799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=ru#line-2799)

  Источник: [H5T.c:2783](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5T.c#L2783) · [H5Tpublic.h:1412](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L1412)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_3b24512258d1a5d4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Topen1`](../../docs/core_catalog/bindings/document.lm2#L47357)

  H5Topen1() открывает именованный datatype в месте, указанном loc_id, и возвращает идентификатор datatype. `loc_id` может быть идентификатором файла или группы. Идентификатор в конечном итоге должен быть закрыт путем вызова H5Tclose() для освобождения ресурсов.

  **Результат:** \herr_t

  Успех: object ID именованного datatype.

  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Topen1`](../../docs/core_catalog/bindings/document.lm2#L47357):**

  ```lm2
  document\hdf5\hdf5\H5Topen1(input_loc_id input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Tdeprec.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tdeprec.c&lang=ru#line-154)

  Источник: [H5Tdeprec.c:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tdeprec.c#L140) · [H5Tpublic.h:3204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L3204)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_24e3dd1234dd282d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Topen2`](../../docs/core_catalog/bindings/document.lm2#L49374)

  ---------------------------------------------------------- H5Topen2() открывает зафиксированный datatype в месте, указанном `loc_id`, и возвращает идентификатор datatype. \p loc_id — это идентификатор файла или группы. Идентификатор в конечном итоге должен быть закрыт путем вызова H5Tclose() для освобождения ресурсов.

  **Результат:** \hid_t{datatype}

  Успех: object ID именованного datatype.

  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Topen2`](../../docs/core_catalog/bindings/document.lm2#L49374):**

  ```lm2
  document\hdf5\hdf5\H5Topen2(input_loc_id input_name input_tapl_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Tcommit.c:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcommit.c&lang=ru#line-680)

  Источник: [H5Tcommit.c:667](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tcommit.c#L667) · [H5Tpublic.h:1495](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L1495)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_d15abcf0ce33dd57).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Topen_async`](../../docs/core_catalog/bindings/document.lm2#L44572)

  ------------------------------------------------------------------------- function: H5Topen_async

  **Результат:** Успех: object ID именованного datatype.

  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Topen_async`](../../docs/core_catalog/bindings/document.lm2#L44572):**

  ```lm2
  document\hdf5\hdf5\H5Topen_async(input_app_file input_app_func input_app_line input_loc_id input_name input_tapl_id input_es_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Tcommit.c:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcommit.c&lang=ru#line-706)

  Источник: [H5Tcommit.c:694](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tcommit.c#L694) · [H5Tpublic.h:1519](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L1519)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_63cd2072268c256e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tpack`](../../docs/core_catalog/bindings/document.lm2#L43153)

  ------------------------------------------------------------------------- function: H5Tpack

  **Результат:** Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tpack`](../../docs/core_catalog/bindings/document.lm2#L43153):**

  ```lm2
  document\hdf5\hdf5\H5Tpack(input_type_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Tcompound.c:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcompound.c&lang=ru#line-357)

  Источник: [H5Tcompound.c:346](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tcompound.c#L346) · [H5Tpublic.h:1780](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L1780)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_f0b4ffc4b1f51a1f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tregister`](../../docs/core_catalog/bindings/document.lm2#L43537)

  H5Tregister() регистрирует function жесткого или мягкого преобразования для пути преобразования datatype. parameter `pers` указывает, является ли function преобразования жесткой (#H5T_PERS_HARD) или мягкой (#H5T_PERS_SOFT). Пользовательские function, использующие приведение compiler, обозначаются как \Emph{hard}; другие определяемые пользователем function преобразования, зарегистрированные в библиотеке HDF5 (с помощью H5Tregister() ), обозначаются как \Emph{soft}. Библиотека HDF5 также имеет собственные function аппаратного и программного преобразования.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tregister`](../../docs/core_catalog/bindings/document.lm2#L43537):**

  ```lm2
  document\hdf5\hdf5\H5Tregister(input_pers input_name input_src_id input_dst_id input_func)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5T.c:3459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=ru#line-3459)

  Источник: [H5T.c:3442](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5T.c#L3442) · [H5Tdevelop.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tdevelop.h#L91)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_b068f060dfbf4898).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tunregister`](../../docs/core_catalog/bindings/document.lm2#L43551)

  H5Tunregister() удаляет критерии соответствия function преобразования, такие как мягкое или жесткое преобразование, type источника и назначения, а также function преобразования.

  **Результат:** \herr_t

  Успех: неотрицательный

  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tunregister`](../../docs/core_catalog/bindings/document.lm2#L43551):**

  ```lm2
  document\hdf5\hdf5\H5Tunregister(input_pers input_name input_src_id input_dst_id input_func)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5T.c:3600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=ru#line-3600)

  Источник: [H5T.c:3586](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5T.c#L3586) · [H5Tdevelop.h:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tdevelop.h#L139)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_f418269c2e6bc7cc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tvlen_create`](../../docs/core_catalog/bindings/document.lm2#L41619)

  ------------------------------------------------------------------------- function: H5Tvlen_create

  **Результат:** Успех: ID нового datatype VL.
  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tvlen_create`](../../docs/core_catalog/bindings/document.lm2#L41619):**

  ```lm2
  document\hdf5\hdf5\H5Tvlen_create(input_base_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Tvlen.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tvlen.c&lang=ru#line-139)

  Источник: [H5Tvlen.c:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tvlen.c#L127) · [H5Tpublic.h:1906](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L1906)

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

- [`document\hdf5\H5Tcompiler_conv`](../../docs/core_catalog/bindings/document.lm2#L42868)

  ------------------------------------------------------------------------- function: H5Tcompiler_conv

  **Результат:** правда: жесткое преобразование.
  false: мягкое преобразование.
  FAIL: не удалось.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tcompiler_conv`](../../docs/core_catalog/bindings/document.lm2#L42868):**

  ```lm2
  document\hdf5\hdf5\H5Tcompiler_conv(input_src_id input_dst_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5T.c:3680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=ru#line-3680)

  Источник: [H5T.c:3665](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5T.c#L3665) · [H5Tdevelop.h:194](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tdevelop.h#L194)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_4f03f74fe27735cf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tcomplex_create`](../../docs/core_catalog/bindings/document.lm2#L41632)

  ------------------------------------------------------------------------- function: H5Tcomplex_create

  **Результат:** Успех: ID нового datatype комплексного числа.
  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tcomplex_create`](../../docs/core_catalog/bindings/document.lm2#L41632):**

  ```lm2
  document\hdf5\hdf5\H5Tcomplex_create(input_base_type_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Tcomplex.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcomplex.c&lang=ru#line-76)

  Источник: [H5Tcomplex.c:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tcomplex.c#L64) · [H5Tpublic.h:2006](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2006)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_35547b0743645c3b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tdecode1`](../../docs/core_catalog/bindings/document.lm2#L41482)

  H5Tdecode1() Учитывая описание object datatype в двоичном виде в buffer, H5Tdecode() реконструирует object datatype HDF5 и возвращает для него новый handle object. Бинарное описание object кодируется с помощью H5Tencode(). Пользователь несет ответственность за передачу правильного buffer.

  **Результат:** \hid_t{datatype}

  Успех: datatype ID (неотрицательный).

  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tdecode1`](../../docs/core_catalog/bindings/document.lm2#L41482):**

  ```lm2
  document\hdf5\hdf5\H5Tdecode1(input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Tdeprec.c:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tdeprec.c&lang=ru#line-208)

  Источник: [H5Tdeprec.c:193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tdeprec.c#L193) · [H5Tpublic.h:3130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L3130)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_8e31ee69049adc3f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tdecode2`](../../docs/core_catalog/bindings/document.lm2#L45795)

  H5Tdecode2() Учитывая описание object datatype в двоичном виде в buffer, H5Tdecode2() реконструирует object datatype HDF5 и возвращает для него новый handle object. Бинарное описание object кодируется с помощью H5Tencode(). Пользователь несет ответственность за передачу правильного buffer.

  **Результат:** \hid_t{datatype}

  Успех: datatype ID (неотрицательный).

  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tdecode2`](../../docs/core_catalog/bindings/document.lm2#L45795):**

  ```lm2
  document\hdf5\hdf5\H5Tdecode2(input_buf input_buf_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5T.c:3846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=ru#line-3846)

  Источник: [H5T.c:3833](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5T.c#L3833) · [H5Tpublic.h:1663](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L1663)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_48c6cf05e3aa95a9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tdetect_class`](../../docs/core_catalog/bindings/document.lm2#L46585)

  H5Tdetect_class() определяет, содержит ли datatype, указанный в type_id, какие-либо datatype class datatype, указанного в `dtype_class.`.

  **Результат:** \htri_t

  true (1) или false (0) в случае успеха/отрицательно в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tdetect_class`](../../docs/core_catalog/bindings/document.lm2#L46585):**

  ```lm2
  document\hdf5\hdf5\H5Tdetect_class(input_type_id input_cls)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5T.c:2895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=ru#line-2895)

  Источник: [H5T.c:2884](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5T.c#L2884) · [H5Tpublic.h:2127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2127)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_9c93efa6b341fa86).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tencode`](../../docs/core_catalog/bindings/document.lm2#L53275)

  H5Tencode() Учитывая идентификатор datatype, H5Tencode() преобразует описание datatype в двоичную форму в buffer. Используя эту двоичную форму в buffer, object datatype можно восстановить с помощью H5Tdecode(), чтобы вернуть новый handle object (`hid_t`) для этого datatype.

  **Результат:** \herr_t

  Успех: неотрицательный

  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tencode`](../../docs/core_catalog/bindings/document.lm2#L53275):**

  ```lm2
  document\hdf5\hdf5\H5Tencode(input_obj_id input_buf input_nalloc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5T.c:3812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=ru#line-3812)

  Источник: [H5T.c:3799](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5T.c#L3799) · [H5Tpublic.h:1629](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L1629)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_358340569b5b59ae).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tenum_nameof`](../../docs/core_catalog/bindings/document.lm2#L50845)

  H5Tenum_nameof() находит имя символа, соответствующее указанному `value` datatype перечисления `type.`.

  **Результат:** Возвращает неотрицательное значение в случае успеха. В противном случае возвращает отрицательное значение

  **Форма вызова [`H5Tenum_nameof`](../../docs/core_catalog/bindings/document.lm2#L50845):**

  ```lm2
  document\hdf5\hdf5\H5Tenum_nameof(input_type input_value input_name input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Tenum.c:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tenum.c&lang=ru#line-284)

  Источник: [H5Tpublic.h:1851](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L1851) · [H5Tpublic.h:1876](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L1876)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_092b29263296fde0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tenum_valueof`](../../docs/core_catalog/bindings/document.lm2#L50077)

  H5Tenum_valueof() находит значение, соответствующее указанному имени datatype перечисления `dtype_id.`.

  **Результат:** \herr_t

  **Форма вызова [`H5Tenum_valueof`](../../docs/core_catalog/bindings/document.lm2#L50077):**

  ```lm2
  document\hdf5\hdf5\H5Tenum_valueof(input_type input_name input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Tenum.c:414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tenum.c&lang=ru#line-414)

  Источник: [H5Tpublic.h:1877](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L1877) · [H5Tpublic.h:1903](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L1903)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_3a391dfc89a81932).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tequal`](../../docs/core_catalog/bindings/document.lm2#L43006)

  ------------------------------------------------------------------------- function: H5Tequal

  **Результат:** Успех: true, если равно, false, если не равно

  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tequal`](../../docs/core_catalog/bindings/document.lm2#L43006):**

  ```lm2
  document\hdf5\hdf5\H5Tequal(input_type1_id input_type2_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5T.c:2763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=ru#line-2763)

  Источник: [H5T.c:2751](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5T.c#L2751) · [H5Tpublic.h:1395](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L1395)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_4a13052c6caa1711).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tflush`](../../docs/core_catalog/bindings/document.lm2#L43137)

  type_id для немедленного сброса на диск без удаления данных из cache.

  **Результат:** \herr_t

  Неотрицательный в случае успеха, отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tflush`](../../docs/core_catalog/bindings/document.lm2#L43137):**

  ```lm2
  document\hdf5\hdf5\H5Tflush(input_type_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Tcommit.c:818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcommit.c&lang=ru#line-818)

  Источник: [H5Tcommit.c:808](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tcommit.c#L808) · [H5Tpublic.h:1689](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L1689)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_c20a3a088079b14d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_array_dims1`](../../docs/core_catalog/bindings/document.lm2#L51877)

  H5Tget_array_dims1() возвращает размеры измерений и перестановки измерений указанного object datatype array.

  **Результат:** Возвращает неотрицательное число измерений type array в случае успеха; в противном случае возвращает отрицательное значение.

  **Форма вызова [`H5Tget_array_dims1`](../../docs/core_catalog/bindings/document.lm2#L51877):**

  ```lm2
  document\hdf5\hdf5\H5Tget_array_dims1(input_type_id input_dims input_perm)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Tarray.c:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tarray.c&lang=ru#line-357)

  Источник: [H5Tpublic.h:3267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L3267) · [H5Tpublic.h:3294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L3294)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_cb4dacd1105d9076).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_array_dims2`](../../docs/core_catalog/bindings/document.lm2#L51804)

  H5Tget_array_dims2() возвращает размеры указанного object datatype array в array `dims.`.

  **Результат:** Возвращает неотрицательное число измерений type array в случае успеха; в противном случае возвращает отрицательное значение.

  **Форма вызова [`H5Tget_array_dims2`](../../docs/core_catalog/bindings/document.lm2#L51804):**

  ```lm2
  document\hdf5\hdf5\H5Tget_array_dims2(input_type_id input_dims)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Tarray.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tarray.c&lang=ru#line-240)

  Источник: [H5Tpublic.h:1986](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L1986) · [H5Tpublic.h:2003](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2003)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_5c0ae1644858d651).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_array_ndims`](../../docs/core_catalog/bindings/document.lm2#L43193)

  ------------------------------------------------------------------------- function: H5Tget_array_ndims

  **Результат:** Успех: количество измерений datatype array.
  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tget_array_ndims`](../../docs/core_catalog/bindings/document.lm2#L43193):**

  ```lm2
  document\hdf5\hdf5\H5Tget_array_ndims(input_type_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Tarray.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tarray.c&lang=ru#line-186)

  Источник: [H5Tarray.c:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tarray.c#L175) · [H5Tpublic.h:1969](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L1969)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_bc115e02a1c53842).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_class`](../../docs/core_catalog/bindings/document.lm2#L43041)

  это H5T_class_t_snip

  **Результат:** Успех: одна из констант class неотрицательного datatype.

  Сбой: H5T_NO_CLASS (отрицательный)

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tget_class`](../../docs/core_catalog/bindings/document.lm2#L43041):**

  ```lm2
  document\hdf5\hdf5\H5Tget_class(input_type_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5T.c:2831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=ru#line-2831)

  Источник: [H5T.c:2819](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5T.c#L2819) · [H5Tpublic.h:2102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2102)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_3b6feeda551dfd02).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_create_plist`](../../docs/core_catalog/bindings/document.lm2#L43029)

  ------------------------------------------------------------------------- function: H5Tget_create_plist

  **Результат:** Успех: ID для копии списка свойств создания datatype.  Список свойств ID следует освободить, вызвав H5Pclose().

  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tget_create_plist`](../../docs/core_catalog/bindings/document.lm2#L43029):**

  ```lm2
  document\hdf5\hdf5\H5Tget_create_plist(input_type_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Tcommit.c:758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcommit.c&lang=ru#line-758)

  Источник: [H5Tcommit.c:741](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tcommit.c#L741) · [H5Tpublic.h:1586](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L1586)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_edbce227a796797a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_cset`](../../docs/core_catalog/bindings/document.lm2#L43053)

  ------------------------------------------------------------------------- function: H5Tget_cset

  **Результат:** Успех: набор символов строкового type.

  Сбой: H5T_CSET_ERROR (отрицательный)

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tget_cset`](../../docs/core_catalog/bindings/document.lm2#L43053):**

  ```lm2
  document\hdf5\hdf5\H5Tget_cset(input_type_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Tcset.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcset.c&lang=ru#line-39)

  Источник: [H5Tcset.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tcset.c#L25) · [H5Tpublic.h:2551](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2551)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_10146c137cd71b0c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_ebias`](../../docs/core_catalog/bindings/document.lm2#L43220)

  ------------------------------------------------------------------------- function: H5Tget_ebias

  **Результат:** Успех: предвзятость

  Ошибка: 0

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tget_ebias`](../../docs/core_catalog/bindings/document.lm2#L43220):**

  ```lm2
  document\hdf5\hdf5\H5Tget_ebias(input_type_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Tfloat.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tfloat.c&lang=ru#line-145)

  Источник: [H5Tfloat.c:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tfloat.c#L133) · [H5Tpublic.h:2318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2318)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_85efabddef1e9438).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_fields`](../../docs/core_catalog/bindings/document.lm2#L54838)

  H5Tget_fields() извлекает информацию о местоположении различных битовых field datatype с плавающей запятой. Позиции field представляют собой позиции bit в значимой области datatype. bit нумеруются, начиная с нулевого младшего bit. Любой (или даже все) argument может быть null pointer.

  **Результат:** \herr_t

  **Форма вызова [`H5Tget_fields`](../../docs/core_catalog/bindings/document.lm2#L54838):**

  ```lm2
  document\hdf5\hdf5\H5Tget_fields(input_type_id input_spos input_epos input_esize input_mpos input_msize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Tfloat.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tfloat.c&lang=ru#line-43)

  Источник: [H5Tpublic.h:2293](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2293) · [H5Tpublic.h:2316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2316)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_25a830f5de3c555a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_inpad`](../../docs/core_catalog/bindings/document.lm2#L43093)

  это H5T_pad_t_snip

  **Результат:** Успех: внутренний type заполнения.

  Сбой: H5T_PAD_ERROR (отрицательный)

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tget_inpad`](../../docs/core_catalog/bindings/document.lm2#L43093):**

  ```lm2
  document\hdf5\hdf5\H5Tget_inpad(input_type_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Tfloat.c:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tfloat.c&lang=ru#line-288)

  Источник: [H5Tfloat.c:273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tfloat.c#L273) · [H5Tpublic.h:2352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2352)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_5f61c220dbce8d78).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_member_class`](../../docs/core_catalog/bindings/document.lm2#L56180)

  Учитывая составной datatype, `dtype_id`, H5Tget_member_class()  возвращает class datatype элемента, указанного `member_no.`.

  **Результат:** Возвращает class datatype, неотрицательное значение, в случае успеха; в противном случае возвращает отрицательное значение.

  Успех: Неотрицательный

  Ошибка: H5T_NO_CLASS

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tget_member_class`](../../docs/core_catalog/bindings/document.lm2#L56180):**

  ```lm2
  document\hdf5\hdf5\H5Tget_member_class(input_type_id input_membno)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Tcompound.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcompound.c&lang=ru#line-143)

  Источник: [H5Tcompound.c:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tcompound.c#L131) · [H5Tpublic.h:2482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2482)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_a04afbc51d55cdff).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_member_index`](../../docs/core_catalog/bindings/document.lm2#L47540)

  H5Tget_member_index() извлекает index field составного datatype или элемента datatype перечисления.

  **Результат:** \herr_t

  Успех: index member, если он существует.
  Ошибка: -1.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tget_member_index`](../../docs/core_catalog/bindings/document.lm2#L47540):**

  ```lm2
  document\hdf5\hdf5\H5Tget_member_index(input_type_id input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Tfields.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tfields.c&lang=ru#line-199)

  Источник: [H5Tfields.c:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tfields.c#L185) · [H5Tpublic.h:2436](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2436)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_9bf51447be4ce741).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_member_name`](../../docs/core_catalog/bindings/document.lm2#L56196)

  H5Tget_member_name() извлекает имя field составного datatype или элемента datatype перечисления.

  **Результат:** Возвращает действительный pointer на string, выделенную с помощью malloc(), в случае успеха; в противном случае возвращается NULL.

  Успех: Ptr для string, выделенной с помощью malloc().  Вызывающая сторона несет ответственность за освобождение string.

  Ошибка: NULL.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tget_member_name`](../../docs/core_catalog/bindings/document.lm2#L56196):**

  ```lm2
  document\hdf5\hdf5\H5Tget_member_name(input_type_id input_membno)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Tfields.c:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tfields.c&lang=ru#line-110)

  Источник: [H5Tfields.c:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tfields.c#L94) · [H5Tpublic.h:2409](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2409)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_7935e1bc00c68861).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_member_offset`](../../docs/core_catalog/bindings/document.lm2#L56212)

  H5Tget_member_offset() извлекает offset в byte начала field внутри составного datatype относительно начала данных составного datatype.

  **Результат:** Возвращает offset byte field в случае успеха; в противном случае возвращается 0 (ноль).

  Успех: offset byte.

  Неудача: ноль. Ноль является допустимым offset, но эта function завершится ошибкой, только если вызов H5Tget_member_dims() завершится неудачно с теми же argument.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tget_member_offset`](../../docs/core_catalog/bindings/document.lm2#L56212):**

  ```lm2
  document\hdf5\hdf5\H5Tget_member_offset(input_type_id input_membno)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Tcompound.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcompound.c&lang=ru#line-84)

  Источник: [H5Tcompound.c:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tcompound.c#L68) · [H5Tpublic.h:2458](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2458)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_bda2dd8fda275ad5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_member_type`](../../docs/core_catalog/bindings/document.lm2#L56164)

  H5Tget_member_type() возвращает datatype указанного элемента. Вызывающий должен вызвать H5Tclose(), чтобы освободить ресурсы, связанные с type.

  **Результат:** Возвращает идентификатор копии datatype field в случае успеха; в противном случае возвращает отрицательное значение.

  Успех: OID копии datatype элемента; изменение возвращаемого datatype не приводит к изменению type member.

  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tget_member_type`](../../docs/core_catalog/bindings/document.lm2#L56164):**

  ```lm2
  document\hdf5\hdf5\H5Tget_member_type(input_type_id input_membno)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Tcompound.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcompound.c&lang=ru#line-181)

  Источник: [H5Tcompound.c:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tcompound.c#L165) · [H5Tpublic.h:2503](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2503)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_2b53131081b34ca8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_member_value`](../../docs/core_catalog/bindings/document.lm2#L56395)

  H5Tget_member_value() возвращает значение member datatype перечисления `member_no.`.

  **Результат:** \herr_t

  **Форма вызова [`H5Tget_member_value`](../../docs/core_catalog/bindings/document.lm2#L56395):**

  ```lm2
  document\hdf5\hdf5\H5Tget_member_value(input_type_id input_membno input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Tenum.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tenum.c&lang=ru#line-218)

  Источник: [H5Tpublic.h:2524](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2524) · [H5Tpublic.h:2550](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2550)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_9075d49807c4f6fd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_native_type`](../../docs/core_catalog/bindings/document.lm2#L46648)

  H5Tget_native_type() возвращает эквивалентный идентификатор собственного datatype для datatype, указанного `type_id.`.

  **Результат:** \hid_t{собственный datatype}

  Успех: в случае успеха возвращает собственный datatype.

  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tget_native_type`](../../docs/core_catalog/bindings/document.lm2#L46648):**

  ```lm2
  document\hdf5\hdf5\H5Tget_native_type(input_type_id input_direction)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Tnative.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tnative.c&lang=ru#line-71)

  Источник: [H5Tnative.c:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tnative.c#L38) · [H5Tpublic.h:2592](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2592)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_b01036661505c623).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_nmembers`](../../docs/core_catalog/bindings/document.lm2#L43201)

  ------------------------------------------------------------------------- function: H5Tget_nmembers

  **Результат:** Успех: количество member, определенных в datatype.

  Неудача: отрицательная

  Ошибки:

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tget_nmembers`](../../docs/core_catalog/bindings/document.lm2#L43201):**

  ```lm2
  document\hdf5\hdf5\H5Tget_nmembers(input_type_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Tfields.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tfields.c&lang=ru#line-41)

  Источник: [H5Tfields.c:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tfields.c#L26) · [H5Tpublic.h:2392](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2392)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_b1176765c8b6a925).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_norm`](../../docs/core_catalog/bindings/document.lm2#L43065)

  ------------------------------------------------------------------------- function: H5Tget_norm

  **Результат:** Успех: нормализация ID

  Сбой: H5T_NORM_ERROR (отрицательный)

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tget_norm`](../../docs/core_catalog/bindings/document.lm2#L43065):**

  ```lm2
  document\hdf5\hdf5\H5Tget_norm(input_type_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Tfloat.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tfloat.c&lang=ru#line-214)

  Источник: [H5Tfloat.c:201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tfloat.c#L201) · [H5Tpublic.h:2351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2351)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_5e85b3995bb4d8af).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_offset`](../../docs/core_catalog/bindings/document.lm2#L43209)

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

  Пример из документации закреплённой версии исходников; здесь не запускался.

  **Форма вызова [`H5Tget_offset`](../../docs/core_catalog/bindings/document.lm2#L43209):**

  ```lm2
  document\hdf5\hdf5\H5Tget_offset(input_type_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Toffset.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Toffset.c&lang=ru#line-55)

  Источник: [H5Toffset.c:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Toffset.c#L28) · [H5Tpublic.h:2228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2228)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_1440fa20857b55e4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_order`](../../docs/core_catalog/bindings/document.lm2#L43081)

  это H5T_order_t_snip member составного datatype не обязательно должны иметь одинаковый byte order. Если member составного datatype имеют более одного byte order с прямым byte order, с прямым byte order или VAX, H5Tget_order() вернет #H5T_ORDER_MIXED для составного datatype. Однако byte order #H5T_ORDER_NONE будет игнорироваться; например, если один или несколько member составного datatype имеют byte order #H5T_ORDER_NONE, а все остальные member имеют byte order #H5T_ORDER_LE, H5Tget_order() , для составного datatype будет возвращен #H5T_ORDER_LE.

  **Результат:** Успех: константа byte order.  Если type является составным и его member имеют смешанный порядок, эта function возвращает H5T_ORDER_MIXED.
  Сбой: H5T_ORDER_ERROR (отрицательный)

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tget_order`](../../docs/core_catalog/bindings/document.lm2#L43081):**

  ```lm2
  document\hdf5\hdf5\H5Tget_order(input_type_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Torder.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Torder.c&lang=ru#line-78)

  Источник: [H5Torder.c:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Torder.c#L65) · [H5Tpublic.h:2182](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2182)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_13854c1dd2f42d39).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_pad`](../../docs/core_catalog/bindings/document.lm2#L53205)

  H5Tget_pad() извлекает type заполнения для наименьшего и наиболее значимого bit заполнения. Допустимые type заполнения: это H5T_pad_t_snip.

  **Результат:** \herr_t

  **Форма вызова [`H5Tget_pad`](../../docs/core_catalog/bindings/document.lm2#L53205):**

  ```lm2
  document\hdf5\hdf5\H5Tget_pad(input_type_id input_lsb input_msb)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Tpad.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tpad.c&lang=ru#line-37)

  Источник: [H5Tpublic.h:2257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2257) · [H5Tpublic.h:2275](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2275)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_53a9abaa45f079b4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_precision`](../../docs/core_catalog/bindings/document.lm2#L43228)

  ------------------------------------------------------------------------- function: H5Tget_precision

  **Результат:** Успех: количество значащих bit.

  Ошибка: 0 (все atomic type имеют хотя бы один значащий bit)

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tget_precision`](../../docs/core_catalog/bindings/document.lm2#L43228):**

  ```lm2
  document\hdf5\hdf5\H5Tget_precision(input_type_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Tprecis.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tprecis.c&lang=ru#line-44)

  Источник: [H5Tprecis.c:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tprecis.c#L28) · [H5Tpublic.h:2208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2208)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_d9f6b71d4198459e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_sign`](../../docs/core_catalog/bindings/document.lm2#L43105)

  это H5T_sign_t_snip

  **Результат:** Успех: type знака.
  Сбой: H5T_SGN_ERROR (отрицательный)

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tget_sign`](../../docs/core_catalog/bindings/document.lm2#L43105):**

  ```lm2
  document\hdf5\hdf5\H5Tget_sign(input_type_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Tfixed.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tfixed.c&lang=ru#line-36)

  Источник: [H5Tfixed.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tfixed.c#L25) · [H5Tpublic.h:2276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2276)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_f3f9ed39c2c1cdee).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_size`](../../docs/core_catalog/bindings/document.lm2#L43240)

  Для atomic datatype, datatype array, составных datatype и других datatype постоянного размера возвращаемое значение — это размер фактического datatype в byte. Для строковых datatype переменной длины возвращаемое значение — это размер pointer на фактическую string или `sizeof`(\c char `*`). Эта function не возвращает размер фактических строковых данных переменной длины. Для datatype последовательности переменной длины (см. H5Tvlen_create()) возвращаемое значение — это размер структуры `hvl_t` или \c. sizeof(`hvl_t`) Структура `hvl_t` содержит pointer на фактические данные и значение размера. Эта function не возвращает размер фактических данных последовательности переменной длины.

  **Результат:** Успех: Размер datatype в byte.     Размер datatype — это размер instance этого datatype.

  Ошибка: 0 (допустимые datatype никогда не имеют нулевого размера)

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tget_size`](../../docs/core_catalog/bindings/document.lm2#L43240):**

  ```lm2
  document\hdf5\hdf5\H5Tget_size(input_type_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5T.c:3052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=ru#line-3052)

  Источник: [H5T.c:3038](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5T.c#L3038) · [H5Tpublic.h:2153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2153)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_95c876bbc59e84bd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_strpad`](../../docs/core_catalog/bindings/document.lm2#L43117)

  ------------------------------------------------------------------------- function: H5Tget_strpad

  **Результат:** Успех: набор символов строкового type.

  Сбой: H5T_STR_ERROR (отрицательный)

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tget_strpad`](../../docs/core_catalog/bindings/document.lm2#L43117):**

  ```lm2
  document\hdf5\hdf5\H5Tget_strpad(input_type_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Tstrpad.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tstrpad.c&lang=ru#line-40)

  Источник: [H5Tstrpad.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tstrpad.c#L25) · [H5Tpublic.h:2371](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2371)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_20bba8a22f95efda).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_super`](../../docs/core_catalog/bindings/document.lm2#L42992)

  type_id является производным. В случае type перечисления return value является integer type.

  **Результат:** Успех: введите ID в качестве базового datatype.

  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tget_super`](../../docs/core_catalog/bindings/document.lm2#L42992):**

  ```lm2
  document\hdf5\hdf5\H5Tget_super(input_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5T.c:3136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=ru#line-3136)

  Источник: [H5T.c:3123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5T.c#L3123) · [H5Tpublic.h:2081](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2081)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_8acd4fee6ada67e7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tget_tag`](../../docs/core_catalog/bindings/document.lm2#L43252)

  type.

  **Результат:** pointer на выделенную string. Вызывающая сторона должна освободить string. NULL возвращается при ошибках.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tget_tag`](../../docs/core_catalog/bindings/document.lm2#L43252):**

  ```lm2
  document\hdf5\hdf5\H5Tget_tag(input_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Topaque.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Topaque.c&lang=ru#line-76)

  Источник: [H5Topaque.c:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Topaque.c#L65) · [H5Tpublic.h:2059](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2059)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_ca27e6028bfa70e0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Tis_variable_str`](../../docs/core_catalog/bindings/document.lm2#L43181)

  положительное значение, если указанный datatype является string переменной длины. 0, если указанный datatype не является string переменной длины. Отрицательное значение, если function завершается с ошибкой.

  **Результат:** истина (1) или ложь (0) в случае успеха/отрицательность в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Tis_variable_str`](../../docs/core_catalog/bindings/document.lm2#L43181):**

  ```lm2
  document\hdf5\hdf5\H5Tis_variable_str(input_type_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5T.c:3002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=ru#line-3002)

  Источник: [H5T.c:2992](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5T.c#L2992) · [H5Tpublic.h:2569](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L2569)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_be2e41bb736999dc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Treclaim`](../../docs/core_catalog/bindings/document.lm2#L51259)

  H5Treclaim() освобождает buffer memory, созданные для хранения datatype VL. Он освобождает только данные переменной длины в выделенном фрагменте, определенном в dataspace, указанном `space_id.`. Список свойств передачи dataset `plist_id` необходим для поиска правильного распределения и/или освобождения method для данных переменной длины в buffer.

  **Результат:** \herr_t

  Неотрицательный в случае успеха, отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Treclaim`](../../docs/core_catalog/bindings/document.lm2#L51259):**

  ```lm2
  document\hdf5\hdf5\H5Treclaim(input_type_id input_space_id input_plist_id input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5T.c:3765](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5T.c&lang=ru#line-3765)

  Источник: [H5T.c:3752](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5T.c#L3752) · [H5Tpublic.h:3079](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L3079)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_d3945f9c857017e3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Trefresh`](../../docs/core_catalog/bindings/document.lm2#L43161)

  ------------------------------------------------------------------------- function: H5Trefresh

  **Результат:** Неотрицательный в случае успеха, отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Trefresh`](../../docs/core_catalog/bindings/document.lm2#L43161):**

  ```lm2
  document\hdf5\hdf5\H5Trefresh(input_type_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Tcommit.c:861](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Tcommit.c&lang=ru#line-861)

  Источник: [H5Tcommit.c:851](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tcommit.c#L851) · [H5Tpublic.h:1728](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Tpublic.h#L1728)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_540f73d2656ec759).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Тип данных](https://ru.wikipedia.org/wiki/%D0%A2%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

[Все группы операторов](../operators.ru.md) · [Иерархические научные данные](document-hdf5.ru.md)
