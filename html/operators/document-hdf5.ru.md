# Иерархические научные данные

Иерархические научные данные — библиотека HDF5.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\hdf5`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| HDF5 | [Справка](../../docs/core_catalog/bindings/scientific_formats_hdf5.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L40337) | Чтение и запись иерархических наборов данных, многомерных массивов и метаданных. |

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

- [`document\hdf5\H5Sclose`](../../docs/core_catalog/bindings/document.lm2#L43793)

  Подпрограмма 1.4.0 Fortran, представленная в этом выпуске.

  **Результат:** Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Sclose`](../../docs/core_catalog/bindings/document.lm2#L43793):**

  ```lm2
  document\hdf5\hdf5\H5Sclose(input_space_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5Sclose

  Цель: Освободить доступ к object dataspace.

  с: 1.0.0

  </details>

  **Реализация C:** [H5S.c:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5S.c&lang=ru#line-474)

  Источник: [H5S.c:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5S.c&lang=ru#line-464) · [H5Spublic.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=ru#line-174) · [Адаптер LMX: document.lm2:43785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-43785)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_78d990f6eeb33c54).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Scombine_hyperslab`](../../docs/core_catalog/bindings/document.lm2#L47362)

  H5Scombine_hyperslab() объединяет выбор гиперслоя, заданный `start`, `stride`, `count`  и `block`, с текущим выбором для dataspace `space_id`, создавая новое dataspace для возврата сгенерированного выбора. Если текущий выбор не является гиперплитой, он освобождается, и переданные parameter гиперплиты объединяются с гиперплитой #H5S_SEL_ALL (т. е. выделением, составляющим весь текущий экстент). Если `stride` или блок — NULL, то ему будет присвоено значение `1.`.

  **Результат:** \hid_t{dataspace}

  **Форма вызова [`H5Scombine_hyperslab`](../../docs/core_catalog/bindings/document.lm2#L47362):**

  ```lm2
  document\hdf5\hdf5\H5Scombine_hyperslab(input_space_id input_op input_start input_stride input_count input_block)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Допустимые operator см. в H5Sselect_hyperslab() (`op`).

  --------------------------------------------------------------------------
  Имя
  H5Scombine_hyperslab
   Цель). Укажите гиперплиту для объединения с текущим выбором гиперплиты и возвратите новое dataspace с объединенным выбором в качестве выбора в новом dataspace.

  Использование
  hid_t H5Scombine_hyperslab(dsid, op, start, stride, count, block) hid_t dsid;             IN: dataspace ID выбора для использования H5S_seloper_t op;       IN: операция, выполняемая с текущим выбором.
  const hsize_t *start;        IN: offset начала гиперплиты const hsize_t *stride;       IN: stride hyperslab.
  const hsize_t *count;        IN: Количество блоков, включенных в гиперплиту const hsize_t *block;        IN: Размер блока в гиперслое. Возвращаемое значение dataspace ID в случае успеха / H5I_INVALID_HID в случае описания ошибки.

  Сочетает выбор гиперслоя с текущим выбором для dataspace.
  создание нового dataspace для возврата сгенерированного выбора. Если текущий выбор не является гиперплитой, он освобождается, и переданные parameter гиперплиты объединяются с гиперплитой H5S_SEL_ALL (т. е. выборкой, составляющей весь текущий экстент). Если STRIDE или BLOCK — NULL, для всех их элементов предполагается значение '1'.

  Глобальные переменные
  , ошибок, примеров предположений, Журнал изменений.
  --------------------------------------------------------------------------

  с: 1.10.6

  </details>

  **Реализация C:** [H5Shyper.c:10667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Shyper.c&lang=ru#line-10667)

  Источник: [H5Shyper.c:10637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Shyper.c&lang=ru#line-10637) · [H5Spublic.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=ru#line-192) · [Адаптер LMX: document.lm2:47345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-47345)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_f7b275027135e0a8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Scombine_select`](../../docs/core_catalog/bindings/document.lm2#L47399)

  H5Scombine_select() объединяет два выбора гиперслоев space1_id и `space2_id` с операцией, возвращающей новое dataspace с результирующим выбором. Экстент dataspace из `space1_id` копируется в экстент dataspace вновь созданного dataspace.

  **Результат:** \hid_t{dataspace}

  **Форма вызова [`H5Scombine_select`](../../docs/core_catalog/bindings/document.lm2#L47399):**

  ```lm2
  document\hdf5\hdf5\H5Scombine_select(input_space1_id input_op input_space2_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Допустимые operator см. в H5Sselect_hyperslab() (`op`).

  --------------------------------------------------------------------------
  Имя
  H5Scombine_select
  Назначение
  Объединяет две hyperslab selections операцией и возвращает dataspace с результатом. Использование
  hid_t H5Scombine_select(space1, op, space2)
  hid_t space1;           IN: первый Dataspace ID
  H5S_seloper_t op;       IN: операция над selections
  hid_t space2;           IN: второй Dataspace ID
  Результат
  Dataspace ID при успехе / H5I_INVALID_HID при ошибке. Описание
  Объединяет две существующие hyperslab selections операцией и возвращает новый dataspace
  с полученной selection.

  Dataspace extent из space1 копируется в новый dataspace. Глобальные переменные
  Комментарии, ошибки, допущения
  Примеры
  История изменений
  --------------------------------------------------------------------------

  с: 1.10.6

  </details>

  **Реализация C:** [H5Shyper.c:10787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Shyper.c&lang=ru#line-10787)

  Источник: [H5Shyper.c:10764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Shyper.c&lang=ru#line-10764) · [H5Spublic.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=ru#line-223) · [Адаптер LMX: document.lm2:47386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-47386)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_1d21b348928b9e05).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Scopy`](../../docs/core_catalog/bindings/document.lm2#L43769)

  Представлена подпрограмма 1.4.0 Fortran.

  **Результат:** Успех: ID нового dataspace.

  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Scopy`](../../docs/core_catalog/bindings/document.lm2#L43769):**

  ```lm2
  document\hdf5\hdf5\H5Scopy(input_space_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5Scopy

  Цель: Копирует dataspace.

  с: 1.0.0

  </details>

  **Реализация C:** [H5S.c:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5S.c&lang=ru#line-504)

  Источник: [H5S.c:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5S.c&lang=ru#line-492) · [H5Spublic.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=ru#line-247) · [Адаптер LMX: document.lm2:43761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-43761)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_80fd6c12dfd19803).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Screate`](../../docs/core_catalog/bindings/document.lm2#L41793)

  H5Screate() создает новое dataspace определенного type. В настоящее время поддерживаются type #H5S_SCALAR, #H5S_SIMPLE и #H5S_NULL.

  **Результат:** \hid_t{dataspace}

  **Форма вызова [`H5Screate`](../../docs/core_catalog/bindings/document.lm2#L41793):**

  ```lm2
  document\hdf5\hdf5\H5Screate(input_type)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Дополнительные type dataspace могут быть добавлены позже.

  Скалярное dataspace #H5S_SCALAR содержит один элемент, хотя этот элемент может иметь составной datatype, например составной datatype или datatype array. По соглашению ранг скалярного dataspace всегда равен `0` (ноль); думайте о ней геометрически как об одной безразмерной точке, хотя эта точка может быть составной.

  Простое dataspace #H5S_SIMPLE состоит из обычного array элементов.

  Пустое dataspace #H5S_NULL не содержит элементов данных.

  Идентификатор dataspace, возвращаемый этой function, можно освободить с помощью H5Sclose(), чтобы не возникло утечек ресурсов.

  Представлена ​​подпрограмма 1.4.0 Fortran.

  ------------------------------------------------------------------------- Имя H5Screate Цель Создать пустое типизированное dataspace Использование
  hid_t  H5Screate(type) H5S_type_t  type;           IN: type dataspace для создания Результат. Действительная область данных ID в случае успеха, отрицательная в случае описания ошибки.
  Создает новое dataspace заданного type.  Объем и выбор не определены Глобальные переменные
  комментарии, ошибки, примеры примеров версия история изменений
  --------------------------------------------------------------------------

  с: 1.0.0

  </details>

  **Реализация C:** [H5S.c:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5S.c&lang=ru#line-371)

  Источник: [H5S.c:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5S.c&lang=ru#line-352) · [H5Spublic.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=ru#line-266) · [Адаптер LMX: document.lm2:41785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-41785)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_9472f5262db4092c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Screate_simple`](../../docs/core_catalog/bindings/document.lm2#L57368)

  H5Screate_simple() создает новое простое dataspace и открывает его для доступа, возвращая идентификатор dataspace.

  **Результат:** \hid_t{dataspace}

  **Форма вызова [`H5Screate_simple`](../../docs/core_catalog/bindings/document.lm2#L57368):**

  ```lm2
  document\hdf5\hdf5\H5Screate_simple(input_rank input_dims input_maxdims)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ранг — это количество измерений, используемых в dataspace.

  dims — это одномерный array ранга размера, определяющий размер каждого измерения dataset. `maxdims` — это array одинакового размера, определяющий верхний предел размера каждого измерения.

  Любой элемент `dims` может быть `0` (ноль). Обратите внимание, что никакие данные не могут быть записаны в dataset, если размер любого измерения текущего dataspace равен `0.`. Иногда это полезное начальное состояние для dataset.

  maxdims может быть null pointer, и в этом случае верхний предел такой же, как у `dims.`. В противном случае ни один элемент `maxdims` не должен быть меньше соответствующего элемента `dims.`.

  Если элементом `maxdims` является #H5S_UNLIMITED, максимальный размер соответствующего измерения не ограничен.

  Любой dataset с неограниченным размером также должен быть разбит на фрагменты; см. H5Pset_chunk(). Аналогично, dataset должен быть разбит на фрагменты, если `dims` не равен `maxdims.`.

  Идентификатор dataspace, возвращаемый этой function, должен быть освобожден с помощью H5Sclose(), иначе произойдет утечка ресурсов.

  Представлена ​​подпрограмма 1.4.0 Fortran.

  Примечание. После создания dataspace можно выбрать определенные области или элементы в dataspace, а также удалить выделение.
  Например, H5Sselect_hyperslab() выбирает область в dataspace, а H5Sselect_elements() выбирает элементы array в dataspace. Эти function используются для подмножества. H5Sselect_none() удаляет все выборки из dataspace и используется в параллельном HDF5, когда процесс не имеет или не нуждается в записи данных.

  с: 1.0.0

  </details>

  **Реализация C:** [H5S.c:1335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5S.c&lang=ru#line-1335)

  Источник: [H5Spublic.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=ru#line-298) · [Адаптер LMX: document.lm2:57358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-57358) · [H5Spublic.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=ru#line-350) · [Адаптер LMX: document.lm2:57358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-57358)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_c2d5abe6aea0eeb0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sdecode`](../../docs/core_catalog/bindings/document.lm2#L42549)

  Учитывая объектное описание dataspace в двоичном виде в buffer, H5Sdecode() реконструирует object datatype HDF5 и возвращает для него новый handle object. Бинарное описание object кодируется function H5Sencode(). Пользователь несет ответственность за передачу правильного buffer. type dataspace, адресуемые в этой function, — это нулевое, скалярное и простое пространство. Для простого dataspace информация выбора (например, выбор гиперслоя) также кодируется и декодируется. В библиотеке не реализовано сложное dataspace.

  **Результат:** \hid_t{dataspace}

  Успех: dataspace ID (неотрицательное).

  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Sdecode`](../../docs/core_catalog/bindings/document.lm2#L42549):**

  ```lm2
  document\hdf5\hdf5\H5Sdecode(input_buf)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5Sdecode

  Цель: декодировать описание двоичного object dataspace и вернуть handle нового object.

  с: 1.8.0

  </details>

  **Реализация C:** [H5S.c:1532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5S.c&lang=ru#line-1532)

  Источник: [H5S.c:1519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5S.c&lang=ru#line-1519) · [H5Spublic.h:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=ru#line-351) · [Адаптер LMX: document.lm2:42529](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-42529)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_a855b06ceb90d6bf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sencode1`](../../docs/core_catalog/bindings/document.lm2#L53991)

  Учитывая идентификатор dataspace `obj_id`, H5Sencode1() преобразует описание dataspace в двоичную форму в buffer. Используя эту двоичную форму в buffer, object dataspace можно реконструировать с помощью H5Sdecode(), чтобы вернуть новый handle object (`hid_t`) для этого dataspace.

  **Результат:** \herr_t

  Успех: неотрицательный
  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5Sencode1`](../../docs/core_catalog/bindings/document.lm2#L53991):**

  ```lm2
  document\hdf5\hdf5\H5Sencode1(input_obj_id input_buf input_nalloc)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Можно выполнить предварительный вызов H5Sencode1(), чтобы узнать размер необходимого buffer. Это значение возвращается как `nalloc.`. Это значение затем можно присвоить `nalloc` для второго вызова H5Sencode1(), который получит фактически закодированный object.

  Если библиотека обнаруживает, что `nalloc` недостаточно велик для object, она просто возвращает необходимый размер buffer через nalloc, не кодируя предоставленный buffer.

  type dataspace, адресуемые в этой function, — это нулевое, скалярное и простое пространство. Для простого dataspace также кодируется и декодируется информация о выборе, например, выборе гиперслоя. В библиотеке не реализовано сложное dataspace.

  1.12.0 function H5Sencode() была переименована в H5Sencode1() и признана устаревшей.

  -------------------------------------------------------------------------
  function: H5Sencode1

  Назначение: Учитывая dataspace ID, преобразует описание object (включая выбор) в двоичный формат в buffer.

  устарел: устарел в пользу H5Sencode2().

  с: 1.8.0

  </details>

  **Реализация C:** [H5Sdeprec.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Sdeprec.c&lang=ru#line-82)

  Источник: [H5Sdeprec.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Sdeprec.c&lang=ru#line-70) · [H5Spublic.h:1401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=ru#line-1401) · [Адаптер LMX: document.lm2:53976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53976)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_03ed1e4ceab4a1f7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sencode2`](../../docs/core_catalog/bindings/document.lm2#L54041)

  Учитывая идентификатор dataspace `obj_id`, H5Sencode2() преобразует описание dataspace в двоичную форму в buffer. Используя эту двоичную форму в buffer, object dataspace можно реконструировать с помощью H5Sdecode(), чтобы вернуть новый handle object (#hid_t) для этого dataspace.

  **Результат:** \herr_t

  Успех: Неотрицательный
  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5Sencode2`](../../docs/core_catalog/bindings/document.lm2#L54041):**

  ```lm2
  document\hdf5\hdf5\H5Sencode2(input_obj_id input_buf input_nalloc input_fapl)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Можно выполнить предварительный вызов H5Sencode2(), чтобы определить размер необходимого buffer. Это значение возвращается в `nalloc.`. Затем это значение можно присвоить `nalloc` для второго вызова H5Sencode2(), который получит фактически закодированный object.

  Если библиотека определяет, что `nalloc` недостаточно велик для object, она просто возвращает необходимый размер buffer через nalloc без кодирования предоставленного buffer.

  Список свойств доступа к файлу `fapl_id` используется для управления кодировкой через свойство `libver_bounds` (см. H5Pset_libver_bounds()). Если свойство `libver_bounds` отсутствует, function H5Sencode2() действует так, как если бы для свойства `libver_bounds` было установлено значение (#H5F_LIBVER_EARLIEST, #H5F_LIBVER_LATEST). (Функционально H5Sencode1() идентичен H5Sencode2() с `libver_bounds`, установленным в (#H5F_LIBVER_EARLIEST, #H5F_LIBVER_LATEST).)

  type dataspace, к которым обращается эта function, — это нулевое, скалярное и простое пространство. Для простого dataspace также кодируется и декодируется информация о выборе, например, выборе гиперслоя. В библиотеке не реализовано сложное dataspace.

  -------------------------------------------------------------------------
  function: H5Sencode2

  Назначение: Учитывая dataspace ID, преобразует описание object (включая выбор) в двоичный format в buffer.
  Выделенный фрагмент будет закодирован в соответствии с настройкой format файла в файле fapl.

  Примечание. Мотивация: эта function была введена в HDF5-1.12  как часть изменения format H5Sencode(), чтобы включить кодировку выбора bit 64 и выбор dataspace, привязанного к файлу. См. `sec_rel_spec_112_feat`, а также \ref_sencode_fmt_change.

  с: 1.12.0

  </details>

  **Реализация C:** [H5S.c:1424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5S.c&lang=ru#line-1424)

  Источник: [H5S.c:1410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5S.c&lang=ru#line-1410) · [H5Spublic.h:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=ru#line-375) · [Адаптер LMX: document.lm2:54024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-54024)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_d559aba8e881d2ae).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sextent_copy`](../../docs/core_catalog/bindings/document.lm2#L42917)

  Добавлена подпрограмма 1.4.0 Fortran.

  **Результат:** Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Sextent_copy`](../../docs/core_catalog/bindings/document.lm2#L42917):**

  ```lm2
  document\hdf5\hdf5\H5Sextent_copy(input_dst_id input_src_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5Sextent_copy

  Назначение: копирует экстент dataspace.

  с: 1.0.0

  </details>

  **Реализация C:** [H5S.c:542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5S.c&lang=ru#line-542)

  Источник: [H5S.c:532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5S.c&lang=ru#line-532) · [H5Spublic.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=ru#line-427) · [Адаптер LMX: document.lm2:42908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-42908)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_c4b2f5a0fc0e9ce9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sextent_equal`](../../docs/core_catalog/bindings/document.lm2#L43747)

  ------------------------------------------------------------------------- function: H5Sextent_equal

  **Результат:** Успех: true, если равно, false, если не равно

  Ошибка: FAIL

  -------------------------------------------------------------------------

  **Форма вызова [`H5Sextent_equal`](../../docs/core_catalog/bindings/document.lm2#L43747):**

  ```lm2
  document\hdf5\hdf5\H5Sextent_equal(input_space1_id input_space2_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: Определяет, равны ли два экстента dataspace.

  </details>

  **Реализация C:** [H5S.c:1878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5S.c&lang=ru#line-1878)

  Источник: [H5S.c:1866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5S.c&lang=ru#line-1866) · [H5Spublic.h:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=ru#line-445) · [Адаптер LMX: document.lm2:43738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-43738)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_23ebf0dee9cd3045).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sget_regular_hyperslab`](../../docs/core_catalog/bindings/document.lm2#L52595)

  H5Sget_regular_hyperslab() принимает идентификатор dataspace spaceid и извлекает значения `start`, `stride`, count и `block` для обычного выбора гиперслоя.

  **Результат:** \herr_t

  **Форма вызова [`H5Sget_regular_hyperslab`](../../docs/core_catalog/bindings/document.lm2#L52595):**

  ```lm2
  document\hdf5\hdf5\H5Sget_regular_hyperslab(input_spaceid input_start input_stride input_count input_block)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обычный выбор гиперплиты — это выбор гиперплиты, описываемый установкой parameter блока `offset`, `stride`, `count`, and в вызов H5Sselect_hyperslab(). Если требуется несколько вызовов H5Sselect_hyperslab(), выбор гиперслоя будет нерегулярным.

  См. H5Sselect_hyperslab() для описания `offset`, stride, `count` и `block.`.

  Примечание. Если выборка гиперплиты изначально является регулярной, затем становится нерегулярной в результате операций выбора, а затем снова становится регулярной, окончательная регулярная выборка может быть эквивалентна, но не идентична исходной регулярной выборке.

  с: 1.10.0

  </details>

  **Реализация C:** [H5Shyper.c:12473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Shyper.c&lang=ru#line-12473)

  Источник: [H5Spublic.h:462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=ru#line-462) · [Адаптер LMX: document.lm2:52582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-52582) · [H5Spublic.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=ru#line-496) · [Адаптер LMX: document.lm2:52582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-52582)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_a4639dfa3bf2c104).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sget_select_bounds`](../../docs/core_catalog/bindings/document.lm2#L52577)

  H5Sget_select_bounds() извлекает координаты ограничивающего прямоугольника, содержащего текущий выбор, и помещает их в buffer, предоставленные пользователем.

  **Результат:** \herr_t

  **Форма вызова [`H5Sget_select_bounds`](../../docs/core_catalog/bindings/document.lm2#L52577):**

  ```lm2
  document\hdf5\hdf5\H5Sget_select_bounds(input_spaceid input_start input_end)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  buffer `start` и `end` должны быть достаточно большими, чтобы хранить количество координат в dataspace.

  Ограничивающая рамка точно содержит выделение. То есть, если выбор элемента размером 2 в настоящее время определен как содержащий точки (4,5), (6,8),  и (10,7), ), то ограничивающая рамка будет (4, 5), (10, 8).

  . Вычисление ограничивающей рамки включает текущее offset выбора в пределах экстента dataspace.

  Вызов этой function для выбора `none` не удастся.

  1.6.0 parameter `start` и `end` изменены с type hsize_t * на `hssize_t` *.
  1.4.0 . Была введена подпрограмма Fortran.

  с: 1.2.0

  </details>

  **Реализация C:** [H5Sselect.c:613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Sselect.c&lang=ru#line-613)

  Источник: [H5Spublic.h:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=ru#line-498) · [Адаптер LMX: document.lm2:52565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-52565) · [H5Spublic.h:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=ru#line-533) · [Адаптер LMX: document.lm2:52565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-52565)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_8b682029da92001f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sget_select_elem_npoints`](../../docs/core_catalog/bindings/document.lm2#L43876)

  -------------------------------------------------------------------------- NAME H5Sget_select_elem_npoints  Цель Получить количество точек в текущем выборе элемента USAGE hssize_t H5Sget_select_elem_npoints(dsid) hid_t dsid; IN: dataspace ID выбора для запроса RETURNS Число точек элемента в выборе в случае успеха, отрицательное значение в случае неудачи. Описание Возвращает количество точек элемента в текущем выборе для dataspace. GLOBAL VARIABLES комментарии, ошибки, предположения примеры ревизии LOG --------------------------------------------------------------------------

  **Форма вызова [`H5Sget_select_elem_npoints`](../../docs/core_catalog/bindings/document.lm2#L43876):**

  ```lm2
  document\hdf5\hdf5\H5Sget_select_elem_npoints(input_spaceid)
  ```

  **Реализация C:** [H5Spoint.c:1001](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spoint.c&lang=ru#line-1001)

  Источник: [H5Spoint.c:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spoint.c&lang=ru#line-983) · [H5Spublic.h:534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=ru#line-534) · [Адаптер LMX: document.lm2:43867](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-43867)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_dfe8711702771f3c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sget_select_elem_pointlist`](../../docs/core_catalog/bindings/document.lm2#L52688)

  H5Sget_select_elem_pointlist() возвращает список точек элементов в текущем выборе dataspace. `space_id.` Начиная с `startpoint` в списке точек, точки `numpoints` помещаются в пользовательский buffer. Если buffer пользователя заполнится до того, как будут вставлены точки `numpoints`, buffer будет содержать только столько точек, сколько поместится.

  **Результат:** \herr_t

  **Форма вызова [`H5Sget_select_elem_pointlist`](../../docs/core_catalog/bindings/document.lm2#L52688):**

  ```lm2
  document\hdf5\hdf5\H5Sget_select_elem_pointlist(input_spaceid input_startpoint input_numpoints input_buf)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Координаты точек элемента имеют ту же размерность (ранг), что и dataspace, в котором они расположены. Список точек элементов форматируется следующим образом:\n \<coordinate\>, за которым следует\n следующая координата,\n и т. д.\n, пока не будут перечислены все выбранные точки элемента.

  Точки возвращаются в том порядке, в котором они будут повторяться при чтении/записи выборки с/на диск.

  с: 1.2.0

  </details>

  **Реализация C:** [H5Spoint.c:1649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spoint.c&lang=ru#line-1649)

  Источник: [H5Spublic.h:561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=ru#line-561) · [Адаптер LMX: document.lm2:52673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-52673) · [H5Spublic.h:594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=ru#line-594) · [Адаптер LMX: document.lm2:52673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-52673)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_99f039b108968290).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sget_select_hyper_blocklist`](../../docs/core_catalog/bindings/document.lm2#L52669)

  H5Sget_select_hyper_blocklist() возвращает список выбранных в данный момент блоков гиперплиты. Начиная с `startblock`-го блока в списке блоков, блоки `numblocks` помещаются в пользовательский buffer. Если buffer пользователя заполнится до того, как будут вставлены блоки `numblocks`, buffer будет содержать ровно столько блоков, сколько поместится.

  **Результат:** \herr_t

  **Форма вызова [`H5Sget_select_hyper_blocklist`](../../docs/core_catalog/bindings/document.lm2#L52669):**

  ```lm2
  document\hdf5\hdf5\H5Sget_select_hyper_blocklist(input_spaceid input_startblock input_numblocks input_buf)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Координаты блока имеют ту же размерность (ранг), что и dataspace, в котором они расположены. Список блоков форматируется следующим образом:\n \<координата "start"\>, сразу за ним следует\n \<угловая координата "opposite"\>, за которым следуют\n следующие координаты "start" и "opposite",\n и т. д., пока не будут перечислены все выбранные блоки.\n Никакая гарантия какого-либо порядка блоков не подразумевается.

  с: 1.2.0

  </details>

  **Реализация C:** [H5Shyper.c:4864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Shyper.c&lang=ru#line-4864)

  Источник: [H5Spublic.h:596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=ru#line-596) · [Адаптер LMX: document.lm2:52655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-52655) · [H5Spublic.h:627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=ru#line-627) · [Адаптер LMX: document.lm2:52655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-52655)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_1b8a0befd3b4b76d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sget_select_hyper_nblocks`](../../docs/core_catalog/bindings/document.lm2#L43885)

  -------------------------------------------------------------------------- NAME H5Sget_select_hyper_nblocks  Цель Получить количество блоков гиперплиты в текущем выборе гиперплиты USAGE hssize_t H5Sget_select_hyper_nblocks(dsid) hid_t dsid; IN: dataspace ID выбора для запроса RETURNS Число блоков гиперслоев в выборе в случае успеха, отрицательное значение в случае неудачи.

  **Форма вызова [`H5Sget_select_hyper_nblocks`](../../docs/core_catalog/bindings/document.lm2#L43885):**

  ```lm2
  document\hdf5\hdf5\H5Sget_select_hyper_nblocks(input_spaceid)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------- NAME H5Sget_select_hyper_nblocks  Цель Получить количество блоков гиперплиты в текущем выборе гиперплиты USAGE hssize_t H5Sget_select_hyper_nblocks(dsid) hid_t dsid; IN: dataspace ID выбора для запроса RETURNS Число блоков гиперслоев в выборе в случае успеха, отрицательное значение в случае неудачи. Описание Возвращает количество блоков гиперслоев в текущем выборе для dataspace. GLOBAL VARIABLES комментарии, ошибки, предположения примеры ревизии LOG --------------------------------------------------------------------------

  </details>

  **Реализация C:** [H5Shyper.c:3503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Shyper.c&lang=ru#line-3503)

  Источник: [H5Shyper.c:3485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Shyper.c&lang=ru#line-3485) · [H5Spublic.h:629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=ru#line-629) · [Адаптер LMX: document.lm2:43867](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-43867)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_81516fe56d2ba413).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sget_select_npoints`](../../docs/core_catalog/bindings/document.lm2#L43891)

  Подпрограмма 1.4.0 Fortran, представленная в этом выпуске.

  **Форма вызова [`H5Sget_select_npoints`](../../docs/core_catalog/bindings/document.lm2#L43891):**

  ```lm2
  document\hdf5\hdf5\H5Sget_select_npoints(input_spaceid)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------- NAME
  H5Sget_select_npoints
   Цель Получить количество элементов в текущем выделении USAGE
  hssize_t H5Sget_select_npoints(dsid) hid_t dsid;             IN: dataspace ID выбора для запроса RETURNS Неотрицательное значение в случае успеха/Отрицательное значение в случае сбоя. Описание Возвращает количество элементов в текущем выборе для dataspace.
  GLOBAL VARIABLES
  комментарии, ошибки, предположения примеры доработки LOG
  --------------------------------------------------------------------------

  с: 1.0.0

  </details>

  **Реализация C:** [H5Sselect.c:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Sselect.c&lang=ru#line-374)

  Источник: [H5Sselect.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Sselect.c&lang=ru#line-356) · [H5Spublic.h:646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=ru#line-646) · [Адаптер LMX: document.lm2:43867](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-43867)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_a2c02a068cda5ba1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sget_select_type`](../../docs/core_catalog/bindings/document.lm2#L43847)

  ------------------------------------------------------------------------- NAME H5Sget_select_type  Цель Получить type выбора в dataspace USAGE H5S_sel_type H5Sget_select_type(space_id) hid_t space_id; IN:  object Dataspace для запроса RETURNS Неотрицательный в случае успеха/Отрицательный в случае неудачи. return value — из набора значений перечислимого type H5S_sel_type. описание Эта function извлекает type выбора, определенный в данный момент для dataspace. --------------------------------------------------------------------------

  **Форма вызова [`H5Sget_select_type`](../../docs/core_catalog/bindings/document.lm2#L43847):**

  ```lm2
  document\hdf5\hdf5\H5Sget_select_type(input_spaceid)
  ```

  **Реализация C:** [H5Sselect.c:1547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Sselect.c&lang=ru#line-1547)

  Источник: [H5Sselect.c:1531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Sselect.c&lang=ru#line-1531) · [H5Spublic.h:666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=ru#line-666) · [Адаптер LMX: document.lm2:43838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-43838)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_6a673b778525bc06).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sget_simple_extent_dims`](../../docs/core_catalog/bindings/document.lm2#L52561)

  H5Sget_simple_extent_dims() возвращает размер и максимальные размеры каждого измерения dataspace `space_id` через parameter `dims` и `maxdims`.

  **Результат:** Возвращает количество измерений в dataspace в случае успеха; в противном случае возвращает отрицательное значение.

  **Форма вызова [`H5Sget_simple_extent_dims`](../../docs/core_catalog/bindings/document.lm2#L52561):**

  ```lm2
  document\hdf5\hdf5\H5Sget_simple_extent_dims(input_space_id input_dims input_maxdims)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Любой из `dims` и `maxdims` или оба могут быть NULL.

  Если значение в возвращаемом array `maxdims` равно #H5S_UNLIMITED (-1),
  , максимальный размер этого измерения не ограничен.

  Представлена ​​подпрограмма 1.4.0 Fortran.

  с: 1.0.0

  </details>

  **Реализация C:** [H5S.c:918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5S.c&lang=ru#line-918)

  Источник: [H5Spublic.h:705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=ru#line-705) · [Адаптер LMX: document.lm2:52550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-52550) · [H5Spublic.h:731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=ru#line-731) · [Адаптер LMX: document.lm2:52550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-52550)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_64382d68f400784b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sget_simple_extent_ndims`](../../docs/core_catalog/bindings/document.lm2#L43834)

  Представлена подпрограмма 1.4.0 Fortran.

  **Результат:** Успех: количество измерений в dataspace.
  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5Sget_simple_extent_ndims`](../../docs/core_catalog/bindings/document.lm2#L43834):**

  ```lm2
  document\hdf5\hdf5\H5Sget_simple_extent_ndims(input_space_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5Sget_simple_extent_ndims

  Цель: определяет размерность dataspace.

  с: 1.0.0

  </details>

  **Реализация C:** [H5S.c:844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5S.c&lang=ru#line-844)

  Источник: [H5S.c:833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5S.c&lang=ru#line-833) · [H5Spublic.h:732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=ru#line-732) · [Адаптер LMX: document.lm2:43826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-43826)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_a56b9a8f246aec52).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sget_simple_extent_npoints`](../../docs/core_catalog/bindings/document.lm2#L43812)

  Представлена подпрограмма 1.4.0 Fortran.

  **Результат:** Успех: количество точек данных в dataset.
  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5Sget_simple_extent_npoints`](../../docs/core_catalog/bindings/document.lm2#L43812):**

  ```lm2
  document\hdf5\hdf5\H5Sget_simple_extent_npoints(input_space_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5Sget_simple_extent_npoints

  Цель: определяет, сколько точек данных имеет экстент dataset.

  с: 1.0.0

  </details>

  **Реализация C:** [H5S.c:755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5S.c&lang=ru#line-755)

  Источник: [H5S.c:744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5S.c&lang=ru#line-744) · [H5Spublic.h:750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=ru#line-750) · [Адаптер LMX: document.lm2:43804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-43804)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_ca1d117fae20616d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sget_simple_extent_type`](../../docs/core_catalog/bindings/document.lm2#L43781)

  Добавлена подпрограмма 1.4.0 Fortran.

  **Результат:** Успех: class object dataspace.

  Ошибка: N5S_NO_CLASS

  -------------------------------------------------------------------------

  **Форма вызова [`H5Sget_simple_extent_type`](../../docs/core_catalog/bindings/document.lm2#L43781):**

  ```lm2
  document\hdf5\hdf5\H5Sget_simple_extent_type(input_space_id)
  ```

  <a id="worked-capi_27e0aa890a1b54c7"></a>
  **Пример на LMX · `H5Sget_simple_extent_type`**

  Соберём входные данные для `H5Sget_simple_extent_type` в одном описании метода.

  ```lm2
  ReadH5SgetSimpleExtentType:
      document\hdf5\hdf5\hid_t: space_id
      return: document\hdf5\hdf5\H5S_class_t
      run:
          return: document\hdf5\hdf5\H5Sget_simple_extent_type(space_id)
  ```

  При вызове `run` получим значение типа `H5S_class_t`. Его можно передать следующему методу с таким же типом входа.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5Sget_simple_extent_type

  Цель: Получает type экстента object dataspace.

  с: 1.0.0

  </details>

  **Реализация C:** [H5S.c:1699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5S.c&lang=ru#line-1699)

  Источник: [H5S.c:1687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5S.c&lang=ru#line-1687) · [H5Spublic.h:769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=ru#line-769) · [Адаптер LMX: document.lm2:43773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-43773)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_27e0aa890a1b54c7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sis_regular_hyperslab`](../../docs/core_catalog/bindings/document.lm2#L43901)

  spaceid и запрашивает type выбора гиперплиты.

  **Форма вызова [`H5Sis_regular_hyperslab`](../../docs/core_catalog/bindings/document.lm2#L43901):**

  ```lm2
  document\hdf5\hdf5\H5Sis_regular_hyperslab(input_spaceid)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обычный выбор гиперплиты — это выбор гиперплиты, описываемый установкой parameter offset, stride, количества и блока для одного вызова H5Sselect_hyperslab(). Если необходимо несколько вызовов H5Sselect_hyperslab(), выбор гиперслоя будет нерегулярным.

  -------------------------------------------------------------------------- NAME
  H5Sis_regular_hyperslab
   Цель Определить, является ли выбор гиперслоя обычным USAGE
  htri_t H5Sis_regular_hyperslab(dsid)
  hid_t dsid;             IN: dataspace ID выбора гиперплиты для запроса RETURNS true/false для выбора гиперплиты, FAIL при ошибке или при запросе других type выбора.
  описание Если гиперплиту можно представить одним вызовом H5Sselect_hyperslab с опцией H5S_SELECT_SET, она является обычной. Если для выбора гиперслоя потребуется несколько вызовов H5Sselect_hyperslab, это нерегулярно.

  GLOBAL VARIABLES
  комментарии, ошибки, предположения примеры доработки LOG
  --------------------------------------------------------------------------

  с: 1.10.0

  </details>

  **Реализация C:** [H5Shyper.c:12427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Shyper.c&lang=ru#line-12427)

  Источник: [H5Shyper.c:12406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Shyper.c&lang=ru#line-12406) · [H5Spublic.h:787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=ru#line-787) · [Адаптер LMX: document.lm2:43895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-43895)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_b39c64de88cc0829).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sis_simple`](../../docs/core_catalog/bindings/document.lm2#L43822)

  Добавлена подпрограмма 1.4.0 Fortran.

  **Форма вызова [`H5Sis_simple`](../../docs/core_catalog/bindings/document.lm2#L43822):**

  ```lm2
  document\hdf5\hdf5\H5Sis_simple(input_space_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ------------------------------------------------------------------------- NAME
  H5Sis_simple
   Цель Проверить, является ли dataspace простым USAGE
  htri_t H5Sis_simple(space_id)
  hid_t space_id;         IN: ID of object dataspace для запроса RETURNS true/false/FAIL описание Эта function определяет, является ли dataspace "simple". то есть. если он имеет ортогональные, равномерно расположенные размеры.
  --------------------------------------------------------------------------

  с: 1.0.0

  </details>

  **Реализация C:** [H5S.c:1164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5S.c&lang=ru#line-1164)

  Источник: [H5S.c:1149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5S.c&lang=ru#line-1149) · [H5Spublic.h:809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=ru#line-809) · [Адаптер LMX: document.lm2:43816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-43816)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_383814e7929d7e5c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Smodify_select`](../../docs/core_catalog/bindings/document.lm2#L47416)

  H5Smodify_select() уточняет существующий выбор гиперплиты space1_id с помощью операции `op`, используя вторую гиперплиту space2_id. Первый выбор изменен и теперь содержит результат `space1_id`, обработанный `space2_id.`.

  **Результат:** \herr_t

  **Форма вызова [`H5Smodify_select`](../../docs/core_catalog/bindings/document.lm2#L47416):**

  ```lm2
  document\hdf5\hdf5\H5Smodify_select(input_space1_id input_op input_space2_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  См. допустимые operator в H5Sselect_hyperslab() (`op`).

  --------------------------------------------------------------------------
  Имя
  H5Smodify_select
   Цель Уточнить выбор гиперплиты с помощью операции с использованием второй гиперплиты для ее изменения Использование
  herr_t H5Smodify_select(space1, op, space2) hid_t space1;           IN/OUT: Первое dataspace ID
  H5S_seloper_t op;       IN: Операция выбора hid_t space2;           IN: Второе dataspace ID
  Результат
  Неотрицательное значение в случае успеха/Отрицательное значение в случае сбоя. Описание Уточнение существующего выбора гиперплиты с помощью операции с использованием второй гиперплиты.

  Первый выбор модифицируется, чтобы содержать результат применения операции к space1 с использованием space2. Глобальные переменные
  Комментарии, ошибки и допущения
  Примеры
  История изменений
  --------------------------------------------------------------------------

  с: 1.10.6

  </details>

  **Реализация C:** [H5Shyper.c:10917](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Shyper.c&lang=ru#line-10917)

  Источник: [H5Shyper.c:10894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Shyper.c&lang=ru#line-10894) · [H5Spublic.h:829](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=ru#line-829) · [Адаптер LMX: document.lm2:47403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-47403)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_9331efddb8c28abc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Soffset_simple`](../../docs/core_catalog/bindings/document.lm2#L54520)

  H5Soffset_simple() устанавливает offset простого dataspace space_id. array offset должен содержать то же количество элементов, что и количество измерений dataspace. Если для array offset установлено значение NULL, offset для dataspace сбрасывается до 0 во всех измерениях.

  **Результат:** \herr_t

  **Форма вызова [`H5Soffset_simple`](../../docs/core_catalog/bindings/document.lm2#L54520):**

  ```lm2
  document\hdf5\hdf5\H5Soffset_simple(input_space_id input_offset)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function позволяет перемещать выделение одной и той же формы в разные места в dataspace без необходимости его переопределения.

  Добавлена ​​подпрограмма 1.4.0 Fortran.

  ------------------------------------------------------------------------- NAME
  H5Soffset_simple
   Цель Изменяет offset выделенного фрагмента в пределах простого экстента dataspace USAGE
  herr_t H5Soffset_simple(space_id, offset) hid_t space_id;	        IN:  object Dataspace для сброса const hssize_t *offset; IN: offset для размещения выделения на RETURNS.
  Неотрицательное значение в случае успеха/отрицательное значение в случае неудачи. Описание Эта function создает offset для выделения внутри экстента, позволяя перемещать выделение одной и той же формы в разные места в dataspace без необходимости его переопределения.
  --------------------------------------------------------------------------

  Примечание. До 1.14.4,  установка parameter offset на NULL считалась ошибкой, несмотря на то, что в справочном руководстве указывалось, что оно имело описанное выше поведение.

  с: 1.0.0

  </details>

  **Реализация C:** [H5Sselect.c:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Sselect.c&lang=ru#line-125)

  Источник: [H5Sselect.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Sselect.c&lang=ru#line-108) · [H5Spublic.h:852](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=ru#line-852) · [Адаптер LMX: document.lm2:54509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-54509)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_5726f29806f151c7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ssel_iter_close`](../../docs/core_catalog/bindings/document.lm2#L43734)

  H5Ssel_iter_close() закрывает iterator выбора dataspace, указанный `sel_iter_id`, освобождая его состояние.

  **Результат:** \herr_t

  **Форма вызова [`H5Ssel_iter_close`](../../docs/core_catalog/bindings/document.lm2#L43734):**

  ```lm2
  document\hdf5\hdf5\H5Ssel_iter_close(input_sel_iter_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ------------------------------------------------------------------------- NAME
  H5Ssel_iter_close
   Цель Закрыть iterator выбора dataspace USAGE
  herr_t H5Ssel_iter_close(sel_iter_id)
  hid_t   sel_iter_id;  IN: ID  iterator выбора dataspace, чтобы закрыть RETURNS Неотрицательное значение в случае успеха / Отрицательное значение в случае сбоя описание Закрыть iterator выбора dataspace, освобождая его состояние.
  PROGRAMMER
  GLOBAL VARIABLES
  комментарии, ошибки, предположения примеры доработки LOG
  --------------------------------------------------------------------------

  с: 1.12.0

  </details>

  **Реализация C:** [H5Sselect.c:3152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Sselect.c&lang=ru#line-3152)

  Источник: [H5Sselect.c:3133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Sselect.c&lang=ru#line-3133) · [H5Spublic.h:881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=ru#line-881) · [Адаптер LMX: document.lm2:43727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-43727)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_a3cc6e824f4c48df).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ssel_iter_create`](../../docs/core_catalog/bindings/document.lm2#L56548)

  `H5S_SEL_ITER_GET_SEQ_LIST_SORTED` `H5S_SEL_ITER_SHARE_WITH_DATASPACE` H5Ssel_iter_create()  создает iterator выбора и инициализирует его, начиная с первого элемента, выбранного в dataspace.

  **Результат:** \hid_t{действительный iterator выбора dataspace}

  **Форма вызова [`H5Ssel_iter_create`](../../docs/core_catalog/bindings/document.lm2#L56548):**

  ```lm2
  document\hdf5\hdf5\H5Ssel_iter_create(input_spaceid input_elmt_size input_flags)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ------------------------------------------------------------------------- Имя
  H5Ssel_iter_create
   Цель Создать iterator выбора dataspace для выбора dataspace Использование
  hid_t H5Ssel_iter_create(space,elmt_size,flags) hid_t   space;     IN: ID dataspace с выбором для перебора Результат Действительный iterator выбора dataspace ID в случае успеха, H5I_INVALID_HID в случае сбоя описание Создает iterator выбора и инициализирует его для запуска с первого элемента, выбранного в dataspace.
  Автор
  Глобальные переменные
  Комментарии, ошибки и допущения
  Примеры
  История изменений
  --------------------------------------------------------------------------

  с: 1.12.0

  </details>

  **Реализация C:** [H5Sselect.c:2834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Sselect.c&lang=ru#line-2834)

  Источник: [H5Sselect.c:2814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Sselect.c&lang=ru#line-2814) · [H5Spublic.h:897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=ru#line-897) · [Адаптер LMX: document.lm2:56536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-56536)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_7a701e47c73a9d0c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ssel_iter_get_seq_list`](../../docs/core_catalog/bindings/document.lm2#L56492)

  H5Ssel_iter_get_seq_list() извлекает список пар offset/длины (список "sequences"), соответствующих выбранным элементам для iterator `sel_iter_id`, в соответствии с порядком итерации для iterator. Возвращаемые длины указаны в byte, а не в элементах.

  **Результат:** \herr_t

  **Форма вызова [`H5Ssel_iter_get_seq_list`](../../docs/core_catalog/bindings/document.lm2#L56492):**

  ```lm2
  document\hdf5\hdf5\H5Ssel_iter_get_seq_list(input_sel_iter_id input_maxseq input_maxelmts input_nseq input_nelmts input_off input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обратите внимание, что порядок итерации для вариантов выбора "all" и "hyperslab" — по строкам (т. е. "C-ordered"), но порядок итерации для вариантов выбора "point" — "in order selected", если только
  flag #H5S_SEL_ITER_GET_SEQ_LIST_SORTED передается в H5Ssel_iter_create() для выбора точки.

  maxseq и `maxelmts` определяют наибольшее количество последовательностей или элементов, которые можно поместить в array `off` и `len`. `nseq` и nelmts возвращают фактическое количество последовательностей и элементов, помещенных в array.

  Каждый вызов H5Ssel_iter_get_seq_list() будет извлекать следующий набор последовательностей для перебираемого выбора.

  Общее количество byte, которое можно получить из iterator выбора, равно `elmt_size`, переданному в H5Ssel_iter_create(), умноженному на количество элементов, выбранных в dataspace, из которого был создан iterator (которое можно получить с помощью H5Sget_select_npoints(). Когда больше нет последовательностей элементов для извлечения, вызовы этой процедуры будут устанавливать `nseq` и `nelmts` на ноль.

  с: 1.12.0

  </details>

  **Реализация C:** [H5Sselect.c:2916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Sselect.c&lang=ru#line-2916)

  Источник: [H5Spublic.h:915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=ru#line-915) · [Адаптер LMX: document.lm2:56473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-56473) · [H5Spublic.h:961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=ru#line-961) · [Адаптер LMX: document.lm2:56473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-56473)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_f185b22ff9e9a082).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ssel_iter_reset`](../../docs/core_catalog/bindings/document.lm2#L43723)

  H5Ssel_iter_reset() сбрасывает iterator выбора dataspace обратно в исходное состояние, чтобы iterator можно было снова использовать для итерации.

  **Результат:** \herr_t

  **Форма вызова [`H5Ssel_iter_reset`](../../docs/core_catalog/bindings/document.lm2#L43723):**

  ```lm2
  document\hdf5\hdf5\H5Ssel_iter_reset(input_sel_iter_id input_space_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------- NAME
  H5Ssel_iter_reset
  function Сбрасывает iterator выбора dataspace обратно в исходное состояние. USAGE
  herr_t H5Ssel_iter_reset(sel_iter_id,space_id)
  hid_t   sel_iter_id;  IN: ID  iterator выбора dataspace для сброса hid_t   space_id;     IN: ID  dataspace с выбором для перебора RETURNS Неотрицательное значение в случае успеха / отрицательное в случае сбоя описание Сбрасывает iterator выбора dataspace обратно в исходное состояние, чтобы iterator можно было использовать для итерации еще раз.

  GLOBAL VARIABLES
  комментарии, ошибки, предположения примеры доработки LOG
  --------------------------------------------------------------------------

  с: 1.12.1

  </details>

  **Реализация C:** [H5Sselect.c:3047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Sselect.c&lang=ru#line-3047)

  Источник: [H5Sselect.c:3025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Sselect.c&lang=ru#line-3025) · [H5Spublic.h:963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=ru#line-963) · [Адаптер LMX: document.lm2:43714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-43714)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_89753ec61e4e2262).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sselect_adjust`](../../docs/core_catalog/bindings/document.lm2#L54533)

  H5Sselect_adjust() сдвигает выбранное dataspace на указанное логическое offset в пределах экстента dataspace.

  **Результат:** \herr_t

  **Форма вызова [`H5Sselect_adjust`](../../docs/core_catalog/bindings/document.lm2#L54533):**

  ```lm2
  document\hdf5\hdf5\H5Sselect_adjust(input_spaceid input_offset)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ---------------------------------------------------------- NAME
  H5Sselect_adjust
   Цель Отрегулируйте выбор, вычитая offset USAGE
  herr_t H5Sselect_adjust_u(space_id, offset) hid_t space_id;        IN: ID of dataspace для настройки const hsize_t *offset; IN: offset для вычитания RETURNS Неотрицательное в случае успеха, отрицательное в случае неудачи. Описание Перемещает выделенный фрагмент, вычитая из него offset.
  GLOBAL VARIABLES
  комментарии, ошибки, предположения примеры доработки LOG
  --------------------------------------------------------------------------

  Примечание. Это может быть полезно разработчикам VOL для реализации фрагментированных dataset.

  с: 1.10.6

  </details>

  **Реализация C:** [H5Sselect.c:1000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Sselect.c&lang=ru#line-1000)

  Источник: [H5Sselect.c:981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Sselect.c&lang=ru#line-981) · [H5Spublic.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=ru#line-983) · [Адаптер LMX: document.lm2:54524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-54524)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_8a6ed12b759487fc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sselect_all`](../../docs/core_catalog/bindings/document.lm2#L43857)

  dspace_id.

  **Форма вызова [`H5Sselect_all`](../../docs/core_catalog/bindings/document.lm2#L43857):**

  ```lm2
  document\hdf5\hdf5\H5Sselect_all(input_spaceid)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Точнее, H5Sselect_all() устанавливает type выбора
  #H5S_SEL_ALL, который определяет все dataspace, где бы оно ни применялось.

  -------------------------------------------------------------------------- NAME
  H5Sselect_all
  назначение Укажите весь выбранный экстент USAGE
  herr_t H5Sselect_all(dsid) hid_t dsid;             IN: dataspace ID выбора для изменения RETURNS Неотрицательное значение в случае успеха/Отрицательное значение в случае сбоя. Описание Эта function выбирает весь экстент dataspace.
  GLOBAL VARIABLES
  комментарии, ошибки, предположения примеры доработки LOG
  --------------------------------------------------------------------------

  с: 1.0.0

  </details>

  **Реализация C:** [H5Sall.c:1159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Sall.c&lang=ru#line-1159)

  Источник: [H5Sall.c:1141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Sall.c&lang=ru#line-1141) · [H5Spublic.h:1001](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=ru#line-1001) · [Адаптер LMX: document.lm2:43851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-43851)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_470224b972a5ca75).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sselect_copy`](../../docs/core_catalog/bindings/document.lm2#L42926)

  ---------------------------------------------------------- NAME H5Sselect_copy  Цель Копировать выделенный фрагмент из одного dataspace в другое USAGE herr_t H5Sselect_copy(dst, src) hid_t dst; OUT: ID  dataspace назначения hid_t src; IN: ID из исходного dataspace

  **Форма вызова [`H5Sselect_copy`](../../docs/core_catalog/bindings/document.lm2#L42926):**

  ```lm2
  document\hdf5\hdf5\H5Sselect_copy(input_dst_id input_src_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  RETURNS Неотрицательное значение в случае успеха/Отрицательное значение в случае сбоя Описание Копирует всю информацию выбора (включая offset) из исходного dataspace в целевое dataspace.

  GLOBAL VARIABLES
  комментарии, ошибки, предположения примеры доработки LOG
  --------------------------------------------------------------------------

  </details>

  **Реализация C:** [H5Sselect.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Sselect.c&lang=ru#line-171)

  Источник: [H5Sselect.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Sselect.c&lang=ru#line-149) · [H5Spublic.h:1021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=ru#line-1021) · [Адаптер LMX: document.lm2:42908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-42908)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_cae7f2761d4761a9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sselect_elements`](../../docs/core_catalog/bindings/document.lm2#L47437)

  H5Sselect_elements() выбирает элементы array, которые будут включены в выборку для dataspace `space_id`. Это называется выбором точки.

  **Результат:** \herr_t

  **Форма вызова [`H5Sselect_elements`](../../docs/core_catalog/bindings/document.lm2#L47437):**

  ```lm2
  document\hdf5\hdf5\H5Sselect_elements(input_space_id input_op input_num_elem input_coord)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Количество выбранных элементов задается parameter `num_elements`.

  parameter `coord` — это pointer на buffer, содержащий сериализованный размерный array 2 размером `num_elements` по рангу dataspace. В array перечислены элементы dataset при выборе точки; то есть это список значений, отсчитываемых от нуля, определяющих координаты в dataset выбранных элементов. Порядок координат элементов в `coord`
  array определяет порядок, в котором элементы array перебираются при выполнении ввода-вывода. Повторяющиеся координаты не проверяются. Ниже приведены примеры сопоставления сериализованного содержимого buffer и array выбора точек, который он представляет.

  operator выбора `op` определяет, как новый выбор должен быть объединен с ранее существовавшим выбором для dataspace. Поддерживаются следующие operator:

  <table>
  <tr>
  <td>#H5S_SELECT_SET</td>
  <td> Заменяет существующий выбор parameter из этого вызова. Этот operator не поддерживает перекрывающиеся блоки. Добавляет новый выбор к существующему выбору.
  </td>
  </tr>
  <tr>
  <td>#H5S_SELECT_APPEND</td>
  <td>Добавляет новую выборку после последнего элемента существующей выборки. </td>
  </tr>
  <tr>
  <td>#H5S_SELECT_PREPEND</td>
  <td>Добавляет новую выборку, предшествующую первому элементу существующей выборки.</td>
  </tr>
  </table>

  Сопоставляет сериализованный buffer `coord` с многомерным 2
  array выбора точек:
  Для иллюстрации построения содержимого buffer `coord` рассмотрим два простых примера: выборку точек 5 в размерном array 1 и выборку точек 3 в размерном array 4.

  В случае 1D мы выберем пять точек, а dataspace 1D имеет ранг 1, поэтому выбор будет описан в array 5 на 1. Чтобы выбрать 1-й, 14-й, 17-й, 23-й и 8-й элементы
  dataset array выбора будет следующим (помним, что координаты точек начинаются с нуля):
  0
  13
  16
  22
  7

  Этот array выбора точек будет сериализован в buffer `coord` как:
  0 13 16 22 7

  В случае 4D мы выберем три точки, а 4D-dataspace имеет ранг 4, поэтому выбор будет описан в array 3 на 4. Для выбора точек (1,1,1,1), (14,6,12,18),  и (8,22,30,22), ) array выбора точек будет следующим:
  0  0  0  0
  13  5 11 17
  7 21 29 21

  Этот array выбора точек будет сериализован в buffer `coord` как:
  0 0 0 0 13 5 11 17 7 21 29 21

  1.6.4 C type parameter координат изменен на `const` hsize_t.
  1.6.4 Fortran `coord` type parameter изменен на `INTEGER`(HSIZE_T).

  --------------------------------------------------------------------------
  NAME
  H5Sselect_elements
   Цель Укажите серию элементов в dataspace для выбора USAGE
  herr_t H5Sselect_elements(dsid, op, num_elem, coord) hid_t dsid;             IN: dataspace ID, выбранное для изменения H5S_seloper_t op;       IN: операция, выполняемая с текущим выбором.
  size_t num_elem;        IN: Количество элементов в array COORD.
  const hsize_t *coord;   IN: Местоположение каждого выбранного элемента. RETURNS Неотрицательное значение в случае успеха/отрицательное значение в случае сбоя.

  Описание Эта function выбирает элементы array, которые будут включены в выборку для dataspace.  array COORD представляет собой array 2-D размером <dataspace rank> на NUM_ELEM (т. е. список координат в dataspace). Порядок
  координаты элемента в array COORD определяют порядок, в котором элементы array перебираются при выполнении ввода-вывода. Повторяющиеся координаты не проверяются.  operator выбора OP определяет, как новый выбор должен быть объединен с существующим выбором для dataspace.

  В настоящее время поддерживается только H5S_SELECT_SET, который заменяет существующий выбор на тот, который определен в этом вызове. Когда operator
  кроме H5S_SELECT_SET, используются для объединения нового выбора с существующим, порядок выбора сбрасывается на порядок array 'C'. GLOBAL VARIABLES
  комментарии, ошибки, предположения примеры доработки LOG
  --------------------------------------------------------------------------

  с: 1.0.0

  </details>

  **Реализация C:** [H5Spoint.c:2458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spoint.c&lang=ru#line-2458)

  Источник: [H5Spoint.c:2427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spoint.c&lang=ru#line-2427) · [H5Spublic.h:1039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=ru#line-1039) · [Адаптер LMX: document.lm2:47421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-47421)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_fe7457cb56a543ce).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sselect_hyperslab`](../../docs/core_catalog/bindings/document.lm2#L47381)

  H5Sselect_hyperslab() выбирает область гиперслоя для добавления к текущей выбранной области для dataspace, указанного space_id.

  **Результат:** \herr_t

  **Форма вызова [`H5Sselect_hyperslab`](../../docs/core_catalog/bindings/document.lm2#L47381):**

  ```lm2
  document\hdf5\hdf5\H5Sselect_hyperslab(input_space_id input_op input_start input_stride input_count input_block)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  array `start`, `stride`, `count`,  и `block` должны иметь тот же размер, что и ранг dataspace. Например, если dataspace является размерным 4, каждый из этих parameter должен быть размерным array 1 размером 4.

  operator выбора `op` определяет, как новый выбор должен быть объединен с уже существующим выбором для dataspace. Поддерживаются следующие operator:

  <table>
  <tr>
  <td>#H5S_SELECT_SET</td>
  <td> Заменяет существующий выбор на
  parameter из этого вызова. Этот operator не поддерживает перекрывающиеся блоки. </td>
  </tr>
  <tr>
  <td>#H5S_SELECT_OR</td>
  <td>Добавляет новый выбор к существующему выбору.
  (Двоичный OR)</td>
  </tr>
  <tr>
  <td>#H5S_SELECT_AND</td>
  <td>Сохраняет только перекрывающиеся части нового выделения и существующего выделения.
  (Двоичный AND)</td>
  </tr>
  <tr>
  <td>#H5S_SELECT_XOR</td>
  <td>Сохраняет только элементы, являющиеся member новой выборки или существующей выборки, исключая элементы, являющиеся member обеих выборок. (Двоичный эксклюзивный-OR, XOR)
  </td>
  </tr>
  <tr>
  <td>#H5S_SELECT_NOTB</td>
  <td>Сохраняет только элементы существующего выделения, которых нет в новом выделении. </td>
  </tr>
  <tr>
  <td>#H5S_SELECT_NOTA</td>
  <td>Сохраняет только элементы нового выделения, которых нет в существующем выделении. </td>
  </tr>
  </table>

  array `start` определяет offset начального элемента указанной гиперплиты.

  array `stride` выбирает местоположения array из dataspace, причем каждое значение в array `stride` определяет, сколько элементов нужно переместить в каждом измерении. Установка значения в array `stride` на 1 перемещается к каждому элементу в этом измерении dataspace; установка значения `2` при выделении в array `stride` перемещается ко всем остальным элементам в этом измерении dataspace. Другими словами, `stride` определяет количество элементов, которые необходимо переместить из местоположения `start` в каждом измерении.

  Значения stride `0` не допускаются. Если parameter `stride` равен NULL,
  выбрана смежная гиперплита (как если бы каждому значению в array `stride` было присвоено значение `1`).

  array `count` определяет, сколько блоков выбрать из dataspace в каждом измерении.

  array `block` определяет размер блока элементов, выбранного из dataspace. Если для parameter `block` установлено значение NULL, размер блока по умолчанию равен одному элементу в каждом измерении (как если бы для каждого значения в array `block` было установлено значение `1`).

  Например, рассмотрим dataspace с размерностью 2 с настройками выбора гиперслоя следующим образом: offset `start` указано как [1,1], `stride` is [4,4], `count` is [3,7], and `block` равно [2,2].
  . В C эти настройки будут определять гиперплита, состоящая из 21 2х2 блоков элементов array, начинающихся с локации (1,1)  с выделенными блоками в локациях (1,1), (5,1), (9,1), (1,5), (5,5), etc.; в Фортране будут указывать гиперплиту, состоящую из 21 2x2
  блоки элементов array, начинающиеся с местоположения (2,2), , поскольку `start` индексируется на основе 0, с выбранными блоками в местоположениях (2,2), (6,2), (10,2), (2,6), (6,6), etc.

  Области, выбранные с помощью этой function, по умолчанию вызывают итерацию порядка C при выполнении ввода-вывода.

  Подпрограмма 1.4.0 Fortran, представленная в этом выпуске.

  -------------------------------------------------------------------------- Имя
  H5Sselect_hyperslab
   Цель Укажите гиперплиту для объединения с текущим выбором гиперплиты.

  Использование
  herr_t H5Sselect_hyperslab(dsid, op, start, stride, count, block) hid_t dsid;             IN: dataspace ID, выбранное для изменения H5S_seloper_t op;       IN: Операция, выполняемая с текущим выбором const hsize_t *start;        IN: offset начала гиперплиты const hsize_t *stride;       IN: stride hyperslab
  const hsize_t *count;        IN: количество блоков, включенных в гиперплиту.
  const hsize_t *block;        IN: Размер блока в гиперслое. Результат Неотрицательное значение в случае успеха/отрицательное значение в случае сбоя.

  Описание Сочетает выбор гиперслоя с текущим выбором для dataspace. Если текущий выбор не является гиперплитой, он освобождается, и переданные parameter гиперплиты объединяются с гиперплитой H5S_SEL_ALL (т. е. выделением, составляющим весь текущий экстент). Если STRIDE или BLOCK
  NULL, предполагается, что они установлены во всех '1'.

  Глобальные переменные
   Комментарии, ошибки и допущения
  Примеры
  История изменений
  --------------------------------------------------------------------------

  с: 1.0.0

  </details>

  **Реализация C:** [H5Shyper.c:10344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Shyper.c&lang=ru#line-10344)

  Источник: [H5Shyper.c:10317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Shyper.c&lang=ru#line-10317) · [H5Spublic.h:1138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=ru#line-1138) · [Адаптер LMX: document.lm2:47366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-47366)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_35fdb579fa434aac).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sselect_intersect_block`](../../docs/core_catalog/bindings/document.lm2#L54442)

  H5Sselect_intersect_block() проверяет, пересекается ли текущий выбор `space_id` в dataspace с блоком, указанным `start` и `end.`.

  **Результат:** \htri_t

  **Форма вызова [`H5Sselect_intersect_block`](../../docs/core_catalog/bindings/document.lm2#L54442):**

  ```lm2
  document\hdf5\hdf5\H5Sselect_intersect_block(input_space_id input_start input_end)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  start == `end` значение OK.

  --------------------------------------------------------------------------
  NAME
  H5Sselect_intersect_block
  назначение Проверить, пересекается ли текущий выбор с блоком USAGE
  htri_t H5Sselect_intersect_block(space_id, start, end) hid_t space1_id;         IN: ID of pointer dataspace для сравнения const hsize_t *start;    IN: Начальная координата блока const hsize_t *end;      IN: Противоположная ("ending") координата блока RETURNS true / false / FAIL описание Проверяет, пересекается ли текущий выбор в dataspace с заданным блоком.

  GLOBAL VARIABLES
  Комментарии, ошибки, предположения Предполагается, что начальная и конечная границы блока равны _inclusive_, поэтому начало == конечное значение OK.
  примеры ревизии LOG
  --------------------------------------------------------------------------

  Примечание. Предполагается, что границы блоков `start` и `end` являются инклюзивными, поэтому
  с: 1.10.6

  </details>

  **Реализация C:** [H5Sselect.c:2006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Sselect.c&lang=ru#line-2006)

  Источник: [H5Sselect.c:1983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Sselect.c&lang=ru#line-1983) · [H5Spublic.h:1247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=ru#line-1247) · [Адаптер LMX: document.lm2:54431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-54431)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_4c2d7946fb4256db).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sselect_none`](../../docs/core_catalog/bindings/document.lm2#L43863)

  space_id, чтобы не включать элементы.

  **Форма вызова [`H5Sselect_none`](../../docs/core_catalog/bindings/document.lm2#L43863):**

  ```lm2
  document\hdf5\hdf5\H5Sselect_none(input_spaceid)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------- NAME
  H5Sselect_none
   Цель Укажите, что в экстенте ничего не выбрано USAGE
  herr_t H5Sselect_none(dsid) hid_t dsid;             IN: dataspace ID выбора для изменения RETURNS Неотрицательное в случае успеха/Отрицательное в случае сбоя. Описание Эта function отменяет выбор всего экстента для dataspace.
  GLOBAL VARIABLES
  комментарии, ошибки, предположения примеры доработки LOG
  --------------------------------------------------------------------------

  с: 1.0.0

  </details>

  **Реализация C:** [H5Snone.c:1060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Snone.c&lang=ru#line-1060)

  Источник: [H5Snone.c:1042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Snone.c&lang=ru#line-1042) · [H5Spublic.h:1269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=ru#line-1269) · [Адаптер LMX: document.lm2:43851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-43851)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_4b996cfc3a7b767f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sselect_project_intersection`](../../docs/core_catalog/bindings/document.lm2#L43935)

  src_intersect_space_id и `src_space_id` проецируются от src_space до `dst_space` в случае успеха, отрицательные в случае неудачи.

  **Форма вызова [`H5Sselect_project_intersection`](../../docs/core_catalog/bindings/document.lm2#L43935):**

  ```lm2
  document\hdf5\hdf5\H5Sselect_project_intersection(input_src_space_id input_dst_space_id input_src_intersect_space_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  H5Sselect_project_intersection() вычисляет пересечение между двумя выборками dataspace и проецирует это пересечение в третий выбор. Это может быть полезно разработчикам VOL для реализации фрагментированных или виртуальных dataset.

  ------------------------------------------------------------------------- NAME
  H5Sselect_project_intersection

  Цель Проецирует пересечение выборок src_space_id и src_intersect_space_id в пределах выбора src_space_id в качестве
  выбор внутри выделения dst_space_id.

  USAGE
  hid_t H5Sselect_project_intersection(src_space_id,dst_space_d,src_intersect_space_id)
  hid_t src_space_id;         IN: Выбор, сопоставленный с dst_space_id и пересекающийся с src_intersect_space_id hid_t dst_space_id;         IN: Выбор, сопоставленный с src_space_id hid_t
  src_intersect_space_id; IN: Выбор, пересечение которого с src_space_id проецируется на dst_space_id для получения результата

  RETURNS dataspace с выбором, равным пересечению src_intersect_space_id и src_space_id, проецируемому от src_space до dst_space в случае успеха и отрицательному в случае неудачи.

  описание
  Проецирует пересечение выборок src_space и src_intersect_space в пределах выборки src_space как выборку в пределах выборки dst_space.  Результат помещаем в подборку new_space_ptr.

  GLOBAL VARIABLES
  . Комментарии, ошибки, предположения, примеры доработок LOG.
  --------------------------------------------------------------------------

  с: 1.10.6

  </details>

  **Реализация C:** [H5Sselect.c:2683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Sselect.c&lang=ru#line-2683)

  Источник: [H5Sselect.c:2650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Sselect.c&lang=ru#line-2650) · [H5Spublic.h:1285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=ru#line-1285) · [Адаптер LMX: document.lm2:43924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-43924)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_80450fca1855570c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sselect_shape_same`](../../docs/core_catalog/bindings/document.lm2#L43757)

  ------------------------------------------------------------------------- NAME H5Sselect_shape_same  Цель Проверить, имеют ли два выбора одинаковую форму USAGE htri_t H5Sselect_shape_same(space1_id, space2_id) hid_t space1_id; IN: ID of 1-й pointer dataspace для сравнения hid_t space2_id; IN: ID of 2-й pointer dataspace для сравнения RETURNS true/false/FAIL описание Проверяет, находится ли текущий выбор в dataspace имеют одинаковую размерность и форму.

  **Форма вызова [`H5Sselect_shape_same`](../../docs/core_catalog/bindings/document.lm2#L43757):**

  ```lm2
  document\hdf5\hdf5\H5Sselect_shape_same(input_space1_id input_space2_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ------------------------------------------------------------------------- NAME H5Sselect_shape_same  Цель Проверить, имеют ли два выбора одинаковую форму USAGE htri_t H5Sselect_shape_same(space1_id, space2_id) hid_t space1_id; IN: ID of 1-й pointer dataspace для сравнения hid_t space2_id; IN: ID of 2-й pointer dataspace для сравнения RETURNS true/false/FAIL описание Проверяет, находится ли текущий выбор в dataspace имеют одинаковую размерность и форму. В основном это используется для чтения всего выделенного фрагмента одним махом. GLOBAL VARIABLES комментарии, ошибки, предположения примеры ревизии LOG --------------------------------------------------------------------------

  </details>

  **Реализация C:** [H5Sselect.c:1904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Sselect.c&lang=ru#line-1904)

  Источник: [H5Sselect.c:1883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Sselect.c&lang=ru#line-1883) · [H5Spublic.h:1309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=ru#line-1309) · [Адаптер LMX: document.lm2:43738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-43738)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_0ea4eb14e5a5063f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sselect_valid`](../../docs/core_catalog/bindings/document.lm2#L43907)

  space_id находится в пределах dataspace, если используется текущее offset dataspace.

  **Форма вызова [`H5Sselect_valid`](../../docs/core_catalog/bindings/document.lm2#L43907):**

  ```lm2
  document\hdf5\hdf5\H5Sselect_valid(input_spaceid)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Подпрограмма 1.4.0 Fortran, представленная в этом выпуске.

  -------------------------------------------------------------------------- NAME
  H5Sselect_valid
   Цель Проверьте, вписывается ли выделение в экстент с заданным текущим offset.
  USAGE
  htri_t H5Sselect_valid(dsid) hid_t dsid;             IN: dataspace ID для запроса RETURNS: true, если выбранный фрагмент соответствует экстенту, false, если это не так, и отрицательное в случае ошибки.
  описание
  Определяет, вписывается ли текущий выбор по текущему offset в экстент dataspace.
  GLOBAL VARIABLES
  комментарии, ошибки, предположения примеры доработки LOG
  --------------------------------------------------------------------------

  с: 1.0.0

  </details>

  **Реализация C:** [H5Sselect.c:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Sselect.c&lang=ru#line-443)

  Источник: [H5Sselect.c:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Sselect.c&lang=ru#line-422) · [H5Spublic.h:1329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=ru#line-1329) · [Адаптер LMX: document.lm2:43895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-43895)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_30314a405f30a16a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sset_extent_none`](../../docs/core_catalog/bindings/document.lm2#L43800)

  1.10.7, 1.12.1 Поведение function изменилось. Предыдущее поведение заключалось в установке class #H5S_NO_CLASS. 1.4.0 Fortran. Была введена подпрограмма.

  **Форма вызова [`H5Sset_extent_none`](../../docs/core_catalog/bindings/document.lm2#L43800):**

  ```lm2
  document\hdf5\hdf5\H5Sset_extent_none(input_space_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ------------------------------------------------------------------------- NAME
  H5Sset_extent_none
   Цель Сбрасывает экстент dataspace обратно на "none"
  USAGE
  herr_t H5Sset_extent_none(space_id)
  hid_t space_id;         IN:  object Dataspace для сброса RETURNS Неотрицательное значение в случае успеха/Отрицательное значение в случае сбоя. Описание Эта function сбрасывает type dataspace на H5S_NULL без сохранения информации о размерах для dataspace.
  --------------------------------------------------------------------------

  с: 1.0.0

  </details>

  **Реализация C:** [H5S.c:1731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5S.c&lang=ru#line-1731)

  Источник: [H5S.c:1716](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5S.c&lang=ru#line-1716) · [H5Spublic.h:1347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=ru#line-1347) · [Адаптер LMX: document.lm2:43785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-43785)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_432941369edf0c84).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Sset_extent_simple`](../../docs/core_catalog/bindings/document.lm2#L52763)

  H5Sset_extent_simple() устанавливает или сбрасывает размер существующего dataspace.

  **Результат:** \herr_t

  **Форма вызова [`H5Sset_extent_simple`](../../docs/core_catalog/bindings/document.lm2#L52763):**

  ```lm2
  document\hdf5\hdf5\H5Sset_extent_simple(input_space_id input_rank input_dims input_max)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  dims — это array размером `rank`, который содержит новый размер каждого измерения в dataspace. `max` — это array ранга размера, который содержит максимальный размер каждого измерения в dataspace.

  Любой предыдущий экстент удаляется из dataspace, type dataspace устанавливается на #H5S_SIMPLE, а экстент устанавливается в соответствии с указанным.

  Добавлена ​​подпрограмма 1.4.0 Fortran.

  с: 1.0.0

  </details>

  **Реализация C:** [H5S.c:1208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5S.c&lang=ru#line-1208)

  Источник: [H5Spublic.h:1366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=ru#line-1366) · [Адаптер LMX: document.lm2:52751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-52751) · [H5Spublic.h:1392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Spublic.h&lang=ru#line-1392) · [Адаптер LMX: document.lm2:52751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-52751)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_ec6983e79dbfb335).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5set_free_list_limits`](../../docs/core_catalog/bindings/document.lm2#L44362)

  H5set_free_list_limits() устанавливает ограничения на размер всех type свободных списков. Библиотека HDF5 использует свободные списки для управления memory. Используемые type списков свободных: Обычные списки свободных управляют memory для отдельных внутренних structure данных. Списки свободных array управляют memory для array внутренних structure данных. Списки свободных блоков управляют memory для блоков byte произвольного размера. Фабричные свободные списки управляют memory для блоков byte фиксированного размера.

  **Результат:** \herr_t

  Успех: неотрицательный

  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5set_free_list_limits`](../../docs/core_catalog/bindings/document.lm2#L44362):**

  ```lm2
  document\hdf5\hdf5\H5set_free_list_limits(input_reg_global_lim input_reg_list_lim input_arr_global_lim input_arr_list_lim input_blk_global_lim input_blk_list_lim)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter определяют глобальные ограничения и ограничения для каждого списка; например, \p reg_global_limit и `reg_list_limit` ограничивают совокупный размер всех обычных списков свободных и размер каждого отдельного обычного списка свободных мест соответственно. Таким образом, если приложение устанавливает ограничение в 1 МБ для каждого из глобальных списков, может быть выделено до 4 МБ общего storage, по 1 МБ для каждого из списков обычного, массивного, блочного и заводского type.

  Настройки, заданные для списков свободного блокирования, дублируются для заводских списков свободного доступа. Таким образом, увеличение глобального ограничения на списки свободных блоков на x byte увеличит потенциальное использование memory свободных списков на 2x byte.

  Использование значения -1 для ограничения означает, что для указанного type списка свободных ресурсов ограничение не установлено.

  В этом выпуске изменена function 1.8.3 , позволяющая устанавливать заводские ограничения memory списка свободной memory.

  -------------------------------------------------------------------------
  function: H5set_free_list_limits

  Цель: Устанавливает ограничения на различные виды бесплатных списков.  Установка значения -1 для лимита означает отсутствие лимита этого type.  Эти ограничения являются глобальными для всей библиотеки.  Каждое ограничение "global" применяется только к свободным спискам этого type, поэтому, если приложение устанавливает ограничение 1 MB  для каждого из глобальных списков, может быть выделено до 3 MB  общего объема memory (1 МБ в каждом из списков обычного type, array и блока).

  Настройки списков свободной блокировки дублируются в заводских списках свободной блокировки.
  Заводские ограничения списка свободных номеров в настоящее время не могут быть установлены независимо.

  parameter:
  int reg_global_lim;  IN: Ограничение всей используемой memory списка свободных "regular" int reg_list_lim;    IN: Ограничение memory, используемой в каждом свободном списке "regular" int arr_global_lim;  IN: Ограничение всей используемой memory свободного списка "array" int arr_list_lim;    IN: Ограничение memory, используемой в каждом Список свободных "array" int blk_global_lim;  IN: Ограничение всей используемой memory списка свободных "block" int blk_list_lim;    IN: Ограничение memory, используемой в каждом списке свободных "block"

  с: 1.4.0

  </details>

  **Реализация C:** [H5.c:603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5.c&lang=ru#line-603)

  Источник: [H5.c:575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5.c&lang=ru#line-575) · [H5public.h:627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5public.h&lang=ru#line-627) · [Адаптер LMX: document.lm2:44342](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-44342)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_2890725324989596).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

<a id="example-capi_ca1d117fae20616d"></a>
### Пример на LMX · `H5Sget_simple_extent_npoints`

Создадим в HDF5 двумерное пространство данных с размерами 2 × 3 и передадим его идентификатор.

```lm2
DataPoints:
    document\hdf5\hdf5\hid_t: space
    return: document\hdf5\hdf5\hssize_t
    run:
        return: document\hdf5\hdf5\H5Sget_simple_extent_npoints(space)
```

Библиотека насчитывает 6 позиций. Размеры задают число элементов независимо от типа хранимых значений.

[`H5Sget_simple_extent_npoints`](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_ca1d117fae20616d) · [Исходные данные](../../docs/core_catalog/bindings/scientific_formats_hdf5.help.lm2#L53) · [Проверка вызова](../../docs/core_catalog/bindings/scientific_formats_hdf5.help.lm2#L67)

**Практические примеры**

- [Сохранить набор данных HDF5](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#scenario-more_data_hdf5_dataset)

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

- [`document\hdf5\H5Aclose`](../../docs/core_catalog/bindings/document.lm2#L42659)

  attr_id и освобождает идентификатор.

  **Результат:** SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Форма вызова [`H5Aclose`](../../docs/core_catalog/bindings/document.lm2#L42659):**

  ```lm2
  document\hdf5\hdf5\H5Aclose(input_attr_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Пример создания H5A_examples.c

  -------------------------------------------------------------------------
  function: H5Aclose

  Цель: Закрывает доступ к атрибуту и освобождает используемые им ресурсы. Незаконно впоследствии использовать тот же dataset ID в вызовах других function атрибутов.

  начиная с: 1.0.0

  см.: H5Acreate(), H5Aopen()

  </details>

  **Реализация C:** [H5A.c:2242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-2242)

  Источник: [H5A.c:2230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-2230) · [H5Apublic.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=ru#line-76) · [Адаптер LMX: document.lm2:42652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-42652)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_a0fd26888871d49e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aclose_async`](../../docs/core_catalog/bindings/document.lm2#L45721)

  ------------------------------------------------------------------------- function: H5Aclose_async

  **Результат:** SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Форма вызова [`H5Aclose_async`](../../docs/core_catalog/bindings/document.lm2#L45721):**

  ```lm2
  document\hdf5\hdf5\H5Aclose_async(input_app_file input_app_func input_app_line input_attr_id input_es_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: асинхронная версия H5Aclose.

  </details>

  **Реализация C:** [H5A.c:2272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-2272)

  Источник: [H5A.c:2262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-2262) · [H5Apublic.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=ru#line-97) · [Адаптер LMX: document.lm2:45705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-45705)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_71a0162bffe3ebb8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Acreate1`](../../docs/core_catalog/bindings/document.lm2#L50408)

  H5Acreate1() создает атрибут `name`, который прикрепляется к object, указанному идентификатором `loc_id.`.

  **Результат:** \hid_ti{атрибут}

  \deprecation_note{H5Acreate2()}

  \plist_unused{acpl}

  **Форма вызова [`H5Acreate1`](../../docs/core_catalog/bindings/document.lm2#L50408):**

  ```lm2
  document\hdf5\hdf5\H5Acreate1(input_loc_id input_name input_type_id input_space_id input_acpl_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Имя атрибута `name` должно быть уникальным для object.

  Атрибут создается с указанным datatype и dataspace type_id и `space_id.`

  1.8.0 . function H5Acreate() была переименована в H5Acreate1() и устарела в этом выпуске.

  ------------------------------------------------------------------------- Имя H5Acreate1 Цель Создает атрибут object Использование
  hid_t H5Acreate1(loc_id, name, type_id, space_id, acpl_id)
  hid_t loc_id;       IN: object (dataset или группа), к которому необходимо присоединить
  const char *name;   IN: Имя атрибута для создания hid_t type_id;      IN: ID datatype для атрибута. hid_t space_id;     IN: ID dataspace для атрибута. hid_t acpl_id;      IN: ID Список свойств создания (в настоящее время не используется). Результат Неотрицательное значение в случае успеха/H5I_INVALID_HID в случае сбоя.

  описание Эта function создает атрибут, который прикрепляется к object, указанному с помощью 'location_id'.  Имя, указанное с помощью 'name' для каждого атрибута object, должно быть уникальным для этого object.  'type_id'
  и 'space_id' создаются с помощью интерфейсов H5T и H5S соответственно.
  Атрибут ID, возвращаемый этой function, должен быть освобожден с помощью H5Aclose, иначе произойдет утечка ресурсов.

  Примечание. Устарело в пользу H5Acreate2.

  --------------------------------------------------------------------------

  с: 1.8.0

  см.: H5Aclose()

  </details>

  **Реализация C:** [H5Adeprec.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Adeprec.c&lang=ru#line-103)

  Источник: [H5Adeprec.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Adeprec.c&lang=ru#line-75) · [H5Apublic.h:1115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=ru#line-1115) · [Адаптер LMX: document.lm2:50395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-50395)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_fe298019fa21641b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Acreate2`](../../docs/core_catalog/bindings/document.lm2#L50453)

  H5Acreate2() создает атрибут `attr_name`, который прикрепляется к object, указанному идентификатором `loc_id.`.

  **Результат:** \hid_ti{атрибут}

  Успех: ID для созданного атрибута.

  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Acreate2`](../../docs/core_catalog/bindings/document.lm2#L50453):**

  ```lm2
  document\hdf5\hdf5\H5Acreate2(input_loc_id input_attr_name input_type_id input_space_id input_acpl_id input_aapl_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Имя атрибута `attr_name` должно быть уникальным для object.

  Атрибут создается с указанным datatype и dataspace type_id и `space_id.`.

  \plist_unused{aapl_id}

  Идентификатор атрибута, возвращаемый этой function, должен быть освобожден с помощью H5Aclose(), иначе произойдет утечка ресурсов.

  Пример создания H5A_examples.c

  --------------------------------------------------------------------------
  function: H5Acreate2

  Цель: Создает атрибут object.

  Использование:
  hid_t H5Acreate2(loc_id, attr_name, type_id, space_id, acpl_id,
  aapl_id)

  Описание: Эта function создает атрибут, прикрепленный к object, указанному с помощью 'loc_id'. Имя, указанное с помощью 'attr_name' для каждого атрибута object, должно быть уникальным для этого object. 'type_id' и 'space_id' создаются с помощью Интерфейсы H5T и H5S соответственно. Список свойств 'aapl_id' в настоящее время не используется, но будет использоваться в будущем для дополнительных свойств доступа к атрибутам. Атрибут ID, возвращаемый этой function, должен быть освобожден с помощью H5Aclose, иначе возникнут утечки ресурсов.

  parameter:
  hid_t loc_id;           IN: object (dataset или group), к которому присоединяется attribute.
  const char *attr_name;  IN: Имя атрибута для поиска и открытия hid_t type_id;          IN: ID datatype для атрибута hid_t space_id;         IN: ID dataspace для атрибута hid_t acpl_id;          IN: ID Список свойств создания hid_t aapl_id;          IN: ID Список свойств доступа к атрибуту (в настоящее время не используется)

  Примечание. Если `loc_id` является идентификатором файла, атрибут будет прикреплен к корневой группе этого файла.

  с: 1.8.0

  см.: H5Aclose()

  </details>

  **Реализация C:** [H5A.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-224)

  Источник: [H5A.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-190) · [H5Apublic.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=ru#line-108) · [Адаптер LMX: document.lm2:50437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-50437)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_5f674b5a598ecd95).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Acreate_async`](../../docs/core_catalog/bindings/document.lm2#L45283)

  ------------------------------------------------------------------------- function: H5Acreate_sync

  **Результат:** Успех: атрибут ID.
  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Acreate_async`](../../docs/core_catalog/bindings/document.lm2#L45283):**

  ```lm2
  document\hdf5\hdf5\H5Acreate_async(input_app_file input_app_func input_app_line input_loc_id input_attr_name input_type_id input_space_id input_acpl_id input_aapl_id input_es_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: Асинхронная версия H5Acreate.

  </details>

  **Реализация C:** [H5A.c:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-250)

  Источник: [H5A.c:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-239) · [H5Apublic.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=ru#line-149) · [Адаптер LMX: document.lm2:45257](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-45257)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_02345c5862070583).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Acreate_by_name`](../../docs/core_catalog/bindings/document.lm2#L49652)

  H5Acreate_by_name() создает атрибут `attr_name`, который прикрепляется к object, указанному `loc_id` и `obj_name.`.

  **Результат:** \hid_ti{атрибут}

  **Форма вызова [`H5Acreate_by_name`](../../docs/core_catalog/bindings/document.lm2#L49652):**

  ```lm2
  document\hdf5\hdf5\H5Acreate_by_name(input_loc_id input_obj_name input_attr_name input_type_id input_space_id input_acpl_id input_aapl_id input_lapl_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  loc_id — идентификатор местоположения; `obj_name` — имя object относительно `loc_id.`.

  Имя атрибута `attr_name` должно быть уникальным для object.

  Атрибут создается с указанным datatype и dataspace `type_id` и `space_id.`.

  \plist_unused{aapl_id}

  Список свойств доступа к ссылке `lapl_id` может предоставлять информацию о свойствах ссылок, необходимых для доступа к object. `obj_name.`

  --------------------------------------------------------------------------
  Имя
  H5Acreate_by_name
   Цель. Создает атрибут object.

  Использование
  hid_t H5Acreate_by_name(loc_id, obj_name, attr_name, type_id, space_id, acpl_id,
  aapl_id, lapl_id)
  hid_t loc_id;       IN: Object (dataset или group), к которому присоединяется attribute
  const char *obj_name;   IN: Имя object относительно местоположения const char *attr_name;  IN: Имя атрибута для поиска и открытия hid_t type_id;          IN: ID of datatype для атрибута hid_t space_id;         IN: ID of dataspace для атрибута hid_t acpl_id;          IN: ID of список свойств создания hid_t aapl_id;          IN: ID of Список свойств доступа к атрибуту (в настоящее время не используется) hid_t lapl_id;          IN: Список свойств доступа к ссылке Результат Неотрицательный в случае успеха/H5I_INVALID_HID в случае сбоя

  описание
  Эта function создает атрибут, прикрепленный к object, указанному с помощью «loc_id/obj_name».  Имя, указанное с помощью 'attr_name' для каждого атрибута object, должно быть уникальным для этого object.  'type_id' и 'space_id' создаются с использованием интерфейсов H5T и H5S соответственно.
  Список свойств 'aapl_id' в настоящее время не используется, но в будущем будет использоваться для дополнительных свойств доступа к атрибутам.  Возвращённый этой function attribute ID необходимо освободить с помощью H5Aclose, иначе возникнут утечки ресурсов.

  --------------------------------------------------------------------------

  с: 1.8.0

  </details>

  **Реализация C:** [H5A.c:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-372)

  Источник: [H5A.c:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-341) · [H5Apublic.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=ru#line-163) · [Адаптер LMX: document.lm2:49635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-49635)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_0514ae6409386204).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Acreate_by_name_async`](../../docs/core_catalog/bindings/document.lm2#L45035)

  ------------------------------------------------------------------------- function: H5Acreate_by_name_async

  **Результат:** Успех: атрибут ID.
  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Acreate_by_name_async`](../../docs/core_catalog/bindings/document.lm2#L45035):**

  ```lm2
  document\hdf5\hdf5\H5Acreate_by_name_async(input_app_file input_app_func input_app_line input_loc_id input_obj_name input_attr_name input_type_id input_space_id input_acpl_id input_aapl_id input_lapl_id input_es_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Назначение: Асинхронная версия H5Acreate_by_name.

  </details>

  **Реализация C:** [H5A.c:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-399)

  Источник: [H5A.c:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-388) · [H5Apublic.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=ru#line-203) · [Адаптер LMX: document.lm2:45007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-45007)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_efc2a4fcaf713b69).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Adelete`](../../docs/core_catalog/bindings/document.lm2#L48156)

  H5Adelete() удаляет атрибут, указанный по его имени, attr_name, из файла, dataset, группы или именованного datatype.

  **Результат:** \herr_t

  **Форма вызова [`H5Adelete`](../../docs/core_catalog/bindings/document.lm2#L48156):**

  ```lm2
  document\hdf5\hdf5\H5Adelete(input_loc_id input_attr_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Пример удаления H5A_examples.c

  ------------------------------------------------------------------------- NAME H5Adelete Цель Удаляет атрибут из местоположения USAGE
  herr_t H5Adelete(loc_id, name) hid_t loc_id;       IN: object (dataset или группа), для удаления атрибута из const char *name;   IN: Имя удаляемого атрибута. RETURNS Неотрицательное значение в случае успеха/Отрицательное значение в случае сбоя. Описание Эта function удаляет именованный атрибут из dataset или группы.
  --------------------------------------------------------------------------

  внимание: эту function не следует использовать, когда на `loc_id.` открыты другие идентификаторы атрибутов. Это может привести к изменению внутренних index атрибутов и к тому, что будущие записи в открытые атрибуты приведут к неверным результатам.

  с: 1.0.0

  </details>

  **Реализация C:** [H5A.c:2047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-2047)

  Источник: [H5A.c:2032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-2032) · [H5Apublic.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=ru#line-219) · [Адаптер LMX: document.lm2:48146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-48146)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_b4f05fd1e24a02c6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Adelete_by_idx`](../../docs/core_catalog/bindings/document.lm2#L48722)

  H5Adelete_by_idx() удаляет из object атрибут, указанный его местоположением в index.

  **Результат:** \herr_t

  **Форма вызова [`H5Adelete_by_idx`](../../docs/core_catalog/bindings/document.lm2#L48722):**

  ```lm2
  document\hdf5\hdf5\H5Adelete_by_idx(input_loc_id input_obj_name input_idx_type input_order input_n input_lapl_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  object, из которого необходимо удалить атрибут, указывается идентификатором местоположения и именем `loc_id` и obj_name соответственно.

  Атрибут, который нужно удалить, определяется позицией в index `n.`. type index определяется `idx_type.`. Порядок, в котором index должен проходиться, определяется порядком. Например, если для `idx_type`, `order`,
   и `n` установлены значения #H5_INDEX_NAME, #H5_ITER_INC и 5,
  соответственно, пятый атрибут в лексикографическом порядке имен атрибутов будет удален.

  Список свойств доступа к ссылке, `lapl_id`, может предоставлять информацию о свойствах ссылок, необходимых для доступа к object, `obj_name.`

  --------------------------------------------------------------------------
  Имя
  H5Adelete_by_idx
  Назначение
  Удаляет attribute из location по его положению в index.

  Использование
  herr_t H5Adelete_by_idx(loc_id, obj_name, idx_type, order, n, lapl_id)
  hid_t loc_id;           IN: базовая location object
  const char *obj_name;   IN: имя object относительно location
  H5_index_t idx_type;    IN: type используемого index
  H5_iter_order_t order;  IN: порядок обхода index
  hsize_t n;              IN: offset внутри index
  hid_t lapl_id;          IN: link access property list
  Результат
  Неотрицательное значение при успехе, отрицательное при ошибке.

  Описание
  Удаляет attribute object, используя index IDX_TYPE для удаления attribute с номером N
  в направлении ORDER. object задаётся путём OBJ_NAME относительно LOC_ID. Чтобы удалить
  attribute object, указанного самим LOC_ID, передайте "." в OBJ_NAME. Link access property list LAPL_ID управляет обходом иерархии group при поиске
  конечного object по OBJ_NAME.
  --------------------------------------------------------------------------

  с: 1.8.0

  </details>

  **Реализация C:** [H5A.c:2179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-2179)

  Источник: [H5A.c:2154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-2154) · [H5Apublic.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=ru#line-245) · [Адаптер LMX: document.lm2:48705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-48705)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_84035a3dda762a92).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Adelete_by_name`](../../docs/core_catalog/bindings/document.lm2#L49592)

  H5Adelete_by_name() удаляет атрибут `attr_name` из object, указанного местоположением и именем, `loc_id` и obj_name соответственно.

  **Результат:** \herr_t

  **Форма вызова [`H5Adelete_by_name`](../../docs/core_catalog/bindings/document.lm2#L49592):**

  ```lm2
  document\hdf5\hdf5\H5Adelete_by_name(input_loc_id input_obj_name input_attr_name input_lapl_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Список свойств доступа к ссылке, `lapl_id`, может предоставлять информацию о свойствах ссылок, необходимых для доступа к object, `obj_name.`

  --------------------------------------------------------------------------
  Имя
  H5Adelete_by_name
  Назначение
  Удаляет attribute из location.
  Использование
  herr_t H5Adelete_by_name(loc_id, obj_name, attr_name, lapl_id)
  hid_t loc_id;           IN: базовая location object
  const char *obj_name;   IN: имя object относительно location
  const char *attr_name;  IN: имя удаляемого attribute
  hid_t lapl_id;          IN: link access property list
  Результат
  Неотрицательное значение при успехе, отрицательное при ошибке.
  Описание
  Удаляет attribute с указанным именем из object.
  --------------------------------------------------------------------------

  с: 1.8.0

  </details>

  **Реализация C:** [H5A.c:2108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-2108)

  Источник: [H5A.c:2091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-2091) · [H5Apublic.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=ru#line-285) · [Адаптер LMX: document.lm2:49579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-49579)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_1646fdc13000b899).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aexists`](../../docs/core_catalog/bindings/document.lm2#L48287)

  H5Aexists() определяет, существует ли атрибут `attr_name` для object, указанного `obj_id.`.

  **Результат:** \htri_t

  Успех: верно/неверно
  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5Aexists`](../../docs/core_catalog/bindings/document.lm2#L48287):**

  ```lm2
  document\hdf5\hdf5\H5Aexists(input_obj_id input_attr_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5Aexists

  Цель: Проверяет, существует ли атрибут с заданным именем в открытом object.

  с: 1.8.0

  </details>

  **Реализация C:** [H5A.c:2415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-2415)

  Источник: [H5A.c:2403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-2403) · [H5Apublic.h:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=ru#line-311) · [Адаптер LMX: document.lm2:48276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-48276)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_0e84712e82e06700).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aexists_async`](../../docs/core_catalog/bindings/document.lm2#L45675)

  ------------------------------------------------------------------------- Имя H5Aexists_async Назначение Асинхронная версия H5Aexists Результат Неотрицательное значение в случае успеха/Отрицательное значение в случае неудачи --------------------------------------------------------------------------

  **Форма вызова [`H5Aexists_async`](../../docs/core_catalog/bindings/document.lm2#L45675):**

  ```lm2
  document\hdf5\hdf5\H5Aexists_async(input_app_file input_app_func input_app_line input_obj_id input_attr_name input_exists input_es_id)
  ```

  **Реализация C:** [H5A.c:2443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-2443)

  Источник: [H5A.c:2434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-2434) · [H5Apublic.h:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=ru#line-330) · [Адаптер LMX: document.lm2:45656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-45656)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_fcf0d63c7ff3dd8d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aexists_by_name`](../../docs/core_catalog/bindings/document.lm2#L49611)

  H5Aexists_by_name() определяет, существует ли атрибут attr_name у object. Этот object определяется его местоположением и именем `loc_id` и `obj_name` соответственно.

  **Результат:** \htri_t

  Успех: верно/неверно
  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5Aexists_by_name`](../../docs/core_catalog/bindings/document.lm2#L49611):**

  ```lm2
  document\hdf5\hdf5\H5Aexists_by_name(input_obj_id input_obj_name input_attr_name input_lapl_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  loc_id указывает местоположение в файле, содержащем object.
  obj_name — это имя object, к которому прикреплен атрибут, и может быть относительным именем относительно `loc_id` или абсолютным именем в зависимости от корневой группы файла.

  Список свойств доступа к ссылке `lapl_id` может предоставлять информацию о свойствах ссылок, необходимых для доступа к obj_name.

  -------------------------------------------------------------------------
  function: H5Aexists_by_name

  Цель: Проверяет, существует ли в object атрибут с заданным именем.

  с: 1.8.0

  </details>

  **Реализация C:** [H5A.c:2528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-2528)

  Источник: [H5A.c:2517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-2517) · [H5Apublic.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=ru#line-342) · [Адаптер LMX: document.lm2:49596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-49596)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_4c7f9d006f5c4bdc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aexists_by_name_async`](../../docs/core_catalog/bindings/document.lm2#L45090)

  ------------------------------------------------------------------------- NAME H5Aexists_by_name_async Назначение Асинхронная версия H5Aexists_by_name RETURNS Неотрицательный в случае успеха/Отрицательный в случае неудачи -------------------------------------------------------------------------------------------------------

  **Форма вызова [`H5Aexists_by_name_async`](../../docs/core_catalog/bindings/document.lm2#L45090):**

  ```lm2
  document\hdf5\hdf5\H5Aexists_by_name_async(input_app_file input_app_func input_app_line input_loc_id input_obj_name input_attr_name input_exists input_lapl_id input_es_id)
  ```

  **Реализация C:** [H5A.c:2556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-2556)

  Источник: [H5A.c:2547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-2547) · [H5Apublic.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=ru#line-373) · [Адаптер LMX: document.lm2:45069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-45069)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_a758938329d7163b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aget_create_plist`](../../docs/core_catalog/bindings/document.lm2#L42632)

  ------------------------------------------------------------------------- NAME H5Aget_create_plist function Получает копию списка свойств создания для атрибута USAGE hssize_t H5Aget_create_plist (attr_id, buf_size, buf) hid_t attr_id; IN: Attribute для получения имени RETURNS Эта function возвращает ID копии списка свойств создания атрибута, или H5I_INVALID_HID при сбое.

  **Форма вызова [`H5Aget_create_plist`](../../docs/core_catalog/bindings/document.lm2#L42632):**

  ```lm2
  document\hdf5\hdf5\H5Aget_create_plist(input_attr_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ERRORS

  описание Эта function возвращает копию списка свойств создания атрибута.  Полученный ID необходимо закрыть с помощью H5Pclose(), иначе произойдет утечка ресурсов.
  --------------------------------------------------------------------------

  </details>

  **Реализация C:** [H5A.c:1190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-1190)

  Источник: [H5A.c:1170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-1170) · [H5Apublic.h:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=ru#line-387) · [Адаптер LMX: document.lm2:42624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-42624)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_6bad3d29eebdb24e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aget_info`](../../docs/core_catalog/bindings/document.lm2#L53193)

  H5Aget_info() извлекает информацию об атрибуте, находя атрибут с идентификатором атрибута `attr_id.`. Информация об атрибуте возвращается в структуре `ainfo`.

  **Результат:** \herr_t

  **Форма вызова [`H5Aget_info`](../../docs/core_catalog/bindings/document.lm2#L53193):**

  ```lm2
  document\hdf5\hdf5\H5Aget_info(input_attr_id input_ainfo)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: 1.8.0

  </details>

  **Реализация C:** [H5A.c:1423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-1423)

  Источник: [H5Apublic.h:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=ru#line-408) · [Адаптер LMX: document.lm2:53183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53183) · [H5Apublic.h:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=ru#line-425) · [Адаптер LMX: document.lm2:53183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53183)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_fe0997a5589d0065).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aget_info_by_idx`](../../docs/core_catalog/bindings/document.lm2#L48773)

  H5Aget_info_by_idx() извлекает информацию для атрибута, прикрепленного к object, который определяется его местоположением и именем, `loc_id` и `obj_name` соответственно. Атрибут находится по его индексной позиции, а информация об атрибуте возвращается в структуре `ainfo`.

  **Результат:** \herr_t

  **Форма вызова [`H5Aget_info_by_idx`](../../docs/core_catalog/bindings/document.lm2#L48773):**

  ```lm2
  document\hdf5\hdf5\H5Aget_info_by_idx(input_loc_id input_obj_name input_idx_type input_order input_n input_ainfo input_lapl_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Атрибут находится с помощью type index, порядка обхода index и позиции в index `idx_type`, order и `n` соответственно.

  Список свойств доступа к ссылке `lapl_id` может предоставлять информацию о свойствах ссылок, необходимых для доступа к object `obj_name.`.

  с: 1.8.0

  </details>

  **Реализация C:** [H5A.c:1522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-1522)

  Источник: [H5Apublic.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=ru#line-427) · [Адаптер LMX: document.lm2:48751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-48751) · [H5Apublic.h:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=ru#line-460) · [Адаптер LMX: document.lm2:48751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-48751)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_4d4120c7e31283ee).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aget_info_by_name`](../../docs/core_catalog/bindings/document.lm2#L49718)

  H5Aget_info_by_name() извлекает информацию для атрибута attr_name, который прикреплен к object, указанному его местоположением и именем, `loc_id` и `obj_name` соответственно. Информация об атрибуте возвращается в структуре `ainfo`.

  **Результат:** \herr_t

  **Форма вызова [`H5Aget_info_by_name`](../../docs/core_catalog/bindings/document.lm2#L49718):**

  ```lm2
  document\hdf5\hdf5\H5Aget_info_by_name(input_loc_id input_obj_name input_attr_name input_ainfo input_lapl_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Список свойств доступа к ссылке `lapl_id` может предоставлять информацию о свойствах ссылок, необходимых для доступа к object `obj_name.`.

  с: 1.8.0

  </details>

  **Реализация C:** [H5A.c:1463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-1463)

  Источник: [H5Apublic.h:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=ru#line-463) · [Адаптер LMX: document.lm2:49701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-49701) · [H5Apublic.h:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=ru#line-489) · [Адаптер LMX: document.lm2:49701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-49701)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_6dac06d814b2b705).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aget_name`](../../docs/core_catalog/bindings/document.lm2#L56308)

  H5Aget_name() извлекает имя атрибута, указанного идентификатором `attr_id.`.

  **Результат:** Возвращает длину имени атрибута, которая в случае успеха может быть длиннее `buf_size`. В противном случае возвращает отрицательное значение.

  **Форма вызова [`H5Aget_name`](../../docs/core_catalog/bindings/document.lm2#L56308):**

  ```lm2
  document\hdf5\hdf5\H5Aget_name(input_attr_id input_buf_size input_buf)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  \details_namelen{атрибут,H5Aget_name}

  с: 1.0.0

  </details>

  **Реализация C:** [H5A.c:1243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-1243)

  Источник: [H5Apublic.h:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=ru#line-492) · [Адаптер LMX: document.lm2:56296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-56296) · [H5Apublic.h:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=ru#line-513) · [Адаптер LMX: document.lm2:56296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-56296)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_20576538e4077374).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aget_name_by_idx`](../../docs/core_catalog/bindings/document.lm2#L49038)

  H5Aget_name_by_idx() извлекает имя атрибута, прикрепленного к object, которое определяется его местоположением и именем, `loc_id` и `obj_name` соответственно. Атрибут располагается по его индексной позиции, размер имени указывается в `size`, а имя атрибута возвращается в `name.`.

  **Результат:** Возвращает размер имени атрибута в byte в случае успеха; в противном случае возвращает отрицательное значение.

  **Форма вызова [`H5Aget_name_by_idx`](../../docs/core_catalog/bindings/document.lm2#L49038):**

  ```lm2
  document\hdf5\hdf5\H5Aget_name_by_idx(input_loc_id input_obj_name input_idx_type input_order input_n input_name input_size input_lapl_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Атрибут находится с помощью type index, порядка обхода index и позиции в index `idx_type`, order и `n` соответственно.

  \details_namelen{атрибут,H5Aget_name_by_idx}

  Список свойств доступа к ссылке `lapl_id` может предоставлять информацию о свойствах ссылок, необходимых для доступа к object `obj_name.`.

  с: 1.8.0

  </details>

  **Реализация C:** [H5A.c:1308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-1308)

  Источник: [H5Apublic.h:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=ru#line-515) · [Адаптер LMX: document.lm2:49015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-49015) · [H5Apublic.h:552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=ru#line-552) · [Адаптер LMX: document.lm2:49015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-49015)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_2d6885fa998466fa).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aget_num_attrs`](../../docs/core_catalog/bindings/document.lm2#L43321)

  ------------------------------------------------------------------------- NAME H5Aget_num_attrs  Цель Определяет количество атрибутов, прикрепленных к object.

  **Форма вызова [`H5Aget_num_attrs`](../../docs/core_catalog/bindings/document.lm2#L43321):**

  ```lm2
  document\hdf5\hdf5\H5Aget_num_attrs(input_loc_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ------------------------------------------------------------------------- NAME H5Aget_num_attrs  Цель Определяет количество атрибутов, прикрепленных к object. Примечание. Устарело в пользу H5Oget_info[_by_idx] USAGE int H5Aget_num_attrs (loc_id) hid_t loc_id; IN: object (dataset или группа), который будет запрошен RETURNS Количество атрибутов в случае успеха, отрицательное значение в случае сбоя. Описание Эта function возвращает количество атрибутов, прикрепленных к dataset или группе, 'location_id'. Примечание Устарело в пользу H5Oget_info ---------------------------------------------------------------------------

  </details>

  **Реализация C:** [H5Adeprec.c:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Adeprec.c&lang=ru#line-312)

  Источник: [H5Adeprec.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Adeprec.c&lang=ru#line-293) · [H5Apublic.h:1150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=ru#line-1150) · [Адаптер LMX: document.lm2:43312](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-43312)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_975f49262a29152c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aget_space`](../../docs/core_catalog/bindings/document.lm2#L42640)

  ------------------------------------------------------------------------- NAME H5Aget_space  Цель Получает копию dataspace для атрибута USAGE hid_t H5Aget_space (attr_id) hid_t attr_id; IN: Attribute для получения dataspace RETURNS dataspace ID в случае успеха, H5I_INVALID_HID в случае сбоя

  **Форма вызова [`H5Aget_space`](../../docs/core_catalog/bindings/document.lm2#L42640):**

  ```lm2
  document\hdf5\hdf5\H5Aget_space(input_attr_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  описание Эта function извлекает копию dataspace для атрибута.
  dataspace ID, возвращаемое этой function, должно быть освобождено с помощью H5Sclose, иначе возникнут утечки ресурсов.
  --------------------------------------------------------------------------

  </details>

  **Реализация C:** [H5A.c:1099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-1099)

  Источник: [H5A.c:1082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-1082) · [H5Apublic.h:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=ru#line-556) · [Адаптер LMX: document.lm2:42624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-42624)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_8bbcf81a661432e0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aget_storage_size`](../../docs/core_catalog/bindings/document.lm2#L42671)

  ------------------------------------------------------------------------- function: H5Aget_storage_size

  **Результат:** Успех: объем памяти, выделенный для атрибута.  return value может быть нулевым, если данные не были сохранены.

  Провал: ноль

  -------------------------------------------------------------------------

  **Форма вызова [`H5Aget_storage_size`](../../docs/core_catalog/bindings/document.lm2#L42671):**

  ```lm2
  document\hdf5\hdf5\H5Aget_storage_size(input_attr_id)
  ```

  <a id="worked-capi_5356d9e14626f9b1"></a>
  **Пример на LMX · `H5Aget_storage_size`**

  Соберём входные данные для `H5Aget_storage_size` в одном описании метода.

  ```lm2
  ReadH5AgetStorageSize:
      document\hdf5\hdf5\hid_t: attr_id
      return: document\hdf5\hdf5\hsize_t
      run:
          return: document\hdf5\hdf5\H5Aget_storage_size(attr_id)
  ```

  При вызове `run` получим значение типа `hsize_t`. Его можно передать следующему методу с таким же типом входа.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Назначение: возвращает размер storage, необходимый для этого атрибута.

  </details>

  **Реализация C:** [H5A.c:1384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-1384)

  Источник: [H5A.c:1369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-1369) · [H5Apublic.h:575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=ru#line-575) · [Адаптер LMX: document.lm2:42663](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-42663)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_5356d9e14626f9b1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aget_type`](../../docs/core_catalog/bindings/document.lm2#L42648)

  ------------------------------------------------------------------------- NAME H5Aget_type  Цель Получает копию datatype для атрибута USAGE hid_t H5Aget_type (attr_id) hid_t attr_id; IN: Attribute для получения datatype RETURNS datatype ID в случае успеха, H5I_INVALID_HID в случае неудачи

  **Форма вызова [`H5Aget_type`](../../docs/core_catalog/bindings/document.lm2#L42648):**

  ```lm2
  document\hdf5\hdf5\H5Aget_type(input_attr_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  описание Эта function извлекает копию datatype для атрибута.
  datatype ID, возвращаемый этой function, должен быть освобожден с помощью H5Tclose, иначе произойдет утечка ресурсов.
  --------------------------------------------------------------------------

  </details>

  **Реализация C:** [H5A.c:1143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-1143)

  Источник: [H5A.c:1126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-1126) · [H5Apublic.h:593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=ru#line-593) · [Адаптер LMX: document.lm2:42624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-42624)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_b7cbf7e27b1750ae).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aiterate1`](../../docs/core_catalog/bindings/document.lm2#L55881)

  H5Aiterate1() перебирает атрибуты object, указанные его идентификатором `loc_id.`. object может быть группой, dataset или именованным datatype. Для каждого атрибута object операторной function `op.` передаются `op_data` и некоторая дополнительная информация, указанная ниже. Итерация начинается с атрибута, указанного его index `idx`; index следующего атрибута, который будет обработан operator op, возвращается в `idx.`. Если `idx` является null pointer, то обрабатываются все атрибуты.

  **Результат:** \herr_t

  \deprecation_note{H5Aiterate2()}

  **Форма вызова [`H5Aiterate1`](../../docs/core_catalog/bindings/document.lm2#L55881):**

  ```lm2
  document\hdf5\hdf5\H5Aiterate1(input_loc_id input_idx input_op input_op_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  1.8.0 function `H5Aiterate` была переименована в H5Aiterate1() и признана устаревшей в этом выпуске.

  предупреждение: добавление или удаление атрибутов object во время итерации приведет к неопределенному поведению.

  \callback_note

  с: 1.0.0

  </details>

  **Реализация C:** [H5Adeprec.c:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Adeprec.c&lang=ru#line-387)

  Источник: [H5Apublic.h:1170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=ru#line-1170) · [Адаптер LMX: document.lm2:55866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55866) · [H5Apublic.h:1205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=ru#line-1205) · [Адаптер LMX: document.lm2:55866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55866)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_9d0781221bf87a8a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aiterate2`](../../docs/core_catalog/bindings/document.lm2#L47942)

  H5Aiterate2() выполняет итерацию по атрибутам, прикрепленным к dataset, именованному datatype или группе, как указано в `loc_id.`. Для каждого атрибута предоставленные пользователем данные `op_data` с дополнительной информацией, как определено ниже, передаются пользовательской function `op`, которая работает с этим атрибутом.

  **Результат:** \herr_t Далее обратите внимание, что эта function возвращает return value последнего operator, если оно было ненулевым, что может быть отрицательным значением, нулевым, если были обработаны все атрибуты, или положительным значением, указывающим на успех короткого замыкания.

  **Форма вызова [`H5Aiterate2`](../../docs/core_catalog/bindings/document.lm2#L47942):**

  ```lm2
  document\hdf5\hdf5\H5Aiterate2(input_loc_id input_idx_type input_order input_idx input_op input_op_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Порядок итерации и перебираемые атрибуты задаются тремя parameter: type index idx_type; порядок перемещения index, order; и позиция атрибута в index `idx.`. Следующий атрибут, над которым нужно работать, определяется `idx`, позицией в index.

  Например, если для `idx_type`, `order`,  и `idx` установлено значение
  #H5_INDEX_NAME, #H5_ITER_INC и 5 соответственно, рассматриваемый атрибут является пятым атрибутом от начала буквенно-цифрового index имен атрибутов. Если для `order` установлено значение
  #H5_ITER_DEC, это будет пятый атрибут с конца index.

  parameter `idx` передается при вызове H5Aiterate2() с одним значением и может быть возвращен с другим значением. Переданное значение идентифицирует parameter, с которым нужно работать в первую очередь; возвращаемое значение идентифицирует parameter, над которым нужно работать на следующем этапе итерации.

  Примечание. Эта function также доступна через макрос H5Aiterate().

  предупреждение: добавление или удаление атрибутов object во время итерации приведет к неопределенному поведению.

  \callback_note

  с: 1.8.0

  </details>

  **Реализация C:** [H5A.c:1884](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-1884)

  Источник: [H5Apublic.h:615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=ru#line-615) · [Адаптер LMX: document.lm2:47921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-47921) · [H5Apublic.h:671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=ru#line-671) · [Адаптер LMX: document.lm2:47921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-47921)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_1ac777da486ea72a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aiterate_by_name`](../../docs/core_catalog/bindings/document.lm2#L49103)

  H5Aiterate_by_name() выполняет итерацию по атрибутам, прикрепленным к dataset или группе, указанным с помощью `loc_id` и `obj_name.`. Для каждого атрибута предоставленные пользователем данные `op_data` с дополнительной информацией, как определено ниже, передаются пользовательской function `op`, которая работает с этим атрибутом.

  **Результат:** \herr_t Далее обратите внимание, что эта function возвращает return value последнего operator, если оно не равно нулю, что может быть отрицательным значением, нулем, если были обработаны все атрибуты, или положительным значением, указывающим на успех короткого замыкания.

  **Форма вызова [`H5Aiterate_by_name`](../../docs/core_catalog/bindings/document.lm2#L49103):**

  ```lm2
  document\hdf5\hdf5\H5Aiterate_by_name(input_loc_id input_obj_name input_idx_type input_order input_idx input_op input_op_data input_lapl_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Порядок итерации и перебираемые атрибуты задаются тремя parameter: type index `idx_type`; порядок обхода index — `order`; и позиция атрибута в index `idx.`. Следующий атрибут, над которым нужно работать, определяется `idx`, позицией в index.

  Например, если для `idx_type`, `order`,  и `idx` установлено значение
  #H5_INDEX_NAME, #H5_ITER_INC и 5 соответственно, рассматриваемый атрибут является пятым атрибутом от начала буквенно-цифрового index имен атрибутов. Если для `order` установлено значение
  #H5_ITER_DEC, это будет пятый атрибут с конца index.

  parameter `idx` передается при вызове H5Aiterate_by_name() с одним значением и может быть возвращен с другим значением. Переданное значение идентифицирует parameter, с которым нужно работать в первую очередь; возвращаемое значение идентифицирует parameter, над которым нужно работать на следующем этапе итерации.

  Список свойств доступа к ссылке `lapl_id` может предоставлять информацию о свойствах ссылок, необходимых для доступа к object `obj_name.`.

  предупреждение: добавление или удаление атрибутов object во время итерации приведет к неопределенному поведению.

  с: 1.8.0

  </details>

  **Реализация C:** [H5A.c:1976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-1976)

  Источник: [H5Apublic.h:674](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=ru#line-674) · [Адаптер LMX: document.lm2:49077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-49077) · [H5Apublic.h:731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=ru#line-731) · [Адаптер LMX: document.lm2:49077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-49077)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_6d524909ba995f2a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aopen`](../../docs/core_catalog/bindings/document.lm2#L50222)

  H5Aopen() открывает существующий атрибут `attr_name`, прикрепленный к object, указанному идентификатором object `obj_id.`.

  **Результат:** \hid_ti{атрибут}

  **Форма вызова [`H5Aopen`](../../docs/core_catalog/bindings/document.lm2#L50222):**

  ```lm2
  document\hdf5\hdf5\H5Aopen(input_obj_id input_attr_name input_aapl_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  \plist_unused{aapl_id}

  Эту function H5Aopen_by_idx() или H5Aopen_by_name() необходимо вызвать до того, как к атрибуту можно будет получить доступ для каких-либо дальнейших целей, включая чтение, запись или любую модификацию.

  Идентификатор атрибута, возвращаемый этой function, должен быть освобожден с помощью H5Aclose(), иначе произойдет утечка ресурсов.

  Пример чтения H5A_examples.c

  ------------------------------------------------------------------------- Имя H5Aopen
  Назначение
  Открывает атрибут object, просматривая имя атрибута Использование
  hid_t H5Aopen(loc_id, attr_name, aapl_id)
  hid_t loc_id;           IN: Object, этот атрибут прикреплен к const char *attr_name;  IN: Name атрибута для поиска и открытия списка свойств доступа к hid_t aapl_id;          IN: Attribute Результат
  ID of атрибут в случае успеха, H5I_INVALID_HID в случае сбоя

  описание Эта function открывает для доступа существующий атрибут.  Указанное имя атрибута используется для поиска соответствующего атрибута object.  Атрибут ID, возвращаемый этой function, должен быть освобожден с помощью H5Aclose, иначе произойдет утечка ресурсов.
  --------------------------------------------------------------------------

  начиная с: 1.8.0

  см.: H5Aclose(), H5Acreate()

  </details>

  **Реализация C:** [H5A.c:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-540)

  Источник: [H5A.c:520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-520) · [H5Apublic.h:735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=ru#line-735) · [Адаптер LMX: document.lm2:50210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-50210)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_f1808fe2c82132a8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aopen_async`](../../docs/core_catalog/bindings/document.lm2#L45544)

  -------------------------------------------------------------------------- NAME H5Aopen_async Назначение Асинхронная версия H5Aopen

  **Форма вызова [`H5Aopen_async`](../../docs/core_catalog/bindings/document.lm2#L45544):**

  ```lm2
  document\hdf5\hdf5\H5Aopen_async(input_app_file input_app_func input_app_line input_obj_id input_attr_name input_aapl_id input_es_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Атрибут RETURNS
  ID of в случае успеха, H5I_INVALID_HID в случае неудачи.

  --------------------------------------------------------------------------

  </details>

  **Реализация C:** [H5A.c:565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-565)

  Источник: [H5A.c:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-554) · [H5Apublic.h:768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=ru#line-768) · [Адаптер LMX: document.lm2:45522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-45522)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_caecdb2af59f269f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aopen_by_idx`](../../docs/core_catalog/bindings/document.lm2#L48746)

  H5Aopen_by_idx() открывает существующий атрибут, прикрепленный к object, указанному по местоположению и имени, `loc_id` и obj_name соответственно.

  **Результат:** \hid_ti{атрибут}

  **Форма вызова [`H5Aopen_by_idx`](../../docs/core_catalog/bindings/document.lm2#L48746):**

  ```lm2
  document\hdf5\hdf5\H5Aopen_by_idx(input_loc_id input_obj_name input_idx_type input_order input_n input_aapl_id input_lapl_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Атрибут идентифицируется type index, порядком обхода index и позицией в index `idx_type`, `order`  и n соответственно.

  \plist_unused{aapl_id}

  Список свойств доступа к ссылке `lapl_id` может предоставлять информацию о свойствах ссылок, необходимых для доступа к object `obj_name.`.

  Эту function H5Aopen() или H5Aopen_by_name() необходимо вызвать перед тем, как к атрибуту можно будет получить доступ для каких-либо дальнейших целей, включая чтение, запись или любое изменение.

  Идентификатор атрибута, возвращаемый этой function, должен быть освобожден с помощью H5Aclose(), иначе произойдет утечка ресурсов.

  -------------------------------------------------------------------------
  Имя
  H5Aopen_by_idx
   Цель Открывает n-й атрибут object в соответствии с порядком внутри index Использование
  hid_t H5Aopen_by_idx(loc_id, obj_ame, idx_type, order, n, aapl_id, lapl_id)
  hid_t loc_id;           IN: object, к которому привязан attribute.
  const char *obj_name;   IN: Имя object относительно местоположения H5_index_t idx_type;    IN: type используемого index
  H5_iter_order_t order;  IN: порядок перебора index hsize_t n;              IN: индексный атрибут (на основе 0) для открытия hid_t aapl_id;          IN: Атрибут списка свойств доступа к атрибуту hid_t lapl_id;          IN: Ссылка на список свойств доступа Возвращаемое значение
  ID атрибута в случае успеха, H5I_INVALID_HID в случае сбоя

  описание Эта function открывает для доступа существующий атрибут.  Указанный index атрибута используется для поиска соответствующего атрибута object.  Атрибут ID, возвращаемый этой function, должен быть освобожден с помощью H5Aclose, иначе произойдет утечка ресурсов.
  --------------------------------------------------------------------------

  с: 1.8.0

  </details>

  **Реализация C:** [H5A.c:807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-807)

  Источник: [H5A.c:782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-782) · [H5Apublic.h:779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=ru#line-779) · [Адаптер LMX: document.lm2:48727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-48727)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_42e6dc3d3606a4c5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aopen_by_idx_async`](../../docs/core_catalog/bindings/document.lm2#L45002)

  -------------------------------------------------------------------------- NAME H5Aopen_by_idx_async Назначение Асинхронная версия H5Aopen_by_idx

  **Форма вызова [`H5Aopen_by_idx_async`](../../docs/core_catalog/bindings/document.lm2#L45002):**

  ```lm2
  document\hdf5\hdf5\H5Aopen_by_idx_async(input_app_file input_app_func input_app_line input_loc_id input_obj_name input_idx_type input_order input_n input_aapl_id input_lapl_id input_es_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Атрибут RETURNS
  ID of в случае успеха, H5I_INVALID_HID в случае неудачи.

  --------------------------------------------------------------------------

  </details>

  **Реализация C:** [H5A.c:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-834)

  Источник: [H5A.c:823](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-823) · [H5Apublic.h:822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=ru#line-822) · [Адаптер LMX: document.lm2:44974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-44974)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_59bbf1539650f46c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aopen_by_name`](../../docs/core_catalog/bindings/document.lm2#L49630)

  H5Aopen_by_name() открывает существующий атрибут `attr_name`, прикрепленный к object, указанному по местоположению и имени loc_id и `obj_name` соответственно.

  **Результат:** \hid_ti{атрибут}

  **Форма вызова [`H5Aopen_by_name`](../../docs/core_catalog/bindings/document.lm2#L49630):**

  ```lm2
  document\hdf5\hdf5\H5Aopen_by_name(input_loc_id input_obj_name input_attr_name input_aapl_id input_lapl_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  loc_id указывает местоположение, из которого может быть расположен целевой object, а `obj_name` — это имя object относительно loc_id.

  \plist_unused{aapl_id}

  Список свойств доступа к ссылке `lapl_id` может предоставлять информацию о свойствах ссылок, необходимых для доступа к object `obj_name.`.

  Эту function, H5Aopen() или H5Aopen_by_idx(), необходимо вызвать перед тем, как к атрибуту можно будет получить доступ для каких-либо дальнейших целей, включая чтение, запись или любую модификацию.

  Идентификатор атрибута, возвращаемый этой function, должен быть освобожден с помощью H5Aclose(), иначе произойдет утечка ресурсов.

  ---------------------------------------------------------- NAME
  H5Aopen_by_name
   Цель Открывает атрибут object путем поиска имени атрибута USAGE
  hid_t H5Aopen_by_name(loc_id, obj_name, attr_name, aapl_id, lapl_id)
  hid_t loc_id;           IN: object, атрибут которого прикреплен к const char *obj_name;   IN: Имя object относительно местоположения const char *attr_name;  IN: Имя атрибута для поиска и открытия hid_t aapl_id;          IN: Список свойств доступа к атрибуту
  hid_t lapl_id;          IN: Список свойств доступа к ссылке. Атрибут RETURNS
  ID of в случае успеха, H5I_INVALID_HID в случае сбоя.

  описание Эта function открывает для доступа существующий атрибут.  Указанное имя атрибута используется для поиска соответствующего атрибута object.  Атрибут ID, возвращаемый этой function, должен быть освобожден с помощью H5Aclose, иначе произойдет утечка ресурсов.
  --------------------------------------------------------------------------

  с: 1.8.0

  </details>

  **Реализация C:** [H5A.c:669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-669)

  Источник: [H5A.c:647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-647) · [H5Apublic.h:836](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=ru#line-836) · [Адаптер LMX: document.lm2:49616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-49616)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_c8ba96003418b7bd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aopen_by_name_async`](../../docs/core_catalog/bindings/document.lm2#L45064)

  -------------------------------------------------------------------------- NAME H5Aopen_by_name_async Назначение Асинхронная версия H5Aopen_by_name

  **Форма вызова [`H5Aopen_by_name_async`](../../docs/core_catalog/bindings/document.lm2#L45064):**

  ```lm2
  document\hdf5\hdf5\H5Aopen_by_name_async(input_app_file input_app_func input_app_line input_loc_id input_obj_name input_attr_name input_aapl_id input_lapl_id input_es_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Атрибут RETURNS
  ID of в случае успеха, H5I_INVALID_HID в случае неудачи.

  --------------------------------------------------------------------------

  </details>

  **Реализация C:** [H5A.c:695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-695)

  Источник: [H5A.c:684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-684) · [H5Apublic.h:877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=ru#line-877) · [Адаптер LMX: document.lm2:45040](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-45040)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_d4f5e924bb13d793).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aopen_idx`](../../docs/core_catalog/bindings/document.lm2#L56679)

  H5Aopen_idx() открывает атрибут, прикрепленный к object, указанному с помощью `loc_id.`. object местоположения может быть группой, dataset или именованным datatype, каждый из которых может иметь атрибут любого типа. Атрибут, указанный index, idx, указывает атрибут, к которому осуществляется доступ. Значение `idx` представляет собой неотрицательное integer на основе 0. Идентификатор атрибута, возвращаемый этой function, должен быть освобожден с помощью H5Aclose(), иначе произойдет утечка ресурсов.

  **Результат:** \hid_ti{атрибут}

  \deprecation_note{H5Aopen_by_idx()}

  **Форма вызова [`H5Aopen_idx`](../../docs/core_catalog/bindings/document.lm2#L56679):**

  ```lm2
  document\hdf5\hdf5\H5Aopen_idx(input_loc_id input_idx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ------------------------------------------------------------------------- NAME
  H5Aopen_idx
   Цель Открывает n-ный атрибут для object USAGE
  hid_t H5Aopen_idx (loc_id, idx) hid_t loc_id;       IN: object, атрибут которого прикреплен к unsigned идентификатору;       IN: индексный атрибут (на основе 0) для открытия атрибута RETURNS
  ID of в случае успеха, H5I_INVALID_HID в случае сбоя.

  описание Эта function открывает для доступа существующий атрибут.  Указанный index атрибута используется для поиска соответствующего атрибута object.  Атрибут ID, возвращаемый этой function, должен быть освобожден с помощью H5Aclose, иначе произойдет утечка ресурсов.
  object местоположения может быть либо группой, либо dataset, оба из которых могут иметь атрибут любого типа.
  Примечание. Устарело в пользу H5Aopen_by_idx.
  --------------------------------------------------------------------------

  с: 1.0.0

  </details>

  **Реализация C:** [H5Adeprec.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Adeprec.c&lang=ru#line-246)

  Источник: [H5Adeprec.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Adeprec.c&lang=ru#line-223) · [H5Apublic.h:1207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=ru#line-1207) · [Адаптер LMX: document.lm2:56668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-56668)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_c31f27082c7852cb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aopen_name`](../../docs/core_catalog/bindings/document.lm2#L48189)

  H5Aopen_name() открывает атрибут, указанный его именем, name, который прикреплен к object, указанному с помощью loc_id. object местоположения может быть группа, dataset или именованный datatype, который может иметь атрибут любого типа. Идентификатор атрибута, возвращаемый этой function, должен быть освобожден с помощью H5Aclose(), иначе произойдет утечка ресурсов.

  **Результат:** \hid_ti{атрибут}

  \deprecation_note{H5Aopen_by_name()}

  **Форма вызова [`H5Aopen_name`](../../docs/core_catalog/bindings/document.lm2#L48189):**

  ```lm2
  document\hdf5\hdf5\H5Aopen_name(input_loc_id input_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ------------------------------------------------------------------------- NAME
  H5Aopen_name
  function Открывает атрибут object путем поиска имени атрибута USAGE
  hid_t H5Aopen_name (loc_id, name) hid_t loc_id;       IN: object (dataset или группа), который будет прикреплен к const char *name;   IN: имя атрибута для поиска и открытия атрибута RETURNS
  ID of в случае успеха, H5I_INVALID_HID в случае сбоя.

  описание Эта function открывает для доступа существующий атрибут.  Атрибут
  указанное имя используется для поиска соответствующего атрибута object.  Атрибут ID, возвращаемый этой function, должен быть освобожден с помощью H5Aclose, иначе произойдет утечка ресурсов.
  object местоположения может быть либо группой, либо dataset, оба из которых могут иметь атрибут любого типа.
  Примечание. Устарело в пользу H5Aopen.
  --------------------------------------------------------------------------

  с: 1.0.0

  </details>

  **Реализация C:** [H5Adeprec.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Adeprec.c&lang=ru#line-179)

  Источник: [H5Adeprec.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Adeprec.c&lang=ru#line-156) · [H5Apublic.h:1233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=ru#line-1233) · [Адаптер LMX: document.lm2:48177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-48177)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_9624f2cc0d69aab3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aread`](../../docs/core_catalog/bindings/document.lm2#L52099)

  H5Aread() считывает атрибут, указанный с помощью `attr_id.`. datatype атрибута в memory указывается с помощью `type_id.`. Весь атрибут считывается в `buf` из файла.

  **Результат:** \herr_t

  **Форма вызова [`H5Aread`](../../docs/core_catalog/bindings/document.lm2#L52099):**

  ```lm2
  document\hdf5\hdf5\H5Aread(input_attr_id input_type_id input_buf)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Преобразование datatype происходит во время чтения или записи и является автоматическим.

  Пример чтения H5A_examples.c

  1.8.8  Fortran обновлен до Fortran2003.
  1.4.2  parameter `dims` был добавлен в Fortran API в этом выпуске.

  с: 1.0.0

  см.: H5Awrite()

  </details>

  **Реализация C:** [H5A.c:1029](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-1029)

  Источник: [H5Apublic.h:891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=ru#line-891) · [Адаптер LMX: document.lm2:52088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-52088) · [H5Apublic.h:920](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=ru#line-920) · [Адаптер LMX: document.lm2:52088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-52088)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_8ea3087ced3ad214).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Aread_async`](../../docs/core_catalog/bindings/document.lm2#L46093)

  **Форма вызова [`H5Aread_async`](../../docs/core_catalog/bindings/document.lm2#L46093):**

  ```lm2
  document\hdf5\hdf5\H5Aread_async(input_app_file input_app_func input_app_line input_attr_id input_dtype_id input_buf input_es_id)
  ```

  **Реализация C:** [H5A.c:1052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-1052)

  Источник: [H5Apublic.h:922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=ru#line-922) · [Адаптер LMX: document.lm2:46077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-46077) · [H5Apublic.h:927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=ru#line-927) · [Адаптер LMX: document.lm2:46077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-46077)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_4e36be3bb84e7785).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Arename`](../../docs/core_catalog/bindings/document.lm2#L49209)

  H5Arename() изменяет имя атрибута, расположенного по адресу loc_id.

  **Результат:** \herr_t

  Успех: Неотрицательный
  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5Arename`](../../docs/core_catalog/bindings/document.lm2#L49209):**

  ```lm2
  document\hdf5\hdf5\H5Arename(input_loc_id input_old_name input_new_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Старое имя `old_name` изменено на новое имя new_name.

  -------------------------------------------------------------------------
  function: H5Arename

  Цель: переименовать атрибут

  с: 1.6.0

  </details>

  **Реализация C:** [H5A.c:1673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-1673)

  Источник: [H5A.c:1662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-1662) · [H5Apublic.h:933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=ru#line-933) · [Адаптер LMX: document.lm2:49197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-49197)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_3ae5b9ebcd438a09).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Arename_async`](../../docs/core_catalog/bindings/document.lm2#L45117)

  ------------------------------------------------------------------------- NAME H5Arename_async Назначение Асинхронная версия H5Arename RETURNS Неотрицательное значение в случае успеха/Отрицательное значение в случае неудачи --------------------------------------------------------------------------

  **Форма вызова [`H5Arename_async`](../../docs/core_catalog/bindings/document.lm2#L45117):**

  ```lm2
  document\hdf5\hdf5\H5Arename_async(input_app_file input_app_func input_app_line input_loc_id input_old_name input_new_name input_es_id)
  ```

  **Реализация C:** [H5A.c:1696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-1696)

  Источник: [H5A.c:1687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-1687) · [H5Apublic.h:955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=ru#line-955) · [Адаптер LMX: document.lm2:45095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-45095)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_a3429b86eabf419f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Arename_by_name`](../../docs/core_catalog/bindings/document.lm2#L49283)

  H5Arename_by_name() изменяет имя атрибута, прикрепленного к object, указанному `loc_id` и `obj_name.`. Атрибут с именем `old_attr_name` переименовывается в new_attr_name.

  **Результат:** Успех: Неотрицательный
  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5Arename_by_name`](../../docs/core_catalog/bindings/document.lm2#L49283):**

  ```lm2
  document\hdf5\hdf5\H5Arename_by_name(input_loc_id input_obj_name input_old_attr_name input_new_attr_name input_lapl_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Список свойств доступа к ссылке `lapl_id` может предоставлять информацию о свойствах ссылок, необходимых для доступа к object `obj_name.`.

  -------------------------------------------------------------------------
  function: H5Arename_by_name

  Цель: переименовать атрибут

  с: 1.8.0

  </details>

  **Реализация C:** [H5A.c:1785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-1785)

  Источник: [H5A.c:1774](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-1774) · [H5Apublic.h:1019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=ru#line-1019) · [Адаптер LMX: document.lm2:49267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-49267)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_ef1841a7c6db475d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Arename_by_name_async`](../../docs/core_catalog/bindings/document.lm2#L45146)

  ------------------------------------------------------------------------- NAME H5Arename_by_name_async Назначение Асинхронная версия H5Arename_by_name RETURNS Неотрицательный в случае успеха/Отрицательный в случае неудачи -------------------------------------------------------------------------------------------------------

  **Форма вызова [`H5Arename_by_name_async`](../../docs/core_catalog/bindings/document.lm2#L45146):**

  ```lm2
  document\hdf5\hdf5\H5Arename_by_name_async(input_app_file input_app_func input_app_line input_loc_id input_obj_name input_old_attr_name input_new_attr_name input_lapl_id input_es_id)
  ```

  **Реализация C:** [H5A.c:1810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-1810)

  Источник: [H5A.c:1801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-1801) · [H5Apublic.h:966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=ru#line-966) · [Адаптер LMX: document.lm2:45122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-45122)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_03ce5f72ffe869e3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Awrite`](../../docs/core_catalog/bindings/document.lm2#L51807)

  H5Awrite() записывает атрибут, указанный с помощью `attr_id.`. datatype атрибута в memory указывается с помощью `type_id.`. Весь атрибут записывается из `buf` в файл.

  **Результат:** \herr_t

  **Форма вызова [`H5Awrite`](../../docs/core_catalog/bindings/document.lm2#L51807):**

  ```lm2
  document\hdf5\hdf5\H5Awrite(input_attr_id input_type_id input_buf)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Преобразование datatype происходит во время чтения или записи и является автоматическим.

  Пример обновления H5A_examples.c

  1.8.8   Fortran обновлен до Fortran2003.
  В этом выпуске добавлен parameter 1.4.2   Fortran `dims`.

  --------------------------------------------------------------------------
  Имя
  H5Awrite
  Назначение
  Записать данные в attribute.
  Использование
  herr_t H5Awrite (attr_id, dtype_id, buf) hid_t attr_id;       IN: Атрибут для записи hid_t dtype_id;       IN: datatype buffer memory
  const void *buf;     IN: buffer данных для записи. Возвращаемое значение Неотрицательный в случае успеха/Отрицательный в случае неудачи.

  описание Эта function записывает полный атрибут на диск.
  --------------------------------------------------------------------------

  с: 1.0.0
  см.: H5Aread()

  </details>

  **Реализация C:** [H5A.c:923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-923)

  Источник: [H5A.c:906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-906) · [H5Apublic.h:979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=ru#line-979) · [Адаптер LMX: document.lm2:51796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-51796)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_003f811fdec38509).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Awrite_async`](../../docs/core_catalog/bindings/document.lm2#L46011)

  ---------------------------------------------------------- NAME H5Awrite_async  Цель Асинхронная версия H5Awrite RETURNS Неотрицательный в случае успеха/Отрицательный в случае неудачи -------------------------------------------------------------------------

  **Форма вызова [`H5Awrite_async`](../../docs/core_catalog/bindings/document.lm2#L46011):**

  ```lm2
  document\hdf5\hdf5\H5Awrite_async(input_app_file input_app_func input_app_line input_attr_id input_type_id input_buf input_es_id)
  ```

  **Реализация C:** [H5A.c:946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-946)

  Источник: [H5A.c:937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5A.c&lang=ru#line-937) · [H5Apublic.h:1008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Apublic.h&lang=ru#line-1008) · [Адаптер LMX: document.lm2:45989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-45989)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_e3cbc6ba4bcaba1c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5allocate_memory`](../../docs/core_catalog/bindings/document.lm2#L59322)

  H5allocate_memory() выделяет buffer memory размером в byte, который позже будет освобожден внутри библиотеки HDF5.

  **Результат:** В случае успеха возвращает pointer на вновь выделенный buffer или возвращает NULL, если размер равен 0 (ноль).\n Возвращает NULL в случае ошибки.

  Успех: pointer на выделенный buffer или NULL, если parameter размера равен нулю.

  Ошибка: NULL (но также может быть NULL с размером 0!)

  -------------------------------------------------------------------------

  **Форма вызова [`H5allocate_memory`](../../docs/core_catalog/bindings/document.lm2#L59322):**

  ```lm2
  document\hdf5\hdf5\H5allocate_memory(input_size input_clear)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  boolean parameter `clear` указывает, следует ли инициализировать buffer. Если значение Clear равно `true`, все bit в buffer должны быть установлены в 0 (ноль); если parameter Clear равен `false`, buffer не будет инициализирован.

  Эта function должна иметь семантику malloc() и calloc(). Однако в отличие от malloc() и calloc(), которые позволяют возвращать pointer "special" вместо NULL, эта function
  всегда возвращает NULL в случае сбоя или когда размер установлен на 0 (ноль).

  -------------------------------------------------------------------------
  function: H5allocate_memory

  Цель: выделить buffer memory с семантикой malloc().

  Примечание. Эта function предназначена для использования с плагинами фильтров, чтобы все операции выделения и освобождения memory использовали один и тот же memory allocator. Он не предназначен для использования в качестве общего memory allocator в приложениях.

  Эта function является thread-safe и не использует lock API.

  parameter:

  Примечание. В настоящее время единственное предполагаемое использование этой function — выделение memory, которая будет возвращена в библиотеку в качестве buffer данных из стороннего фильтра.

  Примечание. Эта function не использует глобальную lock thread и может выполняться одновременно.

  внимание: во избежание повреждения heap выделенную memory следует освобождать с использованием той же библиотеки, которая изначально ее выделила. В большинстве случаев HDF5 API  использует ресурсы, которые выделяются и освобождаются либо полностью пользователем, либо полностью библиотекой, поэтому это не проблема. Однако в редких случаях вызовы HDF5 API  освобождают memory, выделенную пользователем.

  Эта function позволяет пользователю безопасно выделять эту memory.\n Особенно важно использовать эту function для выделения memory в средах Microsoft Windows. В Windows стандартная библиотека C реализована в библиотеках динамической компоновки (DLL), известных как среда выполнения C (CRT).

  Каждая версия Visual Studio поставляется с несколькими версиями библиотек DLL CRT (отладка, выпуск и т. д.), а выделение и освобождение memory через границы DLL может привести к утечкам ресурсов и тонким ошибкам из-за повреждения heap.\n Даже при использовании этой function лучше всего, где это возможно, убедиться, что все компоненты приложения C созданы с использованием одной и той же версии Visual Studio и конфигурации (отладка или выпуск) и, таким образом, связаны друг с другом. тот же CRT.\n Используйте эту function только для выделения memory внутри сторонних фильтров HDF5.

  Обычно небезопасно использовать эту function для выделения memory для каких-либо других целей.

  см.: H5free_memory(), H5resize_memory()

  начиная с: 1.8.15

  </details>

  **Реализация C:** [H5.c:1163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5.c&lang=ru#line-1163)

  Источник: [H5.c:1134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5.c&lang=ru#line-1134) · [H5public.h:842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5public.h&lang=ru#line-842) · [Адаптер LMX: document.lm2:59310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-59310)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_b0eeab347dac9d5e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5atclose`](../../docs/core_catalog/bindings/document.lm2#L44668)

  H5atclose() регистрирует callback, который будет вызывать библиотека HDF5 при закрытии. Все возможности библиотеки HDF5 доступны для callback, вызываемых через этот механизм, и серьезное завершение работы библиотеки начнется только тогда, когда все callback будут вызваны и вернутся.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5atclose`](../../docs/core_catalog/bindings/document.lm2#L44668):**

  ```lm2
  document\hdf5\hdf5\H5atclose(input_func input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Зарегистрированные callback вызываются в порядке LIFO, аналогично стандартному стандарту C 'atexit'.  Например, если зарегистрирован 'func1', то сначала будет вызываться 'func2', при закрытии библиотеки 'func2', затем 'func1'.

  pointer `ctx` будет передан `func` при его вызове.
  NULL разрешен для `ctx.`

  Если библиотека HDF5 инициализируется и закрывается более одного раза, callback function должен быть зарегистрирован в каждом цикле открытия/закрытия.

  -------------------------------------------------------------------------
  function: H5atclose

  Цель: зарегистрировать callback для вызова библиотеки при ее закрытии.  callback вызываются в порядке LIFO.

  с: 1.14.0

  </details>

  **Реализация C:** [H5.c:1083](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5.c&lang=ru#line-1083)

  Источник: [H5.c:1072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5.c&lang=ru#line-1072) · [H5public.h:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5public.h&lang=ru#line-540) · [Адаптер LMX: document.lm2:44656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-44656)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_0345751c6eaaf31e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

<a id="purpose-plugins"></a>
## Подключение фильтров и расширений

Плагины расширяют фильтры и другие механизмы HDF5. Список путей задаёт порядок поиска, а маска загрузки определяет разрешённые категории плагинов.

| Аргументы | Назначение и использование |
| --- | --- |
| `search_path`, `index`, `plugin_control_mask`, `path_buf`, `buf_size`, `num_paths`, `filter`, `filter_config_flags` | Путь и позиция в списке поиска плагинов; маска разрешает категории загрузки. Filter/cls задаёт фильтр или его описание, config_flags сообщает его возможности. |

- [`document\hdf5\H5PLappend`](../../docs/core_catalog/bindings/document.lm2#L42516)

  H5PLappend() вставляет путь к плагину в конец списка путей поиска плагинов.

  **Результат:** \herr_t

  Успех: Неотрицательный
  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5PLappend`](../../docs/core_catalog/bindings/document.lm2#L42516):**

  ```lm2
  document\hdf5\hdf5\H5PLappend(input_search_path)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5PLappend

  Цель: Вставить путь поиска плагина в конец списка.

  с: 1.10.1

  </details>

  **Реализация C:** [H5PL.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5PL.c&lang=ru#line-134)

  Источник: [H5PL.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5PL.c&lang=ru#line-123) · [H5PLpublic.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5PLpublic.h&lang=ru#line-116) · [Адаптер LMX: document.lm2:42508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-42508)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_3fe54b2014835ec7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5PLget`](../../docs/core_catalog/bindings/document.lm2#L59427)

  H5PLget() запрашивает путь к плагину по указанному index. Если `path_buf` не NULL, то он записывает до `buf_size` byte в этот buffer и всегда возвращает длину пути.

  **Результат:** Возвращает длину пути (неотрицательное значение) в случае успеха; в противном случае возвращает отрицательное значение.

  Успех: длина пути
  Неудача: отрицательное значение

  -------------------------------------------------------------------------

  **Форма вызова [`H5PLget`](../../docs/core_catalog/bindings/document.lm2#L59427):**

  ```lm2
  document\hdf5\hdf5\H5PLget(input_index input_path_buf input_buf_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если `path_buf` равен NULL, эта function просто вернет количество символов, необходимое для хранения пути, игнорируя `path_buf` и `buf_size.`.

  Если возникает ошибка, то buffer, на который указывает `path_buf` (NULL  (или не NULL), не изменяется, и function возвращает отрицательное значение. Если в качестве длины имени возвращается ноль, то с index не связано никакое имя пути. и buffer `path_buf` останется неизменным.

  -------------------------------------------------------------------------
  function: H5PLget

  Цель: Запросить путь к плагину по указанному index.

  Если 'path_buf' не NULL, то в этот buffer будет записано до 'buf_size' byte и будет возвращена длина пути.

  Если 'path_buf' равен NULL, эта function просто вернет количество символов, необходимое для хранения пути, игнорируя 'path_buf' и 'buf_size'.

  Если произойдет ошибка, то buffer, на который указывает 'path_buf'
  (NULL  (или не NULL), не изменится, и function вернет отрицательное значение.

  Если в качестве длины имени возвращается ноль, то с index не связано имя пути, и buffer 'path_buf' останется неизменным.

  с: 1.10.1

  </details>

  **Реализация C:** [H5PL.c:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5PL.c&lang=ru#line-326)

  Источник: [H5PL.c:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5PL.c&lang=ru#line-301) · [H5PLpublic.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5PLpublic.h&lang=ru#line-185) · [Адаптер LMX: document.lm2:59413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-59413)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_1a2170cfb21850b8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5PLget_loading_state`](../../docs/core_catalog/bindings/document.lm2#L59828)

  H5PLget_loading_state() извлекает bitmask, которая контролирует, будет ли определенный type плагина (например, фильтры, драйверы VOL) загружаться библиотекой HDF5.

  **Результат:** \herr_t

  **Форма вызова [`H5PLget_loading_state`](../../docs/core_catalog/bindings/document.lm2#L59828):**

  ```lm2
  document\hdf5\hdf5\H5PLget_loading_state(input_plugin_control_mask)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Позиции bit, выделенные на дату, указаны в `H5PL_type_t` следующим образом:
  это H5PL_type_t_snip

  с: 1.8.15

  </details>

  **Реализация C:** [H5PL.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5PL.c&lang=ru#line-106)

  Источник: [H5PLpublic.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5PLpublic.h&lang=ru#line-91) · [Адаптер LMX: document.lm2:59816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-59816) · [H5PLpublic.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5PLpublic.h&lang=ru#line-115) · [Адаптер LMX: document.lm2:59816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-59816)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_3fa30a79612661ad).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5PLget_plugin_info`](../../docs/core_catalog/bindings/document.lm2#L59530)

  **Форма вызова [`H5PLget_plugin_info`](../../docs/core_catalog/bindings/document.lm2#L59530):**

  ```lm2
  document\hdf5\hdf5\H5PLget_plugin_info()
  ```

  Источник: [H5PLextern.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5PLextern.h&lang=ru#line-37) · [Адаптер LMX: document.lm2:59525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-59525)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_2d32dcc3059748a5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5PLget_plugin_type`](../../docs/core_catalog/bindings/document.lm2#L59452)

  Эти две function необходимы для загрузки этого плагина с помощью библиотеки HDF5.

  **Форма вызова [`H5PLget_plugin_type`](../../docs/core_catalog/bindings/document.lm2#L59452):**

  ```lm2
  document\hdf5\hdf5\H5PLget_plugin_type()
  ```

  Источник: [null_vfd_plugin.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Ftest%2Fnull_vfd_plugin.c&lang=ru#line-153) · [H5PLextern.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5PLextern.h&lang=ru#line-36) · [Адаптер LMX: document.lm2:59446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-59446)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_f501a0af726d2b60).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5PLinsert`](../../docs/core_catalog/bindings/document.lm2#L46495)

  H5PLinsert() вставляет путь к плагину по указанному index в списке путей поиска плагинов, перемещая другие пути после `index.`.

  **Результат:** \herr_t

  Успех: Неотрицательный
  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5PLinsert`](../../docs/core_catalog/bindings/document.lm2#L46495):**

  ```lm2
  document\hdf5\hdf5\H5PLinsert(input_search_path input_index)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5PLinsert

  Цель: вставить путь поиска плагина по указанному index, перемещая другие пути после index.

  с: 1.10.1

  </details>

  **Реализация C:** [H5PL.c:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5PL.c&lang=ru#line-237)

  Источник: [H5PL.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5PL.c&lang=ru#line-225) · [H5PLpublic.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5PLpublic.h&lang=ru#line-156) · [Адаптер LMX: document.lm2:46484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-46484)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_992188dfe7e11c17).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5PLprepend`](../../docs/core_catalog/bindings/document.lm2#L42524)

  H5PLprepend() вставляет путь к плагину в конец списка путей поиска плагинов.

  **Результат:** \herr_t

  Успех: Неотрицательный
  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5PLprepend`](../../docs/core_catalog/bindings/document.lm2#L42524):**

  ```lm2
  document\hdf5\hdf5\H5PLprepend(input_search_path)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5PLprepend

  Цель: Вставить путь поиска плагина в начало списка.

  с: 1.10.1

  </details>

  **Реализация C:** [H5PL.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5PL.c&lang=ru#line-165)

  Источник: [H5PL.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5PL.c&lang=ru#line-154) · [H5PLpublic.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5PLpublic.h&lang=ru#line-129) · [Адаптер LMX: document.lm2:42508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-42508)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_63d6188d8137e927).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5PLremove`](../../docs/core_catalog/bindings/document.lm2#L59841)

  H5PLremove() удаляет путь к плагину по указанному адресу `index` и сжимает список путей поиска плагинов.

  **Результат:** \herr_t

  Успех: Неотрицательный
  Неудача: отрицательная

  Неотрицательный или успех.

  -------------------------------------------------------------------------

  **Форма вызова [`H5PLremove`](../../docs/core_catalog/bindings/document.lm2#L59841):**

  ```lm2
  document\hdf5\hdf5\H5PLremove(input_index)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5PLremove

  Цель: Удалить путь к плагину по указанному index и сжать список.

  с: 1.10.1

  </details>

  **Реализация C:** [H5PL.c:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5PL.c&lang=ru#line-278)

  Источник: [H5PL.c:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5PL.c&lang=ru#line-264) · [H5PLpublic.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5PLpublic.h&lang=ru#line-171) · [Адаптер LMX: document.lm2:59833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-59833)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_4821f61c02714a99).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5PLreplace`](../../docs/core_catalog/bindings/document.lm2#L46504)

  H5PLreplace() заменяет путь к плагину по указанному index в списке путей поиска плагинов.

  **Результат:** \herr_t

  Неотрицательный или успех.

  -------------------------------------------------------------------------

  **Форма вызова [`H5PLreplace`](../../docs/core_catalog/bindings/document.lm2#L46504):**

  ```lm2
  document\hdf5\hdf5\H5PLreplace(input_search_path input_index)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5PLreplace

  Цель: Заменить путь по указанному index. Путь по index должен существовать.

  с: 1.10.1

  </details>

  **Реализация C:** [H5PL.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5PL.c&lang=ru#line-196)

  Источник: [H5PL.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5PL.c&lang=ru#line-185) · [H5PLpublic.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5PLpublic.h&lang=ru#line-142) · [Адаптер LMX: document.lm2:46484](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-46484)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_0960f0a27f255079).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5PLset_loading_state`](../../docs/core_catalog/bindings/document.lm2#L59884)

  H5PLset_loading_state() использует один argument для включения или отключения отдельных type плагинов.

  **Результат:** \herr_t

  Успех: Неотрицательный
  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5PLset_loading_state`](../../docs/core_catalog/bindings/document.lm2#L59884):**

  ```lm2
  document\hdf5\hdf5\H5PLset_loading_state(input_plugin_control_mask)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter `plugin_control_mask` представляет собой закодированное integer, в котором каждый bit управляет определенным type плагина. Позиции bit, выделенные на сегодняшний день, указаны в `H5PL_type_t` следующим образом:
  это H5PL_type_t_snip

  bit подключаемого модуля, установленный на 0 (ноль), предотвращает использование type динамического подключаемого модуля, соответствующего этому битовому положению. bit плагина, установленный на 1 (один), позволяет использовать этот type динамического плагина.

  Все type динамических плагинов можно включить, установив для `plugin_control_mask` отрицательное значение. Значение 0 (ноль) отключит все type динамических плагинов.

  Загрузкой внешних динамических плагинов можно управлять во время выполнения с помощью переменной среды. `HDF5_PLUGIN_PRELOAD.` H5PLset_loading_state()  проверяет переменную среды `HDF5_PLUGIN_PRELOAD` при каждом ее вызове. Если для переменной среды установлена ​​специальная string ::, все динамические плагины отключаются.

  -------------------------------------------------------------------------
  function: H5PLset_loading_state

  Цель: контролировать загрузку динамических type плагинов.

  parameter plugin_control_mask — это битовое поле, которое определяет, будут ли определенные class плагинов (например, фильтры, драйверы VOL) загружаться библиотекой.

  bit плагина = 0, предотвратит использование этого динамического type плагина.
  bit плагина = 1, позволит использовать этот динамический type плагина.

  Список предопределенных масок можно найти в H5PLpublic.h.
  Установите mask 0, чтобы отключить все плагины.

  Эта function не разрешает type плагинов, если путь из переменной среды HDF5_PLUGIN_PRELOAD установлен в специальную string "::".

  предупреждение: переменная среды `HDF5_PLUGIN_PRELOAD` управляет загрузкой динамических type плагинов во время выполнения. Если установлено отключение всех type плагинов, они будут отключены для \Emph{все} запущенных программ, которые обращаются к одному и тому же instance переменной.

  с: 1.8.15

  </details>

  **Реализация C:** [H5PL.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5PL.c&lang=ru#line-75)

  Источник: [H5PL.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5PL.c&lang=ru#line-50) · [H5PLpublic.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5PLpublic.h&lang=ru#line-53) · [Адаптер LMX: document.lm2:59873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-59873)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_4f1525747c5eea0f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5PLsize`](../../docs/core_catalog/bindings/document.lm2#L59812)

  H5PLsize() извлекает количество путей, хранящихся в списке путей поиска плагина.

  **Результат:** \herr_t

  SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Форма вызова [`H5PLsize`](../../docs/core_catalog/bindings/document.lm2#L59812):**

  ```lm2
  document\hdf5\hdf5\H5PLsize(input_num_paths)
  ```

  <a id="worked-capi_8fefa2e716363228"></a>
  **Пример на LMX · `H5PLsize`**

  Проверим ответ HDF5 после `H5PLsize`.

  ```lm2
  document\hdf5\hdf5\herr_t: status := document\hdf5\hdf5\H5PLsize(num_paths)
  int: failed := status < 0
  ```

  Отрицательный результат означает ошибку. Нулевой и положительный коды эту проверку проходят.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5PLsize

  Цель: Получить количество сохраненных путей к плагинам.
  XXX: Это ужасное имя. Можно ли это изменить?

  с: 1.10.1

  </details>

  **Реализация C:** [H5PL.c:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5PL.c&lang=ru#line-377)

  Источник: [H5PL.c:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5PL.c&lang=ru#line-366) · [H5PLpublic.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5PLpublic.h&lang=ru#line-209) · [Адаптер LMX: document.lm2:59805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-59805)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_8fefa2e716363228).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Zfilter_avail`](../../docs/core_catalog/bindings/document.lm2#L42362)

  H5Zfilter_avail() определяет, доступен ли приложению фильтр, указанный в `id`.

  **Результат:** \htri_t

  Неотрицательное (истина/ложь) в случае успеха/отрицательное в случае неудачи.
  -------------------------------------------------------------------------

  **Форма вызова [`H5Zfilter_avail`](../../docs/core_catalog/bindings/document.lm2#L42362):**

  ```lm2
  document\hdf5\hdf5\H5Zfilter_avail(input_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5Zfilter_avail

  Цель: Проверить наличие фильтра.

  с: 1.6.0

  </details>

  **Реализация C:** [H5Z.c:772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Z.c&lang=ru#line-772)

  Источник: [H5Z.c:763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Z.c&lang=ru#line-763) · [H5Zpublic.h:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Zpublic.h&lang=ru#line-296) · [Адаптер LMX: document.lm2:42354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-42354)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_bea9600f83f85990).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сжатие данных](https://ru.wikipedia.org/wiki/%D0%A1%D0%B6%D0%B0%D1%82%D0%B8%D0%B5_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Zget_filter_info`](../../docs/core_catalog/bindings/document.lm2#L44651)

  H5Zget_filter_info() получает информацию о фильтре. В настоящее время это означает, что function извлекает flag конфигурации фильтра, указывающие, настроен ли фильтр для декодирования данных, кодирования данных, ни для того, ни для другого, или для того и другого.

  **Результат:** \herr_t

  **Пример из документации:**

  ```c
           H5Z_FILTER_CONFIG_ENCODE_ENABLED & filter_config_flags
  ```

  **Форма вызова [`H5Zget_filter_info`](../../docs/core_catalog/bindings/document.lm2#L44651):**

  ```lm2
  document\hdf5\hdf5\H5Zget_filter_info(input_filter input_filter_config_flags)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если для `filter_config_flags` не установлено значение NULL перед вызовом function, возвращаемый parameter содержит битовое field, определяющее доступную конфигурацию фильтра. Значения flag конфигурации затем можно определить с помощью серии побитовых операций AND, как описано ниже.

  Допустимые flag конфигурации фильтра включают следующее:
  <table>
  <tr><td>#H5Z_FILTER_CONFIG_ENCODE_ENABLED</td>
  <td>Для этого фильтра включено кодирование.</td></tr>
  <tr><td>#H5Z_FILTER_CONFIG_DECODE_ENABLED</td>
  <td>Для этого фильтра включено декодирование.</td></tr>
  </table>

  A Побитовый AND возвращенного `filter_config_flags` и действительный flag конфигурации фильтра покажут, доступен ли соответствующий parameter конфигурации. Например, если значение true, т. е. больше 0 (ноль), запрашиваемый фильтр настроен на кодирование данных; если значение `false`, т. е. равно 0 (ноль), фильтр настроен не так.

  Если фильтр не поддерживает кодирование, соответствующая function `H5Pset_*` вернет ошибку, если фильтр будет добавлен в список свойств создания dataset (который необходим, если фильтр будет использоваться для кодирования этого dataset). Например, если
  flag #H5Z_FILTER_CONFIG_ENCODE_ENABLED не возвращается для фильтра SZIP, #H5Z_FILTER_SZIP, вызов H5Pset_szip() завершится неудачно.

  Если фильтр не поддерживает декодирование, приложение не сможет прочитать существующий файл, закодированный с помощью этого фильтра.

  Эту function следует вызвать и проанализировать возвращаемый \p filter_config_flags перед вызовом любой другой function, такой как H5Pset_szip(), которая может потребовать определенной конфигурации фильтра.

  с: 1.6.0

  </details>

  **Реализация C:** [H5Z.c:2077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Z.c&lang=ru#line-2077)

  Источник: [H5Zpublic.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Zpublic.h&lang=ru#line-310) · [Адаптер LMX: document.lm2:44640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-44640) · [H5Zpublic.h:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Zpublic.h&lang=ru#line-366) · [Адаптер LMX: document.lm2:44640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-44640)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_37f515222b4bfaa8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сжатие данных](https://ru.wikipedia.org/wiki/%D0%A1%D0%B6%D0%B0%D1%82%D0%B8%D0%B5_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Zregister`](../../docs/core_catalog/bindings/document.lm2#L42571)

  H5Zregister() регистрирует новый фильтр в библиотеке HDF5.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи
  -------------------------------------------------------------------------

  **Форма вызова [`H5Zregister`](../../docs/core_catalog/bindings/document.lm2#L42571):**

  ```lm2
  document\hdf5\hdf5\H5Zregister(input_cls)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Создание нового фильтра, доступного приложению, представляет собой двухэтапный процесс. Первым шагом является написание трех callback фильтра, описанных ниже: `can_apply`, `set_local`,  и \c filter. Этот вызов H5Zregister(), регистрирующий фильтр в библиотеке, является вторым шагом. В field can_apply и set_local можно установить значение NULL, если они не требуются для регистрируемого фильтра.

  H5Zregister() принимает единственный parameter — pointer на buffer для structure данных `cls`. Эта structure данных должна соответствовать одному из следующих определений:
  этот H5Z_class1_t_snip, этот H5Z_class2_t_snip или этот H5Z_class3_t_snip

  version — это определяемое библиотекой значение, сообщающее номер версии structure #H5Z_class_t. Должно быть установлено значение #H5Z_CLASS_T_VERS_2 из H5Z_CLASS_T_VERS, если используется H5Z_class2_t, или #H5Z_CLASS_T_VERS_3, если используется H5Z_class3_t.

  id — идентификатор нового фильтра. Это определяемое пользователем значение между #H5Z_FILTER_RESERVED и #H5Z_FILTER_MAX. Эти значения определены в исходном файле HDF5 H5Zpublic.h, но вместо буквальных значений всегда следует использовать символы #H5Z_FILTER_RESERVED и #H5Z_FILTER_MAX.

  encoder_present — это определяемое библиотекой значение, указывающее, доступна ли приложению возможность кодирования фильтра.

  decoder_present — это определяемое библиотекой значение, указывающее, доступна ли приложению возможность кодирования фильтра.

  name — это описательный комментарий, используемый для отладки, может содержать описательное имя фильтра и может быть null pointer.

  can_apply, подробно описанная ниже, представляет собой определяемую пользователем callback, которая определяет, представляет ли комбинация значений списка свойств создания dataset, datatype и dataspace допустимую комбинацию для применения этого фильтра.

  set_local, подробно описанная ниже, представляет собой определяемую пользователем callback, которая устанавливает любые parameter, специфичные для этого
  dataset, основанный на сочетании значений списка свойств создания dataset, datatype и dataspace.

  Фильтр, подробно описанный ниже, представляет собой определяемую пользователем callback, которая выполняет действие фильтра.

  feature_flags — это parameter type битовых flag, указывающий function, которые поддерживает этот фильтр. Доступные flag:
  #H5Z_FEAT_FILTER_THREADSAFE : этот parameter следует установить, если callback фильтра является thread-safe по отношению к его собственным внутренним structure.
  #H5Z_FEAT_FILTER_NO_H5_CALLS : этот parameter следует установить, если callback фильтра \p не выполняет никаких вызовов библиотеки HDF5 (кроме
  #H5OPEN, H5allocate_memory(), H5resize_memory(), H5free_memory(),
   и всех function H5E).

  Все остальные bit будут игнорироваться. Фильтр должен обнулить все остальные bit, чтобы они не были ошибочно интерпретированы как function в будущей версии библиотеки.

  Статистика, связанная с фильтром, не сбрасывается этой function; они накапливаются в течение жизни библиотеки.

  #H5Z_class_t — это макрос, который сопоставляется либо с H5Z_class1_t,
  H5Z_class2_t, , либо с H5Z_class3_t, в зависимости от потребностей приложения. Чтобы повлиять только на этот макрос, H5Z_class_t_vers можно определить как 1, 2,  или 3. В противном случае он будет вести себя так же, как и другие макросы совместимости API. Дополнительную информацию см. в `api`-compat-macros. H5Z_class1_t соответствует structure #H5Z_class_t, которая используется в версиях 1.6.x библиотеки HDF5, а H5Z_class2_t соответствует structure #H5Z_class_t, используемой в 1.8.x, через 2.x.x версии библиотеки. H5Z_class3_t стал доступен в 2.3.0, , но не станет значением по умолчанию до тех пор, пока 3.0.0.

  H5Zregister() автоматически не определит, какой type structure был передан, независимо от сопоставления макроса #H5Z_class_t.
  Однако приложение должно убедиться, что field заполнены в соответствии с правильным определением structure, если для объявления structure используется макрос.

  {callback:}\n Прежде чем H5Zregister() сможет связать фильтр с приложением, необходимо определить три callback, как описано в заголовочном файле библиотеки HDF5 H5Zpublic.h.

  Когда фильтр применяется к фрактальной heap для группы (например, при сжатии метаданных группы) и если они могут применять и устанавливать локальные callback, определенные для этого фильтра, HDF5 передает значение -1 для всех parameter этих callback. Это сделано для того, чтобы фильтр не применялся к группам, если он опирается на эти parameter, поскольку они неприменимы к групповым фрактальным heap; для работы с групповыми фрактальными heap фильтр должен быть способен работать с непрозрачным блоком двоичных данных.

  callback \Emph{can-apply} должна возвращать положительное значение для допустимой комбинации, ноль для недопустимой комбинации и отрицательное значение в случае ошибки.
  это H5Z_can_apply_func_t_snip

  Перед созданием dataset callback \Emph{can apply} для любых фильтров, используемых в списке свойств создания dataset, вызываются со списком свойств создания dataset `dcpl_id`, datatype dataset `type_id` и dataspace, описывающим фрагмент, space_id (для хранения фрагментированного dataset).

  Этот callback должен определить, представляет ли комбинация настроек списка свойств создания dataset, datatype и dataspace допустимую комбинацию, к которой можно применить этот фильтр. Например, недопустимая комбинация может означать, что фильтр работает неправильно с определенными datatype, с определенными размерами datatype или с определенными размерами dataspace фрагмента. Если этот фильтр включен с помощью H5Pset_filter() как необязательный и function can apply возвращает 0, библиотека пропустит фильтр в конвейере фильтров.

  Этот callback может быть pointer NULL, и в этом случае библиотека
  будет предполагать, что фильтр можно применить к dataset с любой комбинацией значений списка свойств создания dataset, datatype и dataspace.

  callback \Emph{set local} определяется следующим образом:
  это H5Z_set_local_func_t_snip

  После проверки возможности применения callback для нового dataset вызываются callback {set local} для любых фильтров, используемых в списке свойств создания dataset. Эти callback получают dcpl_id, частную копию списка свойств создания dataset, переданного в H5Dcreate() (т. е. не фактический список свойств, переданный в H5Dcreate()); `type_id` — идентификатор datatype, передаваемый в H5Dcreate(), который не копируется и не подлежит изменению; и `space_id` — dataspace, описывающее фрагмент (для хранения фрагментированного dataset), которое также не следует изменять.

  callback set local должен установить любые parameter фильтра, специфичные для этого dataset, на основе комбинации значений списка свойств создания dataset, datatype и dataspace. Например, некоторые фильтры выполняют разные действия в зависимости от разных datatype, размеров datatype, количества измерений или размеров dataspace.

  callback \Emph{set ​​local} может быть pointer NULL, и в этом случае библиотека будет считать, что для этого фильтра нет настроек, специфичных для dataset.

  callback \Emph{set ​​local} должна возвращать неотрицательное значение в случае успеха и отрицательное значение в случае ошибки.

  callback \Emph{filter Operation}, определяющая работу фильтра над данными, определяется следующим образом:
  это H5Z_func_t_snip

  parameter `flags`, `cd_nelmts`,  и `cd_values` такие же, как и для function H5Pset_filter(). Единственным исключением является то, что дополнительный flag #H5Z_FLAG_REVERSE устанавливается, когда фильтр вызывается как часть входного конвейера.

  parameter `buf` указывает на input buffer размером
  buf_size byte, из которых `nbytes` являются действительными данными.

  Если возможно, фильтр должен выполнить преобразование на месте.
  Если преобразование невозможно выполнить на месте, то фильтр должен выделить новый buffer и назначить его `buf`, назначив выделенный размер этого buffer `buf_size.`. Старый buffer должен быть освобожден фильтром.

  Необходимо проявлять некоторую осторожность с function, которые выделяют и освобождают memory. Стандартные function библиотеки C, такие как malloc(3) и free(3), будут работать во многих случаях, но если существует несоответствие между memory allocator, используемыми в библиотеке, и любым фильтром, который перераспределяет buffer, могут возникнуть проблемы. Чаще всего это происходит в Windows и/или при использовании memory allocator для отладки.

  В обоих случаях "state" memory allocator находится в разных библиотеках и будет поврежден, если вы выделите memory в одной библиотеке и освободите ее в другой. Windows добавляет стандартную библиотеку C через библиотеки DLL, которые могут различаться в зависимости от версии Visual Studio и отладочной версии.
  релизные сборки. Статические ссылки на MSVC CRT  также могут ввести новое состояние memory allocator.

  Библиотека предоставляет function H5allocate_memory() и H5free_memory(), которые будут использовать function выделения и освобождения библиотеки, однако использование этих function потребует привязки вашего фильтра к определенной версии библиотеки, что может быть неудобно.

  В случае успеха callback \Emph{операция фильтра} возвращает количество допустимых byte данных, содержащихся в `buf.`. Возвращаемый `*buf_size` должен быть достаточно большим, чтобы вместить возвращенный (через return value) размер данных. В случае сбоя return value — 0 (ноль), а все argument pointer остаются неизменными.

  Когда фильтр запускается в обратном режиме, callback \Emph{filter Operation} должна в случае успеха вернуть размер данных, равный
  точно равен исходному размеру данных (`nbytes`) до того, как фильтр был запущен в прямом режиме.

  Если эта callback \Emph{операция фильтра} зарегистрирована в H5Z_class3_t, flag function которого включают
  #H5Z_FEAT_FILTER_THREADSAFE, то библиотека может выполнять его одновременно из нескольких thread. Внутренняя обработка thread в настоящее время используется только в том случае, если каждый фильтр в конвейере устанавливает
  #H5Z_FEAT_FILTER_NO_H5_CALLS.

  2.3.0 function теперь принимает pointer на H5Z_class3_t в дополнение к H5Z_class2_t и H5Z_class1_t.
  1.8.6 . type возврата для callback \Emph{can apply}, H5Z_can_apply_func_t, изменен на `htri_t`.
  1.8.5 Семантика \Emph{can apply} и callback \Emph{set local} изменены с учетом использования фильтров с групповыми фрактальными heap.
  structure 1.8.3 #H5Z_class_t переименована в H5Z_class2_t, H5Z_class1_t , введенная для обратной совместимости с выпуском 1.6.x, и макрос #H5Z_class_t, представленный в этом выпуске. function изменена для приема любого type structure.
  1.8.0 field `version`, `encoder_present`,  и decoder_present были добавлены в #H5Z_class_t `struct`
   в этом выпуске.
  1.6.0 Эта function была существенно переработана в выпуске 1.6.0  с новой structure #H5Z_class_t и новым локальным набором, а также может применять callback.

  -------------------------------------------------------------------------
  function: H5Zregister

  Цель: Эта function регистрирует новый фильтр.

  с: 1.0.0

  </details>

  **Реализация C:** [H5Z.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Z.c&lang=ru#line-223)

  Источник: [H5Z.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Z.c&lang=ru#line-214) · [H5Zdevelop.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Zdevelop.h&lang=ru#line-242) · [Адаптер LMX: document.lm2:42563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-42563)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_975690f96cb873e6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Сжатие данных](https://ru.wikipedia.org/wiki/%D0%A1%D0%B6%D0%B0%D1%82%D0%B8%D0%B5_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Zunregister`](../../docs/core_catalog/bindings/document.lm2#L42350)

  H5Zunregister() отменяет регистрацию фильтра, указанного в `id.`.

  **Результат:** \herr_t

  Неотрицательный в случае успеха Отрицательный в случае неудачи
  -------------------------------------------------------------------------

  **Форма вызова [`H5Zunregister`](../../docs/core_catalog/bindings/document.lm2#L42350):**

  ```lm2
  document\hdf5\hdf5\H5Zunregister(input_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function сначала перебирает все открытые dataset и группы. Если будет найден открытый object, использующий этот фильтр, function завершится ошибкой с сообщением, указывающим, что object, использующий этот фильтр, все еще открыт. Затем все открытые файлы сбрасываются, чтобы убедиться, что все кэшированные данные, которые могут использовать этот фильтр, записаны.

  Если приложение представляет собой параллельную программу, все процессы, участвующие в коллективной записи данных, должны вызывать эту function, чтобы гарантировать очистку всех данных.

  После вызова H5Zunregister() фильтр, указанный в filter, больше не будет доступен приложению.

  1.8.12 function изменена для проверки открытых object с помощью фильтра.

  -------------------------------------------------------------------------
  function: H5Zunregister

  Назначение: Эта function отменяет регистрацию фильтра.

  с: 1.6.0

  </details>

  **Реализация C:** [H5Z.c:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Z.c&lang=ru#line-425)

  Источник: [H5Z.c:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Z.c&lang=ru#line-415) · [H5Zdevelop.h:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Zdevelop.h&lang=ru#line-480) · [Адаптер LMX: document.lm2:42342](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-42342)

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

- [`document\hdf5\H5Iclear_type`](../../docs/core_catalog/bindings/document.lm2#L44510)

  H5Iclear_type() удаляет все идентификаторы type, определенного argument `type.`.

  **Результат:** \herr_t

  SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Форма вызова [`H5Iclear_type`](../../docs/core_catalog/bindings/document.lm2#L44510):**

  ```lm2
  document\hdf5\hdf5\H5Iclear_type(input_type input_force)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function free type идентификатора сначала вызывается для всех этих идентификаторов, чтобы освободить их memory, затем они удаляются из type.

  Если flag `force` установлен в значение false, будут удалены только те идентификаторы, количество ссылок которых равно 1, а все остальные идентификаторы останутся полностью неизмененными. Если flag Force равен true, все идентификаторы этого type будут удалены.

  -------------------------------------------------------------------------
  function: H5Iclear_type

  Цель: Удаляет все object из type, вызывая function free для каждого object независимо от reference count.
  Открытый интерфейс для H5I_clear_type.

  с: 1.8.0

  </details>

  **Реализация C:** [H5I.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=ru#line-191)

  Источник: [H5I.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=ru#line-179) · [H5Ipublic.h:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ipublic.h&lang=ru#line-417) · [Адаптер LMX: document.lm2:44501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-44501)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_b24377d77669068f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Idec_ref`](../../docs/core_catalog/bindings/document.lm2#L43232)

  ------------------------------------------------------------------------- function: H5Idec_ref

  **Результат:** Успех: новый reference count
  Ошибка: -1

  -------------------------------------------------------------------------

  **Форма вызова [`H5Idec_ref`](../../docs/core_catalog/bindings/document.lm2#L43232):**

  ```lm2
  document\hdf5\hdf5\H5Idec_ref(input_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Назначение: Уменьшает количество невыполненных ссылок для ID.
  Если reference count для ID достигнет нуля, object будет закрыт.

  </details>

  **Реализация C:** [H5I.c:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=ru#line-402)

  Источник: [H5I.c:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=ru#line-389) · [H5Ipublic.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ipublic.h&lang=ru#line-318) · [Адаптер LMX: document.lm2:43224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-43224)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_2dce7fb1d8caeb6e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Idec_type_ref`](../../docs/core_catalog/bindings/document.lm2#L41315)

  H5Idec_type_ref() уменьшает reference count на type идентификатора. reference count используется библиотекой, чтобы указать, когда type идентификатора может быть уничтожен. Если reference count достигнет нуля, эта function уничтожит его.

  **Результат:** Возвращает текущий reference count в случае успеха и отрицательный результат в случае неудачи.

  Успех: количество ссылок на type.
  Ошибка: -1

  -------------------------------------------------------------------------

  **Форма вызова [`H5Idec_type_ref`](../../docs/core_catalog/bindings/document.lm2#L41315):**

  ```lm2
  document\hdf5\hdf5\H5Idec_type_ref(input_type)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter type — это идентификатор type идентификатора, reference count которого должен быть уменьшен. Этот идентификатор должен быть создан вызовом H5Iregister_type().

  -------------------------------------------------------------------------
  function: H5Idec_type_ref

  Назначение: Уменьшает reference count для всего type идентификаторов.
  Если reference count type становится равным нулю, то type уничтожается вместе со всеми идентификаторами этого type независимо от их reference count. Уничтожение идентификаторов включает вызов function free для каждого object ID и последующее добавление структуры ID в список свободных ID.  Открытый интерфейс для H5I_dec_type_ref.
  Возвращает количество ссылок на type в случае успеха; return value 0 означает, что type необходимо будет повторно инициализировать, прежде чем его можно будет использовать снова (и, вероятно, ему следует установить значение H5I_UNINIT).

  Примечание. Использование type ошибки для представления счетчика является семантически неверным. Нам следует рассмотреть возможность исправления этого в будущем основном выпуске (DER).

  с: 1.8.0

  </details>

  **Реализация C:** [H5I.c:534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=ru#line-534)

  Источник: [H5I.c:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=ru#line-509) · [H5Ipublic.h:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ipublic.h&lang=ru#line-489) · [Адаптер LMX: document.lm2:41305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-41305)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_93eb5df9700009a9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Idestroy_type`](../../docs/core_catalog/bindings/document.lm2#L41290)

  H5Idestroy_type удаляет весь type идентификатора `type.`. Все идентификаторы этого type уничтожаются, и новые идентификаторы этого type не могут быть зарегистрированы.

  **Результат:** \herr_t

  SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Форма вызова [`H5Idestroy_type`](../../docs/core_catalog/bindings/document.lm2#L41290):**

  ```lm2
  document\hdf5\hdf5\H5Idestroy_type(input_type)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function free type вызывается для всех идентификаторов, которые удаляются этой function, освобождая их memory. Кроме того, освобождается вся memory, используемая hash table этого type.

  Поскольку значения H5I_type_t уничтоженных type идентификаторов используются повторно при регистрации новых type, рекомендуется установить для переменной, содержащей значение уничтоженного type, значение #H5I_UNINIT.

  -------------------------------------------------------------------------
  function: H5Idestroy_type

  Цель: Уничтожает type вместе со всеми идентификаторами этого type независимо от их количества ссылок. Уничтожение идентификаторов включает вызов function free для каждого object ID и последующее добавление структуры ID в список свободных ID.  Открытый интерфейс для H5I__destroy_type.

  с: 1.8.0

  </details>

  **Реализация C:** [H5I.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=ru#line-220)

  Источник: [H5I.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=ru#line-206) · [H5Ipublic.h:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ipublic.h&lang=ru#line-443) · [Адаптер LMX: document.lm2:41282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-41282)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_1277b10b52ecd099).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Iget_file_id`](../../docs/core_catalog/bindings/document.lm2#L43184)

  ------------------------------------------------------------------------- function: H5Iget_file_id

  **Результат:** Успех: файл ID, связанный с object.

  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Iget_file_id`](../../docs/core_catalog/bindings/document.lm2#L43184):**

  ```lm2
  document\hdf5\hdf5\H5Iget_file_id(input_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: Получает файл ID по object ID.  Пользователь должен закрыть этот ID.

  </details>

  **Реализация C:** [H5I.c:792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=ru#line-792)

  Источник: [H5I.c:779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=ru#line-779) · [H5Ipublic.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ipublic.h&lang=ru#line-211) · [Адаптер LMX: document.lm2:43176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-43176)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_a2f5057392f5ac69).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Iget_name`](../../docs/core_catalog/bindings/document.lm2#L54220)

  H5Iget_name() извлекает имя object, идентифицированного `id.`.

  **Результат:** ssize_t

  **Форма вызова [`H5Iget_name`](../../docs/core_catalog/bindings/document.lm2#L54220):**

  ```lm2
  document\hdf5\hdf5\H5Iget_name(input_id input_name input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  В формате `name` возвращаются символы имени до размера; дополнительные символы, если таковые имеются, не возвращаются пользовательскому приложению.

  \details_namelen{object,H5Iget_name}

  Если object, идентифицированный `id`, является атрибутом, как определено с помощью H5Iget_type(), H5Iget_name() , извлекается имя object, к которому прикреплен этот атрибут. Чтобы получить имя самого атрибута, используйте H5Aget_name().

  Если с идентификатором object не связано имя или имя NULL, H5Iget_name() , возвращается 0 (ноль).

  Примечание. Обратите внимание, что object в файле HDF5 может иметь несколько путей, если на него указывают несколько ссылок. Эта function может возвращать любой из этих путей. Если это возможно, H5Iget_name() возвращает путь, по которому object был открыт.

  с: 1.6.0

  </details>

  **Реализация C:** [H5I.c:852](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=ru#line-852)

  Источник: [H5Ipublic.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ipublic.h&lang=ru#line-235) · [Адаптер LMX: document.lm2:54208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-54208) · [H5Ipublic.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ipublic.h&lang=ru#line-272) · [Адаптер LMX: document.lm2:54208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-54208)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_ea79d9946398cad8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Iget_ref`](../../docs/core_catalog/bindings/document.lm2#L43240)

  ------------------------------------------------------------------------- function: H5Iget_ref

  **Результат:** Успех: количество ссылок
  Ошибка: -1

  -------------------------------------------------------------------------

  **Форма вызова [`H5Iget_ref`](../../docs/core_catalog/bindings/document.lm2#L43240):**

  ```lm2
  document\hdf5\hdf5\H5Iget_ref(input_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: Получает количество невыполненных ссылок для ID.

  </details>

  **Реализация C:** [H5I.c:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=ru#line-460)

  Источник: [H5I.c:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=ru#line-449) · [H5Ipublic.h:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ipublic.h&lang=ru#line-364) · [Адаптер LMX: document.lm2:43224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-43224)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_ead5133a5dec9ca6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Iget_type`](../../docs/core_catalog/bindings/document.lm2#L43208)

  идентификатор. Если допустимый type не может быть определен или отправленный идентификатор недействителен, function возвращает #H5I_BADID.

  **Результат:** Успех: положительное integer (соответствующее значению перечисления H5I_type_t для библиотечных type ID, но не для пользовательских type ID).
  Ошибка: H5I_BADID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Iget_type`](../../docs/core_catalog/bindings/document.lm2#L43208):**

  ```lm2
  document\hdf5\hdf5\H5Iget_type(input_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function особенно полезна при определении type function закрытия object (H5Dclose(), H5Gclose() и т. д.), которую следует вызывать после вызова H5Rdereference().

  -------------------------------------------------------------------------
  function: H5Iget_type

  Назначение: общедоступная версия H5I_get_type() получает номер type при получении ID.  ID не обязательно должен быть ID object, который существует в данный момент, поскольку номер type закодирован как часть ID.

  Примечание. Обратите внимание, что эта function возвращает только тот type object, который `id` идентифицировал бы, если бы он был действительным; он не определяет, является ли `id` действительным идентификатором. Срок действия можно определить с помощью вызова H5Iis_valid().

  с: 1.0.0

  </details>

  **Реализация C:** [H5I.c:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=ru#line-343)

  Источник: [H5I.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=ru#line-327) · [H5Ipublic.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ipublic.h&lang=ru#line-185) · [Адаптер LMX: document.lm2:43200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-43200)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_91f7b31b574d40b1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Iget_type_ref`](../../docs/core_catalog/bindings/document.lm2#L41324)

  H5Iget_type_ref() извлекает reference count для type ID. reference count используется библиотекой, чтобы указать, когда type ID может быть уничтожен.

  **Результат:** Возвращает текущий reference count в случае успеха и отрицательный результат в случае неудачи.

  Успех: количество ссылок
  Ошибка: -1

  -------------------------------------------------------------------------

  **Форма вызова [`H5Iget_type_ref`](../../docs/core_catalog/bindings/document.lm2#L41324):**

  ```lm2
  document\hdf5\hdf5\H5Iget_type_ref(input_type)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter type — это идентификатор type ID, reference count которого необходимо получить. Этот идентификатор должен быть создан вызовом H5Iregister_type().

  -------------------------------------------------------------------------
  function: H5Iget_type_ref

  Цель: Получает количество оставшихся ссылок на type.

  с: 1.8.0

  </details>

  **Реализация C:** [H5I.c:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=ru#line-560)

  Источник: [H5I.c:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=ru#line-549) · [H5Ipublic.h:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ipublic.h&lang=ru#line-511) · [Адаптер LMX: document.lm2:41305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-41305)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_ff6c5df7fc5a9fa4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Iinc_ref`](../../docs/core_catalog/bindings/document.lm2#L43248)

  ------------------------------------------------------------------------- function: H5Iinc_ref

  **Результат:** Успех: новый reference count
  Ошибка: -1

  -------------------------------------------------------------------------

  **Форма вызова [`H5Iinc_ref`](../../docs/core_catalog/bindings/document.lm2#L43248):**

  ```lm2
  document\hdf5\hdf5\H5Iinc_ref(input_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: Увеличивает количество невыполненных ссылок для ID.

  </details>

  **Реализация C:** [H5I.c:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=ru#line-431)

  Источник: [H5I.c:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=ru#line-420) · [H5Ipublic.h:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ipublic.h&lang=ru#line-273) · [Адаптер LMX: document.lm2:43224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-43224)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_8122ef68ff2dce32).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Iinc_type_ref`](../../docs/core_catalog/bindings/document.lm2#L41333)

  H5Iinc_type_ref() увеличивает reference count для type ID. reference count используется библиотекой, чтобы указать, когда type ID может быть уничтожен.

  **Результат:** Возвращает текущий reference count в случае успеха и отрицательный результат в случае неудачи.

  Успех: новый reference count
  Ошибка: -1

  -------------------------------------------------------------------------

  **Форма вызова [`H5Iinc_type_ref`](../../docs/core_catalog/bindings/document.lm2#L41333):**

  ```lm2
  document\hdf5\hdf5\H5Iinc_type_ref(input_type)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter type — это идентификатор type ID, reference count которого необходимо увеличить. Этот идентификатор должен быть создан вызовом H5Iregister_type().

  -------------------------------------------------------------------------
  function: H5Iinc_type_ref

  Цель: Увеличивает количество невыполненных ссылок для type ID.

  с: 1.8.0

  </details>

  **Реализация C:** [H5I.c:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=ru#line-489)

  Источник: [H5I.c:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=ru#line-478) · [H5Ipublic.h:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ipublic.h&lang=ru#line-468) · [Адаптер LMX: document.lm2:41305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-41305)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_be6b686ed230a93e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Iis_valid`](../../docs/core_catalog/bindings/document.lm2#L43220)

  Значения вне диапазона: например, отрицательные. Ранее действительные идентификаторы, которые были выпущены: например, идентификатор dataset, для которого dataset был закрыт.

  **Результат:** правда/ложь/FAIL

  -------------------------------------------------------------------------

  **Форма вызова [`H5Iis_valid`](../../docs/core_catalog/bindings/document.lm2#L43220):**

  ```lm2
  document\hdf5\hdf5\H5Iis_valid(input_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  H5Iis_valid() может использоваться с любым type идентификатора: идентификатором object, идентификатором списка свойств, идентификатором атрибута, идентификатором сообщения об ошибке и т. д. При необходимости вызов H5Iget_type() может определить type object, который идентифицирует `id`.

  -------------------------------------------------------------------------
  function: H5Iis_valid

  Цель: проверить, действителен ли данный идентификатор.  Идентификатор действителен, если он используется и имеет reference count приложения не менее 1.

  с: 1.8.3

  </details>

  **Реализация C:** [H5I.c:591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=ru#line-591)

  Источник: [H5I.c:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=ru#line-580) · [H5Ipublic.h:647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ipublic.h&lang=ru#line-647) · [Адаптер LMX: document.lm2:43212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-43212)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_4a886d02a6721315).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Iiterate`](../../docs/core_catalog/bindings/document.lm2#L44438)

  H5Iiterate() вызывает callback `op` для каждого member type идентификатора `type.`. type callback для `op`, H5I_iterate_func_t,  определен в H5Ipublic.h следующим образом: эта операция H5I_iterate_func_t_snip принимает в качестве parameter идентификатор и проход op_data и возвращает herr_t.

  **Результат:** Последнее значение, возвращаемое `op`

  Последнее значение, возвращаемое op

  -------------------------------------------------------------------------

  **Форма вызова [`H5Iiterate`](../../docs/core_catalog/bindings/document.lm2#L44438):**

  ```lm2
  document\hdf5\hdf5\H5Iiterate(input_type input_op input_op_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Положительный возврат от op приведет к остановке итерации, а H5Iiterate() вернет значение, возвращенное `op.`. Отрицательный возврат от `op` приведет к остановке итерации, а H5Iiterate() вернет ошибку. Нулевой возврат из `op` позволит продолжить итерацию, пока в type остаются другие идентификаторы.

  -------------------------------------------------------------------------
  function: H5Iiterate

  Цель: вызвать callback op для каждого member type type id.  op принимает в качестве parameter идентификатор и передачу op_data и возвращает herr_t.  Положительный возврат из op приведет к остановке итерации, а H5Iiterate вернет значение, возвращенное op.  Отрицательный результат операции op приведет к остановке итерации, а H5Iiterate вернет ошибку.  Нулевой возврат из операции позволит продолжить итерацию, пока в type остаются другие идентификаторы.

  Ограничение: в настоящее время невозможно начать поиск с того места, где остановился предыдущий поиск.

  предупреждение: добавление или удаление member type идентификатора во время итерации приведет к неопределенному поведению.

  \callback_note

  с: 1.12.0

  </details>

  **Реализация C:** [H5I.c:758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=ru#line-758)

  Источник: [H5I.c:737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=ru#line-737) · [H5Ipublic.h:575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ipublic.h&lang=ru#line-575) · [Адаптер LMX: document.lm2:44424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-44424)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_d835e3025ea3ce09).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Inmembers`](../../docs/core_catalog/bindings/document.lm2#L44524)

  H5Inmembers() возвращает количество идентификаторов type идентификатора, указанного в `type.`.

  **Результат:** \herr_t

  SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Форма вызова [`H5Inmembers`](../../docs/core_catalog/bindings/document.lm2#L44524):**

  ```lm2
  document\hdf5\hdf5\H5Inmembers(input_type input_num_members)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Количество идентификаторов возвращается в `num_members.`. Если идентификаторы этого type не были зарегистрированы, type не существует или был уничтожен, `num_members` возвращается со значением 0.

  -------------------------------------------------------------------------
  function: H5Inmembers

  Назначение: Возвращает количество member type.  Открытый интерфейс для H5I_nmembers.  Открытый интерфейс выдает ошибку, если указанный type не существует.  Это отличается от частного интерфейса, который просто возвращает 0.

  с: 1.8.0

  </details>

  **Реализация C:** [H5I.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=ru#line-148)

  Источник: [H5I.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=ru#line-135) · [H5Ipublic.h:609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ipublic.h&lang=ru#line-609) · [Адаптер LMX: document.lm2:44515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-44515)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_63ba381b0f479ae0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Iobject_verify`](../../docs/core_catalog/bindings/document.lm2#L47135)

  H5Iobject_verify() возвращает pointer на memory, на которую ссылается идентификатор, после проверки того, что `id` имеет type `type.`. Эта function аналогична разыменованию pointer в C с проверкой type.

  **Результат:** pointer на object, на который ссылается `id` в случае успеха, и NULL в случае неудачи.

  Успех: pointer object, отличный от NULL, связанный с указанным ID.
  Ошибка: NULL.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Iobject_verify`](../../docs/core_catalog/bindings/document.lm2#L47135):**

  ```lm2
  document\hdf5\hdf5\H5Iobject_verify(input_id input_type)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5Iobject_verify

  Цель: найти pointer object для указанного ID, проверив, что он относится к определенному type.  Открытый интерфейс для H5I_object_verify.

  примечание: H5Iobject_verify() никоим образом не меняет ID, который он вызывает (в отличие от H5Iremove_verify(), который удаляет ID из hash table его type).

  см.: H5Iregister()

  с: 1.8.0

  </details>

  **Реализация C:** [H5I.c:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=ru#line-309)

  Источник: [H5I.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=ru#line-295) · [H5Ipublic.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ipublic.h&lang=ru#line-128) · [Адаптер LMX: document.lm2:47123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-47123)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_63182b54477d7125).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Iregister`](../../docs/core_catalog/bindings/document.lm2#L44474)

  H5Iregister() создает и возвращает новый ID для object.

  **Результат:** \hid_t{object}

  Успех: Новый object ID.
  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Iregister`](../../docs/core_catalog/bindings/document.lm2#L44474):**

  ```lm2
  document\hdf5\hdf5\H5Iregister(input_type input_object)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter `type` является идентификатором type ID, к которому будет принадлежать этот новый ID. Этот идентификатор должен быть создан вызовом H5Iregister_type().

  parameter `object` — это pointer на memory, на которую будет ссылаться новый ID. Этот pointer будет сохранен библиотекой и возвращен посредством вызова H5Iobject_verify().

  -------------------------------------------------------------------------
  function: H5Iregister

  Цель: Зарегистрировать object.

  с: 1.8.0

  </details>

  **Реализация C:** [H5I.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=ru#line-246)

  Источник: [H5I.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=ru#line-235) · [H5Ipublic.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ipublic.h&lang=ru#line-104) · [Адаптер LMX: document.lm2:44464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-44464)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_9456557d4f526d76).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Iregister_future`](../../docs/core_catalog/bindings/document.lm2#L44496)

  H5Iregister_future() создает и возвращает новый ID для object "future". Будущие object представляют собой особый тип object и представляют собой заполнитель для object, который еще не был создан или открыт. `realize_cb` будет вызываться библиотекой HDF5 для 'realize' будущего object как фактического object. Вызов H5Iobject_verify() вызовет callback `realize_cb` и в случае успешного завершения вернет фактический object, а не будущий object.

  **Результат:** \hid_t{object}

  Успех: Новый object будущего ID.
  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Iregister_future`](../../docs/core_catalog/bindings/document.lm2#L44496):**

  ```lm2
  document\hdf5\hdf5\H5Iregister_future(input_type input_object input_realize_cb input_discard_cb)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter `type` является идентификатором type ID, к которому будет принадлежать этот новый будущий ID. Этот идентификатор мог быть создан вызовом H5Iregister_type() или может быть одним из предопределенных class HDF5 ID (например, H5I_FILE, H5I_GROUP, H5I_DATASPACE, etc).

  parameter `object` — это pointer на memory, на которую будет ссылаться новый ID. Этот pointer будет сохранен библиотекой, но не будет возвращен при вызове H5Iobject_verify() до тех пор, пока callback realize_cb не вернет фактический pointer на object.

  Допускается значение NULL для `object`.

  parameter `realize_cb` — это function pointer, которая будет вызываться библиотекой HDF5 для преобразования будущего object в реальный object.   function `realize_cb` может быть вызвана function H5Iobject_verify() для возврата фактического object для определяемого пользователем class ID (т. е. class ID, зарегистрированного с помощью H5Iregister_type()) или внутри библиотеки HDF5 для использования или получения информации из HDF5 предварительно определенный type ID.  Например, `realize_cb` для будущего object dataspace будет вызываться в процессе возврата информации из H5Sget_simple_extent_dims().

  Обратите внимание: хотя подпрограмма `realize_cb` возвращает ID (в качестве parameter) для фактического object, библиотека HDF5 заменит фактический object в этом ID на будущий object в будущем ID.  Это гарантирует, что значение ID object не изменится для пользователя при реализации object.

  Обратите внимание, что callback `realize_cb` может получить значение NULL для pointer будущего object, если он использовался при первоначальном вызове H5Iregister_future().  Это разрешено как средство, позволяющее `realize_cb` действовать как генератор новых object, не требуя создания ненужных будущих object.

  Ошибка при передаче NULL вместо `realize_cb.`.

  parameter `discard_cb` — это function pointer, которая будет вызываться библиотекой HDF5 для уничтожения будущего object.  Этот callback всегда будет вызываться для будущего object _every_, независимо от того, вызывается ли для него `realize_cb` или нет.  Возможно, что `discard_cb` вызывается для будущего object без вызова realize_cb, например. когда будущий ID закрывается, не требуя, чтобы будущий object был реализован в реальный.

  Обратите внимание, что callback `discard_cb` может получить значение NULL для pointer будущего object, если он использовался при первоначальном вызове H5Iregister_future().

  Ошибка при передаче NULL вместо `discard_cb.`.

  -------------------------------------------------------------------------
  function: H5Iregister_future

  Цель: зарегистрировать object "future".

  Примечание. function H5Iregister_future() в первую очередь предназначена для авторов соединителей VOL и _not_ предназначена для использования в приложениях общего назначения.

  с: 1.14.0

  </details>

  **Реализация C:** [H5I.c:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=ru#line-274)

  Источник: [H5I.c:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=ru#line-263) · [H5Idevelop.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Idevelop.h&lang=ru#line-58) · [Адаптер LMX: document.lm2:44479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-44479)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_083cf3e83a0d9e09).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Iregister_type1`](../../docs/core_catalog/bindings/document.lm2#L59339)

  H5Iregister_type1() выделяет место для нового type ID и возвращает для него идентификатор.

  **Результат:** Возвращает идентификатор type в случае успеха и отрицательный в случае неудачи.

  **Форма вызова [`H5Iregister_type1`](../../docs/core_catalog/bindings/document.lm2#L59339):**

  ```lm2
  document\hdf5\hdf5\H5Iregister_type1(input_hash_size input_reserved input_free_func)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter `hash_size` указывает минимальный размер hash table, используемой для хранения идентификаторов нового type. Этот parameter не используется в 1.8.13  и позже, когда изменилась реализация storage ID.

  parameter `reserved` указывает количество идентификаторов этого нового type, которые необходимо зарезервировать. Зарезервированные идентификаторы — это действительные идентификаторы, которые не связаны ни с каким storage в библиотеке.

  parameter `free_func` представляет собой function pointer.
  которая возвращает herr_t и принимает `void*.`. Целью этой function является освобождение memory для одного ID. Он будет вызываться function H5Iclear_type() и H5Idestroy_type() для каждого ID. Эта function не вызывается function H5Iremove_verify(). `void*` будет тем же pointer, который был передан в function H5Iregister(). function \p free_func должна возвращать 0 в случае успеха и -1 в случае неудачи.

  с: 1.8.0
   устарел: 2.0.0  Устарел в пользу function H5Iregister_type2()

  </details>

  **Реализация C:** [H5Ideprec.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ideprec.c&lang=ru#line-85)

  Источник: [H5Ipublic.h:682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ipublic.h&lang=ru#line-682) · [Адаптер LMX: document.lm2:59327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-59327) · [H5Ipublic.h:717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ipublic.h&lang=ru#line-717) · [Адаптер LMX: document.lm2:59327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-59327)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_6b0394fd4bbfe67c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Iregister_type2`](../../docs/core_catalog/bindings/document.lm2#L59408)

  H5Iregister_type2() выделяет место для нового type ID и возвращает для него идентификатор.

  **Результат:** Возвращает идентификатор type в случае успеха и отрицательный в случае неудачи.

  Успех: Введите ID нового type.
  Ошибка: H5I_BADID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Iregister_type2`](../../docs/core_catalog/bindings/document.lm2#L59408):**

  ```lm2
  document\hdf5\hdf5\H5Iregister_type2(input_reserved input_free_func)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter `reserved` указывает количество идентификаторов этого нового type, которые необходимо зарезервировать. Зарезервированные идентификаторы — это действительные идентификаторы, которые не связаны ни с каким storage в библиотеке.

  parameter `free_func` — это function pointer, которая возвращает herr_t и принимает `void*.`. Целью этой function является освобождение memory для одного ID. Он будет вызываться function H5Iclear_type() и H5Idestroy_type() для каждого ID. Эта function не вызывается function H5Iremove_verify(). `void*` будет тем же pointer, который был передан в function H5Iregister(). function \p free_func должна возвращать 0 в случае успеха и -1 в случае неудачи.

  -------------------------------------------------------------------------
  function: H5Iregister_type2

  Назначение: Публичный интерфейс к H5I_register_type2.  Создает новый type ID для раздачи.  Определенное количество (RESERVED) записей type может быть зарезервировано для обеспечения возможности обработки значений "constant".
  out, которые являются действительными идентификаторами type, но не сопоставляются ни с какими structure данных и не распределяются динамически позже.
  FREE_FUNC вызывается с pointer object, когда object удаляется из type.

  с: 2.0.0

  </details>

  **Реализация C:** [H5I.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=ru#line-92)

  Источник: [H5I.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=ru#line-75) · [H5Ipublic.h:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ipublic.h&lang=ru#line-388) · [Адаптер LMX: document.lm2:59398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-59398)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_3ec462f95d846561).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Iremove_verify`](../../docs/core_catalog/bindings/document.lm2#L47147)

  H5Iremove_verify() сначала проверяет, принадлежит ли `id` к `type.`. Если это так, он удаляет `id` из его type и возвращает pointer на memory, на которую он ссылается. Этот pointer — тот же pointer, который был помещен в storage функцией H5Iregister(). Если id не принадлежит type, то возвращается NULL.

  **Результат:** Возвращает pointer на memory, на которую ссылается `id` в случае успеха и NULL в случае неудачи.

  Успех: pointer на удаленный object, тот же pointer, который можно было бы найти при вызове H5I_object().
  Ошибка: NULL.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Iremove_verify`](../../docs/core_catalog/bindings/document.lm2#L47147):**

  ```lm2
  document\hdf5\hdf5\H5Iremove_verify(input_id input_type)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter `id` — это ID, который необходимо удалить из его type.

  parameter `type` является идентификатором type ID, к которому должен принадлежать `id`. Этот идентификатор должен быть создан вызовом H5Iregister_type().

  -------------------------------------------------------------------------
  function: H5Iremove_verify

  Цель: Удаляет указанный ID из его type, сначала проверяя, что type ID и type type совпадают.  Публичный интерфейс для H5I__remove_verify.

  Примечание. Эта function не освобождает memory, на которую ссылается `id`.
  pointer, возвращаемый function H5Iregister(), должен быть освобожден пользователем во избежание утечек memory.

  с: 1.8.0

  </details>

  **Реализация C:** [H5I.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=ru#line-373)

  Источник: [H5I.c:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=ru#line-358) · [H5Ipublic.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ipublic.h&lang=ru#line-153) · [Адаптер LMX: document.lm2:47123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-47123)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_ca7ab8b66dafe12c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Isearch`](../../docs/core_catalog/bindings/document.lm2#L44459)

  H5Isearch() выполняет поиск по заданному type ID, чтобы найти object, удовлетворяющий критериям, определенным `func.`. Если такой object найден, возвращается pointer на memory, содержащую этот object. В противном случае возвращается NULL. Для этого `func` вызывается для каждого member type `type.`. Возвращается первый member, удовлетворяющий func.

  **Результат:** Возвращает pointer на object, который удовлетворяет function поиска в случае успеха, NULL в случае неудачи.

  Успех: первый object type, для которого FUNC возвращает ненулевое значение. NULL, если FUNC вернул ноль для каждого object type.

  Ошибка: NULL.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Isearch`](../../docs/core_catalog/bindings/document.lm2#L44459):**

  ```lm2
  document\hdf5\hdf5\H5Isearch(input_type input_func input_key)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter `type` является идентификатором type ID, который необходимо найти. Этот идентификатор должен быть создан вызовом H5Iregister_type().

  parameter `func` — это function pointer, которая принимает три parameter. Первый parameter — `void*` — pointer на тестируемый object. Это тот же object, который был помещен в storage с помощью H5Iregister().

  Второй parameter — hid_t — ID тестируемого object. Последний parameter — `void*.`. Это parameter `key`, и его можно использовать так, как пользователь считает полезным, или его можно игнорировать, если он не нужен. `func` возвращает 0, если тестируемый object не соответствует его критериям.

  Ненулевое значение должно быть возвращено, если object соответствует критериям. H5I_search_func_t определен в H5Ipublic.h и показан ниже.
  этот H5I_search_func_t_snip parameter `key` будет передан function поиска в качестве parameter. Его можно использовать для дальнейшего определения поиска во время выполнения.

  -------------------------------------------------------------------------
  function: H5Isearch

  Цель: применить function FUNC к каждому member type TYPE и вернуть pointer на первый object, для которого FUNC возвращает ненулевое значение.
  FUNC должен принимать pointer на object и KEY в качестве argument и возвращать ненулевое значение для прекращения поиска (ноль для продолжения).  Открытый интерфейс для H5I_search.

  Ограничение: в настоящее время невозможно начать поиск с того места, где остановился предыдущий поиск.

  с: 1.8.0

  </details>

  **Реализация C:** [H5I.c:668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=ru#line-668)

  Источник: [H5I.c:647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=ru#line-647) · [H5Ipublic.h:532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ipublic.h&lang=ru#line-532) · [Адаптер LMX: document.lm2:44443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-44443)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_8fb0d860a29b4870).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Itype_exists`](../../docs/core_catalog/bindings/document.lm2#L41301)

  H5Itype_exists() определяет, зарегистрирован ли данный type идентификатора type в библиотеке.

  **Результат:** \htri_t

  правда/ложь/FAIL

  -------------------------------------------------------------------------

  **Форма вызова [`H5Itype_exists`](../../docs/core_catalog/bindings/document.lm2#L41301):**

  ```lm2
  document\hdf5\hdf5\H5Itype_exists(input_type)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5Itype_exists

  Цель: function запроса, чтобы сообщить пользователю, зарегистрирован ли данный type в данный момент в библиотеке.

  с: 1.8.0

  </details>

  **Реализация C:** [H5I.c:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=ru#line-116)

  Источник: [H5I.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5I.c&lang=ru#line-105) · [H5Ipublic.h:631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ipublic.h&lang=ru#line-631) · [Адаптер LMX: document.lm2:41294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-41294)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_1dde3716b7c51fa0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Mclose`](../../docs/core_catalog/bindings/document.lm2#L43408)

  ------------------------------------------------------------------------- function: H5Mclose

  **Результат:** SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Форма вызова [`H5Mclose`](../../docs/core_catalog/bindings/document.lm2#L43408):**

  ```lm2
  document\hdf5\hdf5\H5Mclose(input_map_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Назначение: Закрывает доступ к карте и освобождает используемые ею ресурсы.
  Незаконно впоследствии использовать ту же самую карту ID в вызовах других function карты.

  </details>

  **Реализация C:** [H5M.c:638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=ru#line-638)

  Источник: [H5M.c:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=ru#line-626) · [H5Mpublic.h:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Mpublic.h&lang=ru#line-320) · [Адаптер LMX: document.lm2:43401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-43401)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_855d548ac0f15e7f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Mclose_async`](../../docs/core_catalog/bindings/document.lm2#L45844)

  ------------------------------------------------------------------------- function: H5Mclose_async

  **Результат:** SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Форма вызова [`H5Mclose_async`](../../docs/core_catalog/bindings/document.lm2#L45844):**

  ```lm2
  document\hdf5\hdf5\H5Mclose_async(input_app_file input_app_func input_app_line input_map_id input_es_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Назначение: Асинхронная версия H5Mclose

  </details>

  **Реализация C:** [H5M.c:668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=ru#line-668)

  Источник: [H5M.c:658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=ru#line-658) · [H5Mpublic.h:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Mpublic.h&lang=ru#line-344) · [Адаптер LMX: document.lm2:45828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-45828)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_fbcaf8205cfc8ce1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Mcreate`](../../docs/core_catalog/bindings/document.lm2#L50501)

  H5Mcreate() создает новый object карты для хранения пар ключ-значение. datatype в файле для ключей определяется `key_type_id`, а datatype в файле для значений определяется `val_type_id.`. \p loc_id указывает местоположение для создания object карты, а \p name указывает имя ссылки на object карты относительно loc_id.

  **Результат:** \hid_t{object карты}

  Успех: object ID новой карты.

  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Mcreate`](../../docs/core_catalog/bindings/document.lm2#L50501):**

  ```lm2
  document\hdf5\hdf5\H5Mcreate(input_loc_id input_name input_key_type_id input_val_type_id input_lcpl_id input_mcpl_id input_mapl_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5Mcreate

  Цель: Создает новый object карты для хранения пар ключ-значение.  datatype в файле для ключей определяется KEY_TYPE_ID, а datatype в файле для значений определяется как VAL_TYPE_ID.
  LOC_ID  указывает местоположение для создания object карты, а NAME указывает имя ссылки на object (относительно LOC_ID).  Другие параметры можно указать в списках свойств LCPL_ID, MCPL_ID,  и MAPL_ID.

  с: 1.12.0

  </details>

  **Реализация C:** [H5M.c:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=ru#line-337)

  Источник: [H5M.c:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=ru#line-319) · [H5Mpublic.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Mpublic.h&lang=ru#line-219) · [Адаптер LMX: document.lm2:50481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-50481)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_e85e8a13080b96c7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Mcreate_anon`](../../docs/core_catalog/bindings/document.lm2#L43308)

  ------------------------------------------------------------------------- function: H5Mcreate_anon

  **Результат:** Успех: object ID новой карты. Перед закрытием карта должна быть связана с иерархией групп, иначе она будет удалена. dataset должен быть закрыт, когда вызывающий object больше не заинтересован в нем.

  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Mcreate_anon`](../../docs/core_catalog/bindings/document.lm2#L43308):**

  ```lm2
  document\hdf5\hdf5\H5Mcreate_anon(input_loc_id input_key_type_id input_val_type_id input_mcpl_id input_mapl_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Назначение: создать новый map object для хранения пар key-value.
  Datatype для keys в файле задаётся KEY_TYPE_ID,
  а datatype для values в файле — VAL_TYPE_ID.
  LOC_ID задаёт файл, в котором создаётся map object, но
  link на object не создаётся. Остальные параметры задаются
  через property lists MCPL_ID и MAPL_ID.

  Полученный ID нужно связать с файлом через
  H5Olink; иначе при закрытии object будет удалён.

  </details>

  **Реализация C:** [H5M.c:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=ru#line-424)

  Источник: [H5M.c:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=ru#line-400) · [H5Mpublic.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Mpublic.h&lang=ru#line-259) · [Адаптер LMX: document.lm2:43294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-43294)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_cae17ff9b5b7b2cf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Mcreate_async`](../../docs/core_catalog/bindings/document.lm2#L45177)

  ------------------------------------------------------------------------- function: H5Mcreate_async

  **Результат:** Успех: object ID новой карты.

  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Mcreate_async`](../../docs/core_catalog/bindings/document.lm2#L45177):**

  ```lm2
  document\hdf5\hdf5\H5Mcreate_async(input_app_file input_app_func input_app_line input_loc_id input_name input_key_type_id input_val_type_id input_lcpl_id input_mcpl_id input_mapl_id input_es_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: Асинхронная версия H5Mcreate.

  </details>

  **Реализация C:** [H5M.c:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=ru#line-365)

  Источник: [H5M.c:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=ru#line-353) · [H5Mpublic.h:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Mpublic.h&lang=ru#line-251) · [Адаптер LMX: document.lm2:45151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-45151)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_f47253dbcf873d06).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Mdelete`](../../docs/core_catalog/bindings/document.lm2#L51875)

  H5Mdelete() удаляет пару ключ-значение из object карты, указанного `map_id.` `key_mem_type_id` , указывает datatype для предоставленного ключа buffer ключей, и если он отличается от того, который использовался для создания object карты, ключ будет внутренне преобразован в datatype для object карты.

  **Результат:** \herr_t

  SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Форма вызова [`H5Mdelete`](../../docs/core_catalog/bindings/document.lm2#L51875):**

  ```lm2
  document\hdf5\hdf5\H5Mdelete(input_map_id input_key_mem_type_id input_key input_dxpl_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Любые дополнительные параметры можно указать в списке свойств `dxpl_id.`.

  -------------------------------------------------------------------------
  function: H5Mdelete

  Цель: H5Mdelete удаляет пару ключ-значение из карты, указанной MAP_ID. KEY_MEM_TYPE_ID . Указывает datatype для предоставленных buffer ключей, и если он отличается от того, который использовался для создания object карты, ключ будет внутренне преобразован в datatype для object карты.
  Любые дополнительные параметры можно указать в списке свойств DXPL_ID.

  с: 1.12.0

  </details>

  **Реализация C:** [H5M.c:1449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=ru#line-1449)

  Источник: [H5M.c:1433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=ru#line-1433) · [H5Mpublic.h:642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Mpublic.h&lang=ru#line-642) · [Адаптер LMX: document.lm2:51861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-51861)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_34a5f6a08806834f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Mexists`](../../docs/core_catalog/bindings/document.lm2#L51941)

  H5Mexists() проверяет, хранится ли предоставленный ключ в object карты, указанном `map_id.`. Если `key_mem_type_id` отличается от того, который использовался для создания object карты, ключ будет внутренне преобразован в datatype для object карты для запроса.

  **Результат:** \herr_t

  SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Форма вызова [`H5Mexists`](../../docs/core_catalog/bindings/document.lm2#L51941):**

  ```lm2
  document\hdf5\hdf5\H5Mexists(input_map_id input_key_mem_type_id input_key input_exists input_dxpl_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Любые дополнительные параметры можно указать в списке свойств dxpl_id.

  -------------------------------------------------------------------------
  function: H5Mexists

  Цель: H5Mexists проверяет, хранится ли предоставленный ключ в карте, указанной MAP_ID. Если KEY_MEM_TYPE_ID отличается от того, который использовался для создания object карты, ключ будет внутренне преобразован в datatype object карты для запроса.

  с: 1.12.0

  </details>

  **Реализация C:** [H5M.c:1222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=ru#line-1222)

  Источник: [H5M.c:1208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=ru#line-1208) · [H5Mpublic.h:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Mpublic.h&lang=ru#line-527) · [Адаптер LMX: document.lm2:51925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-51925)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_0cad4ab4d91134f8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Mget`](../../docs/core_catalog/bindings/document.lm2#L51920)

  H5Mget() извлекает из object карты, указанного `map_id`, значение, связанное с предоставленным ключом `key.` `key_mem_type_id` , а `val_mem_type_id` указывает datatype для предоставленных buffer ключей и значений.

  **Результат:** \herr_t

  SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Форма вызова [`H5Mget`](../../docs/core_catalog/bindings/document.lm2#L51920):**

  ```lm2
  document\hdf5\hdf5\H5Mget(input_map_id input_key_mem_type_id input_key input_val_mem_type_id input_value input_dxpl_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  H5Mget() извлекает из object карты, указанного `map_id`, значение, связанное с предоставленным ключом `key.` `key_mem_type_id` , а `val_mem_type_id` указывает datatype для предоставленных buffer ключей и значений. Если datatype, указанный в \p key_mem_type_id, отличается от того, который использовался для создания object карты, ключ будет внутренне преобразован в datatype для object карты для запроса, и если datatype, указанный в \p val_mem_type_id, отличается от того, который использовался для создания object карты, возвращаемое значение будет преобразовано в datatype, указанный в `val_mem_type_id`, перед возвратом function.

  Любые дополнительные параметры можно указать в списке свойств dxpl_id.

  -------------------------------------------------------------------------
  function: H5Mget

  Цель: H5Mget извлекает из карты, указанной MAP_ID, значение, связанное с предоставленным ключом.  KEY_MEM_TYPE_ID и VAL_MEM_TYPE_ID определяют datatype для предоставленных buffer KEY и VALUE. Если KEY_MEM_TYPE_ID отличается от того, который использовался для создания object карты, ключ будет внутренне преобразован в datatype object карты для запроса, а если VAL_MEM_TYPE_ID отличается от того, который использовался для создания object карты, возвращаемое значение будет преобразовано в VAL_MEM_TYPE_ID перед возвратом function. Любые дополнительные параметры можно указать в списке свойств DXPL_ID.

  с: 1.12.0

  </details>

  **Реализация C:** [H5M.c:1150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=ru#line-1150)

  Источник: [H5M.c:1130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=ru#line-1130) · [H5Mpublic.h:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Mpublic.h&lang=ru#line-481) · [Адаптер LMX: document.lm2:51902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-51902)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_a0a80e63b26075ca).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Mget_access_plist`](../../docs/core_catalog/bindings/document.lm2#L43373)

  ------------------------------------------------------------------------- function: H5Mget_access_plist

  **Результат:** Успех: ID для копии списка свойств доступа к карте.  Шаблон следует освободить, вызвав H5Pclose().

  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Mget_access_plist`](../../docs/core_catalog/bindings/document.lm2#L43373):**

  ```lm2
  document\hdf5\hdf5\H5Mget_access_plist(input_map_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Назначение: Возвращает копию списка свойств доступа к карте.

  Описание: H5Mget_access_plist возвращает идентификатор списка свойств доступа к карте указанной карты.

  </details>

  **Реализация C:** [H5M.c:867](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=ru#line-867)

  Источник: [H5M.c:850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=ru#line-850) · [H5Mpublic.h:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Mpublic.h&lang=ru#line-403) · [Адаптер LMX: document.lm2:43365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-43365)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_c41499fa764b41b0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Mget_async`](../../docs/core_catalog/bindings/document.lm2#L45954)

  ------------------------------------------------------------------------- function: H5Mget_async

  **Результат:** SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Форма вызова [`H5Mget_async`](../../docs/core_catalog/bindings/document.lm2#L45954):**

  ```lm2
  document\hdf5\hdf5\H5Mget_async(input_app_file input_app_func input_app_line input_map_id input_key_mem_type_id input_key input_val_mem_type_id input_value input_dxpl_id input_es_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: Асинхронная версия H5Mget.

  </details>

  **Реализация C:** [H5M.c:1176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=ru#line-1176)

  Источник: [H5M.c:1166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=ru#line-1166) · [H5Mpublic.h:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Mpublic.h&lang=ru#line-519) · [Адаптер LMX: document.lm2:45929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-45929)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_7a86bb8675709502).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Mget_count`](../../docs/core_catalog/bindings/document.lm2#L54781)

  H5Mget_count() извлекает количество пар ключ-значение, хранящихся в карте, указанной map_id.

  **Результат:** \herr_t

  **Форма вызова [`H5Mget_count`](../../docs/core_catalog/bindings/document.lm2#L54781):**

  ```lm2
  document\hdf5\hdf5\H5Mget_count(input_map_id input_count input_dxpl_id)
  ```

  <a id="worked-capi_53553a851c4a1597"></a>
  **Пример на LMX · `H5Mget_count`**

  Проверим ответ HDF5 после `H5Mget_count`.

  ```lm2
  document\hdf5\hdf5\herr_t: status := document\hdf5\hdf5\H5Mget_count(map_id count dxpl_id)
  int: failed := status < 0
  ```

  Отрицательный результат означает ошибку. Нулевой и положительный коды эту проверку проходят.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: 1.12.0

  </details>

  **Реализация C:** [H5M.c:910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=ru#line-910)

  Источник: [H5Mpublic.h:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Mpublic.h&lang=ru#line-419) · [Адаптер LMX: document.lm2:54770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-54770) · [H5Mpublic.h:435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Mpublic.h&lang=ru#line-435) · [Адаптер LMX: document.lm2:54770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-54770)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_53553a851c4a1597).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Mget_create_plist`](../../docs/core_catalog/bindings/document.lm2#L43381)

  ------------------------------------------------------------------------- function: H5Mget_create_plist

  **Результат:** Успех: ID для копии списка свойств создания карты.  Шаблон следует освободить, вызвав H5P_close().

  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Mget_create_plist`](../../docs/core_catalog/bindings/document.lm2#L43381):**

  ```lm2
  document\hdf5\hdf5\H5Mget_create_plist(input_map_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Назначение: Возвращает копию списка свойств создания карты.

  </details>

  **Реализация C:** [H5M.c:820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=ru#line-820)

  Источник: [H5M.c:806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=ru#line-806) · [H5Mpublic.h:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Mpublic.h&lang=ru#line-384) · [Адаптер LMX: document.lm2:43365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-43365)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_c4b7f684259ca313).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Mget_key_type`](../../docs/core_catalog/bindings/document.lm2#L43389)

  ------------------------------------------------------------------------- function: H5Mget_key_type

  **Результат:** Успех: ID для копии datatype. datatype должен быть освобожден путем вызова H5Tclose().

  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Mget_key_type`](../../docs/core_catalog/bindings/document.lm2#L43389):**

  ```lm2
  document\hdf5\hdf5\H5Mget_key_type(input_map_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Назначение: Возвращает копию ключевого datatype для карты.

  </details>

  **Реализация C:** [H5M.c:732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=ru#line-732)

  Источник: [H5M.c:718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=ru#line-718) · [H5Mpublic.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Mpublic.h&lang=ru#line-350) · [Адаптер LMX: document.lm2:43365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-43365)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_b8ad36a230cabf7e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Mget_val_type`](../../docs/core_catalog/bindings/document.lm2#L43397)

  ------------------------------------------------------------------------- function: H5Mget_val_type

  **Результат:** Успех: ID для копии datatype. datatype должен быть освобожден путем вызова H5Tclose().

  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Mget_val_type`](../../docs/core_catalog/bindings/document.lm2#L43397):**

  ```lm2
  document\hdf5\hdf5\H5Mget_val_type(input_map_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Назначение: Возвращает копию datatype значения для карты.

  </details>

  **Реализация C:** [H5M.c:776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=ru#line-776)

  Источник: [H5M.c:762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=ru#line-762) · [H5Mpublic.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Mpublic.h&lang=ru#line-367) · [Адаптер LMX: document.lm2:43365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-43365)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_6c3733dc90c1fb4e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Miterate`](../../docs/core_catalog/bindings/document.lm2#L54807)

  H5Miterate() перебирает все пары ключ-значение, хранящиеся в object карты, указанном `map_id`, выполняя callback, указанный \p op для каждой. parameter `idx` — это входной/выходной parameter, который можно использовать для перезапуска ранее прерванной итерации.

  **Результат:** \herr_t

  Последнее значение, возвращаемое op

  -------------------------------------------------------------------------

  **Форма вызова [`H5Miterate`](../../docs/core_catalog/bindings/document.lm2#L54807):**

  ```lm2
  document\hdf5\hdf5\H5Miterate(input_map_id input_idx input_key_mem_type_id input_op input_op_data input_dxpl_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  H5Miterate() перебирает все пары ключ-значение, хранящиеся в object карты, указанном `map_id`, выполняя callback, указанный \p op для каждой. parameter `idx` — это входной/выходной parameter, который можно использовать для перезапуска ранее прерванной итерации.

  В начале итерации для `idx` должно быть установлено значение 0, а для перезапуска итерации в том же месте при последующем вызове H5Miterate() `idx` должно иметь то же значение, которое было возвращено предыдущим вызовом. callback Iterate определяется следующим образом: этот H5M_iterate_t_snip parameter `key` — это buffer для ключа для этой итерации, преобразованный в datatype, указанный `key_mem_type_id.`. parameter \p op_data — это простая передача значения, передаваемого в H5Miterate(), который можно использовать для хранения определяемых приложением данных для итерации.

  Отрицательное return value этой function приведет к тому, что H5Miterate() выдаст ошибку, а положительное return value приведет к тому, что H5Miterate() прекратит итерацию и вернет это значение без выдачи ошибки. return value, равное нулю, позволяет продолжить итерацию.

  Любые дополнительные parameter можно указать в списке свойств `dxpl_id.`.

  -------------------------------------------------------------------------
  function: H5Miterate

  Цель: H5Miterate перебирает все пары ключ-значение, хранящиеся в карте, указанной MAP_ID, выполняя для каждой callback, указанный OP. parameter IDX — это входной/выходной parameter, который можно использовать для перезапуска ранее прерванной итерации.
  В начале итерации для IDX должно быть установлено значение 0, а для перезапуска итерации в том же месте при последующем вызове H5Miterate IDX должно иметь то же значение, которое было возвращено предыдущим вызовом.

  H5M_iterate_t определяется как:
  herr_t (*H5M_iterate_t)(hid_t map_id, const void *key, void *ctx)

  parameter KEY — это buffer для ключа для этой итерации, преобразованный в datatype, указанный KEY_MEM_TYPE_ID. parameter OP_DATA — это простая передача значения, передаваемого в H5Miterate, которое можно использовать для хранения определяемых приложением данных для итерации. Отрицательное return value этой function приведет к тому, что H5Miterate выдаст ошибку, а положительное return value заставит H5Miterate прекратить итерацию и вернуть это значение без выдачи ошибки. return value, равное нулю, позволяет продолжить итерацию.

  предупреждение: добавление или удаление пар ключ-значение на карте во время итерации приведет к неопределенному поведению.

  \callback_note

  с: 1.12.0

  </details>

  **Реализация C:** [H5M.c:1296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=ru#line-1296)

  Источник: [H5M.c:1264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=ru#line-1264) · [H5Mpublic.h:552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Mpublic.h&lang=ru#line-552) · [Адаптер LMX: document.lm2:54786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-54786)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_19e0caa2fdd17d7a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Miterate_by_name`](../../docs/core_catalog/bindings/document.lm2#L51186)

  H5Miterate_by_name() перебирает все пары ключ-значение, хранящиеся в object карты, указанном `map_id`, выполняя callback, указанный op для каждой. parameter `idx` — это входной/выходной parameter, который можно использовать для перезапуска ранее прерванной итерации.

  **Результат:** \herr_t

  Последнее значение, возвращаемое op

  -------------------------------------------------------------------------

  **Форма вызова [`H5Miterate_by_name`](../../docs/core_catalog/bindings/document.lm2#L51186):**

  ```lm2
  document\hdf5\hdf5\H5Miterate_by_name(input_loc_id input_map_name input_idx input_key_mem_type_id input_op input_op_data input_dxpl_id input_lapl_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  H5Miterate_by_name() перебирает все пары ключ-значение, хранящиеся в object карты, указанном `map_id`, выполняя callback, указанный op для каждой. parameter `idx` — это входной/выходной parameter, который можно использовать для перезапуска ранее прерванной итерации.

  В начале итерации для `idx` должно быть установлено значение 0, а для перезапуска итерации в том же месте при последующем вызове H5Miterate() `idx` должно иметь то же значение, которое было возвращено предыдущим вызовом. callback Iterate определяется следующим образом: этот H5M_iterate_t_snip parameter `key` — это buffer для ключа для этой итерации, преобразованный в datatype, указанный `key_mem_type_id.`. parameter \p op_data — это простая передача значения, передаваемого в H5Miterate(), который можно использовать для хранения определяемых приложением данных для итерации.

  Отрицательное return value этой function приведет к тому, что H5Miterate() выдаст ошибку, а положительное return value приведет к тому, что H5Miterate() прекратит итерацию и вернет это значение без выдачи ошибки. return value, равное нулю, позволяет продолжить итерацию.

  Любые дополнительные parameter можно указать в списке свойств `dxpl_id.`.

  -------------------------------------------------------------------------
  function: H5Miterate_by_name

  Цель: H5Miterate_by_name перебирает все пары ключ-значение, хранящиеся в карте, указанной MAP_ID, выполняя callback, указанный OP для каждой. parameter IDX — это входной/выходной parameter, который можно использовать для перезапуска ранее прерванной итерации.  В начале итерации для IDX должно быть установлено значение 0, а для перезапуска итерации в том же месте при последующем вызове H5Miterate IDX должно иметь то же значение, которое было возвращено предыдущим вызовом.

  H5M_iterate_t определяется как:
  herr_t (*H5M_iterate_t)(hid_t map_id, const void *key, void *ctx)

  parameter KEY — это buffer для ключа для этой итерации, преобразованный в datatype, указанный KEY_MEM_TYPE_ID. parameter OP_DATA — это простая передача значения, передаваемого в H5Miterate, которое можно использовать для хранения определяемых приложением данных для итерации. Отрицательное return value этой function приведет к тому, что H5Miterate выдаст ошибку, а положительное return value заставит H5Miterate прекратить итерацию и вернуть это значение без выдачи ошибки. return value, равное нулю, позволяет продолжить итерацию.

  предупреждение: добавление или удаление пар ключ-значение на карте во время итерации приведет к неопределенному поведению.

  \callback_note

  с: 1.12.0

  </details>

  **Реализация C:** [H5M.c:1377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=ru#line-1377)

  Источник: [H5M.c:1345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=ru#line-1345) · [H5Mpublic.h:596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Mpublic.h&lang=ru#line-596) · [Адаптер LMX: document.lm2:51162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-51162)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_8e6fbb7576d85d28).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Mopen`](../../docs/core_catalog/bindings/document.lm2#L50171)

  H5Mopen() находит object карты, указанный `name`, в местоположении, указанном `loc_id.`. object карты должен быть закрыт с помощью H5Mclose(), когда приложение больше не заинтересовано в доступе к нему.

  **Результат:** \hid_t{object карты}

  Успех: object ID на карте.

  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Mopen`](../../docs/core_catalog/bindings/document.lm2#L50171):**

  ```lm2
  document\hdf5\hdf5\H5Mopen(input_loc_id input_name input_mapl_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ------------------------------------------------------------------------
  function: H5Mopen

  Цель: Находит карту с именем NAME по адресу LOC_ID, открывает ее и возвращает ID. Карта должна быть близко, когда вызывающий абонент больше не заинтересован в ней.

  Принимает список свойств доступа к карте

  с: 1.12.0

  </details>

  **Реализация C:** [H5M.c:567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=ru#line-567)

  Источник: [H5M.c:551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=ru#line-551) · [H5Mpublic.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Mpublic.h&lang=ru#line-289) · [Адаптер LMX: document.lm2:50157](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-50157)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_44cf859111e0dadb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Mopen_async`](../../docs/core_catalog/bindings/document.lm2#L45496)

  ------------------------------------------------------------------------ function: H5Mopen_async

  **Результат:** Успех: object ID на карте.

  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Mopen_async`](../../docs/core_catalog/bindings/document.lm2#L45496):**

  ```lm2
  document\hdf5\hdf5\H5Mopen_async(input_app_file input_app_func input_app_line input_loc_id input_name input_mapl_id input_es_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: Асинхронная версия H5Mopen.

  </details>

  **Реализация C:** [H5M.c:593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=ru#line-593)

  Источник: [H5M.c:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=ru#line-581) · [H5Mpublic.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Mpublic.h&lang=ru#line-314) · [Адаптер LMX: document.lm2:45474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-45474)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_1d94b7d0994b8f85).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Mput`](../../docs/core_catalog/bindings/document.lm2#L51897)

  H5Mput() добавляет пару ключ-значение к object карты, указанному \p map_id, или обновляет значение для указанного ключа, если оно было установлено ранее.

  **Результат:** \herr_t

  SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Форма вызова [`H5Mput`](../../docs/core_catalog/bindings/document.lm2#L51897):**

  ```lm2
  document\hdf5\hdf5\H5Mput(input_map_id input_key_mem_type_id input_key input_val_mem_type_id input_value input_dxpl_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  key_mem_type_id и `val_mem_type_id` определяют datatype для предоставленных buffer ключей и значений, и если они отличаются от тех, которые использовались для создания object карты, ключ и значение будут внутренне преобразованы в datatype для object карты.

  Любые дополнительные параметры можно указать в списке свойств dxpl_id.

  -------------------------------------------------------------------------
  function: H5Mput

  Цель: H5Mput добавляет пару ключ-значение в карту, указанную MAP_ID, или обновляет значение для указанного ключа, если оно было установлено ранее. KEY_MEM_TYPE_ID и VAL_MEM_TYPE_ID определяют datatype для предоставленных buffer KEY и VALUE, и если они отличаются от тех, которые использовались для создания object карты, ключ и значение будут внутренне преобразованы в datatype для object карты. Любые дополнительные параметры можно указать в списке свойств DXPL_ID.

  с: 1.12.0

  </details>

  **Реализация C:** [H5M.c:1018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=ru#line-1018)

  Источник: [H5M.c:1001](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=ru#line-1001) · [H5Mpublic.h:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Mpublic.h&lang=ru#line-437) · [Адаптер LMX: document.lm2:51880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-51880)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_fec1989f7fababb0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Mput_async`](../../docs/core_catalog/bindings/document.lm2#L45984)

  ------------------------------------------------------------------------- function: H5Mput_async

  **Результат:** SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Форма вызова [`H5Mput_async`](../../docs/core_catalog/bindings/document.lm2#L45984):**

  ```lm2
  document\hdf5\hdf5\H5Mput_async(input_app_file input_app_func input_app_line input_map_id input_key_mem_type_id input_key input_val_mem_type_id input_value input_dxpl_id input_es_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: Асинхронная версия H5Mput.

  </details>

  **Реализация C:** [H5M.c:1044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=ru#line-1044)

  Источник: [H5M.c:1034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5M.c&lang=ru#line-1034) · [H5Mpublic.h:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Mpublic.h&lang=ru#line-473) · [Адаптер LMX: document.lm2:45959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-45959)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_ced5f8e9346d6f36).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5check_version`](../../docs/core_catalog/bindings/document.lm2#L59856)

  H5check_version() проверяет, что версия библиотеки HDF5, с которой было скомпилировано приложение, как указано в переданных parameter, соответствует версии библиотеки HDF5, с которой в данный момент связано приложение.

  **Результат:** \herr_t

  **Форма вызова [`H5check_version`](../../docs/core_catalog/bindings/document.lm2#L59856):**

  ```lm2
  document\hdf5\hdf5\H5check_version(input_majnum input_minnum input_relnum)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  majnum — это основной номер версии библиотеки HDF, с которой было скомпилировано приложение, `minnum` — это дополнительный номер версии, а `relnum` — номер выпуска. Рассмотрим следующее
  пример:

  Официальный выпуск HDF5 помечен следующим образом:
  Версия HDF5 \TText{\<majnum\>.\<minnum\>.\<relnum\>}\n Например, в версии HDF5 1.8.5:
  1  — основной номер версии, `majnum.`
  8  — дополнительный номер версии, `minnum.`
  5  — номер выпуска, `relnum.`.

  Как указано выше, H5check_version() сначала проверяет, соответствует ли версия библиотеки HDF5, с которой было скомпилировано приложение, версии библиотеки HDF5, с которой в данный момент связано приложение. Если эта проверка не удалась, H5check_version() вызывает аварийное завершение приложения (посредством стандартного вызова C abort()) и печатает информацию, которая обычно полезна для отладки. Эта мера предосторожности принята во избежание риска повреждения данных или ошибок сегментации.

  Наиболее распространенной причиной этого сбоя является то, что приложение было скомпилировано с одной версией HDF5 и динамически связано с другой версией, другой версией.

  Если вышеуказанный тест пройден успешно, H5check_version() приступает к проверке согласованности дополнительной информации о версии библиотеки. Это предназначено для выявления несоответствий исходного кода, которые обычно не вызывают сбоев; если эта проверка выявит несоответствие, выводится информационное предупреждение, но запуск приложения разрешен.

  с: 1.0.0

  </details>

  **Реализация C:** [H5.c:1034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5.c&lang=ru#line-1034)

  Источник: [H5public.h:717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5public.h&lang=ru#line-717) · [Адаптер LMX: document.lm2:59845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-59845) · [H5public.h:766](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5public.h&lang=ru#line-766) · [Адаптер LMX: document.lm2:59845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-59845)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_ba203ec55e9a0205).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5close`](../../docs/core_catalog/bindings/document.lm2#L59471)

  ------------------------------------------------------------------------- function: H5close

  **Результат:** Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5close`](../../docs/core_catalog/bindings/document.lm2#L59471):**

  ```lm2
  document\hdf5\hdf5\H5close()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: Завершить работу библиотеки и освободить все ресурсы.

  </details>

  **Реализация C:** [H5.c:1120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5.c&lang=ru#line-1120)

  Источник: [H5.c:1110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5.c&lang=ru#line-1110) · [H5public.h:567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5public.h&lang=ru#line-567) · [Адаптер LMX: document.lm2:59455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-59455)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_1a0efdbe661f255a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5is_library_terminating`](../../docs/core_catalog/bindings/document.lm2#L59708)

  H5is_library_terminating() запрашивает, находится ли библиотека HDF5 в процессе завершения работы. flag `is_terminating` будет установлен в значение true только после начала завершения работы, он будет иметь значение false до инициализации библиотеки, во время инициализации библиотеки и после ее закрытия. Значение `is_terminating` не определено в случае сбоя этой процедуры.

  **Результат:** \herr_t

  **Форма вызова [`H5is_library_terminating`](../../docs/core_catalog/bindings/document.lm2#L59708):**

  ```lm2
  document\hdf5\hdf5\H5is_library_terminating(input_is_terminating)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: 1.14.0

  </details>

  **Реализация C:** [H5.c:1291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5.c&lang=ru#line-1291)

  Источник: [H5public.h:767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5public.h&lang=ru#line-767) · [Адаптер LMX: document.lm2:59698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-59698) · [H5public.h:782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5public.h&lang=ru#line-782) · [Адаптер LMX: document.lm2:59698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-59698)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_ef104d1a9c9e53c9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5is_library_threadsafe`](../../docs/core_catalog/bindings/document.lm2#L59721)

  Библиотека HDF5, хотя и не является многопоточной внутри, может быть построена с включенной функцией потокобезопасности, которая защищает внутренние structure данных с помощью mutex. В определенных обстоятельствах может быть полезно во время выполнения определить, была ли собрана связанная библиотека HDF5 с включенной функцией потокобезопасности.

  **Результат:** \herr_t

  **Форма вызова [`H5is_library_threadsafe`](../../docs/core_catalog/bindings/document.lm2#L59721):**

  ```lm2
  document\hdf5\hdf5\H5is_library_threadsafe(input_is_ts)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: 1.10.0

  </details>

  **Реализация C:** [H5.c:1257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5.c&lang=ru#line-1257)

  Источник: [H5public.h:783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5public.h&lang=ru#line-783) · [Адаптер LMX: document.lm2:59712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-59712) · [H5public.h:801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5public.h&lang=ru#line-801) · [Адаптер LMX: document.lm2:59712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-59712)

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

- [`document\hdf5\H5EScancel`](../../docs/core_catalog/bindings/document.lm2#L55392)

  H5EScancel() пытается отменить операции в наборе событий, указанном `es_id.` H5ES_NONE . Это допустимое значение для `es_id`, но работает как неактивный.

  **Результат:** \herr_t

  **Форма вызова [`H5EScancel`](../../docs/core_catalog/bindings/document.lm2#L55392):**

  ```lm2
  document\hdf5\hdf5\H5EScancel(input_es_id input_num_not_canceled input_err_occurred)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: 1.14.0

  </details>

  **Реализация C:** [H5ES.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ES.c&lang=ru#line-327)

  Источник: [H5ESpublic.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ESpublic.h&lang=ru#line-200) · [Адаптер LMX: document.lm2:55380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55380) · [H5ESpublic.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ESpublic.h&lang=ru#line-216) · [Адаптер LMX: document.lm2:55380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55380)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_a3032c8bb3383add).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5ESclose`](../../docs/core_catalog/bindings/document.lm2#L42986)

  ------------------------------------------------------------------------- function: H5ESclose

  **Результат:** SUCCEED / FAIL

  -------------------------------------------------------------------------

  **Форма вызова [`H5ESclose`](../../docs/core_catalog/bindings/document.lm2#L42986):**

  ```lm2
  document\hdf5\hdf5\H5ESclose(input_es_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: Закрывает набор событий.

  Примечание. Ошибка, если присутствуют активные операции.

  Примечание. H5ES_NONE является допустимым значением для 'es_id', но работает как неактивный параметр.

  </details>

  **Реализация C:** [H5ES.c:609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ES.c&lang=ru#line-609)

  Источник: [H5ES.c:595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ES.c&lang=ru#line-595) · [H5ESpublic.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ESpublic.h&lang=ru#line-372) · [Адаптер LMX: document.lm2:42979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-42979)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_9d6e92d439a6495b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5EScreate`](../../docs/core_catalog/bindings/document.lm2#L59506)

  ------------------------------------------------------------------------- function: H5EScreate

  **Результат:** Успех: ID для набора событий.
  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5EScreate`](../../docs/core_catalog/bindings/document.lm2#L59506):**

  ```lm2
  document\hdf5\hdf5\H5EScreate()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: Создает набор событий.

  </details>

  **Реализация C:** [H5ES.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ES.c&lang=ru#line-80)

  Источник: [H5ES.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ES.c&lang=ru#line-69) · [H5ESpublic.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ESpublic.h&lang=ru#line-152) · [Адаптер LMX: document.lm2:59498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-59498)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_1e7658a2dadf8254).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5ESfree_err_info`](../../docs/core_catalog/bindings/document.lm2#L59256)

  ------------------------------------------------------------------------- function: H5ESfree_err_info

  **Результат:** \herr_t

  SUCCEED / FAIL

  -------------------------------------------------------------------------

  **Форма вызова [`H5ESfree_err_info`](../../docs/core_catalog/bindings/document.lm2#L59256):**

  ```lm2
  document\hdf5\hdf5\H5ESfree_err_info(input_num_err_info input_err_info)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: Удобная процедура освобождения структур 1+ H5ES_err_info_t .

  с: 1.14.0

  </details>

  **Реализация C:** [H5ES.c:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ES.c&lang=ru#line-486)

  Источник: [H5ES.c:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ES.c&lang=ru#line-476) · [H5ESpublic.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ESpublic.h&lang=ru#line-318) · [Адаптер LMX: document.lm2:59247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-59247)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_ff1e6d93ff6246ca).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5ESget_count`](../../docs/core_catalog/bindings/document.lm2#L55297)

  H5ESget_count() извлекает количество событий в наборе событий, указанном `es_id.`.

  **Результат:** \herr_t

  **Форма вызова [`H5ESget_count`](../../docs/core_catalog/bindings/document.lm2#L55297):**

  ```lm2
  document\hdf5\hdf5\H5ESget_count(input_es_id input_count)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: 1.14.0

  </details>

  **Реализация C:** [H5ES.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ES.c&lang=ru#line-148)

  Источник: [H5ESpublic.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ESpublic.h&lang=ru#line-218) · [Адаптер LMX: document.lm2:55288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55288) · [H5ESpublic.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ESpublic.h&lang=ru#line-233) · [Адаптер LMX: document.lm2:55288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55288)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_5b4596ea4272cecb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5ESget_err_count`](../../docs/core_catalog/bindings/document.lm2#L55310)

  H5ESget_err_count() извлекает количество неудачных операций в наборе событий, указанном `es_id.`.

  **Результат:** \herr_t

  **Форма вызова [`H5ESget_err_count`](../../docs/core_catalog/bindings/document.lm2#L55310):**

  ```lm2
  document\hdf5\hdf5\H5ESget_err_count(input_es_id input_num_errs)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function не ожидает завершения активных операций, поэтому подсчет может не включать все сбои.

  с: 1.14.0

  </details>

  **Реализация C:** [H5ES.c:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ES.c&lang=ru#line-404)

  Источник: [H5ESpublic.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ESpublic.h&lang=ru#line-274) · [Адаптер LMX: document.lm2:55301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55301) · [H5ESpublic.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ESpublic.h&lang=ru#line-292) · [Адаптер LMX: document.lm2:55301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55301)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_e51a68d38c2d3cc1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5ESget_err_info`](../../docs/core_catalog/bindings/document.lm2#L56195)

  H5ESget_err_info() извлекает информацию о неудачных операциях в наборе событий, указанном `es_id.`. string, полученные для каждой информации об ошибке, должны быть освобождены путем вызова H5free_memory().

  **Результат:** \herr_t

  **Форма вызова [`H5ESget_err_info`](../../docs/core_catalog/bindings/document.lm2#L56195):**

  ```lm2
  document\hdf5\hdf5\H5ESget_err_info(input_es_id input_num_err_info input_err_info input_err_cleared)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Ниже приведено описание structure `H5ES_err_info_t`:
  это H5ES_err_info_t_snip \click4more

  с: 1.14.0

  </details>

  **Реализация C:** [H5ES.c:446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ES.c&lang=ru#line-446)

  Источник: [H5ESpublic.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ESpublic.h&lang=ru#line-294) · [Адаптер LMX: document.lm2:56181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-56181) · [H5ESpublic.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ESpublic.h&lang=ru#line-316) · [Адаптер LMX: document.lm2:56181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-56181)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_1fb746707012d8a4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5ESget_err_status`](../../docs/core_catalog/bindings/document.lm2#L54927)

  H5ESget_err_status() проверяет, произошел ли сбой при выполнении набора событий, указанного es_id.

  **Результат:** \herr_t

  **Форма вызова [`H5ESget_err_status`](../../docs/core_catalog/bindings/document.lm2#L54927):**

  ```lm2
  document\hdf5\hdf5\H5ESget_err_status(input_es_id input_err_occurred)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: 1.14.0

  </details>

  **Реализация C:** [H5ES.c:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ES.c&lang=ru#line-366)

  Источник: [H5ESpublic.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ESpublic.h&lang=ru#line-256) · [Адаптер LMX: document.lm2:54918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-54918) · [H5ESpublic.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ESpublic.h&lang=ru#line-272) · [Адаптер LMX: document.lm2:54918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-54918)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_875fbddd740ad7aa).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5ESget_op_counter`](../../docs/core_catalog/bindings/document.lm2#L55832)

  H5ESget_op_counter() извлекает текущее совокупное количество операций с набором событий с момента создания набора событий `es_id.`.

  **Результат:** \herr_t

  **Форма вызова [`H5ESget_op_counter`](../../docs/core_catalog/bindings/document.lm2#L55832):**

  ```lm2
  document\hdf5\hdf5\H5ESget_op_counter(input_es_id input_counter)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Это предназначено главным образом для библиотек-оболочек и используется в качестве механизма сопоставления операций, вставленных в набор событий, с возможными возникающими ошибками.

  с: 1.14.0

  </details>

  **Реализация C:** [H5ES.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ES.c&lang=ru#line-188)

  Источник: [H5ESpublic.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ESpublic.h&lang=ru#line-235) · [Адаптер LMX: document.lm2:55822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55822) · [H5ESpublic.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ESpublic.h&lang=ru#line-254) · [Адаптер LMX: document.lm2:55822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55822)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_a99c63ee7780723d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5ESget_requests`](../../docs/core_catalog/bindings/document.lm2#L48020)

  **Форма вызова [`H5ESget_requests`](../../docs/core_catalog/bindings/document.lm2#L48020):**

  ```lm2
  document\hdf5\hdf5\H5ESget_requests(input_es_id input_order input_connector_ids input_requests input_array_len input_count)
  ```

  **Реализация C:** [H5ES.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ES.c&lang=ru#line-235)

  Источник: [H5ESdevelop.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ESdevelop.h&lang=ru#line-45) · [Адаптер LMX: document.lm2:48005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-48005)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_f8d6135dab601960).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5ESinsert_request`](../../docs/core_catalog/bindings/document.lm2#L52113)

  ------------------------------------------------------------------------- function: H5ESinsert_request

  **Результат:** SUCCEED / FAIL

  -------------------------------------------------------------------------

  **Форма вызова [`H5ESinsert_request`](../../docs/core_catalog/bindings/document.lm2#L52113):**

  ```lm2
  document\hdf5\hdf5\H5ESinsert_request(input_es_id input_connector_id input_request)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: Вставить запрос от соединителя VOL в набор событий.

  Примечание. Эта function в первую очередь предназначена для разработчиков соединителей VOL и _not_ предназначена для использования в приложениях общего назначения.

  </details>

  **Реализация C:** [H5ES.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ES.c&lang=ru#line-112)

  Источник: [H5ES.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ES.c&lang=ru#line-99) · [H5ESdevelop.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ESdevelop.h&lang=ru#line-44) · [Адаптер LMX: document.lm2:52103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-52103)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_8cc2793685d387c8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5ESregister_complete_func`](../../docs/core_catalog/bindings/document.lm2#L46794)

  Для каждого набора событий можно зарегистрировать только один полный callback. Регистрация нового callback заменит существующий. H5ES_NONE является допустимым значением для 'es_id', но работает как неактивный

  **Результат:** \herr_t

  SUCCEED / FAIL

  -------------------------------------------------------------------------

  **Форма вызова [`H5ESregister_complete_func`](../../docs/core_catalog/bindings/document.lm2#L46794):**

  ```lm2
  document\hdf5\hdf5\H5ESregister_complete_func(input_es_id input_func input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5ESregister_complete_func

  Назначение: Регистрирует callback для вызова при завершении операции в наборе событий.

  Примечание. Для каждого набора событий можно зарегистрировать только один полный callback.
  Регистрация нового callback заменит существующий.

  Примечание. H5ES_NONE является допустимым значением для 'es_id', но работает как неактивный параметр.

  с: 1.14.0

  </details>

  **Реализация C:** [H5ES.c:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ES.c&lang=ru#line-570)

  Источник: [H5ES.c:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ES.c&lang=ru#line-554) · [H5ESpublic.h:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ESpublic.h&lang=ru#line-352) · [Адаптер LMX: document.lm2:46782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-46782)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_09b5a8363d28c129).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5ESregister_insert_func`](../../docs/core_catalog/bindings/document.lm2#L46811)

  Для каждого набора событий можно зарегистрировать только один callback вставки. Регистрация нового callback заменит существующий. H5ES_NONE является допустимым значением для 'es_id', но работает как неактивный

  **Результат:** \herr_t

  SUCCEED / FAIL

  -------------------------------------------------------------------------

  **Форма вызова [`H5ESregister_insert_func`](../../docs/core_catalog/bindings/document.lm2#L46811):**

  ```lm2
  document\hdf5\hdf5\H5ESregister_insert_func(input_es_id input_func input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5ESregister_insert_func

  Назначение: Регистрирует callback для вызова, когда новая операция вставляется в набор событий.

  Примечание. Для каждого набора событий можно зарегистрировать только один callback вставки.
  Регистрация нового callback заменит существующий.

  Примечание. H5ES_NONE является допустимым значением для 'es_id', но работает как неактивный параметр.

  с: 1.14.0

  </details>

  **Реализация C:** [H5ES.c:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ES.c&lang=ru#line-529)

  Источник: [H5ES.c:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ES.c&lang=ru#line-513) · [H5ESpublic.h:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ESpublic.h&lang=ru#line-332) · [Адаптер LMX: document.lm2:46799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-46799)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_6e2fbe47efb49f4f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5ESwait`](../../docs/core_catalog/bindings/document.lm2#L56931)

  H5ESwait() ожидает операций в наборе событий `es_id` для ожидания с `timeout.`

  **Результат:** \herr_t

  **Форма вызова [`H5ESwait`](../../docs/core_catalog/bindings/document.lm2#L56931):**

  ```lm2
  document\hdf5\hdf5\H5ESwait(input_es_id input_timeout input_num_in_progress input_err_occurred)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Значение timeout указывается в наносекундах и предназначено для вызова H5ESwait(), а не для каждой отдельной операции в наборе событий. Например, если "10" передается в качестве значения timeout, а набор событий ждал 4 наносекунд для завершения первой операции, оставшимся операциям будет разрешено ждать не более 6 наносекунд, т. е. значение timeout, используемое для всех операций в наборе событий, пока не достигнет 0, тогда все оставшиеся операции проверяются только на наличие завершение, не дождавшись.

  Этот вызов прекратит ожидание операций и немедленно вернется в случае сбоя операции. В случае сбоя возвращаемое значение количества выполняемых операций может быть неточным.

  с: 1.14.0

  </details>

  **Реализация C:** [H5ES.c:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ES.c&lang=ru#line-288)

  Источник: [H5ESpublic.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ESpublic.h&lang=ru#line-167) · [Адаптер LMX: document.lm2:56918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-56918) · [H5ESpublic.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5ESpublic.h&lang=ru#line-198) · [Адаптер LMX: document.lm2:56918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-56918)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_96c7133f8f137bfc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Eappend_stack`](../../docs/core_catalog/bindings/document.lm2#L52083)

  ------------------------------------------------------------------------- H5Eappend_stack() добавляет сообщения из stack ошибок src_stack_id в stack ошибок `dst_stack_id.`. Если `close_source_stack` равен `true`, исходный stack ошибок будет закрыт.

  **Результат:** \herr_t

  Неотрицательное значение в случае успеха/Отрицательное в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Eappend_stack`](../../docs/core_catalog/bindings/document.lm2#L52083):**

  ```lm2
  document\hdf5\hdf5\H5Eappend_stack(input_dst_stack_id input_src_stack_id input_close_source_stack)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5Eappend_stack

  Назначение: добавляет один stack ошибок к другому, при необходимости закрывая исходный stack.

  с: 1.14.0

  </details>

  **Реализация C:** [H5E.c:895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=ru#line-895)

  Источник: [H5E.c:884](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=ru#line-884) · [H5Epublic.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Epublic.h&lang=ru#line-298) · [Адаптер LMX: document.lm2:52070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-52070)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_dc4ae73947c38550).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Eauto_is_v2`](../../docs/core_catalog/bindings/document.lm2#L55582)

  ------------------------------------------------------------------------- H5Eauto_is_v2() определяет, соответствует ли function автоматического сообщения об ошибках для stack ошибок #H5E_auto2_t `typedef`  или #H5E_auto1_t `typedef.`

  **Результат:** \herr_t

  Неотрицательное значение в случае успеха/Отрицательное в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Eauto_is_v2`](../../docs/core_catalog/bindings/document.lm2#L55582):**

  ```lm2
  document\hdf5\hdf5\H5Eauto_is_v2(input_err_stack input_is_stack)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter `is_stack` имеет значение 1, если stack ошибок соответствует
  #H5E_auto2_t и 0, если он соответствует #H5E_auto1_t.

  -------------------------------------------------------------------------
  function: H5Eauto_is_v2

  Цель: определяет, соответствует ли function автоматического сообщения об ошибках для stack ошибок описанию типа H5E_auto_stack_t или описанию типа H5E_auto_t.  parameter IS_STACK имеет значение 1 для первого случая и 0 для второго случая.

  с: 1.8.0

  </details>

  **Реализация C:** [H5E.c:852](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=ru#line-852)

  Источник: [H5E.c:839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=ru#line-839) · [H5Epublic.h:665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Epublic.h&lang=ru#line-665) · [Адаптер LMX: document.lm2:55569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55569)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_2d2e1f370f0af7f5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Eclear1`](../../docs/core_catalog/bindings/document.lm2#L59463)

  ------------------------------------------------------------------------- function: H5Eclear1

  **Результат:** Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Eclear1`](../../docs/core_catalog/bindings/document.lm2#L59463):**

  ```lm2
  document\hdf5\hdf5\H5Eclear1()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Назначение: Эта function предназначена для обратной совместимости.
  Очищает stack ошибок для указанного stack ошибок.

  </details>

  **Реализация C:** [H5Edeprec.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Edeprec.c&lang=ru#line-252)

  Источник: [H5Edeprec.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Edeprec.c&lang=ru#line-241) · [H5Epublic.h:807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Epublic.h&lang=ru#line-807) · [Адаптер LMX: document.lm2:59455](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-59455)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_c618efaa642ded3d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Eclear2`](../../docs/core_catalog/bindings/document.lm2#L42963)

  -------------------------------------------------------------------------- err_stack имеет значение #H5E_DEFAULT, stack ошибок для текущего thread.

  **Результат:** Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Eclear2`](../../docs/core_catalog/bindings/document.lm2#L42963):**

  ```lm2
  document\hdf5\hdf5\H5Eclear2(input_err_stack)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  err_stack — это идентификатор stack ошибок, например, возвращаемый H5Eget_current_stack().

  Текущий stack ошибок также очищается при каждом вызове function API, за некоторыми исключениями (например, H5Eprint1() или H5Eprint2()).

  -------------------------------------------------------------------------
  function: H5Eclear2

  Цель: Очищает stack ошибок для указанного stack ошибок.

  с: 1.8.0

  </details>

  **Реализация C:** [H5E.c:625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=ru#line-625)

  Источник: [H5E.c:615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=ru#line-615) · [H5Epublic.h:642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Epublic.h&lang=ru#line-642) · [Адаптер LMX: document.lm2:42954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-42954)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_9244d063926f5c72).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Eclose_msg`](../../docs/core_catalog/bindings/document.lm2#L42938)

  -------------------------------------------------------------------------- H5Eclose_msg() закрывает идентификатор сообщения об ошибке, который может быть как основным, так и второстепенным сообщением.

  **Результат:** \herr_t

  SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Форма вызова [`H5Eclose_msg`](../../docs/core_catalog/bindings/document.lm2#L42938):**

  ```lm2
  document\hdf5\hdf5\H5Eclose_msg(input_err_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5Eclose_msg

  Цель: Закрывает серьезную или незначительную ошибку.

  с: 1.8.0

  </details>

  **Реализация C:** [H5E.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=ru#line-200)

  Источник: [H5E.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=ru#line-190) · [H5Epublic.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Epublic.h&lang=ru#line-233) · [Адаптер LMX: document.lm2:42930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-42930)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_ac3260f9a4058eb7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Eclose_stack`](../../docs/core_catalog/bindings/document.lm2#L43947)

  ------------------------------------------------------------------------- function: H5Eclose_stack

  **Результат:** Неотрицательное значение в случае успеха/Отрицательное в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Eclose_stack`](../../docs/core_catalog/bindings/document.lm2#L43947):**

  ```lm2
  document\hdf5\hdf5\H5Eclose_stack(input_stack_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: Закрывает stack ошибок.

  </details>

  **Реализация C:** [H5E.c:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=ru#line-402)

  Источник: [H5E.c:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=ru#line-392) · [H5Epublic.h:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Epublic.h&lang=ru#line-398) · [Адаптер LMX: document.lm2:43939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-43939)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_27bc49926deab216).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ecreate_msg`](../../docs/core_catalog/bindings/document.lm2#L46870)

  -------------------------------------------------------------------------- H5Ecreate_msg() добавляет сообщение об ошибке в class ошибок, определенный клиентской библиотекой или прикладной программой. Сообщение об ошибке может быть как серьезным, так и второстепенным, как указано в parameter `msg_type.`.

  **Результат:** Ошибка ID (успех), H5I_INVALID_HID (неудача)

  Успех: ошибка ID.
  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Ecreate_msg`](../../docs/core_catalog/bindings/document.lm2#L46870):**

  ```lm2
  document\hdf5\hdf5\H5Ecreate_msg(input_cls input_msg_type input_msg)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Используйте H5Eclose_msg(), чтобы закрыть идентификатор сообщения, возвращаемый этой function.

  -------------------------------------------------------------------------
  function: H5Ecreate_msg

  Цель: Создает серьезную или незначительную ошибку, возвращает ID.

  с: 1.8.0

  </details>

  **Реализация C:** [H5E.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=ru#line-229)

  Источник: [H5E.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=ru#line-218) · [H5Epublic.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Epublic.h&lang=ru#line-248) · [Адаптер LMX: document.lm2:46856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-46856)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_edb7a5d3b687e64f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ecreate_stack`](../../docs/core_catalog/bindings/document.lm2#L59514)

  ------------------------------------------------------------------------- function: H5Ecreate_stack

  **Результат:** Успех: stack ошибок ID.
  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Ecreate_stack`](../../docs/core_catalog/bindings/document.lm2#L59514):**

  ```lm2
  document\hdf5\hdf5\H5Ecreate_stack()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: Создает новый пустой stack ошибок.

  </details>

  **Реализация C:** [H5E.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=ru#line-300)

  Источник: [H5E.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=ru#line-289) · [H5Epublic.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Epublic.h&lang=ru#line-283) · [Адаптер LMX: document.lm2:59498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-59498)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_1908d68f9f877362).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Eget_auto1`](../../docs/core_catalog/bindings/document.lm2#L57384)

  -------------------------------------------------------------------------- H5Eget_auto1() возвращает текущие настройки function автоматического обхода stack ошибок `func` и ее данные client_data. Один или оба argument могут быть `NULL`, и в этом случае значение не возвращается.

  **Результат:** \herr_t

  **Форма вызова [`H5Eget_auto1`](../../docs/core_catalog/bindings/document.lm2#L57384):**

  ```lm2
  document\hdf5\hdf5\H5Eget_auto1(input_func input_client_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Библиотека инициализирует свои function обхода stack ошибок по умолчанию для H5Eprint1() и H5Eprint2(). Вызов H5Eget_auto2() возвращает H5Eprint2() или пользовательскую function, переданную через H5Eset_auto2(). Вызов H5Eget_auto1() возвращает H5Eprint1() или пользовательскую function, переданную через H5Eset_auto1(). Однако если приложение передает пользовательскую function через H5Eset_auto1(), оно должно вызвать H5Eget_auto1() для запроса function обхода. Если приложение передает пользовательскую function через H5Eset_auto2(), оно должно вызвать H5Eget_auto2() для запроса function обхода.

  Смешение нового стиля и function старого стиля приведет к сбою. Например, если приложение устанавливает определяемую пользователем function обхода старого стиля через H5Eset_auto1(), вызов H5Eget_auto2() завершится неудачей и укажет, что приложение смешало H5Eset_auto1() и H5Eget_auto2(). С другой стороны, смешивание H5Eset_auto2() и H5Eget_auto1() также приведет к сбою. Но если function обхода являются function библиотеки по умолчанию H5Eprint1() или H5Eprint2(), смешивание H5Eset_auto1() и H5Eget_auto2() или смешивание H5Eset_auto2() и H5Eget_auto1() не приведет к ошибке.

  устарело: 1.8.0 function H5Eget_auto() переименована в H5Eget_auto1() и устарела в этом выпуске.

  с: 1.0.0

  </details>

  **Реализация C:** [H5Edeprec.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Edeprec.c&lang=ru#line-349)

  Источник: [H5Epublic.h:808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Epublic.h&lang=ru#line-808) · [Адаптер LMX: document.lm2:57373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-57373) · [H5Epublic.h:853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Epublic.h&lang=ru#line-853) · [Адаптер LMX: document.lm2:57373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-57373)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_bd68fd34e273e400).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Eget_auto2`](../../docs/core_catalog/bindings/document.lm2#L53348)

  ------------------------------------------------------------------------- H5Eget_auto2() возвращает настройки function автоматического обхода stack ошибок `func` и ее данные `client_data`, которые связаны со stack ошибок, указанным `estack_id.`.

  **Результат:** \herr_t

  **Форма вызова [`H5Eget_auto2`](../../docs/core_catalog/bindings/document.lm2#L53348):**

  ```lm2
  document\hdf5\hdf5\H5Eget_auto2(input_estack_id input_func input_client_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Один или оба argument `func` и `client_data` могут быть NULL, и в этом случае значение не возвращается.

  Библиотека инициализирует свои function обхода stack ошибок по умолчанию для H5Eprint1() и H5Eprint2(). Вызов H5Eget_auto2() возвращает H5Eprint2() или пользовательскую function, переданную через H5Eset_auto2(). Вызов H5Eget_auto1() возвращает H5Eprint1() или пользовательскую function, переданную через H5Eset_auto1(). Однако если приложение передает пользовательскую function через H5Eset_auto1(), оно должно вызвать H5Eget_auto1() для запроса function обхода. Если приложение передает пользовательскую function через H5Eset_auto2(), оно должно вызвать H5Eget_auto2() для запроса function обхода.

  Смешение нового стиля и function старого стиля приведет к сбою. Например, если приложение устанавливает определяемую пользователем function обхода старого стиля через H5Eset_auto1(), вызов H5Eget_auto2() завершится неудачей и укажет, что приложение смешало H5Eset_auto1() и H5Eget_auto2(). С другой стороны, смешивание H5Eset_auto2() и H5Eget_auto1() также приведет к сбою. Но если function обхода являются function библиотеки по умолчанию H5Eprint1() или H5Eprint2(), смешивание H5Eset_auto1() и H5Eget_auto2() или смешивание H5Eset_auto2() и H5Eget_auto1() не приведет к ошибке.

  с: 1.8.0

  </details>

  **Реализация C:** [H5E.c:736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=ru#line-736)

  Источник: [H5Epublic.h:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Epublic.h&lang=ru#line-563) · [Адаптер LMX: document.lm2:53335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53335) · [H5Epublic.h:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Epublic.h&lang=ru#line-605) · [Адаптер LMX: document.lm2:53335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53335)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_2f76230a9ef96c97).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Eget_class_name`](../../docs/core_catalog/bindings/document.lm2#L54139)

  -------------------------------------------------------------------------- H5Eget_class_name() извлекает имя class ошибки, указанное идентификатором class. Если для имени \p передается pointer, отличный от NULL, и `size` больше нуля, возвращается имя class `size` long. Также возвращается длина имени class ошибки.

  **Результат:** Возвращает неотрицательное значение в случае успеха; в противном случае возвращает отрицательное значение.

  **Форма вызова [`H5Eget_class_name`](../../docs/core_catalog/bindings/document.lm2#L54139):**

  ```lm2
  document\hdf5\hdf5\H5Eget_class_name(input_class_id input_name input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  \details_namelen{class ошибки,H5Eget_class_name}

  Если возвращается ноль, это означает, что у class ошибки нет имени.

  с: 1.8.0

  </details>

  **Реализация C:** [H5E.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=ru#line-171)

  Источник: [H5Epublic.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Epublic.h&lang=ru#line-399) · [Адаптер LMX: document.lm2:54124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-54124) · [H5Epublic.h:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Epublic.h&lang=ru#line-423) · [Адаптер LMX: document.lm2:54124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-54124)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_0f44f9a314fd5975).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Eget_current_stack`](../../docs/core_catalog/bindings/document.lm2#L59522)

  ------------------------------------------------------------------------- function: H5Eget_current_stack

  **Результат:** Успех: stack ошибок ID.
  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Eget_current_stack`](../../docs/core_catalog/bindings/document.lm2#L59522):**

  ```lm2
  document\hdf5\hdf5\H5Eget_current_stack()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Назначение: Регистрирует текущий stack ошибок, возвращает handle object, очищает его.

  </details>

  **Реализация C:** [H5E.c:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=ru#line-334)

  Источник: [H5E.c:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=ru#line-322) · [H5Epublic.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Epublic.h&lang=ru#line-297) · [Адаптер LMX: document.lm2:59498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-59498)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_6716eecc04e1b88c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Eget_major`](../../docs/core_catalog/bindings/document.lm2#L40685)

  -------------------------------------------------------------------------- H5Eget_major() возвращает постоянную string символов, описывающую ошибку, учитывая номер основной ошибки.

  **Результат:** pointer на сообщение (успех) или NULL (неудача).

  Успех: pointer на сообщение
  Ошибка: NULL.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Eget_major`](../../docs/core_catalog/bindings/document.lm2#L40685):**

  ```lm2
  document\hdf5\hdf5\H5Eget_major(input_maj)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5Eget_major

  Цель: Получает сообщение о серьезной ошибке.

  устарела: 1.8.0 function устарела в этом выпуске.

  внимание: эта function возвращает динамически выделенную string (array `char`). Приложение, вызывающее эту function, должно освободить memory, связанную с return value, чтобы предотвратить утечку memory.

  с: 1.0.0

  </details>

  **Реализация C:** [H5Edeprec.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Edeprec.c&lang=ru#line-80)

  Источник: [H5Edeprec.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Edeprec.c&lang=ru#line-69) · [H5Epublic.h:978](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Epublic.h&lang=ru#line-978) · [Адаптер LMX: document.lm2:40676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-40676)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_e5e11135b937aeff).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Eget_minor`](../../docs/core_catalog/bindings/document.lm2#L40711)

  -------------------------------------------------------------------------- H5Eget_minor() возвращает постоянную string символов, описывающую ошибку, учитывая второстепенный номер ошибки.

  **Результат:** pointer на сообщение (успех) или NULL (неудача).

  Успех: pointer на сообщение
  Ошибка: NULL.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Eget_minor`](../../docs/core_catalog/bindings/document.lm2#L40711):**

  ```lm2
  document\hdf5\hdf5\H5Eget_minor(input_min)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5Eget_minor

  Цель: Получает незначительное сообщение об ошибке.

  устарело: 1.8.0 Function устарела, и type return value изменен в этом выпуске.

  внимание: в серии Release 1.8.x function H5Eget_minor() возвращает string динамически выделенного array `char`. Приложение, вызывающее эту function из библиотеки HDF5 выпуска 1.8.0  или более поздней версии, должно освободить memory, связанную с return value, чтобы предотвратить утечку memory. Это изменение по сравнению с серией выпусков 1.6.x.

  с: 1.0.0

  </details>

  **Реализация C:** [H5Edeprec.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Edeprec.c&lang=ru#line-128)

  Источник: [H5Edeprec.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Edeprec.c&lang=ru#line-117) · [H5Epublic.h:1001](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Epublic.h&lang=ru#line-1001) · [Адаптер LMX: document.lm2:40702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-40702)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_9a01afafcca0d95c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Eget_msg`](../../docs/core_catalog/bindings/document.lm2#L53369)

  -------------------------------------------------------------------------- H5Eget_msg() извлекает сообщение об ошибке, включая его длину и type. Сообщение об ошибке определяется `msg_id.`. Пользователь несет ответственность за передачу достаточного буферного пространства для сообщения. Если `msg` не NULL и `size` больше нуля, возвращается сообщение об ошибке `size` long. Также возвращается длина сообщения. Если NULL передается как `msg`, возвращается только длина и type сообщения. Если return value равно нулю, это означает, что сообщения нет.

  **Результат:** Возвращает размер сообщения об ошибке в byte в случае успеха; в противном случае возвращает отрицательное значение.

  **Форма вызова [`H5Eget_msg`](../../docs/core_catalog/bindings/document.lm2#L53369):**

  ```lm2
  document\hdf5\hdf5\H5Eget_msg(input_msg_id input_type input_msg input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: 1.8.0

  </details>

  **Реализация C:** [H5E.c:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=ru#line-270)

  Источник: [H5Epublic.h:687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Epublic.h&lang=ru#line-687) · [Адаптер LMX: document.lm2:53353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53353) · [H5Epublic.h:712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Epublic.h&lang=ru#line-712) · [Адаптер LMX: document.lm2:53353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53353)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_a6f38fa86ab5bb80).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Eget_num`](../../docs/core_catalog/bindings/document.lm2#L42975)

  ------------------------------------------------------------------------- function: H5Eget_num

  **Результат:** Успех: количество ошибок
  Ошибка: -1

  -------------------------------------------------------------------------

  **Форма вызова [`H5Eget_num`](../../docs/core_catalog/bindings/document.lm2#L42975):**

  ```lm2
  document\hdf5\hdf5\H5Eget_num(input_error_stack_id)
  ```

  <a id="worked-capi_0c78f8eda4e94572"></a>
  **Пример на LMX · `H5Eget_num`**

  Соберём входные данные для `H5Eget_num` в одном описании метода.

  ```lm2
  ReadH5EgetNum:
      document\hdf5\hdf5\hid_t: error_stack_id
      return: native_ssize_t
      run:
          return: document\hdf5\hdf5\H5Eget_num(error_stack_id)
  ```

  При вызове `run` получим значение типа `native_ssize_t`. Его можно передать следующему методу с таким же типом входа.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: Получает количество сообщений об ошибках.

  </details>

  **Реализация C:** [H5E.c:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=ru#line-436)

  Источник: [H5E.c:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=ru#line-425) · [H5Epublic.h:729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Epublic.h&lang=ru#line-729) · [Адаптер LMX: document.lm2:42967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-42967)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_0c78f8eda4e94572).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Eis_paused`](../../docs/core_catalog/bindings/document.lm2#L55106)

  ------------------------------------------------------------------------- H5Eis_paused() можно использовать в коннекторах HDF5 VOL  и других динамически загружаемых компонентах, чтобы проверить, не приостановила ли библиотека HDF5 или другой компонент отправку ошибки в stack ошибок по умолчанию или в stack приложения.

  **Результат:** \herr_t

  Неотрицательное значение в случае успеха/Отрицательное в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Eis_paused`](../../docs/core_catalog/bindings/document.lm2#L55106):**

  ```lm2
  document\hdf5\hdf5\H5Eis_paused(input_stack_id input_is_paused)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Библиотека может приостановить отправку ошибок в stack ошибок по умолчанию при выполнении операций "speculative", например при проверке существования чего-то, что может находиться в одном из многих мест. `stack_id` — это stack ошибок для запроса, а значение, на которое указывает `is_paused`, устанавливается на TRUE/FALSE.

  . Если при попытке запроса состояния `stack_id` возникает ошибка, значение, на которое указывает `is_paused`, остается неизменным.

  -------------------------------------------------------------------------
  function: H5Eis_paused

  Цель: проверить, не приостановлено ли добавление ошибок в stack ошибок.

  с: 1.14.5

  </details>

  **Реализация C:** [H5E.c:934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=ru#line-934)

  Источник: [H5E.c:924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=ru#line-924) · [H5Epublic.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Epublic.h&lang=ru#line-318) · [Адаптер LMX: document.lm2:55094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55094)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_57092c7540f55d44).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Epause_stack`](../../docs/core_catalog/bindings/document.lm2#L43955)

  ------------------------------------------------------------------------- function: H5Epause_stack

  **Результат:** Неотрицательное значение в случае успеха/Отрицательное в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Epause_stack`](../../docs/core_catalog/bindings/document.lm2#L43955):**

  ```lm2
  document\hdf5\hdf5\H5Epause_stack(input_stack_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: приостановить отправку ошибок в stack ошибок.

  </details>

  **Реализация C:** [H5E.c:977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=ru#line-977)

  Источник: [H5E.c:967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=ru#line-967) · [H5Epublic.h:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Epublic.h&lang=ru#line-364) · [Адаптер LMX: document.lm2:43939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-43939)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_dede052fca256741).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Epop`](../../docs/core_catalog/bindings/document.lm2#L56052)

  ------------------------------------------------------------------------- H5Epop() удаляет количество record об ошибках, указанное в `count`, из верхней части stack ошибок, указанного `err_stack` (включая основные, второстепенные сообщения и описание). Количество сообщений об ошибках, которые необходимо удалить, определяется `count.`.

  **Результат:** \herr_t

  Неотрицательное значение в случае успеха/Отрицательное в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Epop`](../../docs/core_catalog/bindings/document.lm2#L56052):**

  ```lm2
  document\hdf5\hdf5\H5Epop(input_err_stack input_count)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5Epop

  Цель: Удаляет некоторые сообщения об ошибках из верхней части stack ошибок.

  с: 1.8.0

  </details>

  **Реализация C:** [H5E.c:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=ru#line-476)

  Источник: [H5E.c:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=ru#line-466) · [H5Epublic.h:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Epublic.h&lang=ru#line-477) · [Адаптер LMX: document.lm2:56040](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-56040)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_5ace43a7cd5f79a3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Eprint1`](../../docs/core_catalog/bindings/document.lm2#L59584)

  ------------------------------------------------------------------------- H5Eprint1() печатает stack ошибок для текущего потока в указанном потоке, `stream.` Даже если stack ошибок пуст, будет напечатано однострочное сообщение следующего вида: H5Eprint1() — это удобная function для H5Ewalk1() с function, которая печатает сообщения об ошибках. Пользователям рекомендуется писать свои собственные, более конкретные обработчики ошибок.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Пример из документации:**

  ```unparsed
           HDF5-DIAG: Error detected in thread 0.
  ```

  **Форма вызова [`H5Eprint1`](../../docs/core_catalog/bindings/document.lm2#L59584):**

  ```lm2
  document\hdf5\hdf5\H5Eprint1(input_stream)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5Eprint1

  Назначение: Эта function предназначена для обратной совместимости.
  Печатает stack ошибок каким-либо способом по умолчанию.  Это просто удобная function для H5Ewalk() с function вывода сообщений об ошибках.  Пользователям рекомендуется писать собственные более конкретные обработчики ошибок.

  устарело: 1.8.0 function H5Eprint() переименована в H5Eprint1() и устарела в этом выпуске.

  с: 1.0.0

  </details>

  **Реализация C:** [H5Edeprec.c:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Edeprec.c&lang=ru#line-281)

  Источник: [H5Edeprec.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Edeprec.c&lang=ru#line-267) · [H5Epublic.h:884](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Epublic.h&lang=ru#line-884) · [Адаптер LMX: document.lm2:59573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-59573)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_85542c68bf735099).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Eprint2`](../../docs/core_catalog/bindings/document.lm2#L53110)

  ---------------------------------------------------------- H5Eprint2() печатает stack ошибок, указанный `err_stack`, в указанном stream, `stream.`. Даже если stack ошибок пуст, будет напечатано однострочное сообщение следующего вида:

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Пример из документации:**

  ```unparsed
           HDF5-DIAG: Error detected in HDF5 library version: 1.5.62 thread 0.
  ```

  **Форма вызова [`H5Eprint2`](../../docs/core_catalog/bindings/document.lm2#L53110):**

  ```lm2
  document\hdf5\hdf5\H5Eprint2(input_err_stack input_stream)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Аналогичная строка появится перед сообщениями об ошибках каждого class ошибок с указанием имени библиотеки, номера версии библиотеки и идентификатора thread.

  Если `err_stack` — #H5E_DEFAULT, будет напечатан текущий stack ошибок.

  H5Eprint2() — это удобная function для H5Ewalk2(), которая печатает сообщения об ошибках. Пользователям рекомендуется писать свои собственные, более конкретные обработчики ошибок.

  -------------------------------------------------------------------------
  function: H5Eprint2

  Цель: Печатает stack ошибок каким-либо способом по умолчанию. Это просто удобная function для H5Ewalk() с function вывода сообщений об ошибках. Пользователям рекомендуется писать свои собственные, более конкретные обработчики ошибок.

  с: 1.8.0

  </details>

  **Реализация C:** [H5E.c:665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=ru#line-665)

  Источник: [H5E.c:652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=ru#line-652) · [H5Epublic.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Epublic.h&lang=ru#line-496) · [Адаптер LMX: document.lm2:53098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53098)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_991c456400fb431b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Epush1`](../../docs/core_catalog/bindings/document.lm2#L44735)

  ------------------------------------------------------------------------- H5Epush1() помещает новую record об ошибке в stack ошибок для текущего thread.\n Ошибка имеет старшие и младшие номера `maj_num` и `min_num`, function `func`, в которой обнаружена ошибка, имя файла `file`, в котором обнаружена ошибка, строку `line` в этом файле и строка описания ошибки `str.`\n Имя function, имя файла и строки описания ошибки должны быть выделены статически.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Epush1`](../../docs/core_catalog/bindings/document.lm2#L44735):**

  ```lm2
  document\hdf5\hdf5\H5Epush1(input_file input_func input_line input_maj input_min input_str)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5Epush1

  Цель: это определение function предназначено только для обратной совместимости.
  Он не имеет stack ошибок и class ошибок в качестве parameter.
  Старое определение мажора и минора в H5Epublic.h имеет вид HID_T.

  Примечания: По сути, это общедоступная оболочка API для function H5E_push2.  Для обратной совместимости он сохраняет тот же parameter, что и старая function, в отличие от H5Epush2.

  устарело: 1.8.0 function H5Epush() переименована в H5Epush1() и устарела в этом выпуске.

  с: 1.4.0

  </details>

  **Реализация C:** [H5Edeprec.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Edeprec.c&lang=ru#line-183)

  Источник: [H5Edeprec.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Edeprec.c&lang=ru#line-165) · [H5Epublic.h:854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Epublic.h&lang=ru#line-854) · [Адаптер LMX: document.lm2:44715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-44715)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_1a82c77303b218e4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Epush2`](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.md#method-capi_3b513c4d16c9b10b)

  ------------------------------------------------------------------------- H5Epush2() помещает новую record об ошибке в stack ошибок, указанный `err_stack.`\n record об ошибке содержит идентификатор class ошибки `cls_id`, основные и второстепенные идентификаторы сообщений `maj_id` и `min_id`, имя function `func`, где была обнаружена ошибка, имя файла \p файла и номер строки `line` в файле, в котором была обнаружена ошибка, и описание ошибки `msg.`\n Основные и второстепенные ошибки должны относиться к одному и тому же class ошибок.\n Имя function, имя файла и строки описания ошибки должны быть выделены статически.\n msg может быть строкой управления format с дополнительными argument.

  **Результат:** \herr_t

  **Форма вызова `H5Epush2`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ------------------------------------------------------------------------- H5Epush2() помещает новую record об ошибке в stack ошибок, указанный `err_stack.`\n record об ошибке содержит идентификатор class ошибки `cls_id`, основные и второстепенные идентификаторы сообщений `maj_id` и `min_id`, имя function `func`, где была обнаружена ошибка, имя файла \p файла и номер строки `line` в файле, в котором была обнаружена ошибка, и описание ошибки `msg.`\n Основные и второстепенные ошибки должны относиться к одному и тому же class ошибок.\n Имя function, имя файла и строки описания ошибки должны быть выделены статически.\n msg может быть строкой управления format с дополнительными argument.

  Этот способ добавления дополнительных argument аналогичен системным function и function C printf() и fprintf().

  с: 1.8.0

  </details>

  **Реализация C:** [H5E.c:530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=ru#line-530)

  Источник: [H5Epublic.h:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Epublic.h&lang=ru#line-442) · [Описание LMX: scientific_formats_hdf5.lmx:624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fscientific_formats_hdf5.lmx&lang=ru#line-624) · [H5Epublic.h:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Epublic.h&lang=ru#line-475) · [Описание LMX: scientific_formats_hdf5.lmx:624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fscientific_formats_hdf5.lmx&lang=ru#line-624)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_3b513c4d16c9b10b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Eregister_class`](../../docs/core_catalog/bindings/document.lm2#L42453)

  ------------------------------------------------------------------------- H5Eregister_class() регистрирует клиентскую библиотеку или прикладную программу в ошибке HDF5 API, чтобы клиентская библиотека или прикладная программа могли сообщать об ошибках вместе с библиотекой HDF5. Он получает идентификатор этого class ошибок для дальнейших операций с ошибками. Имя библиотеки и номер версии будут распечатаны в сообщении об ошибке в качестве преамбулы.

  **Результат:** Возвращает идентификатор class в случае успеха; в противном случае возвращается H5I_INVALID_ID.

  Успех: ID для class ошибки.
  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Eregister_class`](../../docs/core_catalog/bindings/document.lm2#L42453):**

  ```lm2
  document\hdf5\hdf5\H5Eregister_class(input_cls_name input_lib_name input_version)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5Eregister_class

  Цель: регистрирует class ошибки.

  с: 1.8.0

  </details>

  **Реализация C:** [H5E.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=ru#line-106)

  Источник: [H5E.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=ru#line-95) · [H5Epublic.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Epublic.h&lang=ru#line-195) · [Адаптер LMX: document.lm2:42439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-42439)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_2d892d0f2800e2a4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Eresume_stack`](../../docs/core_catalog/bindings/document.lm2#L43963)

  ------------------------------------------------------------------------- function: H5Eresume_stack

  **Результат:** Неотрицательное значение в случае успеха/Отрицательное в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Eresume_stack`](../../docs/core_catalog/bindings/document.lm2#L43963):**

  ```lm2
  document\hdf5\hdf5\H5Eresume_stack(input_stack_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: Возобновить добавление ошибок в stack ошибок.

  </details>

  **Реализация C:** [H5E.c:1011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=ru#line-1011)

  Источник: [H5E.c:1001](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=ru#line-1001) · [H5Epublic.h:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Epublic.h&lang=ru#line-382) · [Адаптер LMX: document.lm2:43939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-43939)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_3718dc40a2b422e5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Eset_auto1`](../../docs/core_catalog/bindings/document.lm2#L44401)

  -------------------------------------------------------------------------- H5Eset_auto1() включает или выключает автоматическую печать ошибок. При включении (ненулевой pointer `func`) любая function API, возвращающая индикацию ошибки, сначала вызывает `func`, передавая ей \p client_data в качестве argument.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Eset_auto1`](../../docs/core_catalog/bindings/document.lm2#L44401):**

  ```lm2
  document\hdf5\hdf5\H5Eset_auto1(input_func input_client_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  func, function, соответствующая прототипу #H5E_auto1_t, определена в файле исходного кода H5Epublic.h как:
  это H5E_auto1_t_snip

  При первой инициализации библиотеки для function автоматической печати устанавливается значение H5Eprint1() (приведенное соответствующим образом), а `client_data` — это стандартный pointer stream ошибок, `stderr.`.

  Автоматический обход stack всегда осуществляется в направлении #H5E_WALK_DOWNWARD.

  -------------------------------------------------------------------------
  function: H5Eset_auto1

  Назначение: Эта function предназначена для обратной совместимости.
  Включает или выключает автоматическую печать ошибок для определенного stack ошибок.  При включении (ненулевой pointer FUNC) любая function API, возвращающая индикацию ошибки, сначала вызывает FUNC, передавая ей CLIENT_DATA в качестве argument.

  Значениями по умолчанию перед вызовом этой function являются H5Eprint1(), где данные клиента представляют собой стандартный stream ошибок, stderr.

  Автоматический обход stack всегда осуществляется в направлении H5E_WALK_DOWNWARD.

  устарело: 1.8.0 function H5Eset_auto() переименована в H5Eset_auto1() и устарела в этом выпуске.

  с: 1.0.0

  </details>

  **Реализация C:** [H5Edeprec.c:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Edeprec.c&lang=ru#line-397)

  Источник: [H5Edeprec.c:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Edeprec.c&lang=ru#line-376) · [H5Epublic.h:910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Epublic.h&lang=ru#line-910) · [Адаптер LMX: document.lm2:44389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-44389)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_9c59fd5e807ff63b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Eset_auto2`](../../docs/core_catalog/bindings/document.lm2#L46830)

  ------------------------------------------------------------------------- H5Eset_auto2() включает или выключает автоматическую печать ошибок для stack ошибок, указанного с помощью `estack_id.`. Значение `estack_id` #H5E_DEFAULT указывает текущий stack.

  **Результат:** \herr_t

  Неотрицательное значение в случае успеха/Отрицательное в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Eset_auto2`](../../docs/core_catalog/bindings/document.lm2#L46830):**

  ```lm2
  document\hdf5\hdf5\H5Eset_auto2(input_estack_id input_func input_client_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Когда автоматическая печать включена, с использованием ненулевого pointer `func` любая function API, возвращающая сообщение об ошибке, сначала вызывает `func`, передавая его `client_data` в качестве argument.

  func, function, совместимая с прототипом #H5E_auto2_t, определена в файле исходного кода H5Epublic.h как:
  это H5E_auto2_t_snip

  При первой инициализации библиотеки для function автоматической печати устанавливается значение H5Eprint2() (соответствующее преобразование), а `client_data` — это стандартный pointer stream ошибок, `stderr.`.

  Автоматический обход stack всегда осуществляется в направлении #H5E_WALK_DOWNWARD.

  Автоматическая печать ошибок отключается вызовом H5Eset_auto2() с pointer `NULL` `func` .

  -------------------------------------------------------------------------
  function: H5Eset_auto2

  Назначение: Включает или выключает автоматическую печать ошибок для определенного stack ошибок.  При включении (ненулевой pointer FUNC) любая function API, возвращающая индикацию ошибки, сначала вызывает FUNC, передавая ей CLIENT_DATA в качестве argument.

  Значениями по умолчанию перед вызовом этой function являются H5Eprint2(), где данные клиента представляют собой стандартный stream ошибок, stderr.

  Автоматический обход stack всегда осуществляется в направлении H5E_WALK_DOWNWARD.

  с: 1.8.0

  </details>

  **Реализация C:** [H5E.c:794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=ru#line-794)

  Источник: [H5E.c:774](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=ru#line-774) · [H5Epublic.h:606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Epublic.h&lang=ru#line-606) · [Адаптер LMX: document.lm2:46816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-46816)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_7b2c31d298062100).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Eset_current_stack`](../../docs/core_catalog/bindings/document.lm2#L42950)

  ------------------------------------------------------------------------- function: H5Eset_current_stack

  **Результат:** Неотрицательное значение в случае успеха/Отрицательное в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Eset_current_stack`](../../docs/core_catalog/bindings/document.lm2#L42950):**

  ```lm2
  document\hdf5\hdf5\H5Eset_current_stack(input_err_stack_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: Заменяет текущий stack указанным stack. Это также закроет stack ID.

  </details>

  **Реализация C:** [H5E.c:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=ru#line-365)

  Источник: [H5E.c:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=ru#line-354) · [H5Epublic.h:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Epublic.h&lang=ru#line-441) · [Адаптер LMX: document.lm2:42942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-42942)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_bc9dfb6ff6024d5d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Eunregister_class`](../../docs/core_catalog/bindings/document.lm2#L42718)

  -------------------------------------------------------------------------- H5Eunregister_class() удаляет class ошибок, указанный \p class_id. Все крупные и мелкие ошибки в этом class также будут закрыты.

  **Результат:** \herr_t

  Неотрицательное значение в случае успеха/Отрицательное в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Eunregister_class`](../../docs/core_catalog/bindings/document.lm2#L42718):**

  ```lm2
  document\hdf5\hdf5\H5Eunregister_class(input_class_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5Eunregister_class

  Цель: Закрывает class ошибок.

  с: 1.8.0

  </details>

  **Реализация C:** [H5E.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=ru#line-139)

  Источник: [H5E.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=ru#line-129) · [H5Epublic.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Epublic.h&lang=ru#line-217) · [Адаптер LMX: document.lm2:42709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-42709)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_105033282fde96ed).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ewalk1`](../../docs/core_catalog/bindings/document.lm2#L44419)

  ---------------------------------------------------------- H5Ewalk1() просматривает stack ошибок текущего thread и вызывает function, указанную в `func`, для каждой ошибки на этом пути.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Ewalk1`](../../docs/core_catalog/bindings/document.lm2#L44419):**

  ```lm2
  document\hdf5\hdf5\H5Ewalk1(input_direction input_func input_client_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  направление указывает, будет ли проходиться stack изнутри наружу или снаружи внутрь. Значение #H5E_WALK_UPWARD означает, что обработка начинается с наиболее конкретной ошибки и заканчивается на API; значение
  #H5E_WALK_DOWNWARD означает начало с API и завершение самой внутренней function, где ошибка была впервые обнаружена.

  func, function, соответствующая прототипу #H5E_walk1_t, будет вызываться для каждой ошибки в stack ошибок. Его argument будут включать номер index `n` (начинающийся с нуля независимо от направления обхода stack), запись stack ошибок `err_desc` и pointer \c client_data, передаваемый в H5Eprint(). Прототип #H5E_walk1_t выглядит следующим образом:
  это H5E_walk1_t_snip

  -------------------------------------------------------------------------
  function: H5Ewalk1

  Назначение: Эта function предназначена для обратной совместимости.
  Просматривает stack ошибок текущего thread и вызывает некоторую function для каждой ошибки на этом пути.

  устарело: 1.8.0 function H5Ewalk() переименована в H5Ewalk1() и устарела в этом выпуске.

  с: 1.0.0

  </details>

  **Реализация C:** [H5Edeprec.c:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Edeprec.c&lang=ru#line-313)

  Источник: [H5Edeprec.c:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Edeprec.c&lang=ru#line-301) · [H5Epublic.h:943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Epublic.h&lang=ru#line-943) · [Адаптер LMX: document.lm2:44406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-44406)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_667e1287bccab41c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ewalk2`](../../docs/core_catalog/bindings/document.lm2#L46851)

  ---------------------------------------------------------- H5Ewalk2() просматривает stack ошибок, указанный err_stack для текущего thread, и вызывает function, указанную в `func`, для каждой ошибки на этом пути.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Ewalk2`](../../docs/core_catalog/bindings/document.lm2#L46851):**

  ```lm2
  document\hdf5\hdf5\H5Ewalk2(input_err_stack input_direction input_func input_client_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если значение `err_stack` равно #H5E_DEFAULT, то H5Ewalk2() просматривает текущий stack ошибок.

  направление указывает, будет ли проходиться stack изнутри наружу или снаружи внутрь. Значение #H5E_WALK_UPWARD означает, что обработка начинается с наиболее конкретной ошибки и заканчивается на API; значение
  #H5E_WALK_DOWNWARD означает начало с API и завершение самой внутренней function, где ошибка была впервые обнаружена.

  func, function, соответствующая прототипу #H5E_walk2_t, будет вызываться для каждой ошибки в stack ошибок. Его argument будут включать индексный номер `n` (начинающийся с нуля независимо от направления обхода stack), запись stack ошибок `err_desc` и pointer \c client_data, передаваемый в H5Eprint(). Прототип #H5E_walk2_t выглядит следующим образом:
  это H5E_walk2_t_snip

  -------------------------------------------------------------------------
  function: H5Ewalk2

  Цель: просматривает stack ошибок текущего thread и вызывает некоторую function для каждой ошибки на этом пути.

  с: 1.8.0

  </details>

  **Реализация C:** [H5E.c:691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=ru#line-691)

  Источник: [H5E.c:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5E.c&lang=ru#line-680) · [H5Epublic.h:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Epublic.h&lang=ru#line-527) · [Адаптер LMX: document.lm2:46835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-46835)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_1810cc695dbe8fce).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

[Все группы операторов](../operators.ru.md)
