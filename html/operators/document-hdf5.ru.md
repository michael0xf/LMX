# Иерархические научные данные

Иерархические научные данные — библиотека HDF5.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\hdf5`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| HDF5 | [Справка](../../docs/core_catalog/bindings/scientific_formats_hdf5.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L39436) | Чтение и запись иерархических наборов данных, многомерных массивов и метаданных. |

## Операции по назначению

| Раздел | Операций |
| --- | ---: |
| [Файлы и драйверы](document-hdf5--files.ru.md) | 197 |
| [Группы, ссылки и объекты](document-hdf5--groups-links.ru.md) | 197 |
| [Типы данных](document-hdf5--datatypes.ru.md) | 81 |
| [Наборы данных](document-hdf5--datasets.ru.md) | 62 |
| [Параметры доступа и хранения](document-hdf5--properties.ru.md) | 284 |

## Содержание

- [Области данных и выбор элементов](#purpose-dataspaces)
- [Атрибуты](#purpose-attributes)
- [Подключение фильтров и расширений](#purpose-plugins)
- [Идентификаторы и управление ресурсами](#purpose-identifiers)
- [Диагностика и асинхронные события](#purpose-errors)

<a id="purpose-dataspaces"></a>
## Области данных и выбор элементов

Dataspace описывает размерности и выбранные элементы, отдельно от самих значений. Сначала задают размер, затем при необходимости выбирают точки или hyperslab; число всех элементов и размер выборки различаются.

| Аргументы | Назначение и использование |
| --- | --- |
| `obj_id` | Идентификатор открытого объекта HDF5. Loc_id задаёт объект, относительно которого разрешается имя; остальные идентификаторы выбирают файл, dataset, атрибут или группу напрямую. |
| `space_id`, `dims`, `rank` | Dataspace и выборка: rank/dims задают форму, start/stride/count/block — hyperslab. Mem_space_id и file_space_id сопоставляют выбранные элементы памяти и файла. |
| `sel_iter_id`, `maxdims`, `numpoints`, `startpoint`, `startblock`, `numblocks`, `coord`, `nseq` | Максимальные размерности, координаты точек или диапазон блоков. Итератор выборки возвращает последовательности смещений/длин; maxseq/maxelmts ограничивают один шаг. |
| `start`, `op`, `stride`, `count`, `block` | Start, stride, count и block задают начало, шаг, число блоков и их размер по каждой оси. Op выбирает замену, объединение или пересечение с существующей выборкой. |
| `spaceid`, `buf`, `space1_id`, `space2_id`, `src_id`, `dst_id`, `nalloc`, `offset` | Dataspace или два пространства для сравнения/копирования. Buf/nalloc используется для сериализации описания, elmt_size задаёт размер элемента итератора в байтах. |

- [`document\hdf5\H5Sclose`](../../docs/core_catalog/bindings/document.lm2#L42740)

  Подпрограмма 1.4.0 Fortran, представленная в этом выпуске.

  **Результат:** Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Sclose`](../../docs/core_catalog/bindings/document.lm2#L42740):**

  ```lm2
  document\hdf5\hdf5\H5Sclose(input_space_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5S.c:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5S.c&lang=ru#line-474)

  Источник: [H5S.c:464](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5S.c#L464) · [H5Spublic.h:174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L174)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_78d990f6eeb33c54).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Scombine_hyperslab`](../../docs/core_catalog/bindings/document.lm2#L46491)

  H5Scombine_hyperslab() объединяет выбор гиперслоя, заданный `start`, `stride`, `count`  и `block`, с текущим выбором для dataspace `space_id`, создавая новое dataspace для возврата сгенерированного выбора. Если текущий выбор не является гиперплитой, он освобождается, и переданные parameter гиперплиты объединяются с гиперплитой #H5S_SEL_ALL (т. е. выделением, составляющим весь текущий экстент). Если `stride` или блок — NULL, то ему будет присвоено значение `1.`.

  **Результат:** \hid_t{dataspace}

  **Форма вызова [`H5Scombine_hyperslab`](../../docs/core_catalog/bindings/document.lm2#L46491):**

  ```lm2
  document\hdf5\hdf5\H5Scombine_hyperslab(input_space_id input_op input_start input_stride input_count input_block)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Shyper.c:10667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Shyper.c&lang=ru#line-10667)

  Источник: [H5Shyper.c:10637](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Shyper.c#L10637) · [H5Spublic.h:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L192)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_f7b275027135e0a8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Scombine_select`](../../docs/core_catalog/bindings/document.lm2#L46531)

  H5Scombine_select() объединяет два выбора гиперслоев space1_id и `space2_id` с операцией, возвращающей новое dataspace с результирующим выбором. Экстент dataspace из `space1_id` копируется в экстент dataspace вновь созданного dataspace.

  **Результат:** \hid_t{dataspace}

  **Форма вызова [`H5Scombine_select`](../../docs/core_catalog/bindings/document.lm2#L46531):**

  ```lm2
  document\hdf5\hdf5\H5Scombine_select(input_space1_id input_op input_space2_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Shyper.c:10787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Shyper.c&lang=ru#line-10787)

  Источник: [H5Shyper.c:10764](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Shyper.c#L10764) · [H5Spublic.h:223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L223)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_1d21b348928b9e05).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Scopy`](../../docs/core_catalog/bindings/document.lm2#L42716)

  Представлена подпрограмма 1.4.0 Fortran.

  **Результат:** Успех: ID нового dataspace.

  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Scopy`](../../docs/core_catalog/bindings/document.lm2#L42716):**

  ```lm2
  document\hdf5\hdf5\H5Scopy(input_space_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5S.c:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5S.c&lang=ru#line-504)

  Источник: [H5S.c:492](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5S.c#L492) · [H5Spublic.h:247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L247)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_80fd6c12dfd19803).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Screate`](../../docs/core_catalog/bindings/document.lm2#L40662)

  H5Screate() создает новое dataspace определенного type. В настоящее время поддерживаются type #H5S_SCALAR, #H5S_SIMPLE и #H5S_NULL.

  **Результат:** \hid_t{dataspace}

  **Форма вызова [`H5Screate`](../../docs/core_catalog/bindings/document.lm2#L40662):**

  ```lm2
  document\hdf5\hdf5\H5Screate(input_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5S.c:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5S.c&lang=ru#line-371)

  Источник: [H5S.c:352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5S.c#L352) · [H5Spublic.h:266](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L266)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_9472f5262db4092c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Screate_simple`](../../docs/core_catalog/bindings/document.lm2#L56701)

  H5Screate_simple() создает новое простое dataspace и открывает его для доступа, возвращая идентификатор dataspace.

  **Результат:** \hid_t{dataspace}

  **Форма вызова [`H5Screate_simple`](../../docs/core_catalog/bindings/document.lm2#L56701):**

  ```lm2
  document\hdf5\hdf5\H5Screate_simple(input_rank input_dims input_maxdims)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5S.c:1335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5S.c&lang=ru#line-1335)

  Источник: [H5Spublic.h:298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L298) · [H5Spublic.h:350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L350)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_c2d5abe6aea0eeb0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sdecode`](../../docs/core_catalog/bindings/document.lm2#L41472)

  Учитывая объектное описание dataspace в двоичном виде в buffer, H5Sdecode() реконструирует object datatype HDF5 и возвращает для него новый handle object. Бинарное описание object кодируется function H5Sencode(). Пользователь несет ответственность за передачу правильного buffer. type dataspace, адресуемые в этой function, — это нулевое, скалярное и простое пространство. Для простого dataspace информация выбора (например, выбор гиперслоя) также кодируется и декодируется. В библиотеке не реализовано сложное dataspace.

  **Результат:** \hid_t{dataspace}

  Успех: dataspace ID (неотрицательное).

  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Sdecode`](../../docs/core_catalog/bindings/document.lm2#L41472):**

  ```lm2
  document\hdf5\hdf5\H5Sdecode(input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5S.c:1532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5S.c&lang=ru#line-1532)

  Источник: [H5S.c:1519](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5S.c#L1519) · [H5Spublic.h:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L351)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_a855b06ceb90d6bf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sencode1`](../../docs/core_catalog/bindings/document.lm2#L53263)

  Учитывая идентификатор dataspace `obj_id`, H5Sencode1() преобразует описание dataspace в двоичную форму в buffer. Используя эту двоичную форму в buffer, object dataspace можно реконструировать с помощью H5Sdecode(), чтобы вернуть новый handle object (`hid_t`) для этого dataspace.

  **Результат:** \herr_t

  Успех: неотрицательный
  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5Sencode1`](../../docs/core_catalog/bindings/document.lm2#L53263):**

  ```lm2
  document\hdf5\hdf5\H5Sencode1(input_obj_id input_buf input_nalloc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Sdeprec.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Sdeprec.c&lang=ru#line-82)

  Источник: [H5Sdeprec.c:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Sdeprec.c#L70) · [H5Spublic.h:1401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L1401)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_03ed1e4ceab4a1f7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sencode2`](../../docs/core_catalog/bindings/document.lm2#L53313)

  Учитывая идентификатор dataspace `obj_id`, H5Sencode2() преобразует описание dataspace в двоичную форму в buffer. Используя эту двоичную форму в buffer, object dataspace можно реконструировать с помощью H5Sdecode(), чтобы вернуть новый handle object (#hid_t) для этого dataspace.

  **Результат:** \herr_t

  Успех: Неотрицательный
  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5Sencode2`](../../docs/core_catalog/bindings/document.lm2#L53313):**

  ```lm2
  document\hdf5\hdf5\H5Sencode2(input_obj_id input_buf input_nalloc input_fapl)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5S.c:1424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5S.c&lang=ru#line-1424)

  Источник: [H5S.c:1410](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5S.c#L1410) · [H5Spublic.h:375](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L375)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_d559aba8e881d2ae).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sextent_copy`](../../docs/core_catalog/bindings/document.lm2#L41846)

  Добавлена подпрограмма 1.4.0 Fortran.

  **Результат:** Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Sextent_copy`](../../docs/core_catalog/bindings/document.lm2#L41846):**

  ```lm2
  document\hdf5\hdf5\H5Sextent_copy(input_dst_id input_src_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5S.c:542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5S.c&lang=ru#line-542)

  Источник: [H5S.c:532](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5S.c#L532) · [H5Spublic.h:427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L427)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_c4b2f5a0fc0e9ce9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sextent_equal`](../../docs/core_catalog/bindings/document.lm2#L42694)

  ------------------------------------------------------------------------- function: H5Sextent_equal

  **Результат:** Успех: true, если равно, false, если не равно

  Ошибка: FAIL

  -------------------------------------------------------------------------

  **Форма вызова [`H5Sextent_equal`](../../docs/core_catalog/bindings/document.lm2#L42694):**

  ```lm2
  document\hdf5\hdf5\H5Sextent_equal(input_space1_id input_space2_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5S.c:1878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5S.c&lang=ru#line-1878)

  Источник: [H5S.c:1866](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5S.c#L1866) · [H5Spublic.h:445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L445)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_23ebf0dee9cd3045).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sget_regular_hyperslab`](../../docs/core_catalog/bindings/document.lm2#L51859)

  H5Sget_regular_hyperslab() принимает идентификатор dataspace spaceid и извлекает значения `start`, `stride`, count и `block` для обычного выбора гиперслоя.

  **Результат:** \herr_t

  **Форма вызова [`H5Sget_regular_hyperslab`](../../docs/core_catalog/bindings/document.lm2#L51859):**

  ```lm2
  document\hdf5\hdf5\H5Sget_regular_hyperslab(input_spaceid input_start input_stride input_count input_block)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Shyper.c:12473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Shyper.c&lang=ru#line-12473)

  Источник: [H5Spublic.h:462](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L462) · [H5Spublic.h:496](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L496)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_a4639dfa3bf2c104).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sget_select_bounds`](../../docs/core_catalog/bindings/document.lm2#L51838)

  H5Sget_select_bounds() извлекает координаты ограничивающего прямоугольника, содержащего текущий выбор, и помещает их в buffer, предоставленные пользователем.

  **Результат:** \herr_t

  **Форма вызова [`H5Sget_select_bounds`](../../docs/core_catalog/bindings/document.lm2#L51838):**

  ```lm2
  document\hdf5\hdf5\H5Sget_select_bounds(input_spaceid input_start input_end)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Sselect.c:613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Sselect.c&lang=ru#line-613)

  Источник: [H5Spublic.h:498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L498) · [H5Spublic.h:533](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L533)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_8b682029da92001f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sget_select_elem_npoints`](../../docs/core_catalog/bindings/document.lm2#L42823)

  -------------------------------------------------------------------------- NAME H5Sget_select_elem_npoints  Цель Получить количество точек в текущем выборе элемента USAGE hssize_t H5Sget_select_elem_npoints(dsid) hid_t dsid; IN: dataspace ID выбора для запроса RETURNS Число точек элемента в выборе в случае успеха, отрицательное значение в случае неудачи. Описание Возвращает количество точек элемента в текущем выборе для dataspace. GLOBAL VARIABLES комментарии, ошибки, предположения примеры ревизии LOG --------------------------------------------------------------------------

  **Форма вызова [`H5Sget_select_elem_npoints`](../../docs/core_catalog/bindings/document.lm2#L42823):**

  ```lm2
  document\hdf5\hdf5\H5Sget_select_elem_npoints(input_spaceid)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Spoint.c:1001](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spoint.c&lang=ru#line-1001)

  Источник: [H5Spoint.c:983](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spoint.c#L983) · [H5Spublic.h:534](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L534)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_dfe8711702771f3c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sget_select_elem_pointlist`](../../docs/core_catalog/bindings/document.lm2#L51955)

  H5Sget_select_elem_pointlist() возвращает список точек элементов в текущем выборе dataspace. `space_id.` Начиная с `startpoint` в списке точек, точки `numpoints` помещаются в пользовательский buffer. Если buffer пользователя заполнится до того, как будут вставлены точки `numpoints`, buffer будет содержать только столько точек, сколько поместится.

  **Результат:** \herr_t

  **Форма вызова [`H5Sget_select_elem_pointlist`](../../docs/core_catalog/bindings/document.lm2#L51955):**

  ```lm2
  document\hdf5\hdf5\H5Sget_select_elem_pointlist(input_spaceid input_startpoint input_numpoints input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Spoint.c:1649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spoint.c&lang=ru#line-1649)

  Источник: [H5Spublic.h:561](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L561) · [H5Spublic.h:594](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L594)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_99f039b108968290).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sget_select_hyper_blocklist`](../../docs/core_catalog/bindings/document.lm2#L51935)

  H5Sget_select_hyper_blocklist() возвращает список выбранных в данный момент блоков гиперплиты. Начиная с `startblock`-го блока в списке блоков, блоки `numblocks` помещаются в пользовательский buffer. Если buffer пользователя заполнится до того, как будут вставлены блоки `numblocks`, buffer будет содержать ровно столько блоков, сколько поместится.

  **Результат:** \herr_t

  **Форма вызова [`H5Sget_select_hyper_blocklist`](../../docs/core_catalog/bindings/document.lm2#L51935):**

  ```lm2
  document\hdf5\hdf5\H5Sget_select_hyper_blocklist(input_spaceid input_startblock input_numblocks input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Shyper.c:4864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Shyper.c&lang=ru#line-4864)

  Источник: [H5Spublic.h:596](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L596) · [H5Spublic.h:627](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L627)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_1b8a0befd3b4b76d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sget_select_hyper_nblocks`](../../docs/core_catalog/bindings/document.lm2#L42832)

  -------------------------------------------------------------------------- NAME H5Sget_select_hyper_nblocks  Цель Получить количество блоков гиперплиты в текущем выборе гиперплиты USAGE hssize_t H5Sget_select_hyper_nblocks(dsid) hid_t dsid; IN: dataspace ID выбора для запроса RETURNS Число блоков гиперслоев в выборе в случае успеха, отрицательное значение в случае неудачи. Описание Возвращает количество блоков гиперслоев в текущем выборе для dataspace. GLOBAL VARIABLES комментарии, ошибки, предположения примеры ревизии LOG --------------------------------------------------------------------------

  **Форма вызова [`H5Sget_select_hyper_nblocks`](../../docs/core_catalog/bindings/document.lm2#L42832):**

  ```lm2
  document\hdf5\hdf5\H5Sget_select_hyper_nblocks(input_spaceid)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Shyper.c:3503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Shyper.c&lang=ru#line-3503)

  Источник: [H5Shyper.c:3485](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Shyper.c#L3485) · [H5Spublic.h:629](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L629)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_81516fe56d2ba413).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sget_select_npoints`](../../docs/core_catalog/bindings/document.lm2#L42838)

  Подпрограмма 1.4.0 Fortran, представленная в этом выпуске.

  **Форма вызова [`H5Sget_select_npoints`](../../docs/core_catalog/bindings/document.lm2#L42838):**

  ```lm2
  document\hdf5\hdf5\H5Sget_select_npoints(input_spaceid)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Sselect.c:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Sselect.c&lang=ru#line-374)

  Источник: [H5Sselect.c:356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Sselect.c#L356) · [H5Spublic.h:646](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L646)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_a2c02a068cda5ba1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sget_select_type`](../../docs/core_catalog/bindings/document.lm2#L42794)

  ------------------------------------------------------------------------- NAME H5Sget_select_type  Цель Получить type выбора в dataspace USAGE H5S_sel_type H5Sget_select_type(space_id) hid_t space_id; IN:  object Dataspace для запроса RETURNS Неотрицательный в случае успеха/Отрицательный в случае неудачи. return value — из набора значений перечислимого type H5S_sel_type. описание Эта function извлекает type выбора, определенный в данный момент для dataspace. --------------------------------------------------------------------------

  **Форма вызова [`H5Sget_select_type`](../../docs/core_catalog/bindings/document.lm2#L42794):**

  ```lm2
  document\hdf5\hdf5\H5Sget_select_type(input_spaceid)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Sselect.c:1547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Sselect.c&lang=ru#line-1547)

  Источник: [H5Sselect.c:1531](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Sselect.c#L1531) · [H5Spublic.h:666](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L666)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_6a673b778525bc06).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sget_simple_extent_dims`](../../docs/core_catalog/bindings/document.lm2#L51821)

  H5Sget_simple_extent_dims() возвращает размер и максимальные размеры каждого измерения dataspace `space_id` через parameter `dims` и `maxdims`.

  **Результат:** Возвращает количество измерений в dataspace в случае успеха; в противном случае возвращает отрицательное значение.

  **Форма вызова [`H5Sget_simple_extent_dims`](../../docs/core_catalog/bindings/document.lm2#L51821):**

  ```lm2
  document\hdf5\hdf5\H5Sget_simple_extent_dims(input_space_id input_dims input_maxdims)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5S.c:918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5S.c&lang=ru#line-918)

  Источник: [H5Spublic.h:705](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L705) · [H5Spublic.h:731](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L731)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_64382d68f400784b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sget_simple_extent_ndims`](../../docs/core_catalog/bindings/document.lm2#L42781)

  Представлена подпрограмма 1.4.0 Fortran.

  **Результат:** Успех: количество измерений в dataspace.
  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5Sget_simple_extent_ndims`](../../docs/core_catalog/bindings/document.lm2#L42781):**

  ```lm2
  document\hdf5\hdf5\H5Sget_simple_extent_ndims(input_space_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5S.c:844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5S.c&lang=ru#line-844)

  Источник: [H5S.c:833](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5S.c#L833) · [H5Spublic.h:732](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L732)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_a56b9a8f246aec52).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sget_simple_extent_npoints`](../../docs/core_catalog/bindings/document.lm2#L42759)

  Представлена подпрограмма 1.4.0 Fortran.

  **Результат:** Успех: количество точек данных в dataset.
  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5Sget_simple_extent_npoints`](../../docs/core_catalog/bindings/document.lm2#L42759):**

  ```lm2
  document\hdf5\hdf5\H5Sget_simple_extent_npoints(input_space_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5S.c:755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5S.c&lang=ru#line-755)

  Источник: [H5S.c:744](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5S.c#L744) · [H5Spublic.h:750](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L750)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_ca1d117fae20616d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sget_simple_extent_type`](../../docs/core_catalog/bindings/document.lm2#L42728)

  Добавлена подпрограмма 1.4.0 Fortran.

  **Результат:** Успех: class object dataspace.

  Ошибка: N5S_NO_CLASS

  -------------------------------------------------------------------------

  **Форма вызова [`H5Sget_simple_extent_type`](../../docs/core_catalog/bindings/document.lm2#L42728):**

  ```lm2
  document\hdf5\hdf5\H5Sget_simple_extent_type(input_space_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5S.c:1699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5S.c&lang=ru#line-1699)

  Источник: [H5S.c:1687](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5S.c#L1687) · [H5Spublic.h:769](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L769)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_27e0aa890a1b54c7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sis_regular_hyperslab`](../../docs/core_catalog/bindings/document.lm2#L42848)

  spaceid и запрашивает type выбора гиперплиты.

  **Форма вызова [`H5Sis_regular_hyperslab`](../../docs/core_catalog/bindings/document.lm2#L42848):**

  ```lm2
  document\hdf5\hdf5\H5Sis_regular_hyperslab(input_spaceid)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Shyper.c:12427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Shyper.c&lang=ru#line-12427)

  Источник: [H5Shyper.c:12406](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Shyper.c#L12406) · [H5Spublic.h:787](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L787)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_b39c64de88cc0829).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sis_simple`](../../docs/core_catalog/bindings/document.lm2#L42769)

  Добавлена подпрограмма 1.4.0 Fortran.

  **Форма вызова [`H5Sis_simple`](../../docs/core_catalog/bindings/document.lm2#L42769):**

  ```lm2
  document\hdf5\hdf5\H5Sis_simple(input_space_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5S.c:1164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5S.c&lang=ru#line-1164)

  Источник: [H5S.c:1149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5S.c#L1149) · [H5Spublic.h:809](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L809)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_383814e7929d7e5c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Smodify_select`](../../docs/core_catalog/bindings/document.lm2#L46548)

  H5Smodify_select() уточняет существующий выбор гиперплиты space1_id с помощью операции `op`, используя вторую гиперплиту space2_id. Первый выбор изменен и теперь содержит результат `space1_id`, обработанный `space2_id.`.

  **Результат:** \herr_t

  **Форма вызова [`H5Smodify_select`](../../docs/core_catalog/bindings/document.lm2#L46548):**

  ```lm2
  document\hdf5\hdf5\H5Smodify_select(input_space1_id input_op input_space2_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Shyper.c:10917](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Shyper.c&lang=ru#line-10917)

  Источник: [H5Shyper.c:10894](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Shyper.c#L10894) · [H5Spublic.h:829](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L829)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_9331efddb8c28abc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Soffset_simple`](../../docs/core_catalog/bindings/document.lm2#L53795)

  H5Soffset_simple() устанавливает offset простого dataspace space_id. array offset должен содержать то же количество элементов, что и количество измерений dataspace. Если для array offset установлено значение NULL, offset для dataspace сбрасывается до 0 во всех измерениях.

  **Результат:** \herr_t

  **Форма вызова [`H5Soffset_simple`](../../docs/core_catalog/bindings/document.lm2#L53795):**

  ```lm2
  document\hdf5\hdf5\H5Soffset_simple(input_space_id input_offset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Sselect.c:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Sselect.c&lang=ru#line-125)

  Источник: [H5Sselect.c:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Sselect.c#L108) · [H5Spublic.h:852](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L852)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_5726f29806f151c7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ssel_iter_close`](../../docs/core_catalog/bindings/document.lm2#L42680)

  H5Ssel_iter_close() закрывает iterator выбора dataspace, указанный `sel_iter_id`, освобождая его состояние.

  **Результат:** \herr_t

  **Форма вызова [`H5Ssel_iter_close`](../../docs/core_catalog/bindings/document.lm2#L42680):**

  ```lm2
  document\hdf5\hdf5\H5Ssel_iter_close(input_sel_iter_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Sselect.c:3152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Sselect.c&lang=ru#line-3152)

  Источник: [H5Sselect.c:3133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Sselect.c#L3133) · [H5Spublic.h:881](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L881)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_a3cc6e824f4c48df).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ssel_iter_create`](../../docs/core_catalog/bindings/document.lm2#L55864)

  `H5S_SEL_ITER_GET_SEQ_LIST_SORTED` `H5S_SEL_ITER_SHARE_WITH_DATASPACE` H5Ssel_iter_create()  создает iterator выбора и инициализирует его, начиная с первого элемента, выбранного в dataspace.

  **Результат:** \hid_t{действительный iterator выбора dataspace}

  **Форма вызова [`H5Ssel_iter_create`](../../docs/core_catalog/bindings/document.lm2#L55864):**

  ```lm2
  document\hdf5\hdf5\H5Ssel_iter_create(input_spaceid input_elmt_size input_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Sselect.c:2834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Sselect.c&lang=ru#line-2834)

  Источник: [H5Sselect.c:2814](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Sselect.c#L2814) · [H5Spublic.h:897](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L897)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_7a701e47c73a9d0c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ssel_iter_get_seq_list`](../../docs/core_catalog/bindings/document.lm2#L55802)

  H5Ssel_iter_get_seq_list() извлекает список пар offset/длины (список "sequences"), соответствующих выбранным элементам для iterator `sel_iter_id`, в соответствии с порядком итерации для iterator. Возвращаемые длины указаны в byte, а не в элементах.

  **Результат:** \herr_t

  **Форма вызова [`H5Ssel_iter_get_seq_list`](../../docs/core_catalog/bindings/document.lm2#L55802):**

  ```lm2
  document\hdf5\hdf5\H5Ssel_iter_get_seq_list(input_sel_iter_id input_maxseq input_maxelmts input_nseq input_nelmts input_off input_len)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Sselect.c:2916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Sselect.c&lang=ru#line-2916)

  Источник: [H5Spublic.h:915](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L915) · [H5Spublic.h:961](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L961)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_f185b22ff9e9a082).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ssel_iter_reset`](../../docs/core_catalog/bindings/document.lm2#L42669)

  H5Ssel_iter_reset() сбрасывает iterator выбора dataspace обратно в исходное состояние, чтобы iterator можно было снова использовать для итерации.

  **Результат:** \herr_t

  **Форма вызова [`H5Ssel_iter_reset`](../../docs/core_catalog/bindings/document.lm2#L42669):**

  ```lm2
  document\hdf5\hdf5\H5Ssel_iter_reset(input_sel_iter_id input_space_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Sselect.c:3047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Sselect.c&lang=ru#line-3047)

  Источник: [H5Sselect.c:3025](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Sselect.c#L3025) · [H5Spublic.h:963](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L963)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_89753ec61e4e2262).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sselect_adjust`](../../docs/core_catalog/bindings/document.lm2#L53808)

  H5Sselect_adjust() сдвигает выбранное dataspace на указанное логическое offset в пределах экстента dataspace.

  **Результат:** \herr_t

  **Форма вызова [`H5Sselect_adjust`](../../docs/core_catalog/bindings/document.lm2#L53808):**

  ```lm2
  document\hdf5\hdf5\H5Sselect_adjust(input_spaceid input_offset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Sselect.c:1000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Sselect.c&lang=ru#line-1000)

  Источник: [H5Sselect.c:981](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Sselect.c#L981) · [H5Spublic.h:983](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L983)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_8a6ed12b759487fc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sselect_all`](../../docs/core_catalog/bindings/document.lm2#L42804)

  dspace_id.

  **Форма вызова [`H5Sselect_all`](../../docs/core_catalog/bindings/document.lm2#L42804):**

  ```lm2
  document\hdf5\hdf5\H5Sselect_all(input_spaceid)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Sall.c:1159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Sall.c&lang=ru#line-1159)

  Источник: [H5Sall.c:1141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Sall.c#L1141) · [H5Spublic.h:1001](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L1001)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_470224b972a5ca75).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sselect_copy`](../../docs/core_catalog/bindings/document.lm2#L41855)

  ---------------------------------------------------------- NAME H5Sselect_copy  Цель Копировать выделенный фрагмент из одного dataspace в другое USAGE herr_t H5Sselect_copy(dst, src) hid_t dst; OUT: ID  dataspace назначения hid_t src; IN: ID из исходного dataspace

  **Форма вызова [`H5Sselect_copy`](../../docs/core_catalog/bindings/document.lm2#L41855):**

  ```lm2
  document\hdf5\hdf5\H5Sselect_copy(input_dst_id input_src_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Sselect.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Sselect.c&lang=ru#line-171)

  Источник: [H5Sselect.c:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Sselect.c#L149) · [H5Spublic.h:1021](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L1021)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_cae7f2761d4761a9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sselect_elements`](../../docs/core_catalog/bindings/document.lm2#L46569)

  H5Sselect_elements() выбирает элементы array, которые будут включены в выборку для dataspace `space_id`. Это называется выбором точки.

  **Результат:** \herr_t

  **Форма вызова [`H5Sselect_elements`](../../docs/core_catalog/bindings/document.lm2#L46569):**

  ```lm2
  document\hdf5\hdf5\H5Sselect_elements(input_space_id input_op input_num_elem input_coord)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Spoint.c:2458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spoint.c&lang=ru#line-2458)

  Источник: [H5Spoint.c:2427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spoint.c#L2427) · [H5Spublic.h:1039](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L1039)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_fe7457cb56a543ce).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sselect_hyperslab`](../../docs/core_catalog/bindings/document.lm2#L46513)

  H5Sselect_hyperslab() выбирает область гиперслоя для добавления к текущей выбранной области для dataspace, указанного space_id.

  **Результат:** \herr_t

  **Форма вызова [`H5Sselect_hyperslab`](../../docs/core_catalog/bindings/document.lm2#L46513):**

  ```lm2
  document\hdf5\hdf5\H5Sselect_hyperslab(input_space_id input_op input_start input_stride input_count input_block)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Shyper.c:10344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Shyper.c&lang=ru#line-10344)

  Источник: [H5Shyper.c:10317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Shyper.c#L10317) · [H5Spublic.h:1138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L1138)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_35fdb579fa434aac).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sselect_intersect_block`](../../docs/core_catalog/bindings/document.lm2#L53716)

  H5Sselect_intersect_block() проверяет, пересекается ли текущий выбор `space_id` в dataspace с блоком, указанным `start` и `end.`.

  **Результат:** \htri_t

  **Форма вызова [`H5Sselect_intersect_block`](../../docs/core_catalog/bindings/document.lm2#L53716):**

  ```lm2
  document\hdf5\hdf5\H5Sselect_intersect_block(input_space_id input_start input_end)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Sselect.c:2006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Sselect.c&lang=ru#line-2006)

  Источник: [H5Sselect.c:1983](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Sselect.c#L1983) · [H5Spublic.h:1247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L1247)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_4c2d7946fb4256db).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sselect_none`](../../docs/core_catalog/bindings/document.lm2#L42810)

  space_id, чтобы не включать элементы.

  **Форма вызова [`H5Sselect_none`](../../docs/core_catalog/bindings/document.lm2#L42810):**

  ```lm2
  document\hdf5\hdf5\H5Sselect_none(input_spaceid)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Snone.c:1060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Snone.c&lang=ru#line-1060)

  Источник: [H5Snone.c:1042](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Snone.c#L1042) · [H5Spublic.h:1269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L1269)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_4b996cfc3a7b767f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sselect_project_intersection`](../../docs/core_catalog/bindings/document.lm2#L42885)

  src_intersect_space_id и `src_space_id` проецируются от src_space до `dst_space` в случае успеха, отрицательные в случае неудачи.

  **Форма вызова [`H5Sselect_project_intersection`](../../docs/core_catalog/bindings/document.lm2#L42885):**

  ```lm2
  document\hdf5\hdf5\H5Sselect_project_intersection(input_src_space_id input_dst_space_id input_src_intersect_space_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Sselect.c:2683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Sselect.c&lang=ru#line-2683)

  Источник: [H5Sselect.c:2650](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Sselect.c#L2650) · [H5Spublic.h:1285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L1285)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_80450fca1855570c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sselect_shape_same`](../../docs/core_catalog/bindings/document.lm2#L42704)

  ------------------------------------------------------------------------- NAME H5Sselect_shape_same  Цель Проверить, имеют ли два выбора одинаковую форму USAGE htri_t H5Sselect_shape_same(space1_id, space2_id) hid_t space1_id; IN: ID of 1-й pointer dataspace для сравнения hid_t space2_id; IN: ID of 2-й pointer dataspace для сравнения RETURNS true/false/FAIL описание Проверяет, находится ли текущий выбор в dataspace имеют одинаковую размерность и форму. В основном это используется для чтения всего выделенного фрагмента одним махом. GLOBAL VARIABLES комментарии, ошибки, предположения примеры ревизии LOG --------------------------------------------------------------------------

  **Форма вызова [`H5Sselect_shape_same`](../../docs/core_catalog/bindings/document.lm2#L42704):**

  ```lm2
  document\hdf5\hdf5\H5Sselect_shape_same(input_space1_id input_space2_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Sselect.c:1904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Sselect.c&lang=ru#line-1904)

  Источник: [H5Sselect.c:1883](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Sselect.c#L1883) · [H5Spublic.h:1309](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L1309)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_0ea4eb14e5a5063f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sselect_valid`](../../docs/core_catalog/bindings/document.lm2#L42854)

  space_id находится в пределах dataspace, если используется текущее offset dataspace.

  **Форма вызова [`H5Sselect_valid`](../../docs/core_catalog/bindings/document.lm2#L42854):**

  ```lm2
  document\hdf5\hdf5\H5Sselect_valid(input_spaceid)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Sselect.c:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Sselect.c&lang=ru#line-443)

  Источник: [H5Sselect.c:422](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Sselect.c#L422) · [H5Spublic.h:1329](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L1329)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_30314a405f30a16a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sset_extent_none`](../../docs/core_catalog/bindings/document.lm2#L42747)

  1.10.7, 1.12.1 Поведение function изменилось. Предыдущее поведение заключалось в установке class #H5S_NO_CLASS. 1.4.0 Fortran. Была введена подпрограмма.

  **Форма вызова [`H5Sset_extent_none`](../../docs/core_catalog/bindings/document.lm2#L42747):**

  ```lm2
  document\hdf5\hdf5\H5Sset_extent_none(input_space_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5S.c:1731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5S.c&lang=ru#line-1731)

  Источник: [H5S.c:1716](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5S.c#L1716) · [H5Spublic.h:1347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L1347)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_432941369edf0c84).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sset_extent_simple`](../../docs/core_catalog/bindings/document.lm2#L52031)

  H5Sset_extent_simple() устанавливает или сбрасывает размер существующего dataspace.

  **Результат:** \herr_t

  **Форма вызова [`H5Sset_extent_simple`](../../docs/core_catalog/bindings/document.lm2#L52031):**

  ```lm2
  document\hdf5\hdf5\H5Sset_extent_simple(input_space_id input_rank input_dims input_max)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5S.c:1208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5S.c&lang=ru#line-1208)

  Источник: [H5Spublic.h:1366](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L1366) · [H5Spublic.h:1392](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Spublic.h#L1392)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_ec6983e79dbfb335).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5set_free_list_limits`](../../docs/core_catalog/bindings/document.lm2#L43332)

  H5set_free_list_limits() устанавливает ограничения на размер всех type свободных списков. Библиотека HDF5 использует свободные списки для управления memory. Используемые type списков свободных: Обычные списки свободных управляют memory для отдельных внутренних structure данных. Списки свободных array управляют memory для array внутренних structure данных. Списки свободных блоков управляют memory для блоков byte произвольного размера. Фабричные свободные списки управляют memory для блоков byte фиксированного размера.

  **Результат:** \herr_t

  Успех: неотрицательный

  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5set_free_list_limits`](../../docs/core_catalog/bindings/document.lm2#L43332):**

  ```lm2
  document\hdf5\hdf5\H5set_free_list_limits(input_reg_global_lim input_reg_list_lim input_arr_global_lim input_arr_list_lim input_blk_global_lim input_blk_list_lim)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5.c:603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5.c&lang=ru#line-603)

  Источник: [H5.c:575](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5.c#L575) · [H5public.h:627](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5public.h#L627)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_2890725324989596).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

<a id="example-capi_ca1d117fae20616d"></a>
### Шаблон вызова: `document\hdf5\H5Sget_simple_extent_npoints`

Подсчёт всех точек простого двумерного dataspace размером 2 × 3.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        document\hdf5\hdf5\hid_t: space_id
        return: document\hdf5\hdf5\hssize_t
        run:
            return: document\hdf5\H5Sget_simple_extent_npoints(space_id)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `space_id` | A valid hid_t returned by successful H5Screate_simple with rank=2, dims=[2,3], maxdims=NULL. |

Условия этого примера:

- The fixture owns the dataspace ID and closes it with H5Sclose after the query. No HDF5 file is required.

Проверка ожидает нативный результат: `6`.

[Пример LMX](../../docs/core_catalog/bindings/scientific_formats_hdf5.help.lm2#L47) · [Проверка LMX](../../docs/core_catalog/bindings/scientific_formats_hdf5.help.lm2#L60)

Статус исполнения проверок: `NOT_RUN`.

<a id="purpose-attributes"></a>
## Атрибуты

Атрибут прикрепляет небольшое типизированное значение к объекту HDF5. Для чтения или записи его открывают по имени либо индексу, затем закрывают полученный идентификатор.

| Аргументы | Назначение и использование |
| --- | --- |
| `loc_id`, `attr_id`, `obj_id` | Идентификатор открытого объекта HDF5. Loc_id задаёт объект, относительно которого разрешается имя; остальные идентификаторы выбирают файл, dataset, атрибут или группу напрямую. |
| `obj_name`, `attr_name`, `name`, `old_name`, `new_name` | Имя объекта/атрибута или путь; src/dst и old/new различают исходное и новое имя. Имя задаётся относительно соответствующего loc_id. |
| `type_id`, `dtype_id` | Идентификатор типа значения. Mem_type_id описывает представление в памяти, отдельно от типа хранения dataset. |
| `space_id` | Dataspace и выборка: rank/dims задают форму, start/stride/count/block — hyperslab. Mem_space_id и file_space_id сопоставляют выбранные элементы памяти и файла. |
| `lapl_id`, `aapl_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `op_data`, `func`, `ctx` | Callback обхода/преобразования и передаваемое ему пользовательское состояние. Callback получает сведения о текущем объекте по своему контракту. |
| `idx_type`, `order`, `n`, `buf`, `idx`, `ainfo`, `size` | Вид индекса, порядок обхода и позиция n выбирают объект. Структура info или буфер заданной ёмкости получает его метаданные/имя; fields выбирает состав сведений. |

- [`document\hdf5\H5Aclose`](../../docs/core_catalog/bindings/document.lm2#L41586)

  attr_id и освобождает идентификатор.

  **Результат:** SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Форма вызова [`H5Aclose`](../../docs/core_catalog/bindings/document.lm2#L41586):**

  ```lm2
  document\hdf5\hdf5\H5Aclose(input_attr_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5A.c:2242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-2242)

  Источник: [H5A.c:2230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5A.c#L2230) · [H5Apublic.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L76)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_a0fd26888871d49e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aclose_async`](../../docs/core_catalog/bindings/document.lm2#L44791)

  ------------------------------------------------------------------------- function: H5Aclose_async

  **Результат:** SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Форма вызова [`H5Aclose_async`](../../docs/core_catalog/bindings/document.lm2#L44791):**

  ```lm2
  document\hdf5\hdf5\H5Aclose_async(input_app_file input_app_func input_app_line input_attr_id input_es_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5A.c:2272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-2272)

  Источник: [H5A.c:2262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5A.c#L2262) · [H5Apublic.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L97)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_71a0162bffe3ebb8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Acreate1`](../../docs/core_catalog/bindings/document.lm2#L49600)

  H5Acreate1() создает атрибут `name`, который прикрепляется к object, указанному идентификатором `loc_id.`.

  **Результат:** \hid_ti{атрибут}

  \deprecation_note{H5Acreate2()}

  \plist_unused{acpl}

  **Форма вызова [`H5Acreate1`](../../docs/core_catalog/bindings/document.lm2#L49600):**

  ```lm2
  document\hdf5\hdf5\H5Acreate1(input_loc_id input_name input_type_id input_space_id input_acpl_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Adeprec.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Adeprec.c&lang=ru#line-103)

  Источник: [H5Adeprec.c:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Adeprec.c#L75) · [H5Apublic.h:1115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L1115)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_fe298019fa21641b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Acreate2`](../../docs/core_catalog/bindings/document.lm2#L49650)

  H5Acreate2() создает атрибут `attr_name`, который прикрепляется к object, указанному идентификатором `loc_id.`.

  **Результат:** \hid_ti{атрибут}

  Успех: ID для созданного атрибута.

  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Acreate2`](../../docs/core_catalog/bindings/document.lm2#L49650):**

  ```lm2
  document\hdf5\hdf5\H5Acreate2(input_loc_id input_attr_name input_type_id input_space_id input_acpl_id input_aapl_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5A.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-224)

  Источник: [H5A.c:190](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5A.c#L190) · [H5Apublic.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L108)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_5f674b5a598ecd95).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Acreate_async`](../../docs/core_catalog/bindings/document.lm2#L44314)

  ------------------------------------------------------------------------- function: H5Acreate_sync

  **Результат:** Успех: атрибут ID.
  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Acreate_async`](../../docs/core_catalog/bindings/document.lm2#L44314):**

  ```lm2
  document\hdf5\hdf5\H5Acreate_async(input_app_file input_app_func input_app_line input_loc_id input_attr_name input_type_id input_space_id input_acpl_id input_aapl_id input_es_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5A.c:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-250)

  Источник: [H5A.c:239](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5A.c#L239) · [H5Apublic.h:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L149)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_02345c5862070583).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Acreate_by_name`](../../docs/core_catalog/bindings/document.lm2#L48819)

  H5Acreate_by_name() создает атрибут `attr_name`, который прикрепляется к object, указанному `loc_id` и `obj_name.`.

  **Результат:** \hid_ti{атрибут}

  **Форма вызова [`H5Acreate_by_name`](../../docs/core_catalog/bindings/document.lm2#L48819):**

  ```lm2
  document\hdf5\hdf5\H5Acreate_by_name(input_loc_id input_obj_name input_attr_name input_type_id input_space_id input_acpl_id input_aapl_id input_lapl_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5A.c:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-372)

  Источник: [H5A.c:341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5A.c#L341) · [H5Apublic.h:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L163)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_0514ae6409386204).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Acreate_by_name_async`](../../docs/core_catalog/bindings/document.lm2#L44036)

  ------------------------------------------------------------------------- function: H5Acreate_by_name_async

  **Результат:** Успех: атрибут ID.
  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Acreate_by_name_async`](../../docs/core_catalog/bindings/document.lm2#L44036):**

  ```lm2
  document\hdf5\hdf5\H5Acreate_by_name_async(input_app_file input_app_func input_app_line input_loc_id input_obj_name input_attr_name input_type_id input_space_id input_acpl_id input_aapl_id input_lapl_id input_es_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5A.c:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-399)

  Источник: [H5A.c:388](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5A.c#L388) · [H5Apublic.h:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L203)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_efc2a4fcaf713b69).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Adelete`](../../docs/core_catalog/bindings/document.lm2#L47289)

  H5Adelete() удаляет атрибут, указанный по его имени, attr_name, из файла, dataset, группы или именованного datatype.

  **Результат:** \herr_t

  **Форма вызова [`H5Adelete`](../../docs/core_catalog/bindings/document.lm2#L47289):**

  ```lm2
  document\hdf5\hdf5\H5Adelete(input_loc_id input_attr_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5A.c:2047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-2047)

  Источник: [H5A.c:2032](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5A.c#L2032) · [H5Apublic.h:219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L219)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_b4f05fd1e24a02c6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Adelete_by_idx`](../../docs/core_catalog/bindings/document.lm2#L47856)

  H5Adelete_by_idx() удаляет из object атрибут, указанный его местоположением в index.

  **Результат:** \herr_t

  **Форма вызова [`H5Adelete_by_idx`](../../docs/core_catalog/bindings/document.lm2#L47856):**

  ```lm2
  document\hdf5\hdf5\H5Adelete_by_idx(input_loc_id input_obj_name input_idx_type input_order input_n input_lapl_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5A.c:2179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-2179)

  Источник: [H5A.c:2154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5A.c#L2154) · [H5Apublic.h:245](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L245)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_84035a3dda762a92).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Adelete_by_name`](../../docs/core_catalog/bindings/document.lm2#L48751)

  H5Adelete_by_name() удаляет атрибут `attr_name` из object, указанного местоположением и именем, `loc_id` и obj_name соответственно.

  **Результат:** \herr_t

  **Форма вызова [`H5Adelete_by_name`](../../docs/core_catalog/bindings/document.lm2#L48751):**

  ```lm2
  document\hdf5\hdf5\H5Adelete_by_name(input_loc_id input_obj_name input_attr_name input_lapl_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5A.c:2108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-2108)

  Источник: [H5A.c:2091](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5A.c#L2091) · [H5Apublic.h:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L285)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_1646fdc13000b899).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aexists`](../../docs/core_catalog/bindings/document.lm2#L47420)

  H5Aexists() определяет, существует ли атрибут `attr_name` для object, указанного `obj_id.`.

  **Результат:** \htri_t

  Успех: верно/неверно
  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5Aexists`](../../docs/core_catalog/bindings/document.lm2#L47420):**

  ```lm2
  document\hdf5\hdf5\H5Aexists(input_obj_id input_attr_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5A.c:2415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-2415)

  Источник: [H5A.c:2403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5A.c#L2403) · [H5Apublic.h:311](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L311)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_0e84712e82e06700).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aexists_async`](../../docs/core_catalog/bindings/document.lm2#L44742)

  ------------------------------------------------------------------------- Имя H5Aexists_async Назначение Асинхронная версия H5Aexists Результат Неотрицательное значение в случае успеха/Отрицательное значение в случае неудачи --------------------------------------------------------------------------

  **Форма вызова [`H5Aexists_async`](../../docs/core_catalog/bindings/document.lm2#L44742):**

  ```lm2
  document\hdf5\hdf5\H5Aexists_async(input_app_file input_app_func input_app_line input_obj_id input_attr_name input_exists input_es_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5A.c:2443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-2443)

  Источник: [H5A.c:2434](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5A.c#L2434) · [H5Apublic.h:330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L330)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_fcf0d63c7ff3dd8d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aexists_by_name`](../../docs/core_catalog/bindings/document.lm2#L48771)

  H5Aexists_by_name() определяет, существует ли атрибут attr_name у object. Этот object определяется его местоположением и именем `loc_id` и `obj_name` соответственно.

  **Результат:** \htri_t

  Успех: верно/неверно
  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5Aexists_by_name`](../../docs/core_catalog/bindings/document.lm2#L48771):**

  ```lm2
  document\hdf5\hdf5\H5Aexists_by_name(input_obj_id input_obj_name input_attr_name input_lapl_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5A.c:2528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-2528)

  Источник: [H5A.c:2517](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5A.c#L2517) · [H5Apublic.h:342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L342)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_4c7f9d006f5c4bdc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aexists_by_name_async`](../../docs/core_catalog/bindings/document.lm2#L44098)

  ------------------------------------------------------------------------- NAME H5Aexists_by_name_async Назначение Асинхронная версия H5Aexists_by_name RETURNS Неотрицательный в случае успеха/Отрицательный в случае неудачи -------------------------------------------------------------------------------------------------------

  **Форма вызова [`H5Aexists_by_name_async`](../../docs/core_catalog/bindings/document.lm2#L44098):**

  ```lm2
  document\hdf5\hdf5\H5Aexists_by_name_async(input_app_file input_app_func input_app_line input_loc_id input_obj_name input_attr_name input_exists input_lapl_id input_es_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5A.c:2556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-2556)

  Источник: [H5A.c:2547](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5A.c#L2547) · [H5Apublic.h:373](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L373)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_a758938329d7163b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aget_create_plist`](../../docs/core_catalog/bindings/document.lm2#L41559)

  ------------------------------------------------------------------------- NAME H5Aget_create_plist function Получает копию списка свойств создания для атрибута USAGE hssize_t H5Aget_create_plist (attr_id, buf_size, buf) hid_t attr_id; IN: Attribute для получения имени RETURNS Эта function возвращает ID копии списка свойств создания атрибута, или H5I_INVALID_HID при сбое.

  **Форма вызова [`H5Aget_create_plist`](../../docs/core_catalog/bindings/document.lm2#L41559):**

  ```lm2
  document\hdf5\hdf5\H5Aget_create_plist(input_attr_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5A.c:1190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-1190)

  Источник: [H5A.c:1170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5A.c#L1170) · [H5Apublic.h:387](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L387)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_6bad3d29eebdb24e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aget_info`](../../docs/core_catalog/bindings/document.lm2#L52463)

  H5Aget_info() извлекает информацию об атрибуте, находя атрибут с идентификатором атрибута `attr_id.`. Информация об атрибуте возвращается в структуре `ainfo`.

  **Результат:** \herr_t

  **Форма вызова [`H5Aget_info`](../../docs/core_catalog/bindings/document.lm2#L52463):**

  ```lm2
  document\hdf5\hdf5\H5Aget_info(input_attr_id input_ainfo)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5A.c:1423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-1423)

  Источник: [H5Apublic.h:408](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L408) · [H5Apublic.h:425](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L425)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_fe0997a5589d0065).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aget_info_by_idx`](../../docs/core_catalog/bindings/document.lm2#L47908)

  H5Aget_info_by_idx() извлекает информацию для атрибута, прикрепленного к object, который определяется его местоположением и именем, `loc_id` и `obj_name` соответственно. Атрибут находится по его индексной позиции, а информация об атрибуте возвращается в структуре `ainfo`.

  **Результат:** \herr_t

  **Форма вызова [`H5Aget_info_by_idx`](../../docs/core_catalog/bindings/document.lm2#L47908):**

  ```lm2
  document\hdf5\hdf5\H5Aget_info_by_idx(input_loc_id input_obj_name input_idx_type input_order input_n input_ainfo input_lapl_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5A.c:1522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-1522)

  Источник: [H5Apublic.h:427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L427) · [H5Apublic.h:460](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L460)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_4d4120c7e31283ee).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aget_info_by_name`](../../docs/core_catalog/bindings/document.lm2#L48888)

  H5Aget_info_by_name() извлекает информацию для атрибута attr_name, который прикреплен к object, указанному его местоположением и именем, `loc_id` и `obj_name` соответственно. Информация об атрибуте возвращается в структуре `ainfo`.

  **Результат:** \herr_t

  **Форма вызова [`H5Aget_info_by_name`](../../docs/core_catalog/bindings/document.lm2#L48888):**

  ```lm2
  document\hdf5\hdf5\H5Aget_info_by_name(input_loc_id input_obj_name input_attr_name input_ainfo input_lapl_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5A.c:1463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-1463)

  Источник: [H5Apublic.h:463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L463) · [H5Apublic.h:489](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L489)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_6dac06d814b2b705).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aget_name`](../../docs/core_catalog/bindings/document.lm2#L55612)

  H5Aget_name() извлекает имя атрибута, указанного идентификатором `attr_id.`.

  **Результат:** Возвращает длину имени атрибута, которая в случае успеха может быть длиннее `buf_size`. В противном случае возвращает отрицательное значение.

  **Форма вызова [`H5Aget_name`](../../docs/core_catalog/bindings/document.lm2#L55612):**

  ```lm2
  document\hdf5\hdf5\H5Aget_name(input_attr_id input_buf_size input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5A.c:1243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-1243)

  Источник: [H5Apublic.h:492](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L492) · [H5Apublic.h:513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L513)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_20576538e4077374).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aget_name_by_idx`](../../docs/core_catalog/bindings/document.lm2#L48173)

  H5Aget_name_by_idx() извлекает имя атрибута, прикрепленного к object, которое определяется его местоположением и именем, `loc_id` и `obj_name` соответственно. Атрибут располагается по его индексной позиции, размер имени указывается в `size`, а имя атрибута возвращается в `name.`.

  **Результат:** Возвращает размер имени атрибута в byte в случае успеха; в противном случае возвращает отрицательное значение.

  **Форма вызова [`H5Aget_name_by_idx`](../../docs/core_catalog/bindings/document.lm2#L48173):**

  ```lm2
  document\hdf5\hdf5\H5Aget_name_by_idx(input_loc_id input_obj_name input_idx_type input_order input_n input_name input_size input_lapl_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5A.c:1308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-1308)

  Источник: [H5Apublic.h:515](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L515) · [H5Apublic.h:552](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L552)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_2d6885fa998466fa).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aget_num_attrs`](../../docs/core_catalog/bindings/document.lm2#L42258)

  ------------------------------------------------------------------------- NAME H5Aget_num_attrs  Цель Определяет количество атрибутов, прикрепленных к object. Примечание. Устарело в пользу H5Oget_info[_by_idx] USAGE int H5Aget_num_attrs (loc_id) hid_t loc_id; IN: object (dataset или группа), который будет запрошен RETURNS Количество атрибутов в случае успеха, отрицательное значение в случае сбоя. Описание Эта function возвращает количество атрибутов, прикрепленных к dataset или группе, 'location_id'. Примечание Устарело в пользу H5Oget_info ---------------------------------------------------------------------------

  **Форма вызова [`H5Aget_num_attrs`](../../docs/core_catalog/bindings/document.lm2#L42258):**

  ```lm2
  document\hdf5\hdf5\H5Aget_num_attrs(input_loc_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Adeprec.c:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Adeprec.c&lang=ru#line-312)

  Источник: [H5Adeprec.c:293](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Adeprec.c#L293) · [H5Apublic.h:1150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L1150)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_975f49262a29152c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aget_space`](../../docs/core_catalog/bindings/document.lm2#L41567)

  ------------------------------------------------------------------------- NAME H5Aget_space  Цель Получает копию dataspace для атрибута USAGE hid_t H5Aget_space (attr_id) hid_t attr_id; IN: Attribute для получения dataspace RETURNS dataspace ID в случае успеха, H5I_INVALID_HID в случае сбоя

  **Форма вызова [`H5Aget_space`](../../docs/core_catalog/bindings/document.lm2#L41567):**

  ```lm2
  document\hdf5\hdf5\H5Aget_space(input_attr_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5A.c:1099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-1099)

  Источник: [H5A.c:1082](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5A.c#L1082) · [H5Apublic.h:556](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L556)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_8bbcf81a661432e0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aget_storage_size`](../../docs/core_catalog/bindings/document.lm2#L41598)

  ------------------------------------------------------------------------- function: H5Aget_storage_size

  **Результат:** Успех: объем памяти, выделенный для атрибута.  return value может быть нулевым, если данные не были сохранены.

  Провал: ноль

  -------------------------------------------------------------------------

  **Форма вызова [`H5Aget_storage_size`](../../docs/core_catalog/bindings/document.lm2#L41598):**

  ```lm2
  document\hdf5\hdf5\H5Aget_storage_size(input_attr_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5A.c:1384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-1384)

  Источник: [H5A.c:1369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5A.c#L1369) · [H5Apublic.h:575](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L575)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_5356d9e14626f9b1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aget_type`](../../docs/core_catalog/bindings/document.lm2#L41575)

  ------------------------------------------------------------------------- NAME H5Aget_type  Цель Получает копию datatype для атрибута USAGE hid_t H5Aget_type (attr_id) hid_t attr_id; IN: Attribute для получения datatype RETURNS datatype ID в случае успеха, H5I_INVALID_HID в случае неудачи

  **Форма вызова [`H5Aget_type`](../../docs/core_catalog/bindings/document.lm2#L41575):**

  ```lm2
  document\hdf5\hdf5\H5Aget_type(input_attr_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5A.c:1143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-1143)

  Источник: [H5A.c:1126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5A.c#L1126) · [H5Apublic.h:593](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L593)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_b7cbf7e27b1750ae).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aiterate1`](../../docs/core_catalog/bindings/document.lm2#L55177)

  H5Aiterate1() перебирает атрибуты object, указанные его идентификатором `loc_id.`. object может быть группой, dataset или именованным datatype. Для каждого атрибута object операторной function `op.` передаются `op_data` и некоторая дополнительная информация, указанная ниже. Итерация начинается с атрибута, указанного его index `idx`; index следующего атрибута, который будет обработан operator op, возвращается в `idx.`. Если `idx` является null pointer, то обрабатываются все атрибуты.

  **Результат:** \herr_t

  \deprecation_note{H5Aiterate2()}

  **Форма вызова [`H5Aiterate1`](../../docs/core_catalog/bindings/document.lm2#L55177):**

  ```lm2
  document\hdf5\hdf5\H5Aiterate1(input_loc_id input_idx input_op input_op_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Adeprec.c:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Adeprec.c&lang=ru#line-387)

  Источник: [H5Apublic.h:1170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L1170) · [H5Apublic.h:1205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L1205)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_9d0781221bf87a8a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aiterate2`](../../docs/core_catalog/bindings/document.lm2#L47075)

  H5Aiterate2() выполняет итерацию по атрибутам, прикрепленным к dataset, именованному datatype или группе, как указано в `loc_id.`. Для каждого атрибута предоставленные пользователем данные `op_data` с дополнительной информацией, как определено ниже, передаются пользовательской function `op`, которая работает с этим атрибутом.

  **Результат:** \herr_t Далее обратите внимание, что эта function возвращает return value последнего operator, если оно было ненулевым, что может быть отрицательным значением, нулевым, если были обработаны все атрибуты, или положительным значением, указывающим на успех короткого замыкания.

  **Форма вызова [`H5Aiterate2`](../../docs/core_catalog/bindings/document.lm2#L47075):**

  ```lm2
  document\hdf5\hdf5\H5Aiterate2(input_loc_id input_idx_type input_order input_idx input_op input_op_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5A.c:1884](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-1884)

  Источник: [H5Apublic.h:615](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L615) · [H5Apublic.h:671](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L671)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_1ac777da486ea72a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aiterate_by_name`](../../docs/core_catalog/bindings/document.lm2#L48238)

  H5Aiterate_by_name() выполняет итерацию по атрибутам, прикрепленным к dataset или группе, указанным с помощью `loc_id` и `obj_name.`. Для каждого атрибута предоставленные пользователем данные `op_data` с дополнительной информацией, как определено ниже, передаются пользовательской function `op`, которая работает с этим атрибутом.

  **Результат:** \herr_t Далее обратите внимание, что эта function возвращает return value последнего operator, если оно не равно нулю, что может быть отрицательным значением, нулем, если были обработаны все атрибуты, или положительным значением, указывающим на успех короткого замыкания.

  **Форма вызова [`H5Aiterate_by_name`](../../docs/core_catalog/bindings/document.lm2#L48238):**

  ```lm2
  document\hdf5\hdf5\H5Aiterate_by_name(input_loc_id input_obj_name input_idx_type input_order input_idx input_op input_op_data input_lapl_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5A.c:1976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-1976)

  Источник: [H5Apublic.h:674](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L674) · [H5Apublic.h:731](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L731)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_6d524909ba995f2a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aopen`](../../docs/core_catalog/bindings/document.lm2#L49406)

  H5Aopen() открывает существующий атрибут `attr_name`, прикрепленный к object, указанному идентификатором object `obj_id.`.

  **Результат:** \hid_ti{атрибут}

  **Форма вызова [`H5Aopen`](../../docs/core_catalog/bindings/document.lm2#L49406):**

  ```lm2
  document\hdf5\hdf5\H5Aopen(input_obj_id input_attr_name input_aapl_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5A.c:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-540)

  Источник: [H5A.c:520](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5A.c#L520) · [H5Apublic.h:735](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L735)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_f1808fe2c82132a8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aopen_async`](../../docs/core_catalog/bindings/document.lm2#L44600)

  -------------------------------------------------------------------------- NAME H5Aopen_async Назначение Асинхронная версия H5Aopen

  **Форма вызова [`H5Aopen_async`](../../docs/core_catalog/bindings/document.lm2#L44600):**

  ```lm2
  document\hdf5\hdf5\H5Aopen_async(input_app_file input_app_func input_app_line input_obj_id input_attr_name input_aapl_id input_es_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5A.c:565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-565)

  Источник: [H5A.c:554](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5A.c#L554) · [H5Apublic.h:768](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L768)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_caecdb2af59f269f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aopen_by_idx`](../../docs/core_catalog/bindings/document.lm2#L47881)

  H5Aopen_by_idx() открывает существующий атрибут, прикрепленный к object, указанному по местоположению и имени, `loc_id` и obj_name соответственно.

  **Результат:** \hid_ti{атрибут}

  **Форма вызова [`H5Aopen_by_idx`](../../docs/core_catalog/bindings/document.lm2#L47881):**

  ```lm2
  document\hdf5\hdf5\H5Aopen_by_idx(input_loc_id input_obj_name input_idx_type input_order input_n input_aapl_id input_lapl_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5A.c:807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-807)

  Источник: [H5A.c:782](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5A.c#L782) · [H5Apublic.h:779](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L779)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_42e6dc3d3606a4c5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aopen_by_idx_async`](../../docs/core_catalog/bindings/document.lm2#L43996)

  -------------------------------------------------------------------------- NAME H5Aopen_by_idx_async Назначение Асинхронная версия H5Aopen_by_idx

  **Форма вызова [`H5Aopen_by_idx_async`](../../docs/core_catalog/bindings/document.lm2#L43996):**

  ```lm2
  document\hdf5\hdf5\H5Aopen_by_idx_async(input_app_file input_app_func input_app_line input_loc_id input_obj_name input_idx_type input_order input_n input_aapl_id input_lapl_id input_es_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5A.c:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-834)

  Источник: [H5A.c:823](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5A.c#L823) · [H5Apublic.h:822](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L822)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_59bbf1539650f46c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aopen_by_name`](../../docs/core_catalog/bindings/document.lm2#L48792)

  H5Aopen_by_name() открывает существующий атрибут `attr_name`, прикрепленный к object, указанному по местоположению и имени loc_id и `obj_name` соответственно.

  **Результат:** \hid_ti{атрибут}

  **Форма вызова [`H5Aopen_by_name`](../../docs/core_catalog/bindings/document.lm2#L48792):**

  ```lm2
  document\hdf5\hdf5\H5Aopen_by_name(input_loc_id input_obj_name input_attr_name input_aapl_id input_lapl_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5A.c:669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-669)

  Источник: [H5A.c:647](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5A.c#L647) · [H5Apublic.h:836](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L836)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_c8ba96003418b7bd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aopen_by_name_async`](../../docs/core_catalog/bindings/document.lm2#L44069)

  -------------------------------------------------------------------------- NAME H5Aopen_by_name_async Назначение Асинхронная версия H5Aopen_by_name

  **Форма вызова [`H5Aopen_by_name_async`](../../docs/core_catalog/bindings/document.lm2#L44069):**

  ```lm2
  document\hdf5\hdf5\H5Aopen_by_name_async(input_app_file input_app_func input_app_line input_loc_id input_obj_name input_attr_name input_aapl_id input_lapl_id input_es_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5A.c:695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-695)

  Источник: [H5A.c:684](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5A.c#L684) · [H5Apublic.h:877](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L877)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_d4f5e924bb13d793).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aopen_idx`](../../docs/core_catalog/bindings/document.lm2#L55996)

  H5Aopen_idx() открывает атрибут, прикрепленный к object, указанному с помощью `loc_id.`. object местоположения может быть группой, dataset или именованным datatype, каждый из которых может иметь атрибут любого типа. Атрибут, указанный index, idx, указывает атрибут, к которому осуществляется доступ. Значение `idx` представляет собой неотрицательное integer на основе 0. Идентификатор атрибута, возвращаемый этой function, должен быть освобожден с помощью H5Aclose(), иначе произойдет утечка ресурсов.

  **Результат:** \hid_ti{атрибут}

  \deprecation_note{H5Aopen_by_idx()}

  **Форма вызова [`H5Aopen_idx`](../../docs/core_catalog/bindings/document.lm2#L55996):**

  ```lm2
  document\hdf5\hdf5\H5Aopen_idx(input_loc_id input_idx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Adeprec.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Adeprec.c&lang=ru#line-246)

  Источник: [H5Adeprec.c:223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Adeprec.c#L223) · [H5Apublic.h:1207](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L1207)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_c31f27082c7852cb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aopen_name`](../../docs/core_catalog/bindings/document.lm2#L47322)

  H5Aopen_name() открывает атрибут, указанный его именем, name, который прикреплен к object, указанному с помощью loc_id. object местоположения может быть группа, dataset или именованный datatype, который может иметь атрибут любого типа. Идентификатор атрибута, возвращаемый этой function, должен быть освобожден с помощью H5Aclose(), иначе произойдет утечка ресурсов.

  **Результат:** \hid_ti{атрибут}

  \deprecation_note{H5Aopen_by_name()}

  **Форма вызова [`H5Aopen_name`](../../docs/core_catalog/bindings/document.lm2#L47322):**

  ```lm2
  document\hdf5\hdf5\H5Aopen_name(input_loc_id input_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Adeprec.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Adeprec.c&lang=ru#line-179)

  Источник: [H5Adeprec.c:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Adeprec.c#L156) · [H5Apublic.h:1233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L1233)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_9624f2cc0d69aab3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aread`](../../docs/core_catalog/bindings/document.lm2#L51343)

  H5Aread() считывает атрибут, указанный с помощью `attr_id.`. datatype атрибута в memory указывается с помощью `type_id.`. Весь атрибут считывается в `buf` из файла.

  **Результат:** \herr_t

  **Форма вызова [`H5Aread`](../../docs/core_catalog/bindings/document.lm2#L51343):**

  ```lm2
  document\hdf5\hdf5\H5Aread(input_attr_id input_type_id input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5A.c:1029](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-1029)

  Источник: [H5Apublic.h:891](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L891) · [H5Apublic.h:920](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L920)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_8ea3087ced3ad214).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aread_async`](../../docs/core_catalog/bindings/document.lm2#L45195)

  **Форма вызова [`H5Aread_async`](../../docs/core_catalog/bindings/document.lm2#L45195):**

  ```lm2
  document\hdf5\hdf5\H5Aread_async(input_app_file input_app_func input_app_line input_attr_id input_dtype_id input_buf input_es_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5A.c:1052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-1052)

  Источник: [H5Apublic.h:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L922) · [H5Apublic.h:927](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L927)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_4e36be3bb84e7785).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Arename`](../../docs/core_catalog/bindings/document.lm2#L48347)

  H5Arename() изменяет имя атрибута, расположенного по адресу loc_id.

  **Результат:** \herr_t

  Успех: Неотрицательный
  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5Arename`](../../docs/core_catalog/bindings/document.lm2#L48347):**

  ```lm2
  document\hdf5\hdf5\H5Arename(input_loc_id input_old_name input_new_name)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5A.c:1673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-1673)

  Источник: [H5A.c:1662](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5A.c#L1662) · [H5Apublic.h:933](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L933)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_3ae5b9ebcd438a09).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Arename_async`](../../docs/core_catalog/bindings/document.lm2#L44127)

  ------------------------------------------------------------------------- NAME H5Arename_async Назначение Асинхронная версия H5Arename RETURNS Неотрицательное значение в случае успеха/Отрицательное значение в случае неудачи --------------------------------------------------------------------------

  **Форма вызова [`H5Arename_async`](../../docs/core_catalog/bindings/document.lm2#L44127):**

  ```lm2
  document\hdf5\hdf5\H5Arename_async(input_app_file input_app_func input_app_line input_loc_id input_old_name input_new_name input_es_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5A.c:1696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-1696)

  Источник: [H5A.c:1687](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5A.c#L1687) · [H5Apublic.h:955](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L955)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_a3429b86eabf419f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Arename_by_name`](../../docs/core_catalog/bindings/document.lm2#L48427)

  H5Arename_by_name() изменяет имя атрибута, прикрепленного к object, указанному `loc_id` и `obj_name.`. Атрибут с именем `old_attr_name` переименовывается в new_attr_name.

  **Результат:** Успех: Неотрицательный
  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5Arename_by_name`](../../docs/core_catalog/bindings/document.lm2#L48427):**

  ```lm2
  document\hdf5\hdf5\H5Arename_by_name(input_loc_id input_obj_name input_old_attr_name input_new_attr_name input_lapl_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5A.c:1785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-1785)

  Источник: [H5A.c:1774](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5A.c#L1774) · [H5Apublic.h:1019](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L1019)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_ef1841a7c6db475d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Arename_by_name_async`](../../docs/core_catalog/bindings/document.lm2#L44160)

  ------------------------------------------------------------------------- NAME H5Arename_by_name_async Назначение Асинхронная версия H5Arename_by_name RETURNS Неотрицательный в случае успеха/Отрицательный в случае неудачи -------------------------------------------------------------------------------------------------------

  **Форма вызова [`H5Arename_by_name_async`](../../docs/core_catalog/bindings/document.lm2#L44160):**

  ```lm2
  document\hdf5\hdf5\H5Arename_by_name_async(input_app_file input_app_func input_app_line input_loc_id input_obj_name input_old_attr_name input_new_attr_name input_lapl_id input_es_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5A.c:1810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-1810)

  Источник: [H5A.c:1801](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5A.c#L1801) · [H5Apublic.h:966](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L966)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_03ce5f72ffe869e3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Awrite`](../../docs/core_catalog/bindings/document.lm2#L51027)

  H5Awrite() записывает атрибут, указанный с помощью `attr_id.`. datatype атрибута в memory указывается с помощью `type_id.`. Весь атрибут записывается из `buf` в файл.

  **Результат:** \herr_t

  **Форма вызова [`H5Awrite`](../../docs/core_catalog/bindings/document.lm2#L51027):**

  ```lm2
  document\hdf5\hdf5\H5Awrite(input_attr_id input_type_id input_buf)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5A.c:923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-923)

  Источник: [H5A.c:906](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5A.c#L906) · [H5Apublic.h:979](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L979)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_003f811fdec38509).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Awrite_async`](../../docs/core_catalog/bindings/document.lm2#L45108)

  ---------------------------------------------------------- NAME H5Awrite_async  Цель Асинхронная версия H5Awrite RETURNS Неотрицательный в случае успеха/Отрицательный в случае неудачи -------------------------------------------------------------------------

  **Форма вызова [`H5Awrite_async`](../../docs/core_catalog/bindings/document.lm2#L45108):**

  ```lm2
  document\hdf5\hdf5\H5Awrite_async(input_app_file input_app_func input_app_line input_attr_id input_type_id input_buf input_es_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5A.c:946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-946)

  Источник: [H5A.c:937](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5A.c#L937) · [H5Apublic.h:1008](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Apublic.h#L1008)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_e3cbc6ba4bcaba1c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5allocate_memory`](../../docs/core_catalog/bindings/document.lm2#L58651)

  H5allocate_memory() выделяет buffer memory размером в byte, который позже будет освобожден внутри библиотеки HDF5.

  **Результат:** В случае успеха возвращает pointer на вновь выделенный buffer или возвращает NULL, если размер равен 0 (ноль).\n Возвращает NULL в случае ошибки.

  Успех: pointer на выделенный buffer или NULL, если parameter размера равен нулю.

  Ошибка: NULL (но также может быть NULL с размером 0!)

  -------------------------------------------------------------------------

  **Форма вызова [`H5allocate_memory`](../../docs/core_catalog/bindings/document.lm2#L58651):**

  ```lm2
  document\hdf5\hdf5\H5allocate_memory(input_size input_clear)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5.c:1163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5.c&lang=ru#line-1163)

  Источник: [H5.c:1134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5.c#L1134) · [H5public.h:842](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5public.h#L842)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_b0eeab347dac9d5e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5atclose`](../../docs/core_catalog/bindings/document.lm2#L43640)

  H5atclose() регистрирует callback, который будет вызывать библиотека HDF5 при закрытии. Все возможности библиотеки HDF5 доступны для callback, вызываемых через этот механизм, и серьезное завершение работы библиотеки начнется только тогда, когда все callback будут вызваны и вернутся.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5atclose`](../../docs/core_catalog/bindings/document.lm2#L43640):**

  ```lm2
  document\hdf5\hdf5\H5atclose(input_func input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5.c:1083](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5.c&lang=ru#line-1083)

  Источник: [H5.c:1072](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5.c#L1072) · [H5public.h:540](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5public.h#L540)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_0345751c6eaaf31e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

<a id="purpose-plugins"></a>
## Подключение фильтров и расширений

Плагины расширяют фильтры и другие механизмы HDF5. Список путей задаёт порядок поиска, а маска загрузки определяет разрешённые категории плагинов.

| Аргументы | Назначение и использование |
| --- | --- |
| `search_path`, `index`, `plugin_control_mask`, `path_buf`, `buf_size`, `num_paths`, `filter`, `filter_config_flags` | Путь и позиция в списке поиска плагинов; маска разрешает категории загрузки. Filter/cls задаёт фильтр или его описание, config_flags сообщает его возможности. |

- [`document\hdf5\H5PLappend`](../../docs/core_catalog/bindings/document.lm2#L41389)

  H5PLappend() вставляет путь к плагину в конец списка путей поиска плагинов.

  **Результат:** \herr_t

  Успех: Неотрицательный
  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5PLappend`](../../docs/core_catalog/bindings/document.lm2#L41389):**

  ```lm2
  document\hdf5\hdf5\H5PLappend(input_search_path)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5PL.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5PL.c&lang=ru#line-134)

  Источник: [H5PL.c:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5PL.c#L123) · [H5PLpublic.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5PLpublic.h#L116)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_3fe54b2014835ec7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5PLget`](../../docs/core_catalog/bindings/document.lm2#L58754)

  H5PLget() запрашивает путь к плагину по указанному index. Если `path_buf` не NULL, то он записывает до `buf_size` byte в этот buffer и всегда возвращает длину пути.

  **Результат:** Возвращает длину пути (неотрицательное значение) в случае успеха; в противном случае возвращает отрицательное значение.

  Успех: длина пути
  Неудача: отрицательное значение

  -------------------------------------------------------------------------

  **Форма вызова [`H5PLget`](../../docs/core_catalog/bindings/document.lm2#L58754):**

  ```lm2
  document\hdf5\hdf5\H5PLget(input_index input_path_buf input_buf_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5PL.c:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5PL.c&lang=ru#line-326)

  Источник: [H5PL.c:301](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5PL.c#L301) · [H5PLpublic.h:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5PLpublic.h#L185)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_1a2170cfb21850b8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5PLget_loading_state`](../../docs/core_catalog/bindings/document.lm2#L59161)

  H5PLget_loading_state() извлекает bitmask, которая контролирует, будет ли определенный type плагина (например, фильтры, драйверы VOL) загружаться библиотекой HDF5.

  **Результат:** \herr_t

  **Форма вызова [`H5PLget_loading_state`](../../docs/core_catalog/bindings/document.lm2#L59161):**

  ```lm2
  document\hdf5\hdf5\H5PLget_loading_state(input_plugin_control_mask)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5PL.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5PL.c&lang=ru#line-106)

  Источник: [H5PLpublic.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5PLpublic.h#L91) · [H5PLpublic.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5PLpublic.h#L115)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_3fa30a79612661ad).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5PLget_plugin_info`](../../docs/core_catalog/bindings/document.lm2#L58857)

  **Форма вызова [`H5PLget_plugin_info`](../../docs/core_catalog/bindings/document.lm2#L58857):**

  ```lm2
  document\hdf5\hdf5\H5PLget_plugin_info()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [H5PLextern.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5PLextern.h#L37)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_2d32dcc3059748a5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5PLget_plugin_type`](../../docs/core_catalog/bindings/document.lm2#L58779)

  Эти две function необходимы для загрузки этого плагина с помощью библиотеки HDF5.

  **Форма вызова [`H5PLget_plugin_type`](../../docs/core_catalog/bindings/document.lm2#L58779):**

  ```lm2
  document\hdf5\hdf5\H5PLget_plugin_type()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [null_vfd_plugin.c:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/test/null_vfd_plugin.c#L153) · [H5PLextern.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5PLextern.h#L36)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_f501a0af726d2b60).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5PLinsert`](../../docs/core_catalog/bindings/document.lm2#L45612)

  H5PLinsert() вставляет путь к плагину по указанному index в списке путей поиска плагинов, перемещая другие пути после `index.`.

  **Результат:** \herr_t

  Успех: Неотрицательный
  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5PLinsert`](../../docs/core_catalog/bindings/document.lm2#L45612):**

  ```lm2
  document\hdf5\hdf5\H5PLinsert(input_search_path input_index)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5PL.c:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5PL.c&lang=ru#line-237)

  Источник: [H5PL.c:225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5PL.c#L225) · [H5PLpublic.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5PLpublic.h#L156)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_992188dfe7e11c17).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5PLprepend`](../../docs/core_catalog/bindings/document.lm2#L41397)

  H5PLprepend() вставляет путь к плагину в конец списка путей поиска плагинов.

  **Результат:** \herr_t

  Успех: Неотрицательный
  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5PLprepend`](../../docs/core_catalog/bindings/document.lm2#L41397):**

  ```lm2
  document\hdf5\hdf5\H5PLprepend(input_search_path)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5PL.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5PL.c&lang=ru#line-165)

  Источник: [H5PL.c:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5PL.c#L154) · [H5PLpublic.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5PLpublic.h#L129)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_63d6188d8137e927).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5PLremove`](../../docs/core_catalog/bindings/document.lm2#L59174)

  H5PLremove() удаляет путь к плагину по указанному адресу `index` и сжимает список путей поиска плагинов.

  **Результат:** \herr_t

  Успех: Неотрицательный
  Неудача: отрицательная

  Неотрицательный или успех.

  -------------------------------------------------------------------------

  **Форма вызова [`H5PLremove`](../../docs/core_catalog/bindings/document.lm2#L59174):**

  ```lm2
  document\hdf5\hdf5\H5PLremove(input_index)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5PL.c:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5PL.c&lang=ru#line-278)

  Источник: [H5PL.c:264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5PL.c#L264) · [H5PLpublic.h:171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5PLpublic.h#L171)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_4821f61c02714a99).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5PLreplace`](../../docs/core_catalog/bindings/document.lm2#L45621)

  H5PLreplace() заменяет путь к плагину по указанному index в списке путей поиска плагинов.

  **Результат:** \herr_t

  Неотрицательный или успех.

  -------------------------------------------------------------------------

  **Форма вызова [`H5PLreplace`](../../docs/core_catalog/bindings/document.lm2#L45621):**

  ```lm2
  document\hdf5\hdf5\H5PLreplace(input_search_path input_index)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5PL.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5PL.c&lang=ru#line-196)

  Источник: [H5PL.c:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5PL.c#L185) · [H5PLpublic.h:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5PLpublic.h#L142)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_0960f0a27f255079).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5PLset_loading_state`](../../docs/core_catalog/bindings/document.lm2#L59219)

  H5PLset_loading_state() использует один argument для включения или отключения отдельных type плагинов.

  **Результат:** \herr_t

  Успех: Неотрицательный
  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5PLset_loading_state`](../../docs/core_catalog/bindings/document.lm2#L59219):**

  ```lm2
  document\hdf5\hdf5\H5PLset_loading_state(input_plugin_control_mask)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5PL.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5PL.c&lang=ru#line-75)

  Источник: [H5PL.c:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5PL.c#L50) · [H5PLpublic.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5PLpublic.h#L53)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_4f1525747c5eea0f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5PLsize`](../../docs/core_catalog/bindings/document.lm2#L59145)

  H5PLsize() извлекает количество путей, хранящихся в списке путей поиска плагина.

  **Результат:** \herr_t

  SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Форма вызова [`H5PLsize`](../../docs/core_catalog/bindings/document.lm2#L59145):**

  ```lm2
  document\hdf5\hdf5\H5PLsize(input_num_paths)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5PL.c:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5PL.c&lang=ru#line-377)

  Источник: [H5PL.c:366](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5PL.c#L366) · [H5PLpublic.h:209](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5PLpublic.h#L209)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_8fefa2e716363228).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Zfilter_avail`](../../docs/core_catalog/bindings/document.lm2#L41125)

  H5Zfilter_avail() определяет, доступен ли приложению фильтр, указанный в `id`.

  **Результат:** \htri_t

  Неотрицательное (истина/ложь) в случае успеха/отрицательное в случае неудачи.
  -------------------------------------------------------------------------

  **Форма вызова [`H5Zfilter_avail`](../../docs/core_catalog/bindings/document.lm2#L41125):**

  ```lm2
  document\hdf5\hdf5\H5Zfilter_avail(input_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Z.c:772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Z.c&lang=ru#line-772)

  Источник: [H5Z.c:763](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Z.c#L763) · [H5Zpublic.h:296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Zpublic.h#L296)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_bea9600f83f85990).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сжатие данных](https://ru.wikipedia.org/wiki/%D0%A1%D0%B6%D0%B0%D1%82%D0%B8%D0%B5_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Zget_filter_info`](../../docs/core_catalog/bindings/document.lm2#L43623)

  H5Zget_filter_info() получает информацию о фильтре. В настоящее время это означает, что function извлекает flag конфигурации фильтра, указывающие, настроен ли фильтр для декодирования данных, кодирования данных, ни для того, ни для другого, или для того и другого.

  **Результат:** \herr_t

  **Пример из документации:**

  ```c
           H5Z_FILTER_CONFIG_ENCODE_ENABLED & filter_config_flags
  ```

  Пример из документации закреплённой версии исходников; здесь не запускался.

  **Форма вызова [`H5Zget_filter_info`](../../docs/core_catalog/bindings/document.lm2#L43623):**

  ```lm2
  document\hdf5\hdf5\H5Zget_filter_info(input_filter input_filter_config_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Z.c:2077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Z.c&lang=ru#line-2077)

  Источник: [H5Zpublic.h:310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Zpublic.h#L310) · [H5Zpublic.h:366](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Zpublic.h#L366)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_37f515222b4bfaa8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сжатие данных](https://ru.wikipedia.org/wiki/%D0%A1%D0%B6%D0%B0%D1%82%D0%B8%D0%B5_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Zregister`](../../docs/core_catalog/bindings/document.lm2#L41494)

  H5Zregister() регистрирует новый фильтр в библиотеке HDF5.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи
  -------------------------------------------------------------------------

  **Форма вызова [`H5Zregister`](../../docs/core_catalog/bindings/document.lm2#L41494):**

  ```lm2
  document\hdf5\hdf5\H5Zregister(input_cls)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Z.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Z.c&lang=ru#line-223)

  Источник: [H5Z.c:214](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Z.c#L214) · [H5Zdevelop.h:242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Zdevelop.h#L242)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_975690f96cb873e6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сжатие данных](https://ru.wikipedia.org/wiki/%D0%A1%D0%B6%D0%B0%D1%82%D0%B8%D0%B5_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Zunregister`](../../docs/core_catalog/bindings/document.lm2#L41113)

  H5Zunregister() отменяет регистрацию фильтра, указанного в `id.`.

  **Результат:** \herr_t

  Неотрицательный в случае успеха Отрицательный в случае неудачи
  -------------------------------------------------------------------------

  **Форма вызова [`H5Zunregister`](../../docs/core_catalog/bindings/document.lm2#L41113):**

  ```lm2
  document\hdf5\hdf5\H5Zunregister(input_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Z.c:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Z.c&lang=ru#line-425)

  Источник: [H5Z.c:415](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Z.c#L415) · [H5Zdevelop.h:480](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Zdevelop.h#L480)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_252bdca5a807be84).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сжатие данных](https://ru.wikipedia.org/wiki/%D0%A1%D0%B6%D0%B0%D1%82%D0%B8%D0%B5_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

<a id="purpose-identifiers"></a>
## Идентификаторы и управление ресурсами

Идентификатор обозначает открытый объект и его категорию. Счётчики ссылок управляют временем жизни; общие средства библиотеки также настраивают память и читают сведения о сборке.

| Аргументы | Назначение и использование |
| --- | --- |
| `map_id`, `loc_id` | Идентификатор открытого объекта HDF5. Loc_id задаёт объект, относительно которого разрешается имя; остальные идентификаторы выбирают файл, dataset, атрибут или группу напрямую. |
| `name` | Имя объекта/атрибута или путь; src/dst и old/new различают исходное и новое имя. Имя задаётся относительно соответствующего loc_id. |
| `key_mem_type_id`, `val_mem_type_id` | Идентификатор типа значения. Mem_type_id описывает представление в памяти, отдельно от типа хранения dataset. |
| `dxpl_id`, `lcpl_id`, `lapl_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `op_data`, `func` | Callback обхода/преобразования и передаваемое ему пользовательское состояние. Callback получает сведения о текущем объекте по своему контракту. |
| `type`, `id`, `key`, `value`, `key_type_id`, `val_type_id`, `object`, `free_func` | Идентификатор и его категория либо ключ/значение HDF5 map. Регистрация связывает object с категорией и free_func; force управляет принудительной очисткой группы идентификаторов. |

- [`document\hdf5\H5Iclear_type`](../../docs/core_catalog/bindings/document.lm2#L43481)

  H5Iclear_type() удаляет все идентификаторы type, определенного argument `type.`.

  **Результат:** \herr_t

  SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Форма вызова [`H5Iclear_type`](../../docs/core_catalog/bindings/document.lm2#L43481):**

  ```lm2
  document\hdf5\hdf5\H5Iclear_type(input_type input_force)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5I.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=ru#line-191)

  Источник: [H5I.c:179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5I.c#L179) · [H5Ipublic.h:417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ipublic.h#L417)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_b24377d77669068f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Idec_ref`](../../docs/core_catalog/bindings/document.lm2#L42162)

  ------------------------------------------------------------------------- function: H5Idec_ref

  **Результат:** Успех: новый reference count
  Ошибка: -1

  -------------------------------------------------------------------------

  **Форма вызова [`H5Idec_ref`](../../docs/core_catalog/bindings/document.lm2#L42162):**

  ```lm2
  document\hdf5\hdf5\H5Idec_ref(input_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5I.c:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=ru#line-402)

  Источник: [H5I.c:389](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5I.c#L389) · [H5Ipublic.h:318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ipublic.h#L318)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_2dce7fb1d8caeb6e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Idec_type_ref`](../../docs/core_catalog/bindings/document.lm2#L40264)

  H5Idec_type_ref() уменьшает reference count на type идентификатора. reference count используется библиотекой, чтобы указать, когда type идентификатора может быть уничтожен. Если reference count достигнет нуля, эта function уничтожит его.

  **Результат:** Возвращает текущий reference count в случае успеха и отрицательный результат в случае неудачи.

  Успех: количество ссылок на type.
  Ошибка: -1

  -------------------------------------------------------------------------

  **Форма вызова [`H5Idec_type_ref`](../../docs/core_catalog/bindings/document.lm2#L40264):**

  ```lm2
  document\hdf5\hdf5\H5Idec_type_ref(input_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5I.c:534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=ru#line-534)

  Источник: [H5I.c:509](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5I.c#L509) · [H5Ipublic.h:489](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ipublic.h#L489)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_93eb5df9700009a9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Idestroy_type`](../../docs/core_catalog/bindings/document.lm2#L40239)

  H5Idestroy_type удаляет весь type идентификатора `type.`. Все идентификаторы этого type уничтожаются, и новые идентификаторы этого type не могут быть зарегистрированы.

  **Результат:** \herr_t

  SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Форма вызова [`H5Idestroy_type`](../../docs/core_catalog/bindings/document.lm2#L40239):**

  ```lm2
  document\hdf5\hdf5\H5Idestroy_type(input_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5I.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=ru#line-220)

  Источник: [H5I.c:206](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5I.c#L206) · [H5Ipublic.h:443](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ipublic.h#L443)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_1277b10b52ecd099).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Iget_file_id`](../../docs/core_catalog/bindings/document.lm2#L42113)

  ------------------------------------------------------------------------- function: H5Iget_file_id

  **Результат:** Успех: файл ID, связанный с object.

  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Iget_file_id`](../../docs/core_catalog/bindings/document.lm2#L42113):**

  ```lm2
  document\hdf5\hdf5\H5Iget_file_id(input_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5I.c:792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=ru#line-792)

  Источник: [H5I.c:779](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5I.c#L779) · [H5Ipublic.h:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ipublic.h#L211)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_a2f5057392f5ac69).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Iget_name`](../../docs/core_catalog/bindings/document.lm2#L53492)

  H5Iget_name() извлекает имя object, идентифицированного `id.`.

  **Результат:** ssize_t

  **Форма вызова [`H5Iget_name`](../../docs/core_catalog/bindings/document.lm2#L53492):**

  ```lm2
  document\hdf5\hdf5\H5Iget_name(input_id input_name input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5I.c:852](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=ru#line-852)

  Источник: [H5Ipublic.h:235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ipublic.h#L235) · [H5Ipublic.h:272](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ipublic.h#L272)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_ea79d9946398cad8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Iget_ref`](../../docs/core_catalog/bindings/document.lm2#L42170)

  ------------------------------------------------------------------------- function: H5Iget_ref

  **Результат:** Успех: количество ссылок
  Ошибка: -1

  -------------------------------------------------------------------------

  **Форма вызова [`H5Iget_ref`](../../docs/core_catalog/bindings/document.lm2#L42170):**

  ```lm2
  document\hdf5\hdf5\H5Iget_ref(input_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5I.c:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=ru#line-460)

  Источник: [H5I.c:449](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5I.c#L449) · [H5Ipublic.h:364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ipublic.h#L364)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_ead5133a5dec9ca6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Iget_type`](../../docs/core_catalog/bindings/document.lm2#L42138)

  идентификатор. Если допустимый type не может быть определен или отправленный идентификатор недействителен, function возвращает #H5I_BADID.

  **Результат:** Успех: положительное integer (соответствующее значению перечисления H5I_type_t для библиотечных type ID, но не для пользовательских type ID).
  Ошибка: H5I_BADID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Iget_type`](../../docs/core_catalog/bindings/document.lm2#L42138):**

  ```lm2
  document\hdf5\hdf5\H5Iget_type(input_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5I.c:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=ru#line-343)

  Источник: [H5I.c:327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5I.c#L327) · [H5Ipublic.h:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ipublic.h#L185)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_91f7b31b574d40b1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Iget_type_ref`](../../docs/core_catalog/bindings/document.lm2#L40273)

  H5Iget_type_ref() извлекает reference count для type ID. reference count используется библиотекой, чтобы указать, когда type ID может быть уничтожен.

  **Результат:** Возвращает текущий reference count в случае успеха и отрицательный результат в случае неудачи.

  Успех: количество ссылок
  Ошибка: -1

  -------------------------------------------------------------------------

  **Форма вызова [`H5Iget_type_ref`](../../docs/core_catalog/bindings/document.lm2#L40273):**

  ```lm2
  document\hdf5\hdf5\H5Iget_type_ref(input_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5I.c:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=ru#line-560)

  Источник: [H5I.c:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5I.c#L549) · [H5Ipublic.h:511](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ipublic.h#L511)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_ff6c5df7fc5a9fa4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Iinc_ref`](../../docs/core_catalog/bindings/document.lm2#L42178)

  ------------------------------------------------------------------------- function: H5Iinc_ref

  **Результат:** Успех: новый reference count
  Ошибка: -1

  -------------------------------------------------------------------------

  **Форма вызова [`H5Iinc_ref`](../../docs/core_catalog/bindings/document.lm2#L42178):**

  ```lm2
  document\hdf5\hdf5\H5Iinc_ref(input_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5I.c:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=ru#line-431)

  Источник: [H5I.c:420](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5I.c#L420) · [H5Ipublic.h:273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ipublic.h#L273)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_8122ef68ff2dce32).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Iinc_type_ref`](../../docs/core_catalog/bindings/document.lm2#L40282)

  H5Iinc_type_ref() увеличивает reference count для type ID. reference count используется библиотекой, чтобы указать, когда type ID может быть уничтожен.

  **Результат:** Возвращает текущий reference count в случае успеха и отрицательный результат в случае неудачи.

  Успех: новый reference count
  Ошибка: -1

  -------------------------------------------------------------------------

  **Форма вызова [`H5Iinc_type_ref`](../../docs/core_catalog/bindings/document.lm2#L40282):**

  ```lm2
  document\hdf5\hdf5\H5Iinc_type_ref(input_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5I.c:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=ru#line-489)

  Источник: [H5I.c:478](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5I.c#L478) · [H5Ipublic.h:468](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ipublic.h#L468)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_be6b686ed230a93e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Iis_valid`](../../docs/core_catalog/bindings/document.lm2#L42150)

  Значения вне диапазона: например, отрицательные. Ранее действительные идентификаторы, которые были выпущены: например, идентификатор dataset, для которого dataset был закрыт.

  **Результат:** правда/ложь/FAIL

  -------------------------------------------------------------------------

  **Форма вызова [`H5Iis_valid`](../../docs/core_catalog/bindings/document.lm2#L42150):**

  ```lm2
  document\hdf5\hdf5\H5Iis_valid(input_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5I.c:591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=ru#line-591)

  Источник: [H5I.c:580](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5I.c#L580) · [H5Ipublic.h:647](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ipublic.h#L647)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_4a886d02a6721315).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Iiterate`](../../docs/core_catalog/bindings/document.lm2#L43409)

  H5Iiterate() вызывает callback `op` для каждого member type идентификатора `type.`. type callback для `op`, H5I_iterate_func_t,  определен в H5Ipublic.h следующим образом: эта операция H5I_iterate_func_t_snip принимает в качестве parameter идентификатор и проход op_data и возвращает herr_t.

  **Результат:** Последнее значение, возвращаемое `op`

  Последнее значение, возвращаемое op

  -------------------------------------------------------------------------

  **Форма вызова [`H5Iiterate`](../../docs/core_catalog/bindings/document.lm2#L43409):**

  ```lm2
  document\hdf5\hdf5\H5Iiterate(input_type input_op input_op_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5I.c:758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=ru#line-758)

  Источник: [H5I.c:737](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5I.c#L737) · [H5Ipublic.h:575](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ipublic.h#L575)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_d835e3025ea3ce09).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Inmembers`](../../docs/core_catalog/bindings/document.lm2#L43495)

  H5Inmembers() возвращает количество идентификаторов type идентификатора, указанного в `type.`.

  **Результат:** \herr_t

  SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Форма вызова [`H5Inmembers`](../../docs/core_catalog/bindings/document.lm2#L43495):**

  ```lm2
  document\hdf5\hdf5\H5Inmembers(input_type input_num_members)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5I.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=ru#line-148)

  Источник: [H5I.c:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5I.c#L135) · [H5Ipublic.h:609](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ipublic.h#L609)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_63ba381b0f479ae0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Iobject_verify`](../../docs/core_catalog/bindings/document.lm2#L46261)

  H5Iobject_verify() возвращает pointer на memory, на которую ссылается идентификатор, после проверки того, что `id` имеет type `type.`. Эта function аналогична разыменованию pointer в C с проверкой type.

  **Результат:** pointer на object, на который ссылается `id` в случае успеха, и NULL в случае неудачи.

  Успех: pointer object, отличный от NULL, связанный с указанным ID.
  Ошибка: NULL.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Iobject_verify`](../../docs/core_catalog/bindings/document.lm2#L46261):**

  ```lm2
  document\hdf5\hdf5\H5Iobject_verify(input_id input_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5I.c:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=ru#line-309)

  Источник: [H5I.c:295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5I.c#L295) · [H5Ipublic.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ipublic.h#L128)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_63182b54477d7125).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Iregister`](../../docs/core_catalog/bindings/document.lm2#L43445)

  H5Iregister() создает и возвращает новый ID для object.

  **Результат:** \hid_t{object}

  Успех: Новый object ID.
  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Iregister`](../../docs/core_catalog/bindings/document.lm2#L43445):**

  ```lm2
  document\hdf5\hdf5\H5Iregister(input_type input_object)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5I.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=ru#line-246)

  Источник: [H5I.c:235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5I.c#L235) · [H5Ipublic.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ipublic.h#L104)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_9456557d4f526d76).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Iregister_future`](../../docs/core_catalog/bindings/document.lm2#L43467)

  H5Iregister_future() создает и возвращает новый ID для object "future". Будущие object представляют собой особый тип object и представляют собой заполнитель для object, который еще не был создан или открыт. `realize_cb` будет вызываться библиотекой HDF5 для 'realize' будущего object как фактического object. Вызов H5Iobject_verify() вызовет callback `realize_cb` и в случае успешного завершения вернет фактический object, а не будущий object.

  **Результат:** \hid_t{object}

  Успех: Новый object будущего ID.
  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Iregister_future`](../../docs/core_catalog/bindings/document.lm2#L43467):**

  ```lm2
  document\hdf5\hdf5\H5Iregister_future(input_type input_object input_realize_cb input_discard_cb)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5I.c:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=ru#line-274)

  Источник: [H5I.c:263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5I.c#L263) · [H5Idevelop.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Idevelop.h#L58)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_083cf3e83a0d9e09).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Iregister_type1`](../../docs/core_catalog/bindings/document.lm2#L58668)

  H5Iregister_type1() выделяет место для нового type ID и возвращает для него идентификатор.

  **Результат:** Возвращает идентификатор type в случае успеха и отрицательный в случае неудачи.

  **Форма вызова [`H5Iregister_type1`](../../docs/core_catalog/bindings/document.lm2#L58668):**

  ```lm2
  document\hdf5\hdf5\H5Iregister_type1(input_hash_size input_reserved input_free_func)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Ideprec.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ideprec.c&lang=ru#line-85)

  Источник: [H5Ipublic.h:682](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ipublic.h#L682) · [H5Ipublic.h:717](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ipublic.h#L717)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_6b0394fd4bbfe67c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Iregister_type2`](../../docs/core_catalog/bindings/document.lm2#L58735)

  H5Iregister_type2() выделяет место для нового type ID и возвращает для него идентификатор.

  **Результат:** Возвращает идентификатор type в случае успеха и отрицательный в случае неудачи.

  Успех: Введите ID нового type.
  Ошибка: H5I_BADID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Iregister_type2`](../../docs/core_catalog/bindings/document.lm2#L58735):**

  ```lm2
  document\hdf5\hdf5\H5Iregister_type2(input_reserved input_free_func)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5I.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=ru#line-92)

  Источник: [H5I.c:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5I.c#L75) · [H5Ipublic.h:388](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ipublic.h#L388)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_3ec462f95d846561).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Iremove_verify`](../../docs/core_catalog/bindings/document.lm2#L46273)

  H5Iremove_verify() сначала проверяет, принадлежит ли `id` к `type.`. Если это так, он удаляет `id` из его type и возвращает pointer на memory, на которую он ссылается. Этот pointer — тот же pointer, который был помещен в storage функцией H5Iregister(). Если id не принадлежит type, то возвращается NULL.

  **Результат:** Возвращает pointer на memory, на которую ссылается `id` в случае успеха и NULL в случае неудачи.

  Успех: pointer на удаленный object, тот же pointer, который можно было бы найти при вызове H5I_object().
  Ошибка: NULL.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Iremove_verify`](../../docs/core_catalog/bindings/document.lm2#L46273):**

  ```lm2
  document\hdf5\hdf5\H5Iremove_verify(input_id input_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5I.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=ru#line-373)

  Источник: [H5I.c:358](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5I.c#L358) · [H5Ipublic.h:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ipublic.h#L153)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_ca7ab8b66dafe12c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Isearch`](../../docs/core_catalog/bindings/document.lm2#L43430)

  H5Isearch() выполняет поиск по заданному type ID, чтобы найти object, удовлетворяющий критериям, определенным `func.`. Если такой object найден, возвращается pointer на memory, содержащую этот object. В противном случае возвращается NULL. Для этого `func` вызывается для каждого member type `type.`. Возвращается первый member, удовлетворяющий func.

  **Результат:** Возвращает pointer на object, который удовлетворяет function поиска в случае успеха, NULL в случае неудачи.

  Успех: первый object type, для которого FUNC возвращает ненулевое значение. NULL, если FUNC вернул ноль для каждого object type.

  Ошибка: NULL.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Isearch`](../../docs/core_catalog/bindings/document.lm2#L43430):**

  ```lm2
  document\hdf5\hdf5\H5Isearch(input_type input_func input_key)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5I.c:668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=ru#line-668)

  Источник: [H5I.c:647](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5I.c#L647) · [H5Ipublic.h:532](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ipublic.h#L532)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_8fb0d860a29b4870).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Itype_exists`](../../docs/core_catalog/bindings/document.lm2#L40250)

  H5Itype_exists() определяет, зарегистрирован ли данный type идентификатора type в библиотеке.

  **Результат:** \htri_t

  правда/ложь/FAIL

  -------------------------------------------------------------------------

  **Форма вызова [`H5Itype_exists`](../../docs/core_catalog/bindings/document.lm2#L40250):**

  ```lm2
  document\hdf5\hdf5\H5Itype_exists(input_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5I.c:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=ru#line-116)

  Источник: [H5I.c:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5I.c#L105) · [H5Ipublic.h:631](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ipublic.h#L631)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_1dde3716b7c51fa0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Mclose`](../../docs/core_catalog/bindings/document.lm2#L42352)

  ------------------------------------------------------------------------- function: H5Mclose

  **Результат:** SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Форма вызова [`H5Mclose`](../../docs/core_catalog/bindings/document.lm2#L42352):**

  ```lm2
  document\hdf5\hdf5\H5Mclose(input_map_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5M.c:638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=ru#line-638)

  Источник: [H5M.c:626](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5M.c#L626) · [H5Mpublic.h:320](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Mpublic.h#L320)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_855d548ac0f15e7f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Mclose_async`](../../docs/core_catalog/bindings/document.lm2#L44926)

  ------------------------------------------------------------------------- function: H5Mclose_async

  **Результат:** SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Форма вызова [`H5Mclose_async`](../../docs/core_catalog/bindings/document.lm2#L44926):**

  ```lm2
  document\hdf5\hdf5\H5Mclose_async(input_app_file input_app_func input_app_line input_map_id input_es_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5M.c:668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=ru#line-668)

  Источник: [H5M.c:658](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5M.c#L658) · [H5Mpublic.h:344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Mpublic.h#L344)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_fbcaf8205cfc8ce1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Mcreate`](../../docs/core_catalog/bindings/document.lm2#L49705)

  H5Mcreate() создает новый object карты для хранения пар ключ-значение. datatype в файле для ключей определяется `key_type_id`, а datatype в файле для значений определяется `val_type_id.`. \p loc_id указывает местоположение для создания object карты, а \p name указывает имя ссылки на object карты относительно loc_id.

  **Результат:** \hid_t{object карты}

  Успех: object ID новой карты.

  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Mcreate`](../../docs/core_catalog/bindings/document.lm2#L49705):**

  ```lm2
  document\hdf5\hdf5\H5Mcreate(input_loc_id input_name input_key_type_id input_val_type_id input_lcpl_id input_mcpl_id input_mapl_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5M.c:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=ru#line-337)

  Источник: [H5M.c:319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5M.c#L319) · [H5Mpublic.h:219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Mpublic.h#L219)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_e85e8a13080b96c7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Mcreate_anon`](../../docs/core_catalog/bindings/document.lm2#L42245)

  ------------------------------------------------------------------------- function: H5Mcreate_anon

  **Результат:** Успех: object ID новой карты. Перед закрытием карта должна быть связана с иерархией групп, иначе она будет удалена. dataset должен быть закрыт, когда вызывающий object больше не заинтересован в нем.

  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Mcreate_anon`](../../docs/core_catalog/bindings/document.lm2#L42245):**

  ```lm2
  document\hdf5\hdf5\H5Mcreate_anon(input_loc_id input_key_type_id input_val_type_id input_mcpl_id input_mapl_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5M.c:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=ru#line-424)

  Источник: [H5M.c:400](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5M.c#L400) · [H5Mpublic.h:259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Mpublic.h#L259)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_cae17ff9b5b7b2cf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Mcreate_async`](../../docs/core_catalog/bindings/document.lm2#L44197)

  ------------------------------------------------------------------------- function: H5Mcreate_async

  **Результат:** Успех: object ID новой карты.

  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Mcreate_async`](../../docs/core_catalog/bindings/document.lm2#L44197):**

  ```lm2
  document\hdf5\hdf5\H5Mcreate_async(input_app_file input_app_func input_app_line input_loc_id input_name input_key_type_id input_val_type_id input_lcpl_id input_mcpl_id input_mapl_id input_es_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5M.c:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=ru#line-365)

  Источник: [H5M.c:353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5M.c#L353) · [H5Mpublic.h:251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Mpublic.h#L251)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_f47253dbcf873d06).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Mdelete`](../../docs/core_catalog/bindings/document.lm2#L51099)

  H5Mdelete() удаляет пару ключ-значение из object карты, указанного `map_id.` `key_mem_type_id` , указывает datatype для предоставленного ключа buffer ключей, и если он отличается от того, который использовался для создания object карты, ключ будет внутренне преобразован в datatype для object карты.

  **Результат:** \herr_t

  SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Форма вызова [`H5Mdelete`](../../docs/core_catalog/bindings/document.lm2#L51099):**

  ```lm2
  document\hdf5\hdf5\H5Mdelete(input_map_id input_key_mem_type_id input_key input_dxpl_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5M.c:1449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=ru#line-1449)

  Источник: [H5M.c:1433](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5M.c#L1433) · [H5Mpublic.h:642](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Mpublic.h#L642)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_34a5f6a08806834f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Mexists`](../../docs/core_catalog/bindings/document.lm2#L51168)

  H5Mexists() проверяет, хранится ли предоставленный ключ в object карты, указанном `map_id.`. Если `key_mem_type_id` отличается от того, который использовался для создания object карты, ключ будет внутренне преобразован в datatype для object карты для запроса.

  **Результат:** \herr_t

  SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Форма вызова [`H5Mexists`](../../docs/core_catalog/bindings/document.lm2#L51168):**

  ```lm2
  document\hdf5\hdf5\H5Mexists(input_map_id input_key_mem_type_id input_key input_exists input_dxpl_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5M.c:1222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=ru#line-1222)

  Источник: [H5M.c:1208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5M.c#L1208) · [H5Mpublic.h:527](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Mpublic.h#L527)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_0cad4ab4d91134f8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Mget`](../../docs/core_catalog/bindings/document.lm2#L51146)

  H5Mget() извлекает из object карты, указанного `map_id`, значение, связанное с предоставленным ключом `key.` `key_mem_type_id` , а `val_mem_type_id` указывает datatype для предоставленных buffer ключей и значений. Если datatype, указанный в \p key_mem_type_id, отличается от того, который использовался для создания object карты, ключ будет внутренне преобразован в datatype для object карты для запроса, и если datatype, указанный в \p val_mem_type_id, отличается от того, который использовался для создания object карты, возвращаемое значение будет преобразовано в datatype, указанный в `val_mem_type_id`, перед возвратом function.

  **Результат:** \herr_t

  SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Форма вызова [`H5Mget`](../../docs/core_catalog/bindings/document.lm2#L51146):**

  ```lm2
  document\hdf5\hdf5\H5Mget(input_map_id input_key_mem_type_id input_key input_val_mem_type_id input_value input_dxpl_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5M.c:1150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=ru#line-1150)

  Источник: [H5M.c:1130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5M.c#L1130) · [H5Mpublic.h:481](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Mpublic.h#L481)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_a0a80e63b26075ca).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Mget_access_plist`](../../docs/core_catalog/bindings/document.lm2#L42317)

  ------------------------------------------------------------------------- function: H5Mget_access_plist

  **Результат:** Успех: ID для копии списка свойств доступа к карте.  Шаблон следует освободить, вызвав H5Pclose().

  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Mget_access_plist`](../../docs/core_catalog/bindings/document.lm2#L42317):**

  ```lm2
  document\hdf5\hdf5\H5Mget_access_plist(input_map_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5M.c:867](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=ru#line-867)

  Источник: [H5M.c:850](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5M.c#L850) · [H5Mpublic.h:403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Mpublic.h#L403)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_c41499fa764b41b0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Mget_async`](../../docs/core_catalog/bindings/document.lm2#L45047)

  ------------------------------------------------------------------------- function: H5Mget_async

  **Результат:** SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Форма вызова [`H5Mget_async`](../../docs/core_catalog/bindings/document.lm2#L45047):**

  ```lm2
  document\hdf5\hdf5\H5Mget_async(input_app_file input_app_func input_app_line input_map_id input_key_mem_type_id input_key input_val_mem_type_id input_value input_dxpl_id input_es_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5M.c:1176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=ru#line-1176)

  Источник: [H5M.c:1166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5M.c#L1166) · [H5Mpublic.h:519](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Mpublic.h#L519)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_7a86bb8675709502).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Mget_count`](../../docs/core_catalog/bindings/document.lm2#L54058)

  H5Mget_count() извлекает количество пар ключ-значение, хранящихся в карте, указанной map_id.

  **Результат:** \herr_t

  **Форма вызова [`H5Mget_count`](../../docs/core_catalog/bindings/document.lm2#L54058):**

  ```lm2
  document\hdf5\hdf5\H5Mget_count(input_map_id input_count input_dxpl_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5M.c:910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=ru#line-910)

  Источник: [H5Mpublic.h:419](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Mpublic.h#L419) · [H5Mpublic.h:435](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Mpublic.h#L435)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_53553a851c4a1597).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Mget_create_plist`](../../docs/core_catalog/bindings/document.lm2#L42325)

  ------------------------------------------------------------------------- function: H5Mget_create_plist

  **Результат:** Успех: ID для копии списка свойств создания карты.  Шаблон следует освободить, вызвав H5P_close().

  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Mget_create_plist`](../../docs/core_catalog/bindings/document.lm2#L42325):**

  ```lm2
  document\hdf5\hdf5\H5Mget_create_plist(input_map_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5M.c:820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=ru#line-820)

  Источник: [H5M.c:806](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5M.c#L806) · [H5Mpublic.h:384](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Mpublic.h#L384)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_c4b7f684259ca313).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Mget_key_type`](../../docs/core_catalog/bindings/document.lm2#L42333)

  ------------------------------------------------------------------------- function: H5Mget_key_type

  **Результат:** Успех: ID для копии datatype. datatype должен быть освобожден путем вызова H5Tclose().

  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Mget_key_type`](../../docs/core_catalog/bindings/document.lm2#L42333):**

  ```lm2
  document\hdf5\hdf5\H5Mget_key_type(input_map_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5M.c:732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=ru#line-732)

  Источник: [H5M.c:718](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5M.c#L718) · [H5Mpublic.h:350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Mpublic.h#L350)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_b8ad36a230cabf7e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Mget_val_type`](../../docs/core_catalog/bindings/document.lm2#L42341)

  ------------------------------------------------------------------------- function: H5Mget_val_type

  **Результат:** Успех: ID для копии datatype. datatype должен быть освобожден путем вызова H5Tclose().

  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Mget_val_type`](../../docs/core_catalog/bindings/document.lm2#L42341):**

  ```lm2
  document\hdf5\hdf5\H5Mget_val_type(input_map_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5M.c:776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=ru#line-776)

  Источник: [H5M.c:762](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5M.c#L762) · [H5Mpublic.h:367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Mpublic.h#L367)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_6c3733dc90c1fb4e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Miterate`](../../docs/core_catalog/bindings/document.lm2#L54084)

  H5Miterate() перебирает все пары ключ-значение, хранящиеся в object карты, указанном `map_id`, выполняя callback, указанный \p op для каждой. parameter `idx` — это входной/выходной parameter, который можно использовать для перезапуска ранее прерванной итерации. В начале итерации для `idx` должно быть установлено значение 0, а для перезапуска итерации в том же месте при последующем вызове H5Miterate() `idx` должно иметь то же значение, которое было возвращено предыдущим вызовом. callback Iterate определяется следующим образом: этот H5M_iterate_t_snip parameter `key` — это buffer для ключа для этой итерации, преобразованный в datatype, указанный `key_mem_type_id.`. parameter \p op_data — это простая передача значения, передаваемого в H5Miterate(), который можно использовать для хранения определяемых приложением данных для итерации. Отрицательное return value этой function приведет к тому, что H5Miterate() выдаст ошибку, а положительное return value приведет к тому, что H5Miterate() прекратит итерацию и вернет это значение без выдачи ошибки. return value, равное нулю, позволяет продолжить итерацию.

  **Результат:** \herr_t

  Последнее значение, возвращаемое op

  -------------------------------------------------------------------------

  **Форма вызова [`H5Miterate`](../../docs/core_catalog/bindings/document.lm2#L54084):**

  ```lm2
  document\hdf5\hdf5\H5Miterate(input_map_id input_idx input_key_mem_type_id input_op input_op_data input_dxpl_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5M.c:1296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=ru#line-1296)

  Источник: [H5M.c:1264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5M.c#L1264) · [H5Mpublic.h:552](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Mpublic.h#L552)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_19e0caa2fdd17d7a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Miterate_by_name`](../../docs/core_catalog/bindings/document.lm2#L50396)

  H5Miterate_by_name() перебирает все пары ключ-значение, хранящиеся в object карты, указанном `map_id`, выполняя callback, указанный op для каждой. parameter `idx` — это входной/выходной parameter, который можно использовать для перезапуска ранее прерванной итерации. В начале итерации для `idx` должно быть установлено значение 0, а для перезапуска итерации в том же месте при последующем вызове H5Miterate() `idx` должно иметь то же значение, которое было возвращено предыдущим вызовом. callback Iterate определяется следующим образом: этот H5M_iterate_t_snip parameter `key` — это buffer для ключа для этой итерации, преобразованный в datatype, указанный `key_mem_type_id.`. parameter \p op_data — это простая передача значения, передаваемого в H5Miterate(), который можно использовать для хранения определяемых приложением данных для итерации. Отрицательное return value этой function приведет к тому, что H5Miterate() выдаст ошибку, а положительное return value приведет к тому, что H5Miterate() прекратит итерацию и вернет это значение без выдачи ошибки. return value, равное нулю, позволяет продолжить итерацию.

  **Результат:** \herr_t

  Последнее значение, возвращаемое op

  -------------------------------------------------------------------------

  **Форма вызова [`H5Miterate_by_name`](../../docs/core_catalog/bindings/document.lm2#L50396):**

  ```lm2
  document\hdf5\hdf5\H5Miterate_by_name(input_loc_id input_map_name input_idx input_key_mem_type_id input_op input_op_data input_dxpl_id input_lapl_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5M.c:1377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=ru#line-1377)

  Источник: [H5M.c:1345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5M.c#L1345) · [H5Mpublic.h:596](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Mpublic.h#L596)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_8e6fbb7576d85d28).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Mopen`](../../docs/core_catalog/bindings/document.lm2#L49355)

  H5Mopen() находит object карты, указанный `name`, в местоположении, указанном `loc_id.`. object карты должен быть закрыт с помощью H5Mclose(), когда приложение больше не заинтересовано в доступе к нему.

  **Результат:** \hid_t{object карты}

  Успех: object ID на карте.

  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Mopen`](../../docs/core_catalog/bindings/document.lm2#L49355):**

  ```lm2
  document\hdf5\hdf5\H5Mopen(input_loc_id input_name input_mapl_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5M.c:567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=ru#line-567)

  Источник: [H5M.c:551](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5M.c#L551) · [H5Mpublic.h:289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Mpublic.h#L289)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_44cf859111e0dadb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Mopen_async`](../../docs/core_catalog/bindings/document.lm2#L44548)

  ------------------------------------------------------------------------ function: H5Mopen_async

  **Результат:** Успех: object ID на карте.

  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Mopen_async`](../../docs/core_catalog/bindings/document.lm2#L44548):**

  ```lm2
  document\hdf5\hdf5\H5Mopen_async(input_app_file input_app_func input_app_line input_loc_id input_name input_mapl_id input_es_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5M.c:593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=ru#line-593)

  Источник: [H5M.c:581](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5M.c#L581) · [H5Mpublic.h:314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Mpublic.h#L314)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_1d94b7d0994b8f85).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Mput`](../../docs/core_catalog/bindings/document.lm2#L51122)

  H5Mput() добавляет пару ключ-значение к object карты, указанному \p map_id, или обновляет значение для указанного ключа, если оно было установлено ранее.

  **Результат:** \herr_t

  SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Форма вызова [`H5Mput`](../../docs/core_catalog/bindings/document.lm2#L51122):**

  ```lm2
  document\hdf5\hdf5\H5Mput(input_map_id input_key_mem_type_id input_key input_val_mem_type_id input_value input_dxpl_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5M.c:1018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=ru#line-1018)

  Источник: [H5M.c:1001](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5M.c#L1001) · [H5Mpublic.h:437](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Mpublic.h#L437)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_fec1989f7fababb0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Mput_async`](../../docs/core_catalog/bindings/document.lm2#L45080)

  ------------------------------------------------------------------------- function: H5Mput_async

  **Результат:** SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Форма вызова [`H5Mput_async`](../../docs/core_catalog/bindings/document.lm2#L45080):**

  ```lm2
  document\hdf5\hdf5\H5Mput_async(input_app_file input_app_func input_app_line input_map_id input_key_mem_type_id input_key input_val_mem_type_id input_value input_dxpl_id input_es_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5M.c:1044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=ru#line-1044)

  Источник: [H5M.c:1034](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5M.c#L1034) · [H5Mpublic.h:473](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Mpublic.h#L473)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_ced5f8e9346d6f36).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5check_version`](../../docs/core_catalog/bindings/document.lm2#L59191)

  H5check_version() проверяет, что версия библиотеки HDF5, с которой было скомпилировано приложение, как указано в переданных parameter, соответствует версии библиотеки HDF5, с которой в данный момент связано приложение.

  **Результат:** \herr_t

  **Форма вызова [`H5check_version`](../../docs/core_catalog/bindings/document.lm2#L59191):**

  ```lm2
  document\hdf5\hdf5\H5check_version(input_majnum input_minnum input_relnum)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5.c:1034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5.c&lang=ru#line-1034)

  Источник: [H5public.h:717](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5public.h#L717) · [H5public.h:766](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5public.h#L766)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_ba203ec55e9a0205).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5close`](../../docs/core_catalog/bindings/document.lm2#L58798)

  ------------------------------------------------------------------------- function: H5close

  **Результат:** Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5close`](../../docs/core_catalog/bindings/document.lm2#L58798):**

  ```lm2
  document\hdf5\hdf5\H5close()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [H5.c:1120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5.c&lang=ru#line-1120)

  Источник: [H5.c:1110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5.c#L1110) · [H5public.h:567](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5public.h#L567)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_1a0efdbe661f255a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5is_library_terminating`](../../docs/core_catalog/bindings/document.lm2#L59036)

  H5is_library_terminating() запрашивает, находится ли библиотека HDF5 в процессе завершения работы. flag `is_terminating` будет установлен в значение true только после начала завершения работы, он будет иметь значение false до инициализации библиотеки, во время инициализации библиотеки и после ее закрытия. Значение `is_terminating` не определено в случае сбоя этой процедуры.

  **Результат:** \herr_t

  **Форма вызова [`H5is_library_terminating`](../../docs/core_catalog/bindings/document.lm2#L59036):**

  ```lm2
  document\hdf5\hdf5\H5is_library_terminating(input_is_terminating)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5.c:1291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5.c&lang=ru#line-1291)

  Источник: [H5public.h:767](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5public.h#L767) · [H5public.h:782](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5public.h#L782)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_ef104d1a9c9e53c9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5is_library_threadsafe`](../../docs/core_catalog/bindings/document.lm2#L59049)

  Библиотека HDF5, хотя и не является многопоточной внутри, может быть построена с включенной функцией потокобезопасности, которая защищает внутренние structure данных с помощью mutex. В определенных обстоятельствах может быть полезно во время выполнения определить, была ли собрана связанная библиотека HDF5 с включенной функцией потокобезопасности.

  **Результат:** \herr_t

  **Форма вызова [`H5is_library_threadsafe`](../../docs/core_catalog/bindings/document.lm2#L59049):**

  ```lm2
  document\hdf5\hdf5\H5is_library_threadsafe(input_is_ts)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5.c:1257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5.c&lang=ru#line-1257)

  Источник: [H5public.h:783](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5public.h#L783) · [H5public.h:801](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5public.h#L801)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_084bde637358dcb6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

<a id="purpose-errors"></a>
## Диагностика и асинхронные события

Стек ошибок хранит подробности неудачных операций. Event set собирает асинхронные действия и позволяет дождаться их завершения, отменить их или получить сведения об ошибках.

| Аргументы | Назначение и использование |
| --- | --- |
| `name` | Имя объекта/атрибута или путь; src/dst и old/new различают исходное и новое имя. Имя задаётся относительно соответствующего loc_id. |
| `func`, `client_data`, `ctx` | Callback обхода/преобразования и передаваемое ему пользовательское состояние. Callback получает сведения о текущем объекте по своему контракту. |
| `err_stack`, `stack_id`, `msg`, `estack_id`, `direction`, `size`, `maj`, `min` | Стек ошибок, направление его обхода и сообщение с major/minor-кодами. Stream задаёт вывод диагностики, file/line — место возникновения. |
| `es_id`, `err_occurred`, `request`, `requests`, `timeout`, `num_in_progress`, `num_not_canceled` | Event set или запрос асинхронной операции; wait/cancel возвращают состояние и число ещё выполняемых/неотменённых операций. Timeout задаёт предел ожидания по API HDF5. |

- [`document\hdf5\H5EScancel`](../../docs/core_catalog/bindings/document.lm2#L54674)

  H5EScancel() пытается отменить операции в наборе событий, указанном `es_id.` H5ES_NONE . Это допустимое значение для `es_id`, но работает как неактивный.

  **Результат:** \herr_t

  **Форма вызова [`H5EScancel`](../../docs/core_catalog/bindings/document.lm2#L54674):**

  ```lm2
  document\hdf5\hdf5\H5EScancel(input_es_id input_num_not_canceled input_err_occurred)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5ES.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ES.c&lang=ru#line-327)

  Источник: [H5ESpublic.h:200](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5ESpublic.h#L200) · [H5ESpublic.h:216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5ESpublic.h#L216)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_a3032c8bb3383add).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5ESclose`](../../docs/core_catalog/bindings/document.lm2#L41915)

  ------------------------------------------------------------------------- function: H5ESclose

  **Результат:** SUCCEED / FAIL

  -------------------------------------------------------------------------

  **Форма вызова [`H5ESclose`](../../docs/core_catalog/bindings/document.lm2#L41915):**

  ```lm2
  document\hdf5\hdf5\H5ESclose(input_es_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5ES.c:609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ES.c&lang=ru#line-609)

  Источник: [H5ES.c:595](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5ES.c#L595) · [H5ESpublic.h:372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5ESpublic.h#L372)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_9d6e92d439a6495b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5EScreate`](../../docs/core_catalog/bindings/document.lm2#L58833)

  ------------------------------------------------------------------------- function: H5EScreate

  **Результат:** Успех: ID для набора событий.
  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5EScreate`](../../docs/core_catalog/bindings/document.lm2#L58833):**

  ```lm2
  document\hdf5\hdf5\H5EScreate()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [H5ES.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ES.c&lang=ru#line-80)

  Источник: [H5ES.c:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5ES.c#L69) · [H5ESpublic.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5ESpublic.h#L152)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_1e7658a2dadf8254).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5ESfree_err_info`](../../docs/core_catalog/bindings/document.lm2#L58579)

  ------------------------------------------------------------------------- function: H5ESfree_err_info

  **Результат:** \herr_t

  SUCCEED / FAIL

  -------------------------------------------------------------------------

  **Форма вызова [`H5ESfree_err_info`](../../docs/core_catalog/bindings/document.lm2#L58579):**

  ```lm2
  document\hdf5\hdf5\H5ESfree_err_info(input_num_err_info input_err_info)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5ES.c:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ES.c&lang=ru#line-486)

  Источник: [H5ES.c:476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5ES.c#L476) · [H5ESpublic.h:318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5ESpublic.h#L318)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_ff1e6d93ff6246ca).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5ESget_count`](../../docs/core_catalog/bindings/document.lm2#L54579)

  H5ESget_count() извлекает количество событий в наборе событий, указанном `es_id.`.

  **Результат:** \herr_t

  **Форма вызова [`H5ESget_count`](../../docs/core_catalog/bindings/document.lm2#L54579):**

  ```lm2
  document\hdf5\hdf5\H5ESget_count(input_es_id input_count)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5ES.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ES.c&lang=ru#line-148)

  Источник: [H5ESpublic.h:218](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5ESpublic.h#L218) · [H5ESpublic.h:233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5ESpublic.h#L233)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_5b4596ea4272cecb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5ESget_err_count`](../../docs/core_catalog/bindings/document.lm2#L54592)

  H5ESget_err_count() извлекает количество неудачных операций в наборе событий, указанном `es_id.`.

  **Результат:** \herr_t

  **Форма вызова [`H5ESget_err_count`](../../docs/core_catalog/bindings/document.lm2#L54592):**

  ```lm2
  document\hdf5\hdf5\H5ESget_err_count(input_es_id input_num_errs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5ES.c:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ES.c&lang=ru#line-404)

  Источник: [H5ESpublic.h:274](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5ESpublic.h#L274) · [H5ESpublic.h:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5ESpublic.h#L292)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_e51a68d38c2d3cc1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5ESget_err_info`](../../docs/core_catalog/bindings/document.lm2#L55498)

  H5ESget_err_info() извлекает информацию о неудачных операциях в наборе событий, указанном `es_id.`. string, полученные для каждой информации об ошибке, должны быть освобождены путем вызова H5free_memory().

  **Результат:** \herr_t

  **Форма вызова [`H5ESget_err_info`](../../docs/core_catalog/bindings/document.lm2#L55498):**

  ```lm2
  document\hdf5\hdf5\H5ESget_err_info(input_es_id input_num_err_info input_err_info input_err_cleared)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5ES.c:446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ES.c&lang=ru#line-446)

  Источник: [H5ESpublic.h:294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5ESpublic.h#L294) · [H5ESpublic.h:316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5ESpublic.h#L316)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_1fb746707012d8a4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5ESget_err_status`](../../docs/core_catalog/bindings/document.lm2#L54206)

  H5ESget_err_status() проверяет, произошел ли сбой при выполнении набора событий, указанного es_id.

  **Результат:** \herr_t

  **Форма вызова [`H5ESget_err_status`](../../docs/core_catalog/bindings/document.lm2#L54206):**

  ```lm2
  document\hdf5\hdf5\H5ESget_err_status(input_es_id input_err_occurred)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5ES.c:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ES.c&lang=ru#line-366)

  Источник: [H5ESpublic.h:256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5ESpublic.h#L256) · [H5ESpublic.h:272](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5ESpublic.h#L272)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_875fbddd740ad7aa).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5ESget_op_counter`](../../docs/core_catalog/bindings/document.lm2#L55128)

  H5ESget_op_counter() извлекает текущее совокупное количество операций с набором событий с момента создания набора событий `es_id.`.

  **Результат:** \herr_t

  **Форма вызова [`H5ESget_op_counter`](../../docs/core_catalog/bindings/document.lm2#L55128):**

  ```lm2
  document\hdf5\hdf5\H5ESget_op_counter(input_es_id input_counter)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5ES.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ES.c&lang=ru#line-188)

  Источник: [H5ESpublic.h:235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5ESpublic.h#L235) · [H5ESpublic.h:254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5ESpublic.h#L254)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_a99c63ee7780723d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5ESget_requests`](../../docs/core_catalog/bindings/document.lm2#L47153)

  **Форма вызова [`H5ESget_requests`](../../docs/core_catalog/bindings/document.lm2#L47153):**

  ```lm2
  document\hdf5\hdf5\H5ESget_requests(input_es_id input_order input_connector_ids input_requests input_array_len input_count)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5ES.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ES.c&lang=ru#line-235)

  Источник: [H5ESdevelop.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5ESdevelop.h#L45)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_f8d6135dab601960).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5ESinsert_request`](../../docs/core_catalog/bindings/document.lm2#L51358)

  ------------------------------------------------------------------------- function: H5ESinsert_request

  **Результат:** SUCCEED / FAIL

  -------------------------------------------------------------------------

  **Форма вызова [`H5ESinsert_request`](../../docs/core_catalog/bindings/document.lm2#L51358):**

  ```lm2
  document\hdf5\hdf5\H5ESinsert_request(input_es_id input_connector_id input_request)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5ES.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ES.c&lang=ru#line-112)

  Источник: [H5ES.c:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5ES.c#L99) · [H5ESdevelop.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5ESdevelop.h#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_8cc2793685d387c8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5ESregister_complete_func`](../../docs/core_catalog/bindings/document.lm2#L45917)

  Для каждого набора событий можно зарегистрировать только один полный callback. Регистрация нового callback заменит существующий. H5ES_NONE является допустимым значением для 'es_id', но работает как неактивный

  **Результат:** \herr_t

  SUCCEED / FAIL

  -------------------------------------------------------------------------

  **Форма вызова [`H5ESregister_complete_func`](../../docs/core_catalog/bindings/document.lm2#L45917):**

  ```lm2
  document\hdf5\hdf5\H5ESregister_complete_func(input_es_id input_func input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5ES.c:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ES.c&lang=ru#line-570)

  Источник: [H5ES.c:554](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5ES.c#L554) · [H5ESpublic.h:352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5ESpublic.h#L352)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_09b5a8363d28c129).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5ESregister_insert_func`](../../docs/core_catalog/bindings/document.lm2#L45934)

  Для каждого набора событий можно зарегистрировать только один callback вставки. Регистрация нового callback заменит существующий. H5ES_NONE является допустимым значением для 'es_id', но работает как неактивный

  **Результат:** \herr_t

  SUCCEED / FAIL

  -------------------------------------------------------------------------

  **Форма вызова [`H5ESregister_insert_func`](../../docs/core_catalog/bindings/document.lm2#L45934):**

  ```lm2
  document\hdf5\hdf5\H5ESregister_insert_func(input_es_id input_func input_ctx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5ES.c:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ES.c&lang=ru#line-529)

  Источник: [H5ES.c:513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5ES.c#L513) · [H5ESpublic.h:332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5ESpublic.h#L332)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_6e2fbe47efb49f4f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5ESwait`](../../docs/core_catalog/bindings/document.lm2#L56248)

  H5ESwait() ожидает операций в наборе событий `es_id` для ожидания с `timeout.`

  **Результат:** \herr_t

  **Форма вызова [`H5ESwait`](../../docs/core_catalog/bindings/document.lm2#L56248):**

  ```lm2
  document\hdf5\hdf5\H5ESwait(input_es_id input_timeout input_num_in_progress input_err_occurred)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5ES.c:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ES.c&lang=ru#line-288)

  Источник: [H5ESpublic.h:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5ESpublic.h#L167) · [H5ESpublic.h:198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5ESpublic.h#L198)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_96c7133f8f137bfc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Eappend_stack`](../../docs/core_catalog/bindings/document.lm2#L51326)

  ------------------------------------------------------------------------- H5Eappend_stack() добавляет сообщения из stack ошибок src_stack_id в stack ошибок `dst_stack_id.`. Если `close_source_stack` равен `true`, исходный stack ошибок будет закрыт.

  **Результат:** \herr_t

  Неотрицательное значение в случае успеха/Отрицательное в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Eappend_stack`](../../docs/core_catalog/bindings/document.lm2#L51326):**

  ```lm2
  document\hdf5\hdf5\H5Eappend_stack(input_dst_stack_id input_src_stack_id input_close_source_stack)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5E.c:895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=ru#line-895)

  Источник: [H5E.c:884](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5E.c#L884) · [H5Epublic.h:298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Epublic.h#L298)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_dc4ae73947c38550).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Eauto_is_v2`](../../docs/core_catalog/bindings/document.lm2#L54877)

  ------------------------------------------------------------------------- H5Eauto_is_v2() определяет, соответствует ли function автоматического сообщения об ошибках для stack ошибок #H5E_auto2_t `typedef`  или #H5E_auto1_t `typedef.`

  **Результат:** \herr_t

  Неотрицательное значение в случае успеха/Отрицательное в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Eauto_is_v2`](../../docs/core_catalog/bindings/document.lm2#L54877):**

  ```lm2
  document\hdf5\hdf5\H5Eauto_is_v2(input_err_stack input_is_stack)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5E.c:852](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=ru#line-852)

  Источник: [H5E.c:839](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5E.c#L839) · [H5Epublic.h:665](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Epublic.h#L665)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_2d2e1f370f0af7f5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Eclear1`](../../docs/core_catalog/bindings/document.lm2#L58790)

  ------------------------------------------------------------------------- function: H5Eclear1

  **Результат:** Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Eclear1`](../../docs/core_catalog/bindings/document.lm2#L58790):**

  ```lm2
  document\hdf5\hdf5\H5Eclear1()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [H5Edeprec.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Edeprec.c&lang=ru#line-252)

  Источник: [H5Edeprec.c:241](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Edeprec.c#L241) · [H5Epublic.h:807](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Epublic.h#L807)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_c618efaa642ded3d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Eclear2`](../../docs/core_catalog/bindings/document.lm2#L41892)

  -------------------------------------------------------------------------- err_stack имеет значение #H5E_DEFAULT, stack ошибок для текущего thread.

  **Результат:** Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Eclear2`](../../docs/core_catalog/bindings/document.lm2#L41892):**

  ```lm2
  document\hdf5\hdf5\H5Eclear2(input_err_stack)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5E.c:625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=ru#line-625)

  Источник: [H5E.c:615](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5E.c#L615) · [H5Epublic.h:642](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Epublic.h#L642)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_9244d063926f5c72).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Eclose_msg`](../../docs/core_catalog/bindings/document.lm2#L41867)

  -------------------------------------------------------------------------- H5Eclose_msg() закрывает идентификатор сообщения об ошибке, который может быть как основным, так и второстепенным сообщением.

  **Результат:** \herr_t

  SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Форма вызова [`H5Eclose_msg`](../../docs/core_catalog/bindings/document.lm2#L41867):**

  ```lm2
  document\hdf5\hdf5\H5Eclose_msg(input_err_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5E.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=ru#line-200)

  Источник: [H5E.c:190](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5E.c#L190) · [H5Epublic.h:233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Epublic.h#L233)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_ac3260f9a4058eb7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Eclose_stack`](../../docs/core_catalog/bindings/document.lm2#L42897)

  ------------------------------------------------------------------------- function: H5Eclose_stack

  **Результат:** Неотрицательное значение в случае успеха/Отрицательное в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Eclose_stack`](../../docs/core_catalog/bindings/document.lm2#L42897):**

  ```lm2
  document\hdf5\hdf5\H5Eclose_stack(input_stack_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5E.c:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=ru#line-402)

  Источник: [H5E.c:392](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5E.c#L392) · [H5Epublic.h:398](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Epublic.h#L398)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_27bc49926deab216).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ecreate_msg`](../../docs/core_catalog/bindings/document.lm2#L45993)

  -------------------------------------------------------------------------- H5Ecreate_msg() добавляет сообщение об ошибке в class ошибок, определенный клиентской библиотекой или прикладной программой. Сообщение об ошибке может быть как серьезным, так и второстепенным, как указано в parameter `msg_type.`.

  **Результат:** Ошибка ID (успех), H5I_INVALID_HID (неудача)

  Успех: ошибка ID.
  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Ecreate_msg`](../../docs/core_catalog/bindings/document.lm2#L45993):**

  ```lm2
  document\hdf5\hdf5\H5Ecreate_msg(input_cls input_msg_type input_msg)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5E.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=ru#line-229)

  Источник: [H5E.c:218](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5E.c#L218) · [H5Epublic.h:248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Epublic.h#L248)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_edb7a5d3b687e64f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ecreate_stack`](../../docs/core_catalog/bindings/document.lm2#L58841)

  ------------------------------------------------------------------------- function: H5Ecreate_stack

  **Результат:** Успех: stack ошибок ID.
  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Ecreate_stack`](../../docs/core_catalog/bindings/document.lm2#L58841):**

  ```lm2
  document\hdf5\hdf5\H5Ecreate_stack()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [H5E.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=ru#line-300)

  Источник: [H5E.c:289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5E.c#L289) · [H5Epublic.h:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Epublic.h#L283)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_1908d68f9f877362).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Eget_auto1`](../../docs/core_catalog/bindings/document.lm2#L56717)

  -------------------------------------------------------------------------- H5Eget_auto1() возвращает текущие настройки function автоматического обхода stack ошибок `func` и ее данные client_data. Один или оба argument могут быть `NULL`, и в этом случае значение не возвращается.

  **Результат:** \herr_t

  **Форма вызова [`H5Eget_auto1`](../../docs/core_catalog/bindings/document.lm2#L56717):**

  ```lm2
  document\hdf5\hdf5\H5Eget_auto1(input_func input_client_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Edeprec.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Edeprec.c&lang=ru#line-349)

  Источник: [H5Epublic.h:808](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Epublic.h#L808) · [H5Epublic.h:853](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Epublic.h#L853)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_bd68fd34e273e400).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Eget_auto2`](../../docs/core_catalog/bindings/document.lm2#L52618)

  ------------------------------------------------------------------------- H5Eget_auto2() возвращает настройки function автоматического обхода stack ошибок `func` и ее данные `client_data`, которые связаны со stack ошибок, указанным `estack_id.`.

  **Результат:** \herr_t

  **Форма вызова [`H5Eget_auto2`](../../docs/core_catalog/bindings/document.lm2#L52618):**

  ```lm2
  document\hdf5\hdf5\H5Eget_auto2(input_estack_id input_func input_client_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5E.c:736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=ru#line-736)

  Источник: [H5Epublic.h:563](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Epublic.h#L563) · [H5Epublic.h:605](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Epublic.h#L605)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_2f76230a9ef96c97).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Eget_class_name`](../../docs/core_catalog/bindings/document.lm2#L53411)

  -------------------------------------------------------------------------- H5Eget_class_name() извлекает имя class ошибки, указанное идентификатором class. Если для имени \p передается pointer, отличный от NULL, и `size` больше нуля, возвращается имя class `size` long. Также возвращается длина имени class ошибки.

  **Результат:** Возвращает неотрицательное значение в случае успеха; в противном случае возвращает отрицательное значение.

  **Форма вызова [`H5Eget_class_name`](../../docs/core_catalog/bindings/document.lm2#L53411):**

  ```lm2
  document\hdf5\hdf5\H5Eget_class_name(input_class_id input_name input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5E.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=ru#line-171)

  Источник: [H5Epublic.h:399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Epublic.h#L399) · [H5Epublic.h:423](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Epublic.h#L423)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_0f44f9a314fd5975).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Eget_current_stack`](../../docs/core_catalog/bindings/document.lm2#L58849)

  ------------------------------------------------------------------------- function: H5Eget_current_stack

  **Результат:** Успех: stack ошибок ID.
  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Eget_current_stack`](../../docs/core_catalog/bindings/document.lm2#L58849):**

  ```lm2
  document\hdf5\hdf5\H5Eget_current_stack()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [H5E.c:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=ru#line-334)

  Источник: [H5E.c:322](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5E.c#L322) · [H5Epublic.h:297](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Epublic.h#L297)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_6716eecc04e1b88c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Eget_major`](../../docs/core_catalog/bindings/document.lm2#L39728)

  -------------------------------------------------------------------------- H5Eget_major() возвращает постоянную string символов, описывающую ошибку, учитывая номер основной ошибки.

  **Результат:** pointer на сообщение (успех) или NULL (неудача).

  Успех: pointer на сообщение
  Ошибка: NULL.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Eget_major`](../../docs/core_catalog/bindings/document.lm2#L39728):**

  ```lm2
  document\hdf5\hdf5\H5Eget_major(input_maj)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Edeprec.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Edeprec.c&lang=ru#line-80)

  Источник: [H5Edeprec.c:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Edeprec.c#L69) · [H5Epublic.h:978](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Epublic.h#L978)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_e5e11135b937aeff).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Eget_minor`](../../docs/core_catalog/bindings/document.lm2#L39752)

  -------------------------------------------------------------------------- H5Eget_minor() возвращает постоянную string символов, описывающую ошибку, учитывая второстепенный номер ошибки.

  **Результат:** pointer на сообщение (успех) или NULL (неудача).

  Успех: pointer на сообщение
  Ошибка: NULL.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Eget_minor`](../../docs/core_catalog/bindings/document.lm2#L39752):**

  ```lm2
  document\hdf5\hdf5\H5Eget_minor(input_min)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Edeprec.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Edeprec.c&lang=ru#line-128)

  Источник: [H5Edeprec.c:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Edeprec.c#L117) · [H5Epublic.h:1001](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Epublic.h#L1001)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_9a01afafcca0d95c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Eget_msg`](../../docs/core_catalog/bindings/document.lm2#L52639)

  -------------------------------------------------------------------------- H5Eget_msg() извлекает сообщение об ошибке, включая его длину и type. Сообщение об ошибке определяется `msg_id.`. Пользователь несет ответственность за передачу достаточного буферного пространства для сообщения. Если `msg` не NULL и `size` больше нуля, возвращается сообщение об ошибке `size` long. Также возвращается длина сообщения. Если NULL передается как `msg`, возвращается только длина и type сообщения. Если return value равно нулю, это означает, что сообщения нет.

  **Результат:** Возвращает размер сообщения об ошибке в byte в случае успеха; в противном случае возвращает отрицательное значение.

  **Форма вызова [`H5Eget_msg`](../../docs/core_catalog/bindings/document.lm2#L52639):**

  ```lm2
  document\hdf5\hdf5\H5Eget_msg(input_msg_id input_type input_msg input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5E.c:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=ru#line-270)

  Источник: [H5Epublic.h:687](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Epublic.h#L687) · [H5Epublic.h:712](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Epublic.h#L712)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_a6f38fa86ab5bb80).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Eget_num`](../../docs/core_catalog/bindings/document.lm2#L41904)

  ------------------------------------------------------------------------- function: H5Eget_num

  **Результат:** Успех: количество ошибок
  Ошибка: -1

  -------------------------------------------------------------------------

  **Форма вызова [`H5Eget_num`](../../docs/core_catalog/bindings/document.lm2#L41904):**

  ```lm2
  document\hdf5\hdf5\H5Eget_num(input_error_stack_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5E.c:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=ru#line-436)

  Источник: [H5E.c:425](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5E.c#L425) · [H5Epublic.h:729](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Epublic.h#L729)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_0c78f8eda4e94572).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Eis_paused`](../../docs/core_catalog/bindings/document.lm2#L54385)

  ------------------------------------------------------------------------- H5Eis_paused() можно использовать в коннекторах HDF5 VOL  и других динамически загружаемых компонентах, чтобы проверить, не приостановила ли библиотека HDF5 или другой компонент отправку ошибки в stack ошибок по умолчанию или в stack приложения.

  **Результат:** \herr_t

  Неотрицательное значение в случае успеха/Отрицательное в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Eis_paused`](../../docs/core_catalog/bindings/document.lm2#L54385):**

  ```lm2
  document\hdf5\hdf5\H5Eis_paused(input_stack_id input_is_paused)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5E.c:934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=ru#line-934)

  Источник: [H5E.c:924](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5E.c#L924) · [H5Epublic.h:318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Epublic.h#L318)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_57092c7540f55d44).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Epause_stack`](../../docs/core_catalog/bindings/document.lm2#L42905)

  ------------------------------------------------------------------------- function: H5Epause_stack

  **Результат:** Неотрицательное значение в случае успеха/Отрицательное в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Epause_stack`](../../docs/core_catalog/bindings/document.lm2#L42905):**

  ```lm2
  document\hdf5\hdf5\H5Epause_stack(input_stack_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5E.c:977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=ru#line-977)

  Источник: [H5E.c:967](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5E.c#L967) · [H5Epublic.h:364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Epublic.h#L364)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_dede052fca256741).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Epop`](../../docs/core_catalog/bindings/document.lm2#L55355)

  ------------------------------------------------------------------------- H5Epop() удаляет количество record об ошибках, указанное в `count`, из верхней части stack ошибок, указанного `err_stack` (включая основные, второстепенные сообщения и описание). Количество сообщений об ошибках, которые необходимо удалить, определяется `count.`.

  **Результат:** \herr_t

  Неотрицательное значение в случае успеха/Отрицательное в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Epop`](../../docs/core_catalog/bindings/document.lm2#L55355):**

  ```lm2
  document\hdf5\hdf5\H5Epop(input_err_stack input_count)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5E.c:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=ru#line-476)

  Источник: [H5E.c:466](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5E.c#L466) · [H5Epublic.h:477](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Epublic.h#L477)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_5ace43a7cd5f79a3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Eprint1`](../../docs/core_catalog/bindings/document.lm2#L58911)

  ------------------------------------------------------------------------- H5Eprint1() печатает stack ошибок для текущего потока в указанном потоке, `stream.` Даже если stack ошибок пуст, будет напечатано однострочное сообщение следующего вида: H5Eprint1() — это удобная function для H5Ewalk1() с function, которая печатает сообщения об ошибках. Пользователям рекомендуется писать свои собственные, более конкретные обработчики ошибок.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Пример из документации:**

  ```unparsed
           HDF5-DIAG: Error detected in thread 0.
  ```

  Пример из документации закреплённой версии исходников; здесь не запускался.

  **Форма вызова [`H5Eprint1`](../../docs/core_catalog/bindings/document.lm2#L58911):**

  ```lm2
  document\hdf5\hdf5\H5Eprint1(input_stream)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Edeprec.c:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Edeprec.c&lang=ru#line-281)

  Источник: [H5Edeprec.c:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Edeprec.c#L267) · [H5Epublic.h:884](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Epublic.h#L884)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_85542c68bf735099).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Eprint2`](../../docs/core_catalog/bindings/document.lm2#L52380)

  ---------------------------------------------------------- H5Eprint2() печатает stack ошибок, указанный `err_stack`, в указанном stream, `stream.`. Даже если stack ошибок пуст, будет напечатано однострочное сообщение следующего вида:

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Пример из документации:**

  ```unparsed
           HDF5-DIAG: Error detected in HDF5 library version: 1.5.62 thread 0.
  ```

  Пример из документации закреплённой версии исходников; здесь не запускался.

  **Форма вызова [`H5Eprint2`](../../docs/core_catalog/bindings/document.lm2#L52380):**

  ```lm2
  document\hdf5\hdf5\H5Eprint2(input_err_stack input_stream)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5E.c:665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=ru#line-665)

  Источник: [H5E.c:652](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5E.c#L652) · [H5Epublic.h:496](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Epublic.h#L496)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_991c456400fb431b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Epush1`](../../docs/core_catalog/bindings/document.lm2#L43710)

  ------------------------------------------------------------------------- H5Epush1() помещает новую record об ошибке в stack ошибок для текущего thread.\n Ошибка имеет старшие и младшие номера `maj_num` и `min_num`, function `func`, в которой обнаружена ошибка, имя файла `file`, в котором обнаружена ошибка, строку `line` в этом файле и строка описания ошибки `str.`\n Имя function, имя файла и строки описания ошибки должны быть выделены статически.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Epush1`](../../docs/core_catalog/bindings/document.lm2#L43710):**

  ```lm2
  document\hdf5\hdf5\H5Epush1(input_file input_func input_line input_maj input_min input_str)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Edeprec.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Edeprec.c&lang=ru#line-183)

  Источник: [H5Edeprec.c:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Edeprec.c#L165) · [H5Epublic.h:854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Epublic.h#L854)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_1a82c77303b218e4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Epush2`](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_3b513c4d16c9b10b)

  ------------------------------------------------------------------------- H5Epush2() помещает новую record об ошибке в stack ошибок, указанный `err_stack.`\n record об ошибке содержит идентификатор class ошибки `cls_id`, основные и второстепенные идентификаторы сообщений `maj_id` и `min_id`, имя function `func`, где была обнаружена ошибка, имя файла \p файла и номер строки `line` в файле, в котором была обнаружена ошибка, и описание ошибки `msg.`\n Основные и второстепенные ошибки должны относиться к одному и тому же class ошибок.\n Имя function, имя файла и строки описания ошибки должны быть выделены статически.\n msg может быть строкой управления format с дополнительными argument. Этот способ добавления дополнительных argument аналогичен системным function и function C printf() и fprintf().

  **Результат:** \herr_t

  **Форма вызова `H5Epush2`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  **Реализация C:** [H5E.c:530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=ru#line-530)

  Источник: [H5Epublic.h:442](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Epublic.h#L442) · [H5Epublic.h:475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Epublic.h#L475)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_3b513c4d16c9b10b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Eregister_class`](../../docs/core_catalog/bindings/document.lm2#L41326)

  ------------------------------------------------------------------------- H5Eregister_class() регистрирует клиентскую библиотеку или прикладную программу в ошибке HDF5 API, чтобы клиентская библиотека или прикладная программа могли сообщать об ошибках вместе с библиотекой HDF5. Он получает идентификатор этого class ошибок для дальнейших операций с ошибками. Имя библиотеки и номер версии будут распечатаны в сообщении об ошибке в качестве преамбулы.

  **Результат:** Возвращает идентификатор class в случае успеха; в противном случае возвращается H5I_INVALID_ID.

  Успех: ID для class ошибки.
  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Eregister_class`](../../docs/core_catalog/bindings/document.lm2#L41326):**

  ```lm2
  document\hdf5\hdf5\H5Eregister_class(input_cls_name input_lib_name input_version)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5E.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=ru#line-106)

  Источник: [H5E.c:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5E.c#L95) · [H5Epublic.h:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Epublic.h#L195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_2d892d0f2800e2a4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Eresume_stack`](../../docs/core_catalog/bindings/document.lm2#L42913)

  ------------------------------------------------------------------------- function: H5Eresume_stack

  **Результат:** Неотрицательное значение в случае успеха/Отрицательное в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Eresume_stack`](../../docs/core_catalog/bindings/document.lm2#L42913):**

  ```lm2
  document\hdf5\hdf5\H5Eresume_stack(input_stack_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5E.c:1011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=ru#line-1011)

  Источник: [H5E.c:1001](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5E.c#L1001) · [H5Epublic.h:382](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Epublic.h#L382)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_3718dc40a2b422e5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Eset_auto1`](../../docs/core_catalog/bindings/document.lm2#L43372)

  -------------------------------------------------------------------------- H5Eset_auto1() включает или выключает автоматическую печать ошибок. При включении (ненулевой pointer `func`) любая function API, возвращающая индикацию ошибки, сначала вызывает `func`, передавая ей \p client_data в качестве argument.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Eset_auto1`](../../docs/core_catalog/bindings/document.lm2#L43372):**

  ```lm2
  document\hdf5\hdf5\H5Eset_auto1(input_func input_client_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Edeprec.c:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Edeprec.c&lang=ru#line-397)

  Источник: [H5Edeprec.c:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Edeprec.c#L376) · [H5Epublic.h:910](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Epublic.h#L910)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_9c59fd5e807ff63b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Eset_auto2`](../../docs/core_catalog/bindings/document.lm2#L45953)

  ------------------------------------------------------------------------- H5Eset_auto2() включает или выключает автоматическую печать ошибок для stack ошибок, указанного с помощью `estack_id.`. Значение `estack_id` #H5E_DEFAULT указывает текущий stack.

  **Результат:** \herr_t

  Неотрицательное значение в случае успеха/Отрицательное в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Eset_auto2`](../../docs/core_catalog/bindings/document.lm2#L45953):**

  ```lm2
  document\hdf5\hdf5\H5Eset_auto2(input_estack_id input_func input_client_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5E.c:794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=ru#line-794)

  Источник: [H5E.c:774](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5E.c#L774) · [H5Epublic.h:606](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Epublic.h#L606)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_7b2c31d298062100).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Eset_current_stack`](../../docs/core_catalog/bindings/document.lm2#L41879)

  ------------------------------------------------------------------------- function: H5Eset_current_stack

  **Результат:** Неотрицательное значение в случае успеха/Отрицательное в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Eset_current_stack`](../../docs/core_catalog/bindings/document.lm2#L41879):**

  ```lm2
  document\hdf5\hdf5\H5Eset_current_stack(input_err_stack_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5E.c:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=ru#line-365)

  Источник: [H5E.c:354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5E.c#L354) · [H5Epublic.h:441](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Epublic.h#L441)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_bc9dfb6ff6024d5d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Eunregister_class`](../../docs/core_catalog/bindings/document.lm2#L41645)

  -------------------------------------------------------------------------- H5Eunregister_class() удаляет class ошибок, указанный \p class_id. Все крупные и мелкие ошибки в этом class также будут закрыты.

  **Результат:** \herr_t

  Неотрицательное значение в случае успеха/Отрицательное в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Eunregister_class`](../../docs/core_catalog/bindings/document.lm2#L41645):**

  ```lm2
  document\hdf5\hdf5\H5Eunregister_class(input_class_id)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5E.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=ru#line-139)

  Источник: [H5E.c:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5E.c#L129) · [H5Epublic.h:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Epublic.h#L217)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_105033282fde96ed).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ewalk1`](../../docs/core_catalog/bindings/document.lm2#L43390)

  ---------------------------------------------------------- H5Ewalk1() просматривает stack ошибок текущего thread и вызывает function, указанную в `func`, для каждой ошибки на этом пути.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Ewalk1`](../../docs/core_catalog/bindings/document.lm2#L43390):**

  ```lm2
  document\hdf5\hdf5\H5Ewalk1(input_direction input_func input_client_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5Edeprec.c:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Edeprec.c&lang=ru#line-313)

  Источник: [H5Edeprec.c:301](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Edeprec.c#L301) · [H5Epublic.h:943](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Epublic.h#L943)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_667e1287bccab41c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ewalk2`](../../docs/core_catalog/bindings/document.lm2#L45974)

  ---------------------------------------------------------- H5Ewalk2() просматривает stack ошибок, указанный err_stack для текущего thread, и вызывает function, указанную в `func`, для каждой ошибки на этом пути.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Ewalk2`](../../docs/core_catalog/bindings/document.lm2#L45974):**

  ```lm2
  document\hdf5\hdf5\H5Ewalk2(input_err_stack input_direction input_func input_client_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [H5E.c:691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=ru#line-691)

  Источник: [H5E.c:680](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5E.c#L680) · [H5Epublic.h:527](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Epublic.h#L527)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_1810cc695dbe8fce).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

[Все группы операторов](../operators.ru.md)
