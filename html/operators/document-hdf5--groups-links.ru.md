# Группы, ссылки и объекты

Группы, ссылки и объекты — библиотека HDF5.

[Все группы операторов](../operators.ru.md) · [Иерархические научные данные](document-hdf5.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\hdf5`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| HDF5 | [Справка](../../docs/core_catalog/bindings/scientific_formats_hdf5.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L39436) | Чтение и запись иерархических наборов данных, многомерных массивов и метаданных. |

<a id="purpose-groups-links"></a>
## Группы, ссылки и объекты

Группы образуют иерархию имён. Link связывает имя с объектом или внешней целью; object-методы получают сведения об общей цели, независимо от конкретного пути к ней.

### Создание и обход групп

| Аргументы | Назначение и использование |
| --- | --- |
| `loc_id`, `group_id` | Идентификатор открытого объекта HDF5. Loc_id задаёт объект, относительно которого разрешается имя; остальные идентификаторы выбирают файл, dataset, атрибут или группу напрямую. |
| `name`, `group_name`, `src_name`, `dst_name`, `new_name` | Имя объекта/атрибута или путь; src/dst и old/new различают исходное и новое имя. Имя задаётся относительно соответствующего loc_id. |
| `gapl_id`, `lapl_id`, `lcpl_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `op_data` | Callback обхода/преобразования и передаваемое ему пользовательское состояние. Callback получает сведения о текущем объекте по своему контракту. |
| `ginfo`, `idx`, `idx_type`, `order`, `n`, `buf`, `size`, `bufsize` | Вид индекса, порядок обхода и позиция n выбирают объект. Структура info или буфер заданной ёмкости получает его метаданные/имя; fields выбирает состав сведений. |

- [`document\hdf5\H5Gclose`](../../docs/core_catalog/bindings/document.lm2#L42085)

  ------------------------------------------------------------------------- group_id нельзя использовать снова, пока для него не будет вызван другой H5Gcreate() или H5Gopen().

  **Результат:** SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Форма вызова [`H5Gclose`](../../docs/core_catalog/bindings/document.lm2#L42085):**

  ```lm2
  document\hdf5\hdf5\H5Gclose(input_group_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если вы не освободите группу с помощью этого вызова, это приведет к утечке ресурсов.

  Пример монтирования H5F_examples.c

  -------------------------------------------------------------------------
  function: H5Gclose

  Цель: Закрывает указанную группу. Группа ID больше не будет действительна для доступа к группе.

  с: 1.0.0

  </details>

  **Реализация C:** [H5G.c:866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5G.c&lang=ru#line-866)

  Источник: [H5G.c:855](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5G.c#L855) · [H5Gpublic.h:453](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L453)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_d2f9e5524f967dee).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gclose_async`](../../docs/core_catalog/bindings/document.lm2#L44904)

  ------------------------------------------------------------------------- function: H5Gclose_async

  **Результат:** SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Форма вызова [`H5Gclose_async`](../../docs/core_catalog/bindings/document.lm2#L44904):**

  ```lm2
  document\hdf5\hdf5\H5Gclose_async(input_app_file input_app_func input_app_line input_group_id input_es_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: асинхронная версия H5Gclose.

  </details>

  **Реализация C:** [H5G.c:896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5G.c&lang=ru#line-896)

  Источник: [H5G.c:886](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5G.c#L886) · [H5Gpublic.h:488](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L488)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_3b1f9db2faaf8c19).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gcreate1`](../../docs/core_catalog/bindings/document.lm2#L50557)

  --------------------------------------------------------- H5Gcreate1() создает новую группу с указанным именем в указанном месте. `loc_id.` `loc_id`  может быть файлом, группой, dataset, именованным datatype или атрибутом. Если для `loc_id` указан атрибут, dataset или именованный datatype, то группа будет создана в том месте, где прикреплен атрибут, dataset или именованный datatype. Имя name не должно быть уже занято каким-либо другим object, и все родительские группы уже должны существовать.

  **Результат:** \hid_t{группа}

  Успех: object ID новой пустой группы открыт для записи.  Вызовите H5Gclose(), когда закончите с группой.

  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Gcreate1`](../../docs/core_catalog/bindings/document.lm2#L50557):**

  ```lm2
  document\hdf5\hdf5\H5Gcreate1(input_loc_id input_name input_size_hint)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  имя может быть относительным путем, основанным на `loc_id`, или абсолютным путем от корня файла. Для использования этой function необходимо, чтобы все промежуточные группы, указанные в пути, уже существовали.

  Длина имени группы или имени любого object внутри группы не ограничена.

  size_hint — это подсказка о количестве byte, которые необходимо зарезервировать для хранения имен, которые в конечном итоге будут добавлены в новую группу. Это значение должно находиться в диапазоне от 0 до UINT32_MAX (включительно). Если этот parameter равен нулю, будет использоваться значение по умолчанию.

  return value — это идентификатор открытой группы. Этот идентификатор группы следует закрыть, вызвав H5Gclose(), когда он больше не нужен.

  См. H5Gcreate_anon() для обсуждения различий между H5Gcreate1() и H5Gcreate_anon().

  Пример монтирования H5F_examples.c

  1.8.0 function H5Gcreate() переименована в H5Gcreate1() и устарела в этом выпуске.

  -------------------------------------------------------------------------
  function: H5Gcreate1

  Цель: Создает новую группу относительно LOC_ID и присваивает ей указанный NAME.  Группа открывается для доступа на запись, и ей возвращается object ID.

  parameter SIZE_HINT указывает, сколько файлового пространства необходимо зарезервировать для хранения имен, которые будут отображаться в этой группе. Это число должно быть меньше или равно UINT32_MAX. Если для SIZE_HINT указан ноль, то выбирается размер по умолчанию.

  Примечание. Устарело в пользу H5Gcreate2.

  устарела: эта function устарела в пользу H5Gcreate2().

  с: 1.0.0

  </details>

  **Реализация C:** [H5Gdeprec.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gdeprec.c&lang=ru#line-153)

  Источник: [H5Gdeprec.c:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gdeprec.c#L130) · [H5Gpublic.h:591](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L591)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_23ceeab0dbfb0cbe).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gcreate2`](../../docs/core_catalog/bindings/document.lm2#L49581)

  ------------------------------------------------------------------------- H5Gcreate2() создает новую группу в файле. После создания группы можно добавлять ссылки на dataset и на другие группы.

  **Результат:** \hid_t{группа}

  Успех: object ID новой пустой группы открыт для записи.  Вызовите H5Gclose(), когда закончите с группой.

  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Gcreate2`](../../docs/core_catalog/bindings/document.lm2#L49581):**

  ```lm2
  document\hdf5\hdf5\H5Gcreate2(input_loc_id input_name input_lcpl_id input_gcpl_id input_gapl_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter `loc_id` и `name` указывают, где находится группа. `loc_id` может быть файлом, группой, dataset, именованным datatype или атрибутом в файле. Если для `loc_id` указан атрибут, dataset или именованный datatype, группа будет создана в том месте, где прикреплен атрибут, dataset или именованный datatype. `name` — ссылка на группу; имя может быть либо абсолютным путем в файле (ссылки из корневой группы на новую группу), либо относительным путем от loc_id (ссылки из группы, указанной `loc_id`, на новую группу).

  lcpl_id, `gcpl_id`,  и `gapl_id` — идентификаторы списка свойств. Эти списки свойств определяют, как создается ссылка на группу, как создается группа и как к группе можно получить доступ в будущем соответственно. #H5P_DEFAULT можно передать, если свойства по умолчанию подходят для этих списков свойств. В настоящее время API для списка свойств группового доступа отсутствуют; используйте #H5P_DEFAULT.

  Идентификатор группы должен быть закрыт с помощью H5Gclose(), когда доступ больше не требуется, чтобы предотвратить утечку ресурсов.

  -------------------------------------------------------------------------
  function: H5Gcreate2

  Цель: Создает новую группу относительно LOC_ID, присваивая ей указанный список свойств создания GCPL_ID и список свойств доступа GAPL_ID.  Ссылка на новую группу создается с помощью LCPL_ID.

  Использование: H5Gcreate2(loc_id, char *name, lcpl_id, gcpl_id, gapl_id)
  hid_t loc_id;	  IN: Идентификатор файла или группы const char *name; IN: Абсолютное или относительное имя новой группы hid_t lcpl_id;	  IN: Список свойств для создания ссылки hid_t gcpl_id;	  IN: Список свойств для создания группы hid_t gapl_id;	  IN: Список свойств для группового доступа

  с: 1.8.0

  см.: H5Gopen2()

  </details>

  **Реализация C:** [H5G.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5G.c&lang=ru#line-222)

  Источник: [H5G.c:198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5G.c#L198) · [H5Gpublic.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L74)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_a202d5f52b92edb7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gcreate_anon`](../../docs/core_catalog/bindings/document.lm2#L42223)

  --------------------------------------------------------- H5Gcreate1() не предусматривает использование списков пользовательских свойств; H5Gcreate1() всегда использует свойства по умолчанию.

  **Результат:** Успех: object ID новой пустой группы открыт для записи. Вызовите H5Gclose(), когда закончите с группой.

  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Gcreate_anon`](../../docs/core_catalog/bindings/document.lm2#L42223):**

  ```lm2
  document\hdf5\hdf5\H5Gcreate_anon(input_loc_id input_gcpl_id input_gapl_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  --------------------------------------------------------- H5Gcreate1() не предусматривает использование списков пользовательских свойств; H5Gcreate1() всегда использует свойства по умолчанию. H5Gcreate_anon() не предоставляет имя новой группы и не связывает ее с файловой structure HDF5; эти действия должны выполняться отдельно посредством вызова H5Olink(), который обеспечивает больший контроль над связыванием. H5Gcreate_anon() не предоставляет напрямую механизм подсказки для размера heap группы. Сопоставимую информацию можно включить в список свойств создания группы `gcpl_id` с помощью вызова H5Pset_local_heap_size_hint().

  Группа, созданная с помощью этой function, должна быть закрыта с помощью H5Gclose(), когда группа больше не нужна, чтобы не возникала утечка ресурсов.

  -------------------------------------------------------------------------
  function: H5Gcreate_anon

  Цель: Создает новую группу относительно LOC_ID, присваивая ей указанный список свойств создания GCPL_ID и список свойств доступа GAPL_ID.

  Полученный ID должен быть связан с файлом с помощью H5Olink, иначе он будет удален при закрытии.

  Учитывая настройку по умолчанию, H5Gcreate_anon(), за которым следует H5Olink(), будет иметь ту же function, что и H5Gcreate2().

  Использование: H5Gcreate_anon(loc_id, char *name, gcpl_id, gapl_id)
  hid_t loc_id;	  IN: Идентификатор файла или группы const char *name; IN: Абсолютное или относительное имя новой группы. hid_t gcpl_id;	  IN: Список свойств для создания группы. hid_t gapl_id;	  IN: Список свойств для доступа к группе.

  Пример: Чтобы создать недостающие группы "A" и "B01" по заданному пути "/A/B01/grp"
  hid_t create_id = H5Pcreate(H5P_GROUP_CREATE);
  int   status = H5Pset_create_intermediate_group(create_id, true); hid_t gid = H5Gcreate_anon(file_id, "/A/B01/grp", create_id, H5P_DEFAULT);

  см.: H5Olink(), H5Gcreate()

  с: 1.8.0

  </details>

  **Реализация C:** [H5G.c:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5G.c&lang=ru#line-314)

  Источник: [H5G.c:281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5G.c#L281) · [H5Gpublic.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L134)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_c8deb8692e0644a3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gcreate_async`](../../docs/core_catalog/bindings/document.lm2#L44633)

  ------------------------------------------------------------------------- function: H5Gcreate_async

  **Результат:** Успех: группа ID
  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Gcreate_async`](../../docs/core_catalog/bindings/document.lm2#L44633):**

  ```lm2
  document\hdf5\hdf5\H5Gcreate_async(input_app_file input_app_func input_app_line input_loc_id input_name input_lcpl_id input_gcpl_id input_gapl_id input_es_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: Асинхронная версия H5Gcreate.

  </details>

  **Реализация C:** [H5G.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5G.c&lang=ru#line-247)

  Источник: [H5G.c:236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5G.c#L236) · [H5Gpublic.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L127)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_5522145850a8a69b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gflush`](../../docs/core_catalog/bindings/document.lm2#L42093)

  ------------------------------------------------------------------------- function: H5Gflush

  **Результат:** Неотрицательный в случае успеха, отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Gflush`](../../docs/core_catalog/bindings/document.lm2#L42093):**

  ```lm2
  document\hdf5\hdf5\H5Gflush(input_group_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: Сбрасывает на диск все buffer, связанные с группой.

  </details>

  **Реализация C:** [H5G.c:956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5G.c&lang=ru#line-956)

  Источник: [H5G.c:946](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5G.c#L946) · [H5Gpublic.h:428](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L428)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_338be3e10d833781).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gget_comment`](../../docs/core_catalog/bindings/document.lm2#L50735)

  ------------------------------------------------------------------------- bufsize. В противном случае возвращает отрицательное значение.

  **Результат:** Возвращает количество символов в комментарии, считая знак завершения `NULL`, в случае успеха; возвращаемое значение может быть больше, чем

  **Форма вызова [`H5Gget_comment`](../../docs/core_catalog/bindings/document.lm2#L50735):**

  ```lm2
  document\hdf5\hdf5\H5Gget_comment(input_loc_id input_name input_bufsize input_buf)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  H5Gget_comment() извлекает комментарий для object, указанного `loc_id` и `name.`. Комментарий возвращается в buffer \p buf.

  loc_id может указать любой object в файле. имя может быть одним из
  следующее:
  Имя object относительно `loc_id`. Абсолютное имя object, начиная с \c /, корневая группа файла. Точка (`.`), если `loc_id` полностью определяет object.

  \details_namelen{комментарий,H5Gget_comment}

  Если у object нет комментария, в комментарии возвращается пустая string.

  1.8.0 function устарела в этом выпуске.

  устарела: эта function устарела в пользу function H5Oget_comment().

  с: 1.0.0

  </details>

  **Реализация C:** [H5Gdeprec.c:764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gdeprec.c&lang=ru#line-764)

  Источник: [H5Gpublic.h:933](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L933) · [H5Gpublic.h:974](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L974)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_c8dee9ba7f8749c3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gget_create_plist`](../../docs/core_catalog/bindings/document.lm2#L42073)

  ------------------------------------------------------------------------- function: H5Gget_create_plist

  **Результат:** Успех: ID для копии списка свойств создания группы.  Список свойств ID следует освободить, вызвав H5Pclose().

  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Gget_create_plist`](../../docs/core_catalog/bindings/document.lm2#L42073):**

  ```lm2
  document\hdf5\hdf5\H5Gget_create_plist(input_group_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Назначение: Возвращает копию списка свойств создания группы.

  </details>

  **Реализация C:** [H5G.c:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5G.c&lang=ru#line-502)

  Источник: [H5G.c:488](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5G.c#L488) · [H5Gpublic.h:247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L247)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_4a7a2d0c585b3230).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gget_info`](../../docs/core_catalog/bindings/document.lm2#L53028)

  ------------------------------------------------------------------------- H5Gget_info() извлекает информацию о группе в местоположении, указанном `loc_id.`. Информация возвращается в `ginfo.`.

  **Результат:** \hid_t{группа}

  **Форма вызова [`H5Gget_info`](../../docs/core_catalog/bindings/document.lm2#L53028):**

  ```lm2
  document\hdf5\hdf5\H5Gget_info(input_loc_id input_ginfo)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ginfo представляет собой структуру H5G_info_t и определяется (в H5Gpublic.h) следующим образом:

  это H5G_info_t_snip Возможные значения `storage_type`:
  \storage_type

  с: 1.8.0

  </details>

  **Реализация C:** [H5G.c:584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5G.c&lang=ru#line-584)

  Источник: [H5Gpublic.h:249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L249) · [H5Gpublic.h:273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L273)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_ea2a01d51de53f05).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gget_info_async`](../../docs/core_catalog/bindings/document.lm2#L45219)

  **Форма вызова [`H5Gget_info_async`](../../docs/core_catalog/bindings/document.lm2#L45219):**

  ```lm2
  document\hdf5\hdf5\H5Gget_info_async(input_app_file input_app_func input_app_line input_loc_id input_ginfo input_es_id)
  ```

  **Реализация C:** [H5G.c:608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5G.c&lang=ru#line-608)

  Источник: [H5Gpublic.h:284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L284) · [H5Gpublic.h:501](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L501)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_01e6fdfaf42ef8d7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gget_info_by_idx`](../../docs/core_catalog/bindings/document.lm2#L47934)

  --------------------------------------------------------- Размер имени object в случае успеха или 0, если имя не связано с идентификатором группы, или отрицательное значение, если произошел сбой

  **Результат:** Возврат

  **Форма вызова [`H5Gget_info_by_idx`](../../docs/core_catalog/bindings/document.lm2#L47934):**

  ```lm2
  document\hdf5\hdf5\H5Gget_info_by_idx(input_loc_id input_group_name input_idx_type input_order input_n input_ginfo input_lapl_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  H5Gget_info_by_idx() извлекает ту же информацию о группе, что и function H5Gget_info(), но способы идентификации группы отличаются; группа идентифицируется по положению в index, а не по имени.

  loc_id и `group_name` указывают группу, содержащую группу, для которой запрашивается информация. Группы в \p group_name индексируются `idx_type`; группа, для которой извлекается информация, идентифицируется в этом index порядком index `order` и позицией index `n.`.

  Если `loc_id` указывает группу, содержащую группу, для которой запрашивается информация, `group_name` может быть точкой (.).

  Допустимые значения для `index_type` следующие:

  Порядок проверки index, указанный в `order`, может быть одним из следующих:

  с: 1.8.0

  </details>

  **Реализация C:** [H5G.c:797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5G.c&lang=ru#line-797)

  Источник: [H5Gpublic.h:339](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L339) · [H5Gpublic.h:382](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L382)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_8caf8fb6364d513f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gget_info_by_idx_async`](../../docs/core_catalog/bindings/document.lm2#L43960)

  **Форма вызова [`H5Gget_info_by_idx_async`](../../docs/core_catalog/bindings/document.lm2#L43960):**

  ```lm2
  document\hdf5\hdf5\H5Gget_info_by_idx_async(input_app_file input_app_func input_app_line input_loc_id input_group_name input_idx_type input_order input_n input_ginfo input_lapl_id input_es_id)
  ```

  **Реализация C:** [H5G.c:823](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5G.c&lang=ru#line-823)

  Источник: [H5Gpublic.h:394](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L394) · [H5Gpublic.h:503](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L503)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_9d0a946e3b76f25e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gget_info_by_name`](../../docs/core_catalog/bindings/document.lm2#L50098)

  --------------------------------------------------------- H5Gget_info_by_name() извлекает информацию о группе `name` в месте, указанном `loc_id.`. Информация возвращается в структуре `ginfo`.

  **Результат:** \herr_t

  **Форма вызова [`H5Gget_info_by_name`](../../docs/core_catalog/bindings/document.lm2#L50098):**

  ```lm2
  document\hdf5\hdf5\H5Gget_info_by_name(input_loc_id input_name input_ginfo input_lapl_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если `loc_id` указывает группу, для которой запрашивается информация, то `name` группы может быть точкой (.).

  ginfo представляет собой структуру H5G_info_t и определяется (в H5Gpublic.h) следующим образом:

  это H5G_info_t_snip Возможные значения `storage_type`:
  \storage_type

  с: 1.8.0

  </details>

  **Реализация C:** [H5G.c:690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5G.c&lang=ru#line-690)

  Источник: [H5Gpublic.h:290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L290) · [H5Gpublic.h:320](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L320)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_a6f8ac064e12f01f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gget_info_by_name_async`](../../docs/core_catalog/bindings/document.lm2#L44661)

  **Форма вызова [`H5Gget_info_by_name_async`](../../docs/core_catalog/bindings/document.lm2#L44661):**

  ```lm2
  document\hdf5\hdf5\H5Gget_info_by_name_async(input_app_file input_app_func input_app_line input_loc_id input_name input_ginfo input_lapl_id input_es_id)
  ```

  **Реализация C:** [H5G.c:714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5G.c&lang=ru#line-714)

  Источник: [H5Gpublic.h:331](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L331) · [H5Gpublic.h:502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L502)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_22a0137a7fe8cf11).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gget_linkval`](../../docs/core_catalog/bindings/document.lm2#L50753)

  ------------------------------------------------------------------------- H5Gget_linkval() возвращает символы имени object, на который указывает имя символической ссылки, до максимального размера.

  **Результат:** \herr_t

  **Форма вызова [`H5Gget_linkval`](../../docs/core_catalog/bindings/document.lm2#L50753):**

  ```lm2
  document\hdf5\hdf5\H5Gget_linkval(input_loc_id input_name input_size input_buf)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter `loc_id` — это идентификатор файла или группы.

  parameter `name` должен представлять собой символическую ссылку, указывающую на нужный object, и должен быть определен относительно `loc_id.`.

  Если размер меньше размера возвращаемого имени object, то имя, хранящееся в значении buffer, не будет завершаться `NULL`.

  Эта function не работает, если `name` не является символической ссылкой. Наличие символической ссылки можно проверить, передав ноль в качестве `size` и \p NULL в качестве значения.

  Эту function следует использовать только после вызова H5Lget_info1() (или устаревшей function H5Gget_objinfo()) для проверки того, что имя является символической ссылкой.

  1.8.0 function устарела в этом выпуске.

  устарела: эта function устарела в пользу function H5Lget_val().

  с: 1.0.0

  </details>

  **Реализация C:** [H5Gdeprec.c:645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gdeprec.c&lang=ru#line-645)

  Источник: [H5Gpublic.h:851](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L851) · [H5Gpublic.h:890](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L890)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_ba06defebc688141).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gget_num_objs`](../../docs/core_catalog/bindings/document.lm2#L53986)

  ------------------------------------------------------------------------- H5Gget_num_objs() возвращает количество object в группе. Группа указывается по ее идентификатору `loc_id.`. Если передается идентификатор файла, то возвращается количество object в корневой группе.

  **Результат:** \herr_t

  **Форма вызова [`H5Gget_num_objs`](../../docs/core_catalog/bindings/document.lm2#L53986):**

  ```lm2
  document\hdf5\hdf5\H5Gget_num_objs(input_loc_id input_num_objs)
  ```

  <a id="worked-capi_f147a8cc077a493b"></a>
  **Пример на LMX · `H5Gget_num_objs`**

  Проверим ответ HDF5 после `H5Gget_num_objs`.

  ```lm2
  document\hdf5\hdf5\herr_t: status document\hdf5\hdf5\H5Gget_num_objs(loc_id num_objs)
  int: failed status < 0
  ```

  Отрицательный результат означает ошибку. Нулевой и положительный коды эту проверку проходят.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  1.8.0 function устарела в этом выпуске.

  устарела: эта function устарела в пользу function H5Gget_info().

  с: 1.6.0

  </details>

  **Реализация C:** [H5Gdeprec.c:901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gdeprec.c&lang=ru#line-901)

  Источник: [H5Gpublic.h:1044](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L1044) · [H5Gpublic.h:1066](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L1066)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_f147a8cc077a493b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gget_objinfo`](../../docs/core_catalog/bindings/document.lm2#L50044)

  --------------------------------------------------------- H5Gget_objinfo() возвращает информацию об указанном object через argument `statbuf`.

  **Результат:** \herr_t

  **Пример из документации:**

  ```c
           H5Gget_objinfo (loc_id name  ...)
           H5Gget_objinfo (obj_id .     ...)
  ```

  **Форма вызова [`H5Gget_objinfo`](../../docs/core_catalog/bindings/document.lm2#L50044):**

  ```lm2
  document\hdf5\hdf5\H5Gget_objinfo(input_loc_id input_name input_follow_link input_statbuf)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Идентификатор файла или группы `loc_id` и имя object `name` относительно `loc_id` обычно используются для указания object. Однако если идентификатор object уже известен приложению, альтернативным подходом является использование этого идентификатора \c obj_id вместо `loc_id` и точки (`.`) вместо имени \p. Таким образом, альтернативные версии первой части вызова H5Gget_objinfo() будут следующими:

  Если object является символической ссылкой и follow_link равен нулю (0), то возвращаемая информация описывает саму ссылку; в противном случае выполняется переход по ссылке, и возвращаемая информация описывает object, на который указывает ссылка. Если `follow_link` не равен нулю, но последняя символическая ссылка висит (ни на что не указывает), то возвращается ошибка. field `statbuf` не определены из-за ошибки. Существование object можно проверить, вызвав эту function с помощью `NULL` `statbuf.`

  H5Gget_objinfo() , заполняющего следующую structure данных (определенную в H5Gpublic.h):
  это H5G_stat_t_snip

  где `H5O_stat_t` (определенный в H5Opublic.h):
  H5Opublic.h H5O_stat_t_snip

  1.8.0 function устарела в этом выпуске.
  1.6.1 В этом выпуске в structure `H5G_stat_t` были добавлены два новых field.

  устарела: эта function устарела в пользу function H5Oget_info() и H5Lget_info1().

  внимание: некоторые системы способны точно записывать время, но не могут получить правильное время; такие системы (например, Irix64) сообщат значение `mtime`, равное 0 (ноль).

  с: 1.0.0

  </details>

  **Реализация C:** [H5Gdeprec.c:951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gdeprec.c&lang=ru#line-951)

  Источник: [H5Gpublic.h:1067](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L1067) · [H5Gpublic.h:1125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L1125)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_62d60893cf89d534).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gget_objname_by_idx`](../../docs/core_catalog/bindings/document.lm2#L51975)

  ------------------------------------------------------------------------- H5Gget_objname_by_idx() возвращает имя object, указанного index `idx` в группе `loc_id.`

  **Результат:** Возвращает размер имени object в случае успеха или 0, если с идентификатором группы не связано имя. В противном случае возвращает отрицательное значение.

  **Форма вызова [`H5Gget_objname_by_idx`](../../docs/core_catalog/bindings/document.lm2#L51975):**

  ```lm2
  document\hdf5\hdf5\H5Gget_objname_by_idx(input_loc_id input_idx input_name input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Группа указывается идентификатором группы `loc_id.`. При желании идентификатор файла может быть передан в `loc_id`; будет принята корневая группа этого файла.

  idx — это временный index, используемый для перебора object в группе. Значением `idx` является любое неотрицательное число, меньшее общего количества object в группе, которое возвращается function H5Gget_num_objs(). Обратите внимание, что это временный index; object может иметь другой index каждый раз, когда открывается группа.

  Имя object возвращается в указанном пользователем buffer `name.`.

  Если размер предоставленного buffer `name` меньше или равен фактической длине имени object, имя object усекается до символов {max_size - 1}.

  Обратите внимание: если размер имени object неизвестен, предварительный вызов H5Gget_objname_by_idx() с `name`, установленным в `NULL`, вернет длину имени object. Затем можно использовать второй вызов H5Gget_objname_by_idx() для получения фактического имени.

  1.8.0 function устарела в этом выпуске.

  устарела: эта function устарела в пользу function H5Lget_name_by_idx().

  с: 1.6.0

  </details>

  **Реализация C:** [H5Gdeprec.c:1189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gdeprec.c&lang=ru#line-1189)

  Источник: [H5Gpublic.h:1126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L1126) · [H5Gpublic.h:1172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L1172)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_254da4d712dd8857).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gget_objtype_by_idx`](../../docs/core_catalog/bindings/document.lm2#L51743)

  ------------------------------------------------------------------------ H5Gget_objtype_by_idx() возвращает type object, указанного index `idx` в группе `loc_id.`

  **Результат:** Возвращает type object в случае успеха. В противном случае возвращает отрицательное значение.

  Успех: H5G_GROUP(1), H5G_DATASET(2), H5G_TYPE(3)
  Ошибка: H5G_UNKNOWN

  -------------------------------------------------------------------------

  **Форма вызова [`H5Gget_objtype_by_idx`](../../docs/core_catalog/bindings/document.lm2#L51743):**

  ```lm2
  document\hdf5\hdf5\H5Gget_objtype_by_idx(input_loc_id input_idx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Группа указывается идентификатором группы `loc_id.`. При желании идентификатор файла может быть передан в `loc_id`; будет принята корневая группа этого файла.

  idx — это временный index, используемый для перебора object в группе. Этот parameter более подробно описан в обсуждении function H5Gget_objname_by_idx().

  1.8.0 Function, которая в этом выпуске устарела.
  1.6.0 type возвращаемого значения function изменен с `int` на перечисляемый type `H5G_obj_t`.

  -------------------------------------------------------------------------
  function: H5Gget_objtype_by_idx

  Цель: Возвращает type object в группе, указывая index.

  Примечание. Устарело в пользу H5Lget_info/H5Oget_info.

  устарела: эта function устарела в пользу function H5Oget_info().

  примечание: начиная с 1.12.0, H5Gget_objtype_by_idx()  возвращает type object, на который указывает ссылка, но он устарел для H5Oget_info().
  Предыдущее поведение этой function возвращало H5G_LINK для любого type ссылки.
  Чтобы получить type ссылки, приложение может вместо этого использовать H5Lget_info_by_idx().

  с: 1.6.0

  </details>

  **Реализация C:** [H5Gdeprec.c:1251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gdeprec.c&lang=ru#line-1251)

  Источник: [H5Gdeprec.c:1238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gdeprec.c#L1238) · [H5Gpublic.h:1173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L1173)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_d64dfa0509057260).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Giterate`](../../docs/core_catalog/bindings/document.lm2#L50481)

  --------------------------------------------------------- H5Giterate() перебирает элементы имени в файле или группе, указанной с помощью `loc_id.`. Для каждого object в группе операторной function передается \p op_data и некоторая дополнительная информация, указанная ниже. Итерация начинается с object `idx` в группе, а следующий элемент, который будет обработан operator, возвращается в `idx.`.

  **Результат:** \herr_t

  Успех: return value первого operator, который возвращает ненулевое значение или ноль, если все элементы были обработаны без operator, возвращающего ненулевое значение.

  Ошибка: отрицательное значение, если в библиотеке что-то идет не так, или отрицательное значение, возвращаемое одним из operator.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Giterate`](../../docs/core_catalog/bindings/document.lm2#L50481):**

  ```lm2
  document\hdf5\hdf5\H5Giterate(input_loc_id input_name input_idx input_op input_op_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  --------------------------------------------------------- H5Giterate() перебирает элементы имени в файле или группе, указанной с помощью `loc_id.`. Для каждого object в группе операторной function передается \p op_data и некоторая дополнительная информация, указанная ниже. Итерация начинается с object `idx` в группе, а следующий элемент, который будет обработан operator, возвращается в `idx.`.

  Если `idx` — это NULL, то iterator начинается с первого member группы; поскольку в этом случае точка остановки не возвращается, iterator не может быть перезапущен, если один из вызовов его operator возвращает ненулевое значение. H5Giterate() не следует рекурсивно по ссылкам на подгруппы указанной группы.

  Прототип `H5G_iterate_t`:
  это H5G_iterate_t_snip

  Операция получает групповой идентификатор для перебираемой группы `group`, имя текущего object в группе `name` и pointer на данные operator, передаваемые в H5Giterate(), `op_data.`.

  return value operator:
  Ноль заставляет iterator продолжать работу, возвращая ноль, когда все member группы обработаны.
  Позитивное значение заставляет iterator немедленно возвращать это положительное значение.
  значение, указывающее на успех короткого замыкания. iterator можно перезапустить на следующем member группы.
  Отрицательное значение заставляет iterator немедленно возвращать это значение, что указывает на ошибку. iterator можно перезапустить на следующем member группы.

  H5Giterate() предполагает, что членство в группе, указанной по имени, остается неизменным на протяжении итерации. Если членство изменяется во время итерации, поведение function не определено.

  H5Giterate() не является рекурсивным. В частности, если обнаружено, что member `name` является группой, назовите его `subgroup_a`, H5Giterate() не проверяет member `subgroup_a.`. Когда требуется рекурсивная итерация, приложение должно обрабатывать рекурсию, явно вызывая H5Giterate() для обнаруженных подгрупп.

  1.8.0 function устарела в этом выпуске.

  -------------------------------------------------------------------------
  function: H5Giterate

  Назначение: перебирает записи группы.  LOC_ID и NAME идентифицируют группу, по которой следует выполнять итерацию, а IDX указывает, с чего начать итерацию (ноль означает начало).	 OPERATOR вызывается для каждого элемента, и итерация продолжается до тех пор, пока operator не вернет ненулевое значение или пока не будут обработаны все элементы. operator передается группа ID для итерируемой группы, имя member и OP_DATA для каждого member.

  примечание: устарело в пользу H5Literate.

  устарела: эта function устарела в пользу function H5Literate1().

  предупреждение: добавление или удаление участников в группу во время итерации приведет к неопределенному поведению.

  \callback_note

  с: 1.0.0

  </details>

  **Реализация C:** [H5Gdeprec.c:839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gdeprec.c&lang=ru#line-839)

  Источник: [H5Gdeprec.c:814](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gdeprec.c#L814) · [H5Gpublic.h:975](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L975)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_0666dddd4499cee7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Glink`](../../docs/core_catalog/bindings/document.lm2#L46244)

  ------------------------------------------------------------------------- H5Glink() создает новое имя для object, который имеет какое-то текущее имя, возможно, одно из многих имен, которые он имеет в данный момент.

  **Результат:** \herr_t

  **Форма вызова [`H5Glink`](../../docs/core_catalog/bindings/document.lm2#L46244):**

  ```lm2
  document\hdf5\hdf5\H5Glink(input_cur_loc_id input_type input_cur_name input_new_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если `link_type` — #H5G_LINK_HARD, то `cur_name` должен указывать имя существующего object, и оба имени интерпретируются относительно `cur_loc_id`, который является либо идентификатором файла, либо идентификатором группы.

  Если `link_type` — #H5G_LINK_SOFT, то `cur_name` может быть чем угодно и интерпретируется во время поиска относительно группы, которая содержит последний компонент `new_name.`. Например, если \p cur_name — это \TText{./foo}, `new_name` — это \TText{./x/y/bar} и выполняется запрос \TText{./x/y/bar}, то фактический искомый object — это \TText{./x/y/./foo}.

  1.8.0 function устарела в этом выпуске.

  -------------------------------------------------------------------------
  function: H5Glink

  Цель: Создает связь между двумя существующими object.  Для этого используются новые API-интерфейсы H5Lcreate_hard и H5Lcreate_soft.

  -------------------------------------------------------------------------

  устарела: эта function устарела.

  с: 1.0.0

  </details>

  **Реализация C:** [H5Gdeprec.c:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gdeprec.c&lang=ru#line-296)

  Источник: [H5Gdeprec.c:287](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gdeprec.c#L287) · [H5Gpublic.h:669](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L669)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_d3314fbbfce62dfc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Glink2`](../../docs/core_catalog/bindings/document.lm2#L47575)

  ------------------------------------------------------------------------- H5Glink2() создает новое имя для object, который имеет какое-то текущее имя, возможно, одно из многих имен, которые он имеет в данный момент.

  **Результат:** \herr_t

  **Форма вызова [`H5Glink2`](../../docs/core_catalog/bindings/document.lm2#L47575):**

  ```lm2
  document\hdf5\hdf5\H5Glink2(input_cur_loc_id input_cur_name input_type input_new_loc_id input_new_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если `link_type` — #H5G_LINK_HARD, то `cur_name` должен указывать имя существующего object, и оба имени интерпретируются относительно `cur_loc_id` и `new_loc_id` соответственно, которые являются либо идентификаторами файлов, либо идентификаторами групп.

  Если `link_type` — #H5G_LINK_SOFT, то `cur_name` может быть чем угодно и интерпретируется во время поиска относительно группы, которая содержит последний компонент `new_name.`. Например, если \p current_name — это \TText{./foo}, `new_name` — это \TText{./x/y/bar} и выполняется запрос \TText{./x/y/bar}, то фактический искомый object — это \TText{./x/y/./foo}.

  1.8.0 function устарела в этом выпуске.

  -------------------------------------------------------------------------
  function: H5Glink2

  Цель: Создает связь между двумя существующими object.  Для этого используются новые API-интерфейсы H5Lcreate_hard и H5Lcreate_soft.

  -------------------------------------------------------------------------

  устарела: эта function устарела.

  с: 1.6.0

  </details>

  **Реализация C:** [H5Gdeprec.c:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gdeprec.c&lang=ru#line-383)

  Источник: [H5Gdeprec.c:374](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gdeprec.c#L374) · [H5Gpublic.h:706](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L706)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_3c58649aa1468300).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gmove`](../../docs/core_catalog/bindings/document.lm2#L48383)

  ------------------------------------------------------------------------- H5Gmove() переименовывает object в файле HDF5. Исходное имя src_name не связано с графом группы, а новое имя \p dst_name вставляется как atomic операция. Оба имени интерпретируются относительно `loc_id`, который является идентификатором файла или группы.

  **Результат:** \herr_t

  **Форма вызова [`H5Gmove`](../../docs/core_catalog/bindings/document.lm2#L48383):**

  ```lm2
  document\hdf5\hdf5\H5Gmove(input_src_loc_id input_src_name input_dst_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  UG.

  1.8.0 function устарела в этом выпуске.

  -------------------------------------------------------------------------
  function: H5Gmove

  Назначение: Перемещает и переименовывает ссылку.  Новый API для этого — H5Lmove.

  -------------------------------------------------------------------------

  устарела: эта function устарела.

  Внимание: будьте осторожны при перемещении групп, так как можно отобразить данные в файле, недоступном с помощью H5Gmove(). См. раздел «Групповой интерфейс» в
  с: 1.0.0

  </details>

  **Реализация C:** [H5Gdeprec.c:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gdeprec.c&lang=ru#line-477)

  Источник: [H5Gdeprec.c:469](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gdeprec.c#L469) · [H5Gpublic.h:745](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L745)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_3ff7677a556ddc9b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gmove2`](../../docs/core_catalog/bindings/document.lm2#L49426)

  --------------------------------------------------------- H5Gmove2() переименовывает object в файле HDF5. Исходное имя src_name не связано с графом группы, а новое имя \p dst_name вставляется как atomic операция.

  **Результат:** \herr_t

  **Форма вызова [`H5Gmove2`](../../docs/core_catalog/bindings/document.lm2#L49426):**

  ```lm2
  document\hdf5\hdf5\H5Gmove2(input_src_loc_id input_src_name input_dst_loc_id input_dst_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  src_name и `dst_name` интерпретируются относительно \p src_loc_id и `dst_loc_id` соответственно, которые являются идентификаторами файлов или групп.

  UG.

  1.8.0 function устарела в этом выпуске.

  -------------------------------------------------------------------------
  function: H5Gmove2

  Назначение: Перемещает и переименовывает ссылку.  Новый API для этого — H5Lmove.

  -------------------------------------------------------------------------

  устарела: эта function устарела.

  Внимание: будьте осторожны при перемещении групп, так как можно отобразить данные в файле, недоступном с помощью H5Gmove2(). См. раздел «Групповой интерфейс» в
  с: 1.6.0

  </details>

  **Реализация C:** [H5Gdeprec.c:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gdeprec.c&lang=ru#line-521)

  Источник: [H5Gdeprec.c:513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gdeprec.c#L513) · [H5Gpublic.h:775](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L775)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_f0b156dbfbeba172).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gopen1`](../../docs/core_catalog/bindings/document.lm2#L47346)

  --------------------------------------------------------- H5Gopen1() открывает существующую группу `name` в месте, указанном `loc_id.`.

  **Результат:** \hid_t{группа}

  Успех: object ID группы.

  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Gopen1`](../../docs/core_catalog/bindings/document.lm2#L47346):**

  ```lm2
  document\hdf5\hdf5\H5Gopen1(input_loc_id input_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  H5Gopen1() возвращает идентификатор группы, которая была открыта. Этот идентификатор группы следует освободить, вызвав H5Gclose(), когда он больше не нужен.

  1.8.0 function H5Gopen() была переименована в H5Gopen1() и признана устаревшей в этом выпуске.

  -------------------------------------------------------------------------
  function: H5Gopen1

  Цель: открывает существующую группу для изменения.  По завершении вызовите H5Gclose(), чтобы закрыть его и освободить ресурсы.

  Примечание. Устарело в пользу H5Gopen2.

  устарела: эта function устарела в пользу H5Gopen2().

  с: 1.0.0

  </details>

  **Реализация C:** [H5Gdeprec.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gdeprec.c&lang=ru#line-248)

  Источник: [H5Gdeprec.c:233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gdeprec.c#L233) · [H5Gpublic.h:642](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L642)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_12eb516bfe67fca8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gopen2`](../../docs/core_catalog/bindings/document.lm2#L49268)

  ------------------------------------------------------------------------- H5Gopen2() открывает существующую группу `name` в месте, указанном `loc_id.`.

  **Результат:** \hid_t{группа}

  Успех: object ID группы.

  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Gopen2`](../../docs/core_catalog/bindings/document.lm2#L49268):**

  ```lm2
  document\hdf5\hdf5\H5Gopen2(input_loc_id input_name input_gapl_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  С настройками по умолчанию H5Gopen2() предоставляет функциональность, аналогичную той, которую предоставляет H5Gopen(). Единственное отличие состоит в том, что H5Gopen2() может предоставлять список свойств группового доступа `gapl_id.`.

  H5Gopen2() возвращает идентификатор группы, которая была открыта. Этот идентификатор группы должен быть освобожден function H5Gclose(), когда он больше не нужен, чтобы предотвратить утечку ресурсов.

  -------------------------------------------------------------------------
  function: H5Gopen2

  Цель: открывает существующую группу для изменения.  По завершении вызовите H5Gclose(), чтобы закрыть его и освободить ресурсы.

  Эта function позволяет пользователю пройти через список свойств группового доступа, чего не делает H5Gopen1().

  с: 1.8.0

  см.: H5Gcreate2()

  </details>

  **Реализация C:** [H5G.c:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5G.c&lang=ru#line-430)

  Источник: [H5G.c:414](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5G.c#L414) · [H5Gpublic.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L183)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_65899c92f536216c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gopen_async`](../../docs/core_catalog/bindings/document.lm2#L44464)

  ------------------------------------------------------------------------- function: H5Gopen_async

  **Результат:** Успех: группа ID
  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Gopen_async`](../../docs/core_catalog/bindings/document.lm2#L44464):**

  ```lm2
  document\hdf5\hdf5\H5Gopen_async(input_app_file input_app_func input_app_line input_loc_id input_name input_gapl_id input_es_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Назначение: Асинхронная версия H5Gopen2.

  </details>

  **Реализация C:** [H5G.c:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5G.c&lang=ru#line-455)

  Источник: [H5G.c:444](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5G.c#L444) · [H5Gpublic.h:222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L222)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_e5cd1fe9f7a9d38c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Grefresh`](../../docs/core_catalog/bindings/document.lm2#L42101)

  ------------------------------------------------------------------------- function: H5Grefresh

  **Результат:** Неотрицательный в случае успеха, отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Grefresh`](../../docs/core_catalog/bindings/document.lm2#L42101):**

  ```lm2
  document\hdf5\hdf5\H5Grefresh(input_group_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: обновляет все buffer, связанные с группой.

  </details>

  **Реализация C:** [H5G.c:994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5G.c&lang=ru#line-994)

  Источник: [H5G.c:984](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5G.c#L984) · [H5Gpublic.h:451](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L451)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_fc71a9a6dad0490d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gset_comment`](../../docs/core_catalog/bindings/document.lm2#L48330)

  ------------------------------------------------------------------------- H5Gset_comment() устанавливает комментарий для object, указанного \p loc_id, и имя для комментария. Любой ранее существовавший комментарий перезаписывается.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Gset_comment`](../../docs/core_catalog/bindings/document.lm2#L48330):**

  ```lm2
  document\hdf5\hdf5\H5Gset_comment(input_loc_id input_name input_comment)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  loc_id может указать любой object в файле. имя может быть одним из
  следующее:
  Имя object относительно `loc_id`. Абсолютное имя object, начиная с \c /, корневая группа файла. Точка (`.`), если `loc_id` полностью определяет object.

  Если `comment` — пустая string или null pointer, сообщение комментария удаляется из object.

  Комментарии должны представлять собой относительно короткие string ASCII с нулевым завершением.

  Комментарии могут быть прикреплены к любому object, имеющему заголовок object, например, к dataset, группам и именованным datatype, но не к символическим ссылкам.

  1.8.0 function устарела в этом выпуске.

  -------------------------------------------------------------------------
  function: H5Gset_comment

  Назначение: дает указанному object комментарий.  string COMMENT должна быть string с нулевым завершением.  object может иметь только один комментарий одновременно.  Передача NULL в качестве argument COMMENT приведет к удалению свойства комментария из object.

  Примечание. Устарело в пользу H5Oset_comment/H5Oset_comment_by_name.

  устарела: эта function устарела в пользу function H5Oset_comment().

  с: 1.0.0

  </details>

  **Реализация C:** [H5Gdeprec.c:701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gdeprec.c&lang=ru#line-701)

  Источник: [H5Gdeprec.c:686](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gdeprec.c#L686) · [H5Gpublic.h:891](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L891)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_fcec398c1fe8999e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Gunlink`](../../docs/core_catalog/bindings/document.lm2#L47405)

  ------------------------------------------------------------------------- H5Gunlink() удаляет object, указанный `name`, из группового графа и уменьшает счетчик ссылок для object, на который указывает `name`. Это действие устраняет любую связь между именем и object, на который указывает имя.

  **Результат:** \herr_t

  **Форма вызова [`H5Gunlink`](../../docs/core_catalog/bindings/document.lm2#L47405):**

  ```lm2
  document\hdf5\hdf5\H5Gunlink(input_loc_id input_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Заголовки object отслеживают, сколько жестких ссылок ссылаются на object; когда количество ссылок достигает нуля, object можно удалить из файла. Открытые object не удаляются до тех пор, пока все идентификаторы object не будут закрыты.

  Если количество ссылок достигает нуля, все файловое пространство, связанное с object, будет освобождено, т. е. идентифицировано в memory как свободное пространство. Если какой-либо идентификатор object открыт для object, пространство не будет освобождено до тех пор, пока идентификатор object не будет закрыт.

  Обратите внимание, что пространство, определенное как свободное, доступно для повторного использования только до тех пор, пока файл остается открытым; после закрытия файла библиотека HDF5 теряет свободное пространство. Дополнительную информацию см. в разделе «Управление свободным пространством» в `UG`.

  UG.

  1.8.0 function устарела в этом выпуске.

  -------------------------------------------------------------------------
  function: H5Gunlink

  Цель: Удаляет ссылку.  Новый API — H5Ldelete/H5Ldelete_by_idx.

  -------------------------------------------------------------------------

  устарела: эта function устарела в пользу function H5Ldelete().

  Внимание: будьте осторожны при перемещении групп, так как можно отобразить данные в файле, недоступном с помощью H5Gunlink(). См. `sec_group` в
  с: 1.0.0

  </details>

  **Реализация C:** [H5Gdeprec.c:598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Gdeprec.c&lang=ru#line-598)

  Источник: [H5Gdeprec.c:590](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gdeprec.c#L590) · [H5Gpublic.h:808](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Gpublic.h#L808)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_d4d48a7b6d8d5a70).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5garbage_collect`](../../docs/core_catalog/bindings/document.lm2#L58814)

  ------------------------------------------------------------------------- function: H5garbage_collect

  **Результат:** Успех: неотрицательный

  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5garbage_collect`](../../docs/core_catalog/bindings/document.lm2#L58814):**

  ```lm2
  document\hdf5\hdf5\H5garbage_collect()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: Проходит по всем процедурам garbage collection для библиотеки, которые должны освободить всю выделенную неиспользуемую memory.

  Вероятно, их следует регистрировать динамически в связанном списке вызываемых function, но сейчас их не так много, поэтому мы их жестко запрограммировали...

  </details>

  **Реализация C:** [H5.c:561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5.c&lang=ru#line-561)

  Источник: [H5.c:543](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5.c#L543) · [H5public.h:604](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5public.h#L604)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_8e9b650a1847a6a6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5get_free_list_sizes`](../../docs/core_catalog/bindings/document.lm2#L59093)

  H5get_free_list_sizes() получает текущий размер различных типов свободных списков, которые библиотека использует для управления memory. Размеры свободных списков можно установить с помощью H5set_free_list_limits(), а сбор мусора — с помощью H5garbage_collect(). Эти списки являются глобальными для всей библиотеки.

  **Результат:** \herr_t

  **Форма вызова [`H5get_free_list_sizes`](../../docs/core_catalog/bindings/document.lm2#L59093):**

  ```lm2
  document\hdf5\hdf5\H5get_free_list_sizes(input_reg_size input_arr_size input_blk_size input_fac_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: 1.10.7

  </details>

  **Реализация C:** [H5.c:639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5.c&lang=ru#line-639)

  Источник: [H5public.h:681](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5public.h#L681) · [H5public.h:699](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5public.h#L699)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_dd07cd05d21507bc).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5get_libversion`](../../docs/core_catalog/bindings/document.lm2#L59134)

  H5get_libversion() извлекает основной, дополнительный номера и номера версий версии библиотеки HDF5, связанной с приложением.

  **Результат:** \herr_t

  **Форма вызова [`H5get_libversion`](../../docs/core_catalog/bindings/document.lm2#L59134):**

  ```lm2
  document\hdf5\hdf5\H5get_libversion(input_majnum input_minnum input_relnum)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: 1.0.0

  </details>

  **Реализация C:** [H5.c:799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5.c&lang=ru#line-799)

  Источник: [H5public.h:700](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5public.h#L700) · [H5public.h:716](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5public.h#L716)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_74a0dee6520a9bcf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

### Имена и связи

| Аргументы | Назначение и использование |
| --- | --- |
| `loc_id`, `did`, `group_id` | Идентификатор открытого объекта HDF5. Loc_id задаёт объект, относительно которого разрешается имя; остальные идентификаторы выбирают файл, dataset, атрибут или группу напрямую. |
| `group_name`, `name`, `dst_name`, `src_name`, `obj_name`, `filename`, `new_name` | Имя объекта/атрибута или путь; src/dst и old/new различают исходное и новое имя. Имя задаётся относительно соответствующего loc_id. |
| `lapl_id`, `lcpl_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `op_data`, `udata` | Callback обхода/преобразования и передаваемое ему пользовательское состояние. Callback получает сведения о текущем объекте по своему контракту. |
| `idx_type`, `order`, `n`, `idx`, `linfo`, `buf`, `size`, `fields` | Вид индекса, порядок обхода и позиция n выбирают объект. Структура info или буфер заданной ёмкости получает его метаданные/имя; fields выбирает состав сведений. |

- [`document\hdf5\H5LDget_dset_dims`](../../docs/core_catalog/bindings/document.lm2#L53921)

  ------------------------------------------------------------------------ H5LDget_dset_dims() извлекает текущие размеры измерений для dataset `did` через parameter `cur_dims.`. Он вернет ошибку, если `cur_dims` равен NULL.

  **Результат:** \herr_t

  Успех: 0
  Неудача: отрицательное значение

  -------------------------------------------------------------------------

  **Форма вызова [`H5LDget_dset_dims`](../../docs/core_catalog/bindings/document.lm2#L53921):**

  ```lm2
  document\hdf5\hdf5\H5LDget_dset_dims(input_did input_cur_dims)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Пример:
  См. пример кода в H5LDget_dset_elmts() для использования этой процедуры.

  -------------------------------------------------------------------------
  function: H5LDget_dset_dims

  Цель: получить текущие размеры измерений для dataset.

  примечание: См. также:
  Примечание. function отслеживания dataset (используются с `sec_cltools_h5watch`):
  - H5LDget_dset_dims()
  - H5LDget_dset_elmts()
  - H5LDget_dset_type_size()

  , начиная с: 1.10.0).

  </details>

  **Реализация C:** [H5LD.c:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LD.c&lang=ru#line-572)

  Источник: [H5LD.c:561](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LD.c#L561) · [H5LDpublic.h:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LDpublic.h#L20)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_f1b3455e97ff3e1b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LDget_dset_elmts`](../../docs/core_catalog/bindings/document.lm2#L53739)

  --------------------------------------------------------- H5LDget_dset_dims() извлекает выбранные данные из dataset и сохраняет данные в parameter `buf.`. Разница между parameter `prev_dims` и cur_dims указывает размеры измерений данных, которые необходимо выбрать из dataset. Обратите внимание, что `cur_dims` должно иметь хотя бы одно измерение, размер которого больше соответствующего измерения в `prev_dims.`. Пользователи могут определить размер buf, умножив размер datatype dataset на количество выбранных элементов.

  **Результат:** \herr_t

  Успех: 0
  Неудача: отрицательное значение

  -------------------------------------------------------------------------

  **Форма вызова [`H5LDget_dset_elmts`](../../docs/core_catalog/bindings/document.lm2#L53739):**

  ```lm2
  document\hdf5\hdf5\H5LDget_dset_elmts(input_did input_prev_dims input_cur_dims input_fields input_buf)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если parameter `fields` равен NULL, эта процедура возвращает данные для выбранных элементов dataset. Если `fields` — это не NULL и dataset имеет составной datatype, `fields` — это string, содержащая список field, разделенных запятыми.
  Каждое имя в `fields` определяет field составного datatype, и эта процедура возвращает данные выбранных field для выбранных элементов dataset. Обратите внимание, что «,» — это разделитель для field составного datatype, а «.» — разделитель для вложенных field. Используйте обратную косую черту, чтобы экранировать символы в именах field, которые конфликтуют с этими двумя разделителями.

  Примеры:

  В первом примере `DSET1` представляет собой двумерный фрагментированный dataset с atomic type, определенным ниже:
  H5LDget_dset_elmts.c first_declare

  Следующий пример кода иллюстрирует чтение элементов данных, добавленных в dataset `DSET1`:
  H5LDget_dset_elmts.c first_reading.

  output buffer будет содержать элементы данных, выбранные из DSET1, следующим образом:
  H5LDget_dset_elmts.c first_output

  Во втором примере DSET2 представляет собой одномерный фрагментированный dataset с составным type, определенным ниже:
  H5LDget_dset_elmts.c second_declare

  Следующий пример кода иллюстрирует чтение элементов данных, добавленных к dataset `DSET2` с составным datatype.
  В этом примере выбираются только field 2: четвертое field `d` и подполе шестого field `s2.c`:
  H5LDget_dset_elmts.c second_reading.

  output buffer будет содержать данные для `d` и `s2.c`, выбранных из `DSET2`, следующим образом:
  H5LDget_dset_elmts.c second_output

  -------------------------------------------------------------------------
  function: H5LDget_dset_elmts

  Цель: получить выбранные данные из dataset.

  примечание: См. также:
  Примечание. function отслеживания dataset (используются с `sec_cltools_h5watch`):
  - H5LDget_dset_dims()
  - H5LDget_dset_elmts()
  - H5LDget_dset_type_size()

  , начиная с: 1.10.0).

  </details>

  **Реализация C:** [H5LD.c:604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LD.c&lang=ru#line-604)

  Источник: [H5LD.c:593](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LD.c#L593) · [H5LDpublic.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LDpublic.h#L86)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_ff10f95b601b2042).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LDget_dset_type_size`](../../docs/core_catalog/bindings/document.lm2#L47227)

  --------------------------------------------------------- H5LDget_dset_type_size() позволяет пользователю узнать размер datatype для dataset, связанного с `did.`.

  **Результат:** В случае успеха возвращает размер в byte datatype dataset. В противном случае возвращается 0.

  Успех: размер в byte datatype dataset.
  Ошибка: 0 (допустимые datatype никогда не имеют нулевого размера)

  -------------------------------------------------------------------------

  **Форма вызова [`H5LDget_dset_type_size`](../../docs/core_catalog/bindings/document.lm2#L47227):**

  ```lm2
  document\hdf5\hdf5\H5LDget_dset_type_size(input_did input_fields)
  ```

  <a id="worked-capi_9ba184745102a31f"></a>
  **Пример на LMX · `H5LDget_dset_type_size`**

  Соберём входные данные для `H5LDget_dset_type_size` в одном описании метода.

  ```lm2
  ReadH5LDgetDsetTypeSize:
      document\hdf5\hdf5\hid_t: did
      const_char_ptr: fields
      return: document\hdf5\hdf5\H5HL_DLL_size_t
      run:
          return: document\hdf5\hdf5\H5LDget_dset_type_size(did fields)
  ```

  При вызове `run` получим значение типа `H5HL_DLL_size_t`. Его можно передать следующему методу с таким же типом входа.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  --------------------------------------------------------- H5LDget_dset_type_size() позволяет пользователю узнать размер datatype для dataset, связанного с `did.`. Если parameter `fields` равен NULL, эта процедура просто возвращает размер datatype dataset. Если dataset имеет составной datatype, а `fields` не является NULL, эта процедура возвращает размер типа(ов) данных для выбранных field, указанных в `fields.`. Обратите внимание, что «,» — это разделитель для field составного datatype, а «.» (точка) — разделитель для вложенных field. Используйте обратную косую черту (\), чтобы экранировать символы в именах field, которые конфликтуют с этими двумя разделителями.

  Пример:
  См. пример кода в H5LDget_dset_elmts() для использования этой процедуры.

  -------------------------------------------------------------------------
  function: H5LDget_dset_type_size

  Цель: вернуть размер в byte datatype для dataset.

  примечание: См. также:
  Примечание. function отслеживания dataset (используются с `sec_cltools_h5watch`):
  - H5LDget_dset_dims()
  - H5LDget_dset_elmts()
  - H5LDget_dset_type_size()

  , начиная с: 1.10.0).

  </details>

  **Реализация C:** [H5LD.c:588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LD.c&lang=ru#line-588)

  Источник: [H5LD.c:577](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LD.c#L577) · [H5LDpublic.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LDpublic.h#L49)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_9ba184745102a31f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Lcopy`](../../docs/core_catalog/bindings/document.lm2#L49521)

  H5Lcopy() копирует ссылку, указанную `src_name`, из местоположения, указанного `src_loc_id`, в местоположение, указанное dst_loc_id. Новая копия ссылки создается с именем dst_name.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Lcopy`](../../docs/core_catalog/bindings/document.lm2#L49521):**

  ```lm2
  document\hdf5\hdf5\H5Lcopy(input_src_loc input_src_name input_dst_loc input_dst_name input_lcpl_id input_lapl_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если `dst_loc_id` является идентификатором файла, `dst_name` будет интерпретироваться относительно корневой группы этого файла.

  Новая ссылка создается со списками свойств создания и доступа, указанными `lcpl_id` и `lapl_id.`. Интерпретация lcpl_id ограничена способом, описанным в следующем параграфе.

  H5Lcopy() сохраняет время создания и цель исходной ссылки. Однако, поскольку ссылку можно переименовать, кодировка символов указывается в `lcpl_id`, а не в исходной ссылке. Другие свойства создания ссылки игнорируются.

  Если ссылка является программной ссылкой, также известной как символическая ссылка, ее цель интерпретируется относительно местоположения копии.

  Доступно несколько свойств, управляющих поведением H5Lcopy(). Эти свойства задаются в списках свойств создания и доступа к ссылкам, `lcpl_id` и `lapl_id` соответственно. Свойство, управляющее созданием отсутствующих промежуточных групп, устанавливается в списке свойств создания ссылок с помощью H5Pset_create_intermediate_group(); эта function игнорирует любые другие свойства в списке свойств создания ссылки. Свойства, управляющие кодировкой символов, обходом ссылок и префиксами внешних ссылок, задаются в списке свойств доступа к ссылке с помощью H5Pset_char_encoding(), H5Pset_nlinks(),  и H5Pset_elink_prefix().

  -------------------------------------------------------------------------
  function: H5Lcopy

  Цель: Создает идентичную копию ссылки с тем же временем создания и целью.  Новая ссылка может иметь другое имя и находиться в другом месте, чем исходная.

  примечание: H5Lcopy() не влияет на object, на который указывает ссылка.

  внимание: H5Lcopy() не может копировать жесткие ссылки между файлами, поскольку жесткая ссылка недействительна без целевого object; для копирования object из одного файла в другой см. H5Ocopy().

  см.: H5Ocopy()

  с: 1.8.0

  </details>

  **Реализация C:** [H5L.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=ru#line-193)

  Источник: [H5L.c:181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5L.c#L181) · [H5Lpublic.h:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L169)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_05a2c139ab695a5c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Lcreate_external`](../../docs/core_catalog/bindings/document.lm2#L43684)

  H5Lcreate_external() создает новую внешнюю ссылку. Внешняя ссылка — это мягкая ссылка на object в файле HDF5, отличном от местоположения ссылки, т. е. на внешний object.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Lcreate_external`](../../docs/core_catalog/bindings/document.lm2#L43684):**

  ```lm2
  document\hdf5\hdf5\H5Lcreate_external(input_file_name input_obj_name input_link_loc_id input_link_name input_lcpl_id input_lapl_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  file_name идентифицирует целевой файл, содержащий целевой object; `obj_name` указывает путь к целевому object в этом файле. `obj_name` должен быть абсолютным путем в file_name, т. е. он должен начинаться с корневой группы целевого файла, но он не интерпретируется до тех пор, пока приложение не попытается пройти по нему.

  link_loc_id и `link_name` указывают местоположение и имя новой ссылки соответственно. `link_name` интерпретируется относительно `link_loc_id.`. Если `link_name` начинается с \c /, то он интерпретируется как абсолютный путь в файле. Имя созданной ссылки будет последним элементом предоставленного пути. Предыдущие элементы пути используются для поиска родительской группы новой ссылки.

  lcpl_id — это список свойств создания ссылки, используемый при создании новой ссылки.

  lapl_id — это список свойств доступа к ссылке, используемый при переходе по новой ссылке. Обратите внимание, что внешний файл, открытый при прохождении внешней ссылки, всегда открывается с настройкой свойства степени слабого закрытия файла #H5F_CLOSE_WEAK (см. H5Pset_fclose_degree()); любая настройка свойства степени закрытия файла в `lapl_id` игнорируется.

  Внешняя ссылка ведет себя аналогично программной ссылке и, как и программная ссылка в файле HDF5, она может висеть: целевой файл и object не обязательно должны существовать в момент создания внешней ссылки.

  При обращении к внешней ссылке `link_name` библиотека будет искать целевой файл `file_name`, как описано ниже:

  - Если `file_name` является относительным путем, выполните следующие действия.
  выполнено:
  - Библиотека получит префикс(ы), установленные в переменной среды `HDF5_EXT_PREFIX`, и попытается добавить каждый префикс к `file_name`, чтобы сформировать новый `file_name.`.
  - Если новый `file_name` не существует или `HDF5_EXT_PREFIX` не установлен, библиотека получит префикс, установленный с помощью H5Pset_elink_prefix(), и добавит его к `file_name`, чтобы сформировать новый `file_name.`.
  - Если новый `file_name` не существует или префикс H5Pset_elink_prefix() не установлен, то получается путь к файлу, связанному с `link_loc_id`. Этот путь может быть абсолютным путем или текущим рабочим каталогом плюс относительный путь к этому файлу при его создании/открытии. Библиотека добавит этот путь к `file_name`, чтобы сформировать новый file_name.
  - Если новый `file_name` не существует, то библиотека будет искать `file_name` и соответственно вернет неудачу/успех.
  - Если `file_name` является абсолютным путем, библиотека сначала попытается найти `file_name.`. Если `file_name` не существует, из file_name удаляются пути к каталогам, чтобы сформировать новый file_name. Затем поиск нового `file_name` повторяет те же шаги, которые описаны выше для относительного пути. См. примеры ниже, иллюстрирующие, как target_file_name удаляется с образованием нового `file_name.`.

  Обратите внимание, что `file_name` считается абсолютным путем, если выполняется следующее условие:

  - В Unix первым символом `file_name` является косая черта (\c /).
  Например, рассмотрим `file_name` \c /tmp/A.h5.
  Если этот целевой файл не существует, новый `file_name` после удаления будет `A.h5.`.
  - Для Windows есть корпуса 6:
  -# `file_name` — абсолютный диск с абсолютным путем.
  Например, рассмотрим `file_name` \c /tmp/A.h5. Если этот целевой файл не существует, новый `file_name` после удаления будет `A.h5.`.
  -# `file_name` — абсолютный путь без указания имени диска. Например, рассмотрим `file_name` \c /tmp/A.h5.
  Если этот целевой файл не существует, новый `file_name` после удаления будет `A.h5.`.
  -# `file_name` — абсолютный диск с относительным путем.
  Например, рассмотрим `file_name` \c /tmp/A.h5. Если этот целевой файл не существует, новый `file_name` после удаления будет `tmp`\A.h5.
  -# `file_name` имеет format UNC (унифицированное соглашение об именах) и содержит имя сервера, имя общего ресурса и путь. Например, рассмотрим `file_name` \c /tmp/A.h5. Если этот целевой файл не существует, новый `file_name` после удаления будет `A.h5.`.
  -# `file_name` имеет длинный format UNC (унифицированное соглашение об именах) и содержит имя сервера, имя общего ресурса и путь. Например, рассмотрим `file_name` \c /tmp/A.h5. Если этот целевой файл не существует, новый `file_name` после удаления будет A.h5.
  -# `file_name` имеет format Long UNC (Uniform Naming Convention) с абсолютным диском и абсолютным путем. Например, рассмотрим `file_name` \c /tmp/A.h5. Если этот целевой файл не существует, новый `file_name` после удаления будет A.h5.

  Библиотека открывает целевой файл `file_name` со списком свойств доступа к файлу, который устанавливается с помощью H5Pset_elink_fapl() при доступе к внешней ссылке link_name. Если такой список свойств не задан, библиотека использует список свойств доступа к файлу, связанный с файлом `link_loc_id`, для открытия целевого файла.

  Если приложению требуется дополнительный контроль над flag доступа к файлам или списком свойств доступа к файлам, см. H5Pset_elink_cb(); эта function позволяет использовать callback внешней ссылки, как описано в H5L_elink_traverse_t().

  -------------------------------------------------------------------------
  function: H5Lcreate_external

  Цель: Создает внешнюю ссылку с LINK_NAME на OBJ_NAME.

  Внешние ссылки — это ссылки на object в других файлах HDF5.  Они разрешены для "dangle" как мягкие ссылки внутри файла.
  FILE_NAME — это имя файла, в котором содержится OBJ_NAME.  Если OBJ_NAME задан как имя относительного пути, путь будет относиться к корневой группе FILE_NAME.
  LINK_NAME , интерпретируемой относительно LINK_LOC_ID, которая представляет собой либо файл ID, либо группу ID.

  Внимание: настройка свойства степени закрытия файла (H5Pset_fclose_degree()) в списке свойств доступа к файлу внешней ссылки или в callback внешней ссылки будет игнорироваться. Файл, открытый посредством перехода по внешней ссылке, всегда открывается с настройкой свойства степени слабого закрытия файла #H5F_CLOSE_WEAK .

  см.: H5Lcreate_hard(), H5Lcreate_soft(), H5Lcreate_ud()

  начиная с: 1.8.0

  </details>

  **Реализация C:** [H5L.c:609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=ru#line-609)

  Источник: [H5L.c:591](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5L.c#L591) · [H5Lpublic.h:1287](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L1287)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_ac6afb9bbdba60c8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Lcreate_hard`](../../docs/core_catalog/bindings/document.lm2#L49473)

  H5Lcreate_hard() создает новую жесткую ссылку на уже существующий object в файле HDF5.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Lcreate_hard`](../../docs/core_catalog/bindings/document.lm2#L49473):**

  ```lm2
  document\hdf5\hdf5\H5Lcreate_hard(input_cur_loc input_cur_name input_dst_loc input_dst_name input_lcpl_id input_lapl_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  cur_loc и `cur_name` указывают соответственно местоположение и имя целевого object, т. е. object, на который указывает новая жесткая ссылка. `dst_loc` и `dst_name` определяют расположение и имя новой жесткой ссылки соответственно.

  cur_name и `dst_name` интерпретируются относительно `cur_loc` и `dst_loc` соответственно. Если имя начинается с \c /, оно будет интерпретироваться как абсолютный путь в файле.
  Имена созданных ссылок будут последним элементом каждого предоставленного пути. Предыдущие элементы в каждом пути используются для поиска родительских групп каждой новой ссылки. Если `cur_loc` и dst_loc находятся в одном и том же месте, макрос HDF5
  #H5L_SAME_LOC можно использовать для любого parameter (но не для обоих).

  lcpl_id и `lapl_id` — это списки свойств создания ссылок и доступа, связанные с новой ссылкой.

  -------------------------------------------------------------------------
  function: H5Lcreate_hard

  Цель: Создает жесткую ссылку от NEW_NAME до CUR_NAME.

  CUR_NAME , необходимо назвать существующий object.  CUR_NAME и NEW_NAME интерпретируются относительно CUR_LOC_ID и NEW_LOC_ID, которые являются либо file IDs, либо group IDs.

  Примечание. Жесткие и программные ссылки можно использовать только в том случае, если целевой object находится в текущем файле. Если желаемый целевой object находится в другом файле, чем в новой ссылке, внешнюю ссылку можно создать с помощью H5Lcreate_external().

  примечание: библиотека HDF5 ведет подсчет всех жестких ссылок, указывающих на object; если количество жестких ссылок достигнет нуля (0), object будет удален из файла. Создание новых жестких ссылок на object предотвратит его удаление, если будут удалены другие ссылки. Библиотека не ведет аналогичного подсчета программных ссылок, и они могут болтаться.

  Примечание. Новая ссылка может быть одной из многих, указывающих на этот object.

  с: 1.8.0

  </details>

  **Реализация C:** [H5L.c:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=ru#line-527)

  Источник: [H5L.c:513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5L.c#L513) · [H5Lpublic.h:229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L229)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_c20cd0e80899eac0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Lcreate_hard_async`](../../docs/core_catalog/bindings/document.lm2#L44375)

  ------------------------------------------------------------------------- function: H5Lcreate_hard_async

  **Результат:** Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Lcreate_hard_async`](../../docs/core_catalog/bindings/document.lm2#L44375):**

  ```lm2
  document\hdf5\hdf5\H5Lcreate_hard_async(input_app_file input_app_func input_app_line input_cur_loc_id input_cur_name input_new_loc_id input_new_name input_lcpl_id input_lapl_id input_es_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Назначение: Асинхронная версия H5Lcreate_hard.

  Примечание. Реализация этой подпрограммы отличается от других операций _async, поскольку для подпрограммы 'api_common' требуется указатель "real"
  H5VL_object_t , который обычно предоставляется loc_id, но здесь его нет.

  </details>

  **Реализация C:** [H5L.c:558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=ru#line-558)

  Источник: [H5L.c:543](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5L.c#L543) · [H5Lpublic.h:287](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L287)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_b9922a81279980a5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Lcreate_soft`](../../docs/core_catalog/bindings/document.lm2#L45564)

  H5Lcreate_soft() создает новую мягкую ссылку на object в файле HDF5.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Lcreate_soft`](../../docs/core_catalog/bindings/document.lm2#L45564):**

  ```lm2
  document\hdf5\hdf5\H5Lcreate_soft(input_link_target input_link_loc_id input_link_name input_lcpl_id input_lapl_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  link_target задаёт HDF5 path, содержащийся в soft link.
  Это может быть произвольный HDF5 path; он интерпретируется только при lookup.
  Path может быть абсолютным внутри файла или относительным к `link_loc_id.`

  link_loc_id и `link_name` задают location и name новой soft link.
  `link_name` интерпретируется как path относительно `link_loc_id` либо как
  absolute path, если начинается с \c /. Последний element path задаёт name
  созданной link. Предыдущие elements позволяют найти её parent group.

  Если `link_loc_id` — group identifier, object, на который указывает link_name,
  доступен как member этой group. Если link_loc_id — file identifier, object
  доступен как member root group файла.

  lcpl_id и `lapl_id` — property lists для создания новой link и доступа к ней.

  Например, если target_path — `.`/foo, `link_loc_id` задаёт ./x/y/bar,
  а name новой link — `new_link`, последующий запрос `.`/x/y/bar/new_link
  вернёт тот же object, который находится по `.`/foo.

  -------------------------------------------------------------------------
  Function:    H5Lcreate_soft

  Назначение: создаёт soft link от LINK_NAME к LINK_TARGET.

  LINK_TARGET может иметь произвольное значение. При lookup оно интерпретируется
  относительно group, содержащей последний component LINK_NAME.
  Например, при LINK_TARGET = `./foo` и LINK_NAME = `./x/y/bar` запрос
  `./x/y/bar` фактически ищет object по `./x/y/./foo`.

  примечание: H5Lcreate_soft() можно использовать только в том случае, если целевой object находится в текущем файле. Если желаемый целевой object находится в другом файле, чем новая ссылка, используйте H5Lcreate_external() для создания внешней ссылки.

  Примечание. Программные ссылки и внешние ссылки также называются символическими ссылками, поскольку они используют имя для указания на object; жесткие ссылки используют адрес object в файле.

  Примечание. В отличие от жестких ссылок, мягкая ссылка в файле HDF5 может висеть, то есть целевой object не обязательно должен существовать на момент создания ссылки.

  Примечание. Библиотека HDF5 не ведет подсчет программных ссылок, в отличие от жестких ссылок.

  Примечание. Новая ссылка может быть одной из многих, указывающих на этот object.

  см.: H5Lcreate_hard(), H5Lcreate_external()

  начиная с: 1.8.0

  </details>

  **Реализация C:** [H5L.c:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=ru#line-361)

  Источник: [H5L.c:345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5L.c#L345) · [H5Lpublic.h:294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L294)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_88011dab14873498).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Lcreate_soft_async`](../../docs/core_catalog/bindings/document.lm2#L43743)

  ------------------------------------------------------------------------- function: H5Lcreate_soft_async

  **Результат:** Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Lcreate_soft_async`](../../docs/core_catalog/bindings/document.lm2#L43743):**

  ```lm2
  document\hdf5\hdf5\H5Lcreate_soft_async(input_app_file input_app_func input_app_line input_link_target input_link_loc_id input_link_name input_lcpl_id input_lapl_id input_es_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Назначение: Асинхронная версия H5Lcreate_soft.

  </details>

  **Реализация C:** [H5L.c:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=ru#line-386)

  Источник: [H5L.c:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5L.c#L376) · [H5Lpublic.h:366](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L366)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_07306dd8e533ae74).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Lcreate_ud`](../../docs/core_catalog/bindings/document.lm2#L47601)

  H5Lcreate_ud() создает ссылку пользовательского type `link_type` с именем `link_name` в месте, указанном в `link_loc_id`, с указанными пользователем данными `udata.`.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Lcreate_ud`](../../docs/core_catalog/bindings/document.lm2#L47601):**

  ```lm2
  document\hdf5\hdf5\H5Lcreate_ud(input_link_loc_id input_link_name input_link_type input_udata input_udata_size input_lcpl_id input_lapl_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  link_name интерпретируется относительно `link_loc_id.`. Если link_name начинается с \c /, то он будет интерпретироваться как абсолютный путь в файле. Имя созданной ссылки будет последним элементом предоставленного пути. Предыдущие элементы пути используются для поиска родительской группы новой ссылки.

  Допустимые значения для class новой ссылки, `link_type`, включают #H5L_TYPE_EXTERNAL и любые определяемые пользователем class ссылок, зарегистрированные в библиотеке. См. H5Lregister() для получения дополнительной информации.

  format информации, на которую указывает `udata`, определяется пользователем. `udata_size` определяет размер buffer `udata`.
  udata может быть NULL, если `udata_size` равен нулю (0).

  Списки свойств, заданные `lcpl_id` и `lapl_id`, определяют свойства, используемые для создания ссылки и доступа к ней.

  -------------------------------------------------------------------------
  function: H5Lcreate_ud

  Цель: Создает определяемую пользователем ссылку type LINK_TYPE с именем LINK_NAME с указанными пользователем данными UDATA.

  format информации, на которую указывает UDATA, определяется пользователем. UDATA_SIZE содержит размер этого buffer.

  LINK_NAME интерпретируется относительно LINK_LOC_ID.

  Список свойств, указанный LCPL_ID, содержит свойства, используемые для создания ссылки.

  class новой ссылки уже должен быть зарегистрирован в библиотеке.

  Примечание. type внешней ссылки #H5L_TYPE_EXTERNAL, включенный в дистрибутив библиотеки HDF5, реализован как определяемый пользователем type ссылки. Частично это было сделано для того, чтобы обеспечить модель для реализации других пользовательских ссылок.

  с: 1.8.0

  </details>

  **Реализация C:** [H5L.c:712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=ru#line-712)

  Источник: [H5L.c:690](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5L.c#L690) · [H5Lpublic.h:1173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L1173)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_9a0885579b89c095).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ldelete`](../../docs/core_catalog/bindings/document.lm2#L49303)

  H5Ldelete() удаляет ссылку, указанную `name`, из местоположения loc_id.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Ldelete`](../../docs/core_catalog/bindings/document.lm2#L49303):**

  ```lm2
  document\hdf5\hdf5\H5Ldelete(input_loc_id input_name input_lapl_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если удаляемая ссылка является жесткой, H5Ldelete() также уменьшает reference count для object, на который указывает имя.
  Если в этой группе нет дублирующей жесткой ссылки, это действие удаляет object, на который указывает имя, из группы, в которой он ранее содержался.

  Заголовки object отслеживают, сколько жестких ссылок ссылаются на object; когда счетчик жестких ссылок, также называемый reference count, достигает нуля, object можно удалить из файла. Затем связанное файловое пространство будет освобождено, т. е. будет идентифицировано в memory как свободное пространство. Открытые object не удаляются до тех пор, пока все идентификаторы object не будут закрыты.

  -------------------------------------------------------------------------
  function: H5Ldelete

  Цель: Удаляет указанный NAME из графа группы и уменьшает количество ссылок для object, на который указывает NAME. Если количество ссылок достигает нуля, то все файловое пространство, связанное с object, будет освобождено (но если object открыт, то освобождение файлового пространства откладывается до тех пор, пока все handle object не будут закрыты).

  внимание: соблюдайте осторожность при использовании H5Ldelete(); если удаляемая ссылка находится на единственном пути, ведущем к object HDF5, этот object может стать постоянно недоступным в файле.

  см.: H5Lcreate_hard(), H5Lcreate_soft(), H5Lcreate_external()

  начиная с: 1.8.0

  </details>

  **Реализация C:** [H5L.c:821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=ru#line-821)

  Источник: [H5L.c:806](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5L.c#L806) · [H5Lpublic.h:373](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L373)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_69ae61df8f3941d4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ldelete_async`](../../docs/core_catalog/bindings/document.lm2#L44492)

  ------------------------------------------------------------------------- function: H5Ldelete_async

  **Результат:** Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Ldelete_async`](../../docs/core_catalog/bindings/document.lm2#L44492):**

  ```lm2
  document\hdf5\hdf5\H5Ldelete_async(input_app_file input_app_func input_app_line input_loc_id input_name input_lapl_id input_es_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: асинхронная версия H5Ldelete.

  </details>

  **Реализация C:** [H5L.c:845](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=ru#line-845)

  Источник: [H5L.c:835](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5L.c#L835) · [H5Lpublic.h:416](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L416)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_99a79fc249956b7f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ldelete_by_idx`](../../docs/core_catalog/bindings/document.lm2#L47835)

  H5Ldelete_by_idx() удаляет \Emph{n}-ю ссылку в группе в соответствии с указанным порядком `order` в указанном index index.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Ldelete_by_idx`](../../docs/core_catalog/bindings/document.lm2#L47835):**

  ```lm2
  document\hdf5\hdf5\H5Ldelete_by_idx(input_loc_id input_group_name input_idx_type input_order input_n input_lapl_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если `loc_id` указывает группу, в которой находится ссылка, group_name может быть точкой (`.`).

  -------------------------------------------------------------------------
  function: H5Ldelete_by_idx

  Цель: Удаляет указанную ссылку из группового графа и уменьшает количество ссылок для object, на который она указывает, в соответствии с порядком внутри index.

  Если количество ссылок достигает нуля, то все файловое пространство, связанное с object, будет освобождено (но если object открыт, то освобождение файлового пространства откладывается до тех пор, пока все handle object не будут закрыты).

  см.: H5Ldelete()

  с: 1.8.0

  </details>

  **Реализация C:** [H5L.c:940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=ru#line-940)

  Источник: [H5L.c:923](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5L.c#L923) · [H5Lpublic.h:421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L421)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_253bec5f064a7e8a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ldelete_by_idx_async`](../../docs/core_catalog/bindings/document.lm2#L43892)

  ------------------------------------------------------------------------- function: H5Ldelete_by_idx_async

  **Результат:** Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Ldelete_by_idx_async`](../../docs/core_catalog/bindings/document.lm2#L43892):**

  ```lm2
  document\hdf5\hdf5\H5Ldelete_by_idx_async(input_app_file input_app_func input_app_line input_loc_id input_group_name input_idx_type input_order input_n input_lapl_id input_es_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Назначение: Асинхронная версия H5Ldelete_by_idx.

  </details>

  **Реализация C:** [H5L.c:965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=ru#line-965)

  Источник: [H5L.c:955](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5L.c#L955) · [H5Lpublic.h:455](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L455)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_7e1bcd82fcdcad57).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Lexists`](../../docs/core_catalog/bindings/document.lm2#L49321)

  H5Lexists() позволяет приложению определить, существует ли имя ссылки \p в месте, указанном `loc_id.`. Ссылка может быть любого type; проверяется только наличие ссылки с таким именем.

  **Результат:** \herr_t

  Успех: правда/ложь/FAIL

  -------------------------------------------------------------------------

  **Форма вызова [`H5Lexists`](../../docs/core_catalog/bindings/document.lm2#L49321):**

  ```lm2
  document\hdf5\hdf5\H5Lexists(input_loc_id input_name input_lapl_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обратите внимание, что H5Lexists() проверяет только существование целевой ссылки. Если имя включает относительный или абсолютный путь к целевой ссылке, необходимо проверить промежуточные шаги на пути, прежде чем можно будет безопасно проверить существование целевой ссылки. Если путь не проверен и промежуточный элемент пути не существует, H5Lexists() завершится ошибкой. Пример в следующем абзаце иллюстрирует один из пошаговых method проверки существования ссылки с относительным или абсолютным путем.

  {Пример:} Выполните следующие действия, чтобы проверить существование ссылки `datasetD` в группе `group` group1/group2/softlink_to_group3/, где `group1` является member группы, указанной `loc_id`:

  1. . Сначала используйте H5Lexists(), чтобы убедиться, что `group1` существует.
  2. Если `group1` существует, снова используйте H5Lexists(), на этот раз с именем `group1`/group2, чтобы убедиться, что `group2` существует.
  3. Если `group2` существует, используйте H5Lexists() с именем, установленным в group1/group2/softlink_to_group3, чтобы убедиться, что softlink_to_group3 существует.
  4. Если `softlink_to_group3` существует, теперь вы можете безопасно использовать H5Lexists() с `name`, установленным в group1/group2/softlink_to_group3/datasetD , чтобы убедиться, что целевая ссылка `datasetD` существует.

  Если для проверяемой ссылки указан абсолютный путь, следует использовать тот же подход, но начиная с первой ссылки в корневой группе файла. Например, если бы `datasetD` находился в /group1/group2/softlink_to_group3, при первом вызове H5Lexists() имя было бы установлено в \c /group1.

  Обратите внимание, что это схематично и не включает в себя все необходимые детали. Например, в зависимости от обстоятельств вам может потребоваться проверить, что промежуточная ссылка указывает на группу, а мягкая ссылка указывает на существующую цель.

  {H5Lexists(file, "/", lapl)} возвращает положительное значение.
  В версии HDF5 1.8  эта function возвращает 0.</li>
  <li>. Пусть `root` обозначает действительный идентификатор группы HDF5, который относится к корневой группе файла HDF5, и пусть `lapl` обозначает действительный идентификатор списка свойств доступа по ссылке. Вызов H5Lexists() с argument c root, \c "/" и `lapl` возвращает положительное значение; другими словами, \TText{H5Lexists(root, "/", lapl)} возвращает положительное значение. В версии HDF5 1.8  эта function возвращает 0.</li>
  </ol>
  . Обратите внимание, что function принимает имена ссылок и пути. Это потенциально может ввести в заблуждение вызывающих абонентов, и мы планируем разделить функциональность для имен ссылок и имен путей в будущем выпуске.

  1.10.0 Поведение function изменено в этом выпуске. (Смотрите примечание.)

  -------------------------------------------------------------------------
  function: H5Lexists

  Цель: Проверяет, существует ли ссылка с заданным именем в группе.

  Примечание. Поведение H5Lexists() было изменено в выпуске 1.10 в случае, когда корневая группа \c "/" является именем ссылки. Это изменение описано ниже:
  <ol>
  <li>Пусть `file` обозначает действительный идентификатор файла HDF5, а `lapl` обозначает действительный идентификатор списка свойств доступа по ссылке. Вызов H5Lexists() с argument `file`, \c "/" и `lapl` возвращает положительное значение; другими словами,
  внимание: H5Lexists() проверяет наличие только последнего элемента в относительном или абсолютном пути; он не проверяет никакие другие элементы пути. Таким образом, function завершится ошибкой, если существуют оба следующих условия:
  - `name` не является локальным для группы, указанной `loc_id`, или, если `loc_id` не является идентификатором группы, `name` не является локальным для корневой группы.
  - Никакого элемента относительного пути или абсолютного пути в имени, кроме целевой ссылки, не существует.

  с: 1.8.0

  </details>

  **Реализация C:** [H5L.c:1173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=ru#line-1173)

  Источник: [H5L.c:1163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5L.c#L1163) · [H5Lpublic.h:574](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L574)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_1c2b9b326d383d50).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Lexists_async`](../../docs/core_catalog/bindings/document.lm2#L44717)

  ------------------------------------------------------------------------- function: H5Lexists_async

  **Результат:** Успех: правда/ложь/FAIL

  --------------------------------------------------------------------------

  **Форма вызова [`H5Lexists_async`](../../docs/core_catalog/bindings/document.lm2#L44717):**

  ```lm2
  document\hdf5\hdf5\H5Lexists_async(input_app_file input_app_func input_app_line input_loc_id input_name input_exists input_lapl_id input_es_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: Асинхронная версия H5Lexists.

  </details>

  **Реализация C:** [H5L.c:1201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=ru#line-1201)

  Источник: [H5L.c:1192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5L.c#L1192) · [H5Lpublic.h:666](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L666)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_ce345af8508bb865).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Lget_info1`](../../docs/core_catalog/bindings/document.lm2#L50117)

  H5Lget_info1() возвращает информацию об указанной ссылке через argument `linfo`.

  **Результат:** \herr_t

  **Форма вызова [`H5Lget_info1`](../../docs/core_catalog/bindings/document.lm2#L50117):**

  ```lm2
  document\hdf5\hdf5\H5Lget_info1(input_loc_id input_name input_linfo input_lapl_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Идентификатор местоположения `loc_id` указывает местоположение ссылки. Имя ссылки `name`, интерпретируемое относительно `loc_id`, указывает запрашиваемую ссылку.

  lapl_id — это список свойств доступа к ссылке, связанный со ссылкой `name.`. В общем случае, когда свойства доступа к ссылке по умолчанию приемлемы, их можно передать как #H5P_DEFAULT.
  Примером ситуации, когда требуется список свойств доступа к ссылке, отличный от заданного по умолчанию, является ситуация, когда ссылка является внешней ссылкой; для внешней ссылки может потребоваться установка префикса ссылки в списке свойств доступа к ссылке (см. H5Pset_elink_prefix()).

  H5Lget_info1()  возвращает информацию об имени в structure данных H5L_info1_t, которая описана ниже и определена в H5Lpublic.h. Эта structure возвращается в buffer `linfo.` this H5L_info1_t_snip. В приведенной выше structure type указывает class ссылки. Допустимые значения включают следующее:
  \link_types Если были зарегистрированы определяемые пользователем ссылки, будут дополнительные допустимые значения.

  corder указывает позицию порядка создания ссылки, а corder_valid указывает, является ли значение в `corder` допустимым.

  Если `corder_valid` равен `true`, известно, что значение в `corder` допустимо; если `corder_valid` равен `false`, значение в `corder` считается недействительным;

  Corder начинается с нуля (0) и увеличивается на единицу (1) по мере создания новых ссылок. Но записи с более высоким номером не корректируются при удалении ссылки с меньшим номером; позиция в порядке создания удаленной ссылки просто остается вакантной. В таких ситуациях значение `corder` для последней созданной ссылки будет больше, чем количество оставшихся в группе ссылок.

  cset определяет набор символов, в котором закодировано имя ссылки. Допустимые значения включают следующее:

  Это значение устанавливается с помощью #H5Pset_char_encoding.

  адрес и `val_size` возвращаются для жестких и символических ссылок соответственно. Символические ссылки включают в себя программные и внешние ссылки, а также некоторые определяемые пользователем ссылки.

  Если ссылка является жесткой, `address` указывает адрес файла, на который указывает ссылка.

  Если ссылка является символической, `val_size` будет длиной значения ссылки, например, длиной имени пути HDF5 с нулевым завершающим элементом.

  1.12.0 function устарела.
  В этом выпуске добавлена подпрограмма 1.8.2 Fortran.
  В этом выпуске изменен синтаксис подпрограммы 1.8.4 Fortran.

  устарела: Начиная с HDF5-1.12 , эта function устарела в пользу function H5Lget_info2() или макроса H5Lget_info().

  с: 1.8.0

  </details>

  **Реализация C:** [H5Ldeprec.c:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ldeprec.c&lang=ru#line-304)

  Источник: [H5Lpublic.h:1476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L1476) · [H5Lpublic.h:1553](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L1553)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_64fc051e3205664f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Lget_info2`](../../docs/core_catalog/bindings/document.lm2#L50136)

  H5Lget_info2() возвращает информацию об указанной ссылке через argument `linfo`.

  **Результат:** \herr_t

  **Форма вызова [`H5Lget_info2`](../../docs/core_catalog/bindings/document.lm2#L50136):**

  ```lm2
  document\hdf5\hdf5\H5Lget_info2(input_loc_id input_name input_linfo input_lapl_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Идентификатор местоположения `loc_id` указывает местоположение ссылки. Имя ссылки `name`, интерпретируемое относительно `loc_id`, указывает запрашиваемую ссылку.

  lapl_id — это список свойств доступа к ссылке, связанный с именем ссылки. В общем случае, когда свойства доступа по ссылке по умолчанию приемлемы, их можно передать как #H5P_DEFAULT. Примером ситуации, когда требуется список свойств доступа к ссылке, отличный от заданного по умолчанию, является ситуация, когда ссылка является внешней ссылкой; для внешней ссылки может потребоваться установка префикса ссылки в списке свойств доступа к ссылке (см. H5Pset_elink_prefix()).

  H5Lget_info2()  возвращает информацию об имени в structure данных H5L_info2_t, которая описана ниже и определена в H5Lpublic.h.
  Эта structure возвращается в buffer `linfo.` this H5L_info2_t_snip В приведенной выше structure `type` указывает class ссылки. Допустимые значения включают следующее:
  \link_types Если были зарегистрированы определяемые пользователем ссылки, будут дополнительные допустимые значения.

  corder указывает позицию порядка создания ссылки, а corder_valid указывает, является ли значение в corder допустимым.

  Если `corder_valid` равен `true`, известно, что значение в `corder` допустимо; если `corder_valid` равен `false`, значение в `corder` считается недействительным; `corder` начинается с нуля (0) и увеличивается на единицу (1) по мере создания новых ссылок. Но записи с более высоким номером не корректируются при удалении ссылки с меньшим номером; позиция в порядке создания удаленной ссылки просто остается вакантной. В таких ситуациях значение `corder` для последней созданной ссылки будет больше, чем количество оставшихся в группе ссылок.

  cset определяет набор символов, в котором закодировано имя ссылки. Допустимые значения включают следующее:

  Это значение устанавливается с помощью #H5Pset_char_encoding.

  token — это местоположение, на которое указывает жесткая ссылка, а val_size — это размер мягкой ссылки или определяемое пользователем значение ссылки.
  H5O_token_t используется в слое VOL. Он определен в H5public.h.
  как:
  H5public.h H5O_token_t_snip

  Если ссылка является символической ссылкой, `val_size` будет длиной значения ссылки, например, длиной имени пути HDF5 с нулевым завершающим элементом.

  с: 1.12.0

  </details>

  **Реализация C:** [H5L.c:1242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=ru#line-1242)

  Источник: [H5Lpublic.h:671](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L671) · [H5Lpublic.h:739](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L739)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_d3e2bb04fe89a573).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Lget_info_by_idx1`](../../docs/core_catalog/bindings/document.lm2#L47959)

  H5Lget_info_by_idx1() возвращает метаданные для ссылки в группе согласно указанному field или index и указанному порядку.

  **Результат:** \herr_t

  **Форма вызова [`H5Lget_info_by_idx1`](../../docs/core_catalog/bindings/document.lm2#L47959):**

  ```lm2
  document\hdf5\hdf5\H5Lget_info_by_idx1(input_loc_id input_group_name input_idx_type input_order input_n input_linfo input_lapl_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Ссылка, по которой должна быть возвращена информация, определяется \p idx_type, `order`,  и `n` следующим образом:

  - `idx_type` указывает field, по которому упорядочиваются ссылки в \p group_name. Ссылки могут быть проиндексированы в этом field, и в этом случае операции по поиску конкретных ссылок, скорее всего, будут выполняться быстрее.
  - `order` определяет порядок, в котором ссылки должны использоваться для целей этой function.
  - `n` определяет положение ссылки на тему. Обратите внимание, что этот счетчик отсчитывается от нуля; 0 (ноль) указывает, что function вернет значение первой ссылки; если `n` равен 5, function вернет значение шестой ссылки; и т. д.

  Например, предположим, что `idx_type`, `order`,  и `n` являются
  #H5_INDEX_NAME, #H5_ITER_DEC и 5 соответственно. #H5_INDEX_NAME указывает, что доступ к ссылкам осуществляется в лексикографическом порядке по их именам. #H5_ITER_DEC указывает, что список будет просматриваться в обратном порядке или в порядке уменьшения. А 5 указывает, что этот вызов function вернет метаданные для 6-й ссылки (`n` + 1)  с конца.

  См. H5Literate1() для списка допустимых значений и дальнейшего обсуждения `idx_type` и `order.`.

  Если `loc_id` указывает группу, в которой находится ссылка, group_name может быть точкой (`.`).

  1.12.0 Function была переименована в H5Lget_index_by_idx1() и устарела.
  В этом выпуске изменен синтаксис подпрограммы 1.8.4 Fortran.
  В этом выпуске добавлена подпрограмма 1.8.2 Fortran.

  устарела: Начиная с HDF5-1.12 , эта function устарела в пользу function H5Lget_info_by_idx2() и макроса H5Lget_info_by_idx().

  с: 1.8.0

  </details>

  **Реализация C:** [H5Ldeprec.c:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ldeprec.c&lang=ru#line-388)

  Источник: [H5Lpublic.h:1554](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L1554) · [H5Lpublic.h:1612](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L1612)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_2e123d6e081e81cf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Lget_info_by_idx2`](../../docs/core_catalog/bindings/document.lm2#L47985)

  H5Lget_info_by_idx2() возвращает метаданные для ссылки в группе согласно указанному field или index и указанному порядку. Ссылка, по которой должна быть возвращена информация, определяется \p idx_type, `order`,  и `n` следующим образом:

  **Результат:** \herr_t

  **Форма вызова [`H5Lget_info_by_idx2`](../../docs/core_catalog/bindings/document.lm2#L47985):**

  ```lm2
  document\hdf5\hdf5\H5Lget_info_by_idx2(input_loc_id input_group_name input_idx_type input_order input_n input_linfo input_lapl_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  - `idx_type` указывает field, по которому упорядочиваются ссылки в \p group_name. Ссылки могут быть проиндексированы в этом field, и в этом случае операции по поиску конкретных ссылок, скорее всего, будут выполняться быстрее.
  - `order` определяет порядок, в котором ссылки должны использоваться для целей этой function.
  - `n` определяет положение ссылки на тему. Обратите внимание, что этот счетчик отсчитывается от нуля; 0 (ноль) указывает, что function вернет значение первой ссылки; если `n` равен 5, function вернет значение шестой ссылки; и т. д.

  Например, предположим, что `idx_type`, `order`,  и `n` являются
  #H5_INDEX_NAME, #H5_ITER_DEC и 5 соответственно. #H5_INDEX_NAME указывает, что доступ к ссылкам осуществляется в лексикографическом порядке по их именам. #H5_ITER_DEC указывает, что список будет просматриваться в обратном порядке или в порядке уменьшения. А 5 указывает, что этот вызов function вернет метаданные для 6-й ссылки (`n` + 1)  с конца.

  См. H5Literate2() для получения списка допустимых значений и дальнейшего обсуждения `idx_type` и `order.`.

  Если `loc_id` указывает группу, в которой находится ссылка, group_name может быть точкой (`.`).

  с: 1.12.0

  см.: H5Lget_info2()

  </details>

  **Реализация C:** [H5L.c:1294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=ru#line-1294)

  Источник: [H5Lpublic.h:740](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L740) · [H5Lpublic.h:791](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L791)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_8c748d0faaa290de).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Lget_name_by_idx`](../../docs/core_catalog/bindings/document.lm2#L48146)

  H5Lget_name_by_idx() извлекает имя \Emph{n}-й ссылки в группе в соответствии с указанным порядком `order` в указанном field или index `idx_type.`.

  **Результат:** Возвращает размер имени ссылки в случае успеха; в противном случае возвращает отрицательное значение.

  **Форма вызова [`H5Lget_name_by_idx`](../../docs/core_catalog/bindings/document.lm2#L48146):**

  ```lm2
  document\hdf5\hdf5\H5Lget_name_by_idx(input_loc_id input_group_name input_idx_type input_order input_n input_name input_size input_lapl_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  idx_type указывает используемый index. Допустимые значения включают следующее:

  order определяет порядок, в котором object проверяются по index, указанному в `idx_type.`. Допустимые значения включают
  следующее:

  Если `loc_id` указывает группу, в которой находится ссылка, group_name может быть точкой (`.`).

  \details_namelen{ссылка,H5Lget_name_by_idx}

  Примечание. Обратите внимание: чтобы указанный index соответствовал index порядка создания, для `order` должно быть установлено значение #H5_ITER_INC или
  #H5_ITER_DEC при вызове H5Lget_name_by_idx(). \note index `n`, передаваемый в H5Lget_name_by_idx(), является index ссылки в таблице ссылок, отсортированной в соответствии с `order` и `idx_type.`. Если порядок
  #H5_ITER_NATIVE, то таблица ссылок не сортируется и не имеет значения, что такое `idx_type`. Указание #H5_ITER_NATIVE не гарантирует какой-либо конкретный порядок, а только то, что он остается согласованным.

  с: 1.8.0

  </details>

  **Реализация C:** [H5L.c:1480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=ru#line-1480)

  Источник: [H5Lpublic.h:793](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L793) · [H5Lpublic.h:841](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L841)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_9ce6a36ad0305f85).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Lget_val`](../../docs/core_catalog/bindings/document.lm2#L50267)

  H5Lget_val() возвращает значение ссылки `name.` Для символических ссылок это путь, на который указывает ссылка, включая нулевой знак завершения. Для внешних и определяемых пользователем ссылок это buffer ссылок.

  **Результат:** \herr_t

  **Форма вызова [`H5Lget_val`](../../docs/core_catalog/bindings/document.lm2#L50267):**

  ```lm2
  document\hdf5\hdf5\H5Lget_val(input_loc_id input_name input_buf input_size input_lapl_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  size — это размер `buf`, который должен соответствовать размеру возвращаемого значения ссылки. Это значение размера можно определить с помощью вызова H5Lget_info(); оно возвращается в field `val_size` файла `H5L_info_t` `struct.`

  . Если `size` меньше размера возвращаемого значения, то string, хранящаяся в `buf`, будет усечена до `size` byte. Для мягких ссылок это означает, что значение не будет завершаться нулем.

  В случае внешних ссылок имена целевого файла и object извлекаются из `buf` путем вызова H5Lunpack_elink_val().

  class ссылки `name` можно определить с помощью вызова H5Lget_info().

  lapl_id . Указывает список свойств доступа к ссылке, связанный со ссылкой. `name.`. В общем случае, когда свойства доступа к ссылке по умолчанию приемлемы, их можно передать как #H5P_DEFAULT. Примером ситуации, когда требуется список свойств доступа к ссылке, отличный от заданного по умолчанию, является ситуация, когда ссылка является внешней ссылкой; для внешней ссылки может потребоваться установка префикса ссылки в списке свойств доступа к ссылке (см. H5Pset_elink_prefix()).

  Эту function следует использовать только после вызова H5Lget_info() для проверки того, что `name` является символической ссылкой. Это можно определить по field `link_type` структуры `H5L_info_t`.

  Примечание. Эта function завершится ошибкой, если она будет вызвана по жесткой ссылке.

  см.: H5Lget_val_by_idx()

  с: 1.8.0

  </details>

  **Реализация C:** [H5L.c:1014](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=ru#line-1014)

  Источник: [H5Lpublic.h:462](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L462) · [H5Lpublic.h:515](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L515)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_10a142a85c9fcb6b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Lget_val_by_idx`](../../docs/core_catalog/bindings/document.lm2#L48119)

  H5Lget_val_by_idx() извлекает значение \Emph{n}-й ссылки в группе в соответствии с указанным порядком `order` в index `index.`.

  **Результат:** \herr_t

  **Форма вызова [`H5Lget_val_by_idx`](../../docs/core_catalog/bindings/document.lm2#L48119):**

  ```lm2
  document\hdf5\hdf5\H5Lget_val_by_idx(input_loc_id input_group_name input_idx_type input_order input_n input_buf input_size input_lapl_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Для программных ссылок значением является путь HDF5.

  Для внешних ссылок это составное значение, содержащее информацию об имени файла и пути; чтобы использовать эту информацию о внешней ссылке, ее сначала необходимо декодировать с помощью H5Lunpack_elink_val().

  Для пользовательских ссылок это значение будет описано в определении type пользовательской ссылки.

  loc_id указывает идентификатор местоположения группы, указанной `group_name.`

  group_name  указывает группу, в которой существует ссылка. Если loc_id уже указывает группу, в которой существует ссылка, group_name должна быть точкой (`.`).

  Размер link_val в byte указан в `size.`. Значение размера можно определить посредством вызова H5Lget_info_by_idx(); он возвращается в field `val_size` структуры `H5L_info_t`. Если размер меньше размера возвращаемого значения, то string, хранящаяся в link_val, будет усечена до размера в byte. Для мягких ссылок это означает, что значение не будет завершаться нулем.

  Если type ссылки неизвестен или неопределенен, H5Lget_val_by_idx() следует вызывать только после того, как type был определен посредством вызова H5Lget_info_by_idx().

  Примечание. Эта function завершится ошибкой, если она будет вызвана по жесткой ссылке.

  см.: H5Lget_val()

  с: 1.8.0

  </details>

  **Реализация C:** [H5L.c:1071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=ru#line-1071)

  Источник: [H5Lpublic.h:516](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L516) · [H5Lpublic.h:571](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L571)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_9bf18b32bad06ab3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Lis_registered`](../../docs/core_catalog/bindings/document.lm2#L40379)

  H5Lis_registered() проверяет, зарегистрирован ли в данный момент пользовательский class ссылки либо библиотекой HDF5, либо пользователем с помощью H5Lregister().

  **Результат:** \htri_t

  true, если class ссылки зарегистрирован; false, если он не зарегистрирован FAIL в случае ошибки (если class не является допустимым class UD ID).

  -------------------------------------------------------------------------

  **Форма вызова [`H5Lis_registered`](../../docs/core_catalog/bindings/document.lm2#L40379):**

  ```lm2
  document\hdf5\hdf5\H5Lis_registered(input_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5Lis_registered

  Цель: Проверяет, зарегистрирован или нет определенный пользователем class связи.

  Примечание. class ссылок должен быть зарегистрирован для создания новых ссылок этого type или для перемещения по существующим ссылкам этого type.

  с: 1.8.0

  </details>

  **Реализация C:** [H5L.c:1443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=ru#line-1443)

  Источник: [H5L.c:1430](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5L.c#L1430) · [H5Lpublic.h:1220](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L1220)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_db7806935c35e4b2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Literate1`](../../docs/core_catalog/bindings/document.lm2#L47104)

  \op_data H5Literate1() перебирает ссылки в файле или группе `group_id` в порядке указанного index `idx_type`, используя определяемую пользователем процедуру callback op. H5Literate1() не переходит рекурсивно по ссылкам на подгруппы указанной группы.

  **Результат:** \success{return value первого operator, который возвращает ненулевое значение, или ноль, если все элементы были обработаны без operator, возвращающего ненулевое значение.} \failure{Отрицательное значение, если в библиотеке произошла ошибка, или отрицательное значение, возвращенное одним из operator.}

  Успех: return value первого operator, который возвращает ненулевое значение или ноль, если все элементы были обработаны без operator, возвращающего ненулевое значение.

  Ошибка: отрицательное значение, если в библиотеке что-то идет не так, или отрицательное значение, возвращаемое одним из operator.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Literate1`](../../docs/core_catalog/bindings/document.lm2#L47104):**

  ```lm2
  document\hdf5\hdf5\H5Literate1(input_grp_id input_idx_type input_order input_idx input_op input_op_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Для управления ходом итерации используются три parameter:
  idx_type, `order`,  и `idx_p.`

  idx_type  указывают index, который будет использоваться. Если ссылки не были проиндексированы по type index, они сначала будут отсортированы по этому index, а затем начнется итерация; если ссылки были проиндексированы таким образом, этап сортировки станет ненужным, поэтому итерация может начаться быстрее. Допустимые значения включают следующее:

  order определяет порядок, в котором object должны быть проверены по index `idx_type.`. Допустимые значения включают следующее:

  idx_p отслеживает итерацию и позволяет возобновить итерацию, если она была остановлена до обработки всех элементов. Он передается приложением с начальной точкой и возвращается библиотекой с точкой остановки итерации.

  op_data — определяемый пользователем pointer на данные, необходимые для обработки ссылок в ходе итерации. Этот pointer передается обратно на каждый шаг итерации в parameter `op_data` callback `op`. `op` вызывается при каждом обнаружении ссылки.

  op_data передается на каждую итерацию и обратно и может использоваться для предоставления или агрегирования информации между итерациями.

  Тот же образец поведения, что и у H5Giterate().

  1.12.0 Function в этом выпуске устарела.

  -------------------------------------------------------------------------
  function: H5Literate1

  Назначение: перебирает ссылки в группе с помощью процедуры callback пользователя в соответствии с порядком внутри index.

  Та же модель поведения, что и у H5Giterate.

  Примечание. Устарело в пользу H5Literate2.

  устарел: устарел в пользу H5Literate2().

  Примечание. Эта function также доступна через макрос H5Literate().

  предупреждение: поведение H5Literate1() не определено, если членство ссылки `group_id` изменяется во время итерации.
  Это не ограничивает возможность изменять адресаты ссылок во время итерации, но рекомендуется соблюдать осторожность.

  \callback_note

  с: 1.8.0

  см.: H5Literate_by_name2(), H5Lvisit2(), H5Lvisit_by_name2()

  </details>

  **Реализация C:** [H5Ldeprec.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ldeprec.c&lang=ru#line-140)

  Источник: [H5Ldeprec.c:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ldeprec.c#L119) · [H5Lpublic.h:1615](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L1615)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_5399d02eef560e70).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Literate2`](../../docs/core_catalog/bindings/document.lm2#L47133)

  \op_data H5Literate2() перебирает ссылки в файле или группе `group_id` в порядке указанного index `idx_type`, используя определяемую пользователем процедуру callback op. H5Literate2() не переходит рекурсивно по ссылкам на подгруппы указанной группы.

  **Результат:** \success{return value первого operator, который возвращает ненулевое значение, или ноль, если все элементы были обработаны без operator, возвращающего ненулевое значение.} \failure{Отрицательное значение, если в библиотеке произошла ошибка, или отрицательное значение, возвращенное одним из operator.}

  Успех: return value первого operator, который возвращает ненулевое значение или ноль, если все элементы были обработаны без operator, возвращающего ненулевое значение.

  Ошибка: отрицательное значение, если в библиотеке что-то идет не так, или отрицательное значение, возвращаемое одним из operator.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Literate2`](../../docs/core_catalog/bindings/document.lm2#L47133):**

  ```lm2
  document\hdf5\hdf5\H5Literate2(input_grp_id input_idx_type input_order input_idx input_op input_op_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Для управления ходом итерации используются три parameter:
  idx_type, `order`,  и `idx_p.`

  idx_type  указывают index, который будет использоваться. Если ссылки не были проиндексированы по type index, они сначала будут отсортированы по этому index, а затем начнется итерация; если ссылки были проиндексированы таким образом, этап сортировки станет ненужным, поэтому итерация может начаться быстрее. Допустимые значения включают следующее:

  order определяет порядок, в котором object должны быть проверены по index `idx_type.`. Допустимые значения включают следующее:

  idx_p отслеживает итерацию и позволяет возобновить итерацию, если она была остановлена до обработки всех элементов. Он передается приложением с начальной точкой и возвращается библиотекой с точкой остановки итерации.

  op_data — определяемый пользователем pointer на данные, необходимые для обработки ссылок в ходе итерации. Этот pointer передается обратно на каждый шаг итерации в parameter `op_data` callback `op`. `op` вызывается при каждом обнаружении ссылки.

  op_data передается на каждую итерацию и обратно и может использоваться для предоставления или агрегирования информации между итерациями.

  Тот же образец поведения, что и у H5Giterate().

  -------------------------------------------------------------------------
  function: H5Literate2

  Назначение: перебирает ссылки в группе с помощью процедуры callback пользователя в соответствии с порядком внутри index.

  Та же модель поведения, что и у H5Giterate.

  Примечание. Эта function также доступна через макрос H5Literate().

  предупреждение: поведение H5Literate2() не определено, если членство ссылки `group_id` изменяется во время итерации.
  Это не ограничивает возможность изменять адресаты ссылок во время итерации, но рекомендуется соблюдать осторожность.

  \callback_note

  с: 1.12.0

  см.: H5Literate_by_name2(), H5Lvisit2(), H5Lvisit_by_name2()

  </details>

  **Реализация C:** [H5L.c:1614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=ru#line-1614)

  Источник: [H5L.c:1595](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5L.c#L1595) · [H5Lpublic.h:844](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L844)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_b01970fa83e27a47).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Literate_async`](../../docs/core_catalog/bindings/document.lm2#L43857)

  ------------------------------------------------------------------------- function: H5Literate_async

  **Результат:** Успех: return value первого operator, который возвращает ненулевое значение или ноль, если все элементы были обработаны без operator, возвращающего ненулевое значение.

  Ошибка: отрицательное значение, если в библиотеке что-то идет не так, или отрицательное значение, возвращаемое одним из operator.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Literate_async`](../../docs/core_catalog/bindings/document.lm2#L43857):**

  ```lm2
  document\hdf5\hdf5\H5Literate_async(input_app_file input_app_func input_app_line input_group_id input_idx_type input_order input_idx_p input_op input_op_data input_es_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: Асинхронная версия H5Literate2.

  </details>

  **Реализация C:** [H5L.c:1646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=ru#line-1646)

  Источник: [H5L.c:1629](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5L.c#L1629) · [H5Lpublic.h:926](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L926)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_511a62db952c38f4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Literate_by_name1`](../../docs/core_catalog/bindings/document.lm2#L48270)

  \op_data \lapl_id

  **Результат:** \success{return value первого operator, который возвращает ненулевое значение, или ноль, если все элементы были обработаны без operator, возвращающего ненулевое значение.} \failure{Отрицательное значение, если в библиотеке произошла ошибка, или отрицательное значение, возвращенное одним из operator.}

  Успех: return value первого operator, который возвращает ненулевое значение или ноль, если все элементы были обработаны без operator, возвращающего ненулевое значение.

  Ошибка: отрицательное значение, если в библиотеке что-то идет не так, или отрицательное значение, возвращаемое одним из operator.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Literate_by_name1`](../../docs/core_catalog/bindings/document.lm2#L48270):**

  ```lm2
  document\hdf5\hdf5\H5Literate_by_name1(input_loc_id input_group_name input_idx_type input_order input_idx input_op input_op_data input_lapl_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  H5Literate_by_name1() перебирает ссылки в группе, указанной `loc_id` и `group_name`, в порядке указанного index `idx_type`, используя определяемую пользователем процедуру callback op. H5Literate_by_name1() не переходит рекурсивно по ссылкам в подгруппы указанной группы.

  idx_type указывает index, который будет использоваться. Если ссылки не были проиндексированы по type index, они сначала будут отсортированы по этому index, а затем начнется итерация; если ссылки были проиндексированы таким образом, этап сортировки станет ненужным, поэтому итерация может начаться быстрее. Допустимые значения включают следующее:

  order определяет порядок, в котором object должны быть проверены по index, указанному в `idx_type.`. Допустимые значения включают
  следующее:

  idx позволяет возобновить прерванную итерацию; он передается приложением с начальной точкой и возвращается библиотекой с точкой, в которой итерация остановилась.

  Обнаружено, что group_name является группой, назовите ее. `subgroup_a`,
  H5Literate_by_name1()  не проверяет member `subgroup_a.`. Когда требуется рекурсивная итерация, приложение должно обрабатывать рекурсию, явно вызывая H5Literate_by_name1() для обнаруженных подгрупп.

  \callback_note

  1.12.0 Function H5Literate_by_name() была переименована в H5Literate_by_name1() и устарела.
  Добавлена ​​подпрограмма 1.8.8 Fortran.

  -------------------------------------------------------------------------
  function: H5Literate_by_name1

  Назначение: перебирает ссылки в группе с помощью процедуры callback пользователя в соответствии с порядком внутри index.

  Та же модель поведения, что и у H5Giterate.

  Примечание. Устарело в пользу H5Literate_by_name2.

  устарела: Начиная с HDF5-1.12 , эта function устарела в пользу function H5Literate_by_name2() или макроса H5Literate_by_name().

  предупреждение: H5Literate_by_name1() предполагает, что членство в перебираемой группе остается неизменным в течение итерации; если какая-либо из ссылок в группе изменится во время итерации, поведение function не определено. Однако обратите внимание, что object, на которые указывают ссылки, можно изменять.

  примечание: H5Literate_by_name1() не является рекурсивным. В частности, если member
  примечание: H5Literate_by_name1() аналогичен H5Giterate(), за исключением того, что H5Giterate() всегда выполняется в лексикографическом порядке.

  с: 1.8.0

  </details>

  **Реализация C:** [H5Ldeprec.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ldeprec.c&lang=ru#line-223)

  Источник: [H5Ldeprec.c:202](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ldeprec.c#L202) · [H5Lpublic.h:1689](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L1689)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_24e159476e92df86).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Literate_by_name2`](../../docs/core_catalog/bindings/document.lm2#L48207)

  \op_data \lapl_id H5Literate_by_name2()  перебирает ссылки в группе, указанной `loc_id` и `group_name`, в порядке указанного index `idx_type`, используя определяемую пользователем процедуру callback op. H5Literate_by_name2() не переходит рекурсивно по ссылкам на подгруппы указанной группы.

  **Результат:** \success{return value первого operator, который возвращает ненулевое значение, или ноль, если все элементы были обработаны без operator, возвращающего ненулевое значение.} \failure{Отрицательное значение, если в библиотеке произошла ошибка, или отрицательное значение, возвращенное одним из operator.}

  Успех: return value первого operator, который возвращает ненулевое значение или ноль, если все элементы были обработаны без operator, возвращающего ненулевое значение.

  Ошибка: отрицательное значение, если в библиотеке что-то идет не так, или отрицательное значение, возвращаемое одним из operator.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Literate_by_name2`](../../docs/core_catalog/bindings/document.lm2#L48207):**

  ```lm2
  document\hdf5\hdf5\H5Literate_by_name2(input_loc_id input_group_name input_idx_type input_order input_idx input_op input_op_data input_lapl_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  idx_type указывает index, который будет использоваться. Если ссылки не были проиндексированы по type index, они сначала будут отсортированы по этому index, а затем начнется итерация; если ссылки были проиндексированы таким образом, этап сортировки станет ненужным, поэтому итерация может начаться быстрее. Допустимые значения включают следующее:

  order определяет порядок, в котором object должны быть проверены по index, указанному в `idx_type.`. Допустимые значения включают
  следующее:

  idx_p позволяет возобновить прерванную итерацию; он передается приложением с начальной точкой и возвращается библиотекой с точкой, в которой итерация остановилась.

  Обнаружено, что group_name является группой, назовите ее. `subgroup_a`,
  H5Literate_by_name2()  не проверяет member `subgroup_a.`. Когда требуется рекурсивная итерация, приложение должно обрабатывать рекурсию, явно вызывая H5Literate_by_name2() для обнаруженных подгрупп.

  -------------------------------------------------------------------------
  function: H5Literate_by_name2

  Назначение: перебирает ссылки в группе с помощью процедуры callback пользователя в соответствии с порядком внутри index.

  Та же модель поведения, что и у H5Giterate.

  предупреждение: H5Literate_by_name2() предполагает, что членство в перебираемой группе остается неизменным в течение итерации; если какая-либо из ссылок в группе изменится во время итерации, поведение function не определено. Однако обратите внимание, что object, на которые указывают ссылки, можно изменять.

  примечание: H5Literate_by_name2() не является рекурсивным. В частности, если member
  примечание: H5Literate_by_name2() аналогичен H5Literate2(), за исключением того, что H5Literate2() всегда выполняется в буквенно-цифровом порядке.

  \callback_note

  с: 1.12.0

  см.: H5Literate(), H5Lvisit()

  </details>

  **Реализация C:** [H5L.c:1698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=ru#line-1698)

  Источник: [H5L.c:1678](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5L.c#L1678) · [H5Lpublic.h:933](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L933)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_68877df5c3ebe8aa).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Lmove`](../../docs/core_catalog/bindings/document.lm2#L49537)

  H5Lmove() перемещает ссылку внутри файла HDF5. Исходная ссылка src_name удалена из `src_loc`, а новая ссылка dst_name вставлена ​​в dst_loc. Это изменение выполняется как atomic операция.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Lmove`](../../docs/core_catalog/bindings/document.lm2#L49537):**

  ```lm2
  document\hdf5\hdf5\H5Lmove(input_src_loc input_src_name input_dst_loc input_dst_name input_lcpl_id input_lapl_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  src_loc и `src_name` идентифицируют исходную ссылку.
  src_loc — исходный идентификатор местоположения; `src_name` — это путь к ссылке, который интерпретируется относительно `src_loc.`

  dst_loc , а `dst_name` идентифицирует новую ссылку. `dst_loc` — идентификатор файла или группы; `dst_name` — это путь к ссылке, который интерпретируется относительно `dst_loc.`

  lcpl_id , а `lapl_id` — это списки свойств создания и доступа к ссылке, соответственно, связанные с новой ссылкой dst_name.

  В этих списках свойств доступно несколько свойств, управляющих поведением H5Lmove(). Свойство, управляющее созданием отсутствующих промежуточных групп, устанавливается в списке свойств создания ссылок с помощью H5Pset_create_intermediate_group(); H5Lmove() игнорирует любые другие свойства в списке свойств создания ссылки. Свойства, управляющие кодировкой символов, обходом ссылок и префиксами внешних ссылок, задаются в списке свойств доступа к ссылке с помощью H5Pset_char_encoding(), H5Pset_nlinks(),  и H5Pset_elink_prefix() соответственно.

  -------------------------------------------------------------------------
  function: H5Lmove

  Цель: переименовывает object в файле HDF5 и перемещает его в новую группу.  Исходное имя SRC отсоединяется от графа группы, а затем вставляется с новым именем DST (которое может указывать новый путь для object) в виде atomic операции. Имена интерпретируются относительно SRC_LOC_ID и DST_LOC_ID, которые являются либо идентификаторами файлов, либо группой ID.

  Примечание. Обратите внимание, что H5Lmove() не изменяет значение ссылки; новая ссылка указывает на тот же object, на который указывала исходная ссылка.
  Более того, если object, на который указывает исходная ссылка, уже был открыт с действительным идентификатором object, этот идентификатор останется действительным после вызова H5Lmove().

  Внимание: будьте осторожны при перемещении ссылок, так как можно отобразить данные в файле, недоступном с помощью H5Lmove(). Если перемещаемая ссылка находится на единственном пути, ведущем к object HDF5, этот object может стать постоянно недоступным в файле.

  с: 1.8.0

  -------------------------------------------------------------------------

  </details>

  **Реализация C:** [H5L.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=ru#line-90)

  Источник: [H5L.c:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5L.c#L75) · [H5Lpublic.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L111)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_623d52c2e35f12c8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Lregister`](../../docs/core_catalog/bindings/document.lm2#L58991)

  H5Lregister() регистрирует class пользовательских ссылок или изменяет поведение существующего class.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Пример из документации:**

  ```c
           H5L_TYPE_COMPLEX_A = 73
  ```

  **Форма вызова [`H5Lregister`](../../docs/core_catalog/bindings/document.lm2#L58991):**

  ```lm2
  document\hdf5\hdf5\H5Lregister(input_cls)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  cls — это pointer на buffer, содержащий копию структуры H5L_class_t. Эта структура определена в H5Lpublic.h как
  следует:
  это H5L_class_t_snip

  Определение class, передаваемое с помощью `cls`, должно включать как минимум
  следующее:
  Версия H5L_class_t (которая должна иметь номер #H5L_LINK_CLASS_T_VERS). Идентификатор class ссылки `class_id`. function обхода `trav_func`.

  Остальные member `struct` не являются обязательными и могут передаваться как NULL.

  class ссылки, передаваемый в `class_id`, должен находиться в определяемом пользователем диапазоне между #H5L_TYPE_UD_MIN и #H5L_TYPE_UD_MAX (см. таблицу ниже) и переопределит любой существующий class ссылки с этим идентификатором.

  При распределении допустимые значения `class_id`, используемые в HDF5, включают следующее (определено в H5Lpublic.h):
  \link_types

  Идентификаторы class жестких и программных ссылок не могут быть изменены или переназначены, но class внешней ссылки реализован в качестве примера в определяемом пользователем диапазоне идентификаторов class ссылок.
  H5Lregister() используется для регистрации дополнительных class ссылок. Его также можно использовать для изменения поведения class внешней ссылки, хотя это не рекомендуется.

  В следующей таблице приведены существующие type и значения ссылок, а также диапазоны значений зарезервированных и определяемых пользователем идентификаторов class ссылок.
  <table>
  <tr>
  <th>Идентификатор class ссылки или диапазон значений</th>
  <th>Описание</th>
  <th>class или метка ссылки</th>
  </tr>
  <tr>
  <td>0 to 63</td>
  <td>Зарезервированный диапазон</td>
  <td></td>
  </tr>
  <tr>
  <td>64 to 255</td>
  <td> Определяется пользователем диапазон</td>
  <td></td>
  </tr>
  <tr>
  <td>64</td>
  <td>Минимальное пользовательское значение</td>
  <td>#H5L_TYPE_UD_MIN</td>
  </tr>
  <tr>
  <td>64</td>
  <td>Внешняя ссылка</td>
  <td>#H5L_TYPE_EXTERNAL</td>
  </tr>
  <tr>
  <td>255</td>
  <td>Максимальное пользовательское значение</td>
  <td>#H5L_TYPE_UD_MAX</td>
  </tr>
  <tr>
  <td>255</td>
  <td>Максимум value</td>
  <td>#H5L_TYPE_MAX</td>
  </tr>
  <tr>
  <td>-1</td>
  <td>Error</td>
  <td>#H5L_TYPE_ERROR</td>
  </tr>
  </table>

  Обратите внимание, что HDF5 внутренне регистрирует определенные пользователем class ссылок только по числовому значению идентификатора class ссылок. С другой стороны, приложение обычно использует имя определяемого пользователем class, хотя бы для какой-либо иной цели, кроме имени переменной. Предположим,
  например, что сложный type ссылки зарегистрирован с идентификатором class ссылки 73 и что код включает следующее
  задание:
  Приложение может ссылаться на class ссылки с помощью термина H5L_TYPE_COMPLEX_A, который передает значение человеку, просматривающему код, тогда как HDF5 распознает его по более загадочному числовому идентификатору 73.

  Если вы планируете распространять файлы или программное обеспечение с определяемым пользователем class связи, обратитесь в службу поддержки группы HDF, чтобы предотвратить конфликты между значениями `class_id`. См. ниже.
  class внешней ссылки, распространяемый вместе с HDF5, реализован как пример определяемого пользователем class ссылки с
  #H5L_TYPE_EXTERNAL равен #H5L_TYPE_UD_MIN. `class_id`  в H5L_class_t `struct`  не должен быть равен #H5L_TYPE_UD_MIN, если только вы не собираетесь перезаписать или изменить поведение внешних ссылок.
  H5Lregister() можно использовать только с идентификаторами class ссылок в определяемом пользователем диапазоне (см. таблицу выше).
  Жесткие и программные ссылки, определенные библиотекой HDF5,
  #H5L_TYPE_HARD и #H5L_TYPE_SOFT находятся в зарезервированном диапазоне ниже #H5L_TYPE_UD_MIN и не могут быть переопределены или изменены.
  H5Lis_registered() можно использовать, чтобы определить, доступен ли желаемый идентификатор class ссылки. \Emph{Обратите внимание, что эта function сообщит вам только о том, зарегистрирован ли идентификатор class ссылки в установленной копии HDF5; он не может сказать вам, зарегистрирован ли class ссылки в группе HDF.}
  #H5L_TYPE_MAX — максимально допустимое значение идентификатора type ссылки.
  #H5L_TYPE_UD_MIN равен #H5L_TYPE_EXTERNAL.
  #H5L_TYPE_UD_MAX равен #H5L_TYPE_MAX.
  #H5L_TYPE_ERROR указывает на то, что произошла ошибка.

  Определяемый пользователем class связи предназначен для использования в рамках организации, среди сотрудников или в сообществе пользователей.
  Приложение или библиотека, лежащая в основе HDF5, вызывает определяемый пользователем class связи, который должен поставляться вместе с программным обеспечением.
  Распространяются файлы, использующие определяемый пользователем class связи.
  Или просто считается, что определенный пользователем class ссылок широко полезен.

  В таких случаях вам рекомендуется зарегистрировать этот class ссылок в службе поддержки группы HDF. Группа HDF ведет реестр известных определяемых пользователем class ссылок и отслеживает выбранные идентификаторы class ссылок. Этот реестр предназначен для снижения риска конфликтов между значениями `class_id` и для помощи в координации использования специализированных class ссылок.

  -------------------------------------------------------------------------
  function: H5Lregister

  Цель: Регистрирует class определяемых пользователем ссылок или изменяет поведение существующего class.

  Переданный class ссылки переопределит любой существующий class ссылки для указанного class ссылки ID. Он должен как минимум включать версию H5L_class_t (которая должна быть H5L_LINK_CLASS_T_VERS), class связи ID и function обхода.

  Внимание: Важные детали и соображения включают следующее:
  note: \Bold{Регистрация в группе HDF:}\n Иногда есть причины использовать более широкий подход к регистрации определяемого пользователем class ссылки, чем просто вызов H5Lregister(). Для
  пример:
  с: 1.8.0

  </details>

  **Реализация C:** [H5L.c:1359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=ru#line-1359)

  Источник: [H5L.c:1342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5L.c#L1342) · [H5Ldevelop.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ldevelop.h#L118)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_84071a3991ca5ddb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Lunpack_elink_val`](../../docs/core_catalog/bindings/document.lm2#L45819)

  H5Lunpack_elink_val() декодирует информацию о внешней ссылке, возвращаемую H5Lget_val(), в buffer `ext_linkval`.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Lunpack_elink_val`](../../docs/core_catalog/bindings/document.lm2#L45819):**

  ```lm2
  document\hdf5\hdf5\H5Lunpack_elink_val(input_ext_linkval input_link_size input_flags input_filename input_obj_path)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ext_linkval должен быть buffer, установленным H5Lget_val(), и будет состоять из двух string, завершающихся NULL, имени файла и пути к object, следующих друг за другом.

  Учитывая этот buffer, H5Lunpack_elink_val() создает pointer на имя файла и путь к object в buffer и возвращает их в имени файла и `obj_path`, если только они не переданы как NULL.

  H5Lunpack_elink_val()  требует, чтобы `ext_linkval` содержал объединенную пару string с нулевым завершением, поэтому используйте эту function для string, которая не является внешней ссылкой buffer `udata` может привести к ошибке сегментации. Данной неисправности можно избежать, если соблюдать следующий порядок действий:
  <ol>
  <li>Вызовите H5Lget_info(), чтобы получить type ссылки и размер значения ссылки. <li>
  <li>Убедитесь, что ссылка является внешней ссылкой, т. е. что ее type ссылки — #H5L_TYPE_EXTERNAL.</li>
  <li>Call H5Lget_val(), чтобы получить значение ссылки.</li>
  <li>Call H5Lunpack_elink_val(), чтобы распаковать это значение. </li>
  </ol>

  -------------------------------------------------------------------------
  function: H5Lunpack_elink_val

  Цель: Учитывая buffer, содержащий "link value" из внешней ссылки, получает pointer на информацию в buffer значений ссылки.

  Значения внешних ссылок содержат несколько flag и две string, завершающиеся NULL, одну за другой.

  Значение FLAGS будет заполнено, а FILENAME и OBJ_PATH будут установлены как pointer внутри ext_linkval (если ни одно из этих значений не NULL).

  Использование этой function для string, которые не являются buffer udata внешних ссылок, может привести к ошибкам сегментации.

  с: 1.8.0

  </details>

  **Реализация C:** [H5L.c:1930](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=ru#line-1930)

  Источник: [H5L.c:1909](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5L.c#L1909) · [H5Lpublic.h:1242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L1242)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_944358771bd84cf9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Lunregister`](../../docs/core_catalog/bindings/document.lm2#L40366)

  H5Lunregister() отменяет регистрацию class пользовательских ссылок, предотвращая их прохождение, запросы, перемещение и т. д.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Lunregister`](../../docs/core_catalog/bindings/document.lm2#L40366):**

  ```lm2
  document\hdf5\hdf5\H5Lunregister(input_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5Lunregister

  Цель: отменяет регистрацию class пользовательских ссылок, предотвращая их перемещение, запросы, перемещение и т. д.

  class ссылки можно перерегистрировать с помощью H5Lregister().

  Примечание. class ссылки можно перерегистрировать с помощью H5Lregister().

  с: 1.8.0

  </details>

  **Реализация C:** [H5L.c:1412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=ru#line-1412)

  Источник: [H5L.c:1399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5L.c#L1399) · [H5Ldevelop.h:273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ldevelop.h#L273)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_ca89e88663c4c2fe).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Lvisit1`](../../docs/core_catalog/bindings/document.lm2#L46937)

  \op_data

  **Результат:** \success{return value первого operator, который возвращает ненулевое значение, или ноль, если все элементы были обработаны без operator, возвращающего ненулевое значение.} \failure{Отрицательное значение, если в библиотеке произошла ошибка, или отрицательное значение, возвращенное одним из operator.}

  Успех: return value первого operator, который возвращает ненулевое значение или ноль, если все элементы были обработаны без operator, возвращающего ненулевое значение.

  Ошибка: отрицательное значение, если в библиотеке что-то идет не так, или отрицательное значение, возвращаемое одним из operator.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Lvisit1`](../../docs/core_catalog/bindings/document.lm2#L46937):**

  ```lm2
  document\hdf5\hdf5\H5Lvisit1(input_grp_id input_idx_type input_order input_op input_op_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  H5Lvisit1() — это рекурсивная итерационная function для посещения всех ссылок внутри и ниже группы в файле HDF5, тем самым предоставляя приложению механизм для выполнения общего набора операций по всем этим ссылкам или динамически выбранному подмножеству. Для нерекурсивного обхода member группы см. H5Literate1().

  Группа, служащая корнем итерации, указывается ее идентификатором группы или файла `group_id.`.

  Для установления итерации используются два parameter: `idx_type` и порядок.

  idx_type указывает index, который будет использоваться. Если ссылки не были проиндексированы по type index, они сначала будут отсортированы по этому index, а затем начнется итерация; если ссылки были проиндексированы таким образом, этап сортировки станет ненужным, поэтому итерация может начаться быстрее. Допустимые значения включают следующее:

  Обратите внимание, что type index, передаваемый в `idx_type`, является наилучшей настройкой. Если приложение передает значение, указывающее итерацию в порядке создания, и встречается группа, которая не отслеживалась в порядке создания, эта группа будет повторяться в лексикографическом порядке по имени или порядку имен. (Порядок имен — это собственный порядок, используемый библиотекой HDF5, который всегда доступен.)

  order определяет порядок, в котором object должны быть проверены по index, указанному в `idx_type.`. Допустимые значения включают
  следующее:

  op — это callback type `H5L_iterate1_t`, которая вызывается для каждой встреченной ссылки.
  это H5L_iterate1_t_snip

  Структура `H5L_info1_t` определена (в H5Lpublic.h) следующим образом:
  это H5L_info1_t_snip

  Возможные return value callback и эффект каждого из них следующие:
  Ноль заставляет iterator посещения продолжать работу, возвращая ноль, когда все member группы обработаны.
  Положительное значение заставляет iterator посещения немедленно
  верните это положительное значение, указывая на успех короткого замыкания.
  Отрицательное значение заставляет iterator посещения немедленно возвращать это значение, указывая на сбой.

  parameter H5Lvisit1() `op_data` — это определяемый пользователем pointer на данные, необходимые для обработки ссылок в ходе итерации.
  Этот pointer передается обратно на каждый шаг итерации в parameter `op_data` callback op.

  H5Lvisit1() и H5Ovisit1() — сопутствующие function: одна для
  проверка и работа со ссылками; другой — для проверки и работы с object, на которые указывают эти ссылки. Обе function гарантируют, что к моменту успешного завершения function каждая ссылка или object ниже указанной точки в файле будет представлена ​​приложению для любой обработки, которая требуется приложению.

  \callback_note

  1.12.0 Function была переименована из H5Lvisit() в H5Lvisit1() и признана устаревшей.

  -------------------------------------------------------------------------
  function: H5Lvisit1

  Цель: рекурсивно посетить все ссылки в группе и все группы, на которые есть ссылки из этой группы.  Ссылки внутри каждой группы посещаются в соответствии с порядком внутри указанного index (если указанный index не существует для конкретной группы, то используется index "name").

  примечание: каждый _link_, доступный из начальной группы, будет посещен только один раз.  Однако поскольку к object можно добраться из
  более чем одной ссылки, посещение может вызвать callback приложения с более чем одной ссылкой, указывающей на конкретный _object_.

  Примечание. Устарело в пользу H5Lvisit2.

  устарела: Начиная с HDF5-1.12 , эта function устарела в пользу function H5Lvisit2() или макроса H5Lvisit().

  с: 1.8.0

  </details>

  **Реализация C:** [H5Ldeprec.c:494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ldeprec.c&lang=ru#line-494)

  Источник: [H5Ldeprec.c:466](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ldeprec.c#L466) · [H5Lpublic.h:1765](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L1765)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_be13dfbe4d30ffb4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Lvisit2`](../../docs/core_catalog/bindings/document.lm2#L46964)

  \op_data H5Lvisit2() — это рекурсивная итерационная function для посещения всех ссылок внутри и ниже группы в файле HDF5, тем самым предоставляя приложению механизм выполнения общего набора операций по всем этим ссылкам или динамически выбранному подмножеству. Для нерекурсивного обхода member группы см. H5Literate2().

  **Результат:** \success{return value первого operator, который возвращает ненулевое значение, или ноль, если все элементы были обработаны без operator, возвращающего ненулевое значение.} \failure{Отрицательное значение, если в библиотеке произошла ошибка, или отрицательное значение, возвращенное одним из operator.}

  Успех: return value первого operator, который возвращает ненулевое значение или ноль, если все элементы были обработаны без operator, возвращающего ненулевое значение.

  Ошибка: отрицательное значение, если в библиотеке что-то идет не так, или отрицательное значение, возвращаемое одним из operator.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Lvisit2`](../../docs/core_catalog/bindings/document.lm2#L46964):**

  ```lm2
  document\hdf5\hdf5\H5Lvisit2(input_grp_id input_idx_type input_order input_op input_op_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Группа, служащая корнем итерации, указывается ее идентификатором группы или файла `group_id.`.

  Для установления итерации используются два parameter: `idx_type` и порядок.

  idx_type указывает index, который будет использоваться. Если ссылки не были проиндексированы по type index, они сначала будут отсортированы по этому index, а затем начнется итерация; если ссылки были проиндексированы таким образом, этап сортировки станет ненужным, поэтому итерация может начаться быстрее. Допустимые значения включают следующее:

  Обратите внимание, что type index, передаваемый в `idx_type`, является наилучшей настройкой. Если приложение передает значение, указывающее итерацию в порядке создания, и встречается группа, которая не отслеживалась в порядке создания, эта группа будет повторяться в лексикографическом порядке по имени или порядку имен. (Порядок имен — это собственный порядок, используемый библиотекой HDF5, и он всегда доступен.)

  order определяет порядок, в котором object должны быть проверены
  по index, указанному в `idx_type.`. Допустимые значения включают
  следующее:

  op — это callback type `H5L_iterate2_t`, которая вызывается для каждой встреченной ссылки.
  это H5L_iterate2_t_snip

  Структура `H5L_info2_t` определена (в H5Lpublic.h) следующим образом:
  это H5L_info2_t_snip

  Возможные return value callback и эффект каждого из них следующие:
  Ноль заставляет iterator посещения продолжать работу, возвращая ноль, когда все member группы обработаны.
  Положительное значение заставляет iterator посещения немедленно возвращать это положительное значение, указывая на успех короткого замыкания.
  Отрицательное значение заставляет iterator посещения немедленно возвращать это значение, указывая на сбой.

  parameter H5Lvisit2() `op_data` — это определяемый пользователем pointer на данные, необходимые для обработки ссылок в ходе итерации.
  Этот pointer передается обратно на каждый шаг итерации в parameter `op_data` callback op.

  H5Lvisit2() и H5Ovisit2() — сопутствующие function: одна для проверки и работы со ссылками; другой — для проверки и работы с object, на которые указывают эти ссылки. Обе function гарантируют, что к моменту успешного завершения function каждая ссылка или object ниже указанной точки в файле будет представлена ​​приложению для любой обработки, которая требуется приложению.

  \callback_note

  -------------------------------------------------------------------------
  function: H5Lvisit2

  Цель: рекурсивно посетить все ссылки в группе и все группы, на которые есть ссылки из этой группы.  Ссылки внутри каждой группы посещаются в соответствии с порядком внутри указанного index (если указанный index не существует для конкретной группы, то используется index "name").

  примечание: каждый _link_, доступный из начальной группы, будет посещен только один раз.  Однако поскольку к object можно добраться из
  более чем одной ссылки, посещение может вызвать callback приложения с более чем одной ссылкой, указывающей на конкретный _object_.

  с: 1.12.0

  см.: H5Literate()

  </details>

  **Реализация C:** [H5L.c:1779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=ru#line-1779)

  Источник: [H5L.c:1753](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5L.c#L1753) · [H5Lpublic.h:1002](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L1002)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_7cefee2c8796f81e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Lvisit_by_name1`](../../docs/core_catalog/bindings/document.lm2#L47660)

  \op_data \lapl_id

  **Результат:** \success{return value первого operator, который возвращает ненулевое значение, или ноль, если все элементы были обработаны без operator, возвращающего ненулевое значение.} \failure{Отрицательное значение, если в библиотеке произошла ошибка, или отрицательное значение, возвращенное одним из operator.}

  Успех: return value первого operator, который возвращает ненулевое значение или ноль, если все элементы были обработаны без operator, возвращающего ненулевое значение.

  Ошибка: отрицательное значение, если в библиотеке что-то идет не так, или отрицательное значение, возвращаемое одним из operator.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Lvisit_by_name1`](../../docs/core_catalog/bindings/document.lm2#L47660):**

  ```lm2
  document\hdf5\hdf5\H5Lvisit_by_name1(input_loc_id input_group_name input_idx_type input_order input_op input_op_data input_lapl_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  H5Lvisit_by_name1() — это рекурсивная итерационная function для посещения всех ссылок внутри и ниже группы в файле HDF5, тем самым предоставляя приложению механизм для выполнения общего набора операций по всем этим ссылкам или динамически выбранному подмножеству. Для нерекурсивного обхода member группы см. H5Literate1().

  Группа, служащая корнем итерации, определяется парой parameter loc_id / `group_name` . `loc_id` указывает
  файл или группа; group_name указывает либо группу в файле (с абсолютным именем, основанным на корневой группе файла), либо группу относительно `loc_id.`. Если `loc_id` полностью определяет группу, которая должна служить корнем итерации, group_name должен быть '.' (точка). (Обратите внимание, что когда `loc_id` полностью определяет группу, которая будет служить корнем итерации, пользователь может рассмотреть возможность использования H5Lvisit1() вместо H5Lvisit_by_name1().)

  Для установления итерации используются два parameter: `idx_type` и порядок.

  idx_type указывает index, который будет использоваться. Если ссылки не были проиндексированы по type index, они сначала будут отсортированы по этому index, а затем начнется итерация; если ссылки были проиндексированы таким образом, этап сортировки станет ненужным, поэтому итерация может начаться быстрее. Допустимые значения включают следующее:

  Обратите внимание, что type index, передаваемый в `idx_type`, является наилучшей настройкой. Если приложение передает значение, указывающее итерацию в порядке создания, и встречается группа, которая не отслеживалась в порядке создания, эта группа будет повторяться в лексикографическом порядке по имени или порядку имен. (Порядок имен — это собственный порядок, используемый библиотекой HDF5, который всегда доступен.)

  order определяет порядок, в котором object должны быть проверены по index, указанному в `idx_type.`. Допустимые значения включают
  следующее:

  callback `op`, связанная с ней структура `H5L_info1_t` и влияние, которое return value callback оказывает на приложение, описаны в H5Lvisit1().

  parameter H5Lvisit_by_name1() `op_data`  — это определяемый пользователем pointer на данные, необходимые для обработки ссылок в ходе итерации. Этот pointer передается обратно на каждый шаг итерации в parameter `op_data` callback.

  lapl_id — это список свойств доступа по ссылке. В общем случае
  если свойства доступа к ссылке по умолчанию приемлемы, это можно передать как #H5P_DEFAULT. Примером ситуации, когда требуется список свойств доступа к ссылке, отличный от заданного по умолчанию, является ситуация, когда ссылка является внешней ссылкой; для внешней ссылки может потребоваться установка префикса ссылки в списке свойств доступа к ссылке (см. H5Pset_elink_prefix()).

  H5Lvisit_by_name1()  и H5Ovisit_by_name1() являются сопутствующими
  function: один для проверки и работы со ссылками; другой — для проверки и работы с object, на которые указывают эти ссылки.
  Обе function гарантируют, что к моменту успешного завершения function каждая ссылка или object ниже указанной точки в файле будет представлена приложению для любой обработки, которая требуется приложению.

  \callback_note

  1.12.0 function переименована с H5Lvisit_by_name() в H5Lvisit_by_name1() и устарела.

  -------------------------------------------------------------------------
  function: H5Lvisit_by_name1

  Цель: Рекурсивно посетить все ссылки в группе и все
  группы, которые связаны с этой группой.  Ссылки внутри каждой группы посещаются в соответствии с порядком внутри указанного index (если указанный index не существует для конкретной группы, то используется index "name").

  примечание: каждый _link_, доступный из начальной группы, будет посещен только один раз.  Однако, поскольку к object можно перейти по нескольким ссылкам, посещение может вызвать callback приложения с более чем одной ссылкой, указывающей на конкретный object.
  _object_.

  Примечание. Устарело в пользу H5Lvisit_by_name2.

  устарела: Начиная с HDF5-1.12 , эта function устарела в пользу function H5Lvisit_by_name2() или макроса H5Lvisit_by_name().

  с: 1.8.0

  </details>

  **Реализация C:** [H5Ldeprec.c:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Ldeprec.c&lang=ru#line-583)

  Источник: [H5Ldeprec.c:555](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Ldeprec.c#L555) · [H5Lpublic.h:1855](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L1855)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_5126d8ade20a5436).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Lvisit_by_name2`](../../docs/core_catalog/bindings/document.lm2#L47687)

  \op_data \lapl_id

  **Результат:** \herr_t

  Успех: return value первого operator, который возвращает ненулевое значение или ноль, если все элементы были обработаны без operator, возвращающего ненулевое значение.

  Ошибка: отрицательное значение, если в библиотеке что-то идет не так, или отрицательное значение, возвращаемое одним из operator.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Lvisit_by_name2`](../../docs/core_catalog/bindings/document.lm2#L47687):**

  ```lm2
  document\hdf5\hdf5\H5Lvisit_by_name2(input_loc_id input_group_name input_idx_type input_order input_op input_op_data input_lapl_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  H5Lvisit_by_name2() — это рекурсивная итерационная function для посещения всех ссылок внутри и ниже группы в файле HDF5, тем самым предоставляя приложению механизм для выполнения общего набора операций по всем этим ссылкам или динамически выбранному подмножеству. Для нерекурсивного обхода member группы см. H5Literate2().

  Группа, служащая корнем итерации, определяется парой parameter loc_id / `group_name` . `loc_id` указывает
  файл или группа; group_name указывает либо группу в файле (с абсолютным именем, основанным на корневой группе файла), либо группу относительно `loc_id.`. Если `loc_id` полностью определяет группу, которая должна служить корнем итерации, group_name должен быть '.' (точка). (Обратите внимание, что когда `loc_id` полностью определяет группу, которая будет служить корнем итерации, пользователь может рассмотреть возможность использования H5Lvisit2() вместо H5Lvisit_by_name2().)

  Для установления итерации используются два parameter: `idx_type` и порядок.

  idx_type указывает index, который будет использоваться. Если ссылки не были проиндексированы по type index, они сначала будут отсортированы по этому index, а затем начнется итерация; если ссылки были проиндексированы таким образом, этап сортировки станет ненужным, поэтому итерация может начаться быстрее. Допустимые значения включают следующее:

  Обратите внимание, что type index, передаваемый в `idx_type`, является наилучшей настройкой. Если приложение передает значение, указывающее итерацию в порядке создания, и встречается группа, которая не отслеживалась в порядке создания, эта группа будет повторяться в лексикографическом порядке по имени или порядку имен. (Порядок имен — это собственный порядок, используемый библиотекой HDF5, который всегда доступен.)

  order определяет порядок, в котором object должны быть проверены по index, указанному в `idx_type.`. Допустимые значения включают
  следующее:

  callback `op`, связанная с ней структура `H5L_info2_t` и влияние, которое return value callback оказывает на приложение, описаны в H5Lvisit2().

  parameter H5Lvisit_by_name2() `op_data`  — это определяемый пользователем pointer на данные, необходимые для обработки ссылок в ходе итерации. Этот pointer передается обратно на каждый шаг итерации в parameter `op_data` callback.

  lapl_id — это список свойств доступа по ссылке. В общем случае
  если свойства доступа к ссылке по умолчанию приемлемы, это можно передать как #H5P_DEFAULT. Примером ситуации, когда требуется список свойств доступа к ссылке, отличный от заданного по умолчанию, является ситуация, когда ссылка является внешней ссылкой; для внешней ссылки может потребоваться установка префикса ссылки в списке свойств доступа к ссылке (см. H5Pset_elink_prefix()).

  H5Lvisit_by_name2()  и H5Ovisit_by_name2() являются сопутствующими
  function: один для проверки и работы со ссылками; другой — для проверки и работы с object, на которые указывают эти ссылки.
  Обе function гарантируют, что к моменту успешного завершения function каждая ссылка или object ниже указанной точки в файле будет представлена приложению для любой обработки, которая требуется приложению.

  \callback_note

  -------------------------------------------------------------------------
  function: H5Lvisit_by_name2

  Цель: рекурсивно посетить все ссылки в группе и все группы, на которые есть ссылки из этой группы.  Ссылки внутри
  каждая группа посещается в соответствии с порядком внутри указанного index (если указанный index не существует для конкретной группы, то используется index "name").

  примечание: каждый _link_, доступный из начальной группы, будет посещен только один раз.  Однако, поскольку к object можно перейти по нескольким ссылкам, посещение может вызвать callback приложения с более чем одной ссылкой, указывающей на конкретный _object_.

  с: 1.12.0

  </details>

  **Реализация C:** [H5L.c:1853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5L.c&lang=ru#line-1853)

  Источник: [H5L.c:1827](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5L.c#L1827) · [H5Lpublic.h:1087](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Lpublic.h#L1087)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_18ef63573bac9a4a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

### Сведения и операции над объектами

| Аргументы | Назначение и использование |
| --- | --- |
| `loc_id`, `obj_id`, `object_id` | Идентификатор открытого объекта HDF5. Loc_id задаёт объект, относительно которого разрешается имя; остальные идентификаторы выбирают файл, dataset, атрибут или группу напрямую. |
| `name`, `group_name`, `obj_name`, `src_name`, `dst_name`, `new_name` | Имя объекта/атрибута или путь; src/dst и old/new различают исходное и новое имя. Имя задаётся относительно соответствующего loc_id. |
| `lapl_id`, `lcpl_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `op_data` | Callback обхода/преобразования и передаваемое ему пользовательское состояние. Callback получает сведения о текущем объекте по своему контракту. |
| `fields`, `oinfo`, `idx_type`, `order`, `n`, `bufsize` | Вид индекса, порядок обхода и позиция n выбирают объект. Структура info или буфер заданной ёмкости получает его метаданные/имя; fields выбирает состав сведений. |

- [`document\hdf5\H5Oare_mdc_flushes_disabled`](../../docs/core_catalog/bindings/document.lm2#L54299)

  ------------------------------------------------------------------------- H5Oare_mdc_flushes_disabled() определяет, отключена ли для object HDF5 (dataset, группы, зафиксированного datatype) очистка записей метаданных.

  **Результат:** Для `are_disabled` будет установлено значение `1`, если для object отключены сбросы, и `0`, если для него не отключены сбросы.
  \herr_t

  Успех: Неотрицательный
  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5Oare_mdc_flushes_disabled`](../../docs/core_catalog/bindings/document.lm2#L54299):**

  ```lm2
  document\hdf5\hdf5\H5Oare_mdc_flushes_disabled(input_object_id input_are_disabled)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Связанные с H5Oenable_mdc_flushes(), H5Odisable_mdc_flushes()  и function очистки можно использовать для управления очисткой записей из cache метаданных файла. Записями cache метаданных можно управлять как на уровне отдельных object HDF5 (dataset, группы, зафиксированные datatype), так и на уровне всего cache метаданных.

  -------------------------------------------------------------------------
  function: H5Oare_mdc_flushes_disabled

  Цель: Получить статус object "cork" в parameter "are_disabled":
  true, если очистка mdc для object отключена, false, если очистка mdc для object не отключена

  Ошибка возврата, если parameter "are_disabled" не указан.

  Примечание. object HDF5 включают dataset, группы и зафиксированные datatype.
  В function можно передавать только идентификаторы #hid_t, представляющие эти object.
  Примечание. Передача идентификатора #hid_t, который представляет любой другой object HDF5, считается ошибкой.
  Примечание. Передача идентификатора файла HDF5 (полученного из H5Fopen() или H5Fcreate()) в эту function является ошибкой.

  с: 1.10.0

  </details>

  **Реализация C:** [H5O.c:2167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=ru#line-2167)

  Источник: [H5O.c:2152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L2152) · [H5Opublic.h:1540](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1540)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_08462fdad1a7b0ec).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oclose`](../../docs/core_catalog/bindings/document.lm2#L42400)

  ------------------------------------------------------------------------- function: H5Oclose

  **Результат:** SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Форма вызова [`H5Oclose`](../../docs/core_catalog/bindings/document.lm2#L42400):**

  ```lm2
  document\hdf5\hdf5\H5Oclose(input_object_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: Закрыть открытый файловый object.

  Это компаньон H5Oopen. Он используется для закрытия любого открытого object в файле HDF5 (но не ID, которые не обозначают файловые object, например ID property lists и dataspaces). Это имеет тот же эффект, что и вызов H5Gclose, H5Dclose или H5Tclose.

  </details>

  **Реализация C:** [H5O.c:1910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=ru#line-1910)

  Источник: [H5O.c:1895](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L1895) · [H5Opublic.h:1360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1360)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_fbfd165df4c4c5b8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oclose_async`](../../docs/core_catalog/bindings/document.lm2#L44971)

  ------------------------------------------------------------------------- function: H5Oclose_async

  **Результат:** SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Форма вызова [`H5Oclose_async`](../../docs/core_catalog/bindings/document.lm2#L44971):**

  ```lm2
  document\hdf5\hdf5\H5Oclose_async(input_app_file input_app_func input_app_line input_object_id input_es_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: асинхронная версия H5Oclose.

  </details>

  **Реализация C:** [H5O.c:1937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=ru#line-1937)

  Источник: [H5O.c:1927](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L1927) · [H5Opublic.h:1367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1367)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_8fd2614a95850358).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ocopy`](../../docs/core_catalog/bindings/document.lm2#L49496)

  --------------------------------------------------------- H5Ocopy() копирует группу, dataset или зафиксированный datatype, указанный `src_name`, из файла или группы, указанных src_loc_id, в место назначения `dst_loc_id.`

  **Результат:** \herr_t

  SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Форма вызова [`H5Ocopy`](../../docs/core_catalog/bindings/document.lm2#L49496):**

  ```lm2
  document\hdf5\hdf5\H5Ocopy(input_src_loc_id input_src_name input_dst_loc_id input_dst_name input_ocpypl_id input_lcpl_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Местом назначения, указанным в dst_loc_id, может быть группа в текущем файле или местоположение в другом файле. Если dst_loc_id является идентификатором файла, копия будет помещена в корневую группу этого файла.

  Копия будет создана по пути, указанному в `dst_name`, который не должен существовать в месте назначения. Если dst_name уже существует по адресу `dst_loc_id`, H5Ocopy() завершится ошибкой. Если `dst_name` — абсолютный путь,
  копия будет создана относительно корневой группы файла.

  Копия object создается со списками свойств, указанными `ocpypl_id` и `lcpl_id.`. #H5P_DEFAULT можно передать для этих списков свойств. Поведение по умолчанию:

  - в списке свойств создания ссылок не создавать промежуточные группы.
  - список flag, указанных в списке свойств создания object, описан в H5Pset_copy_object().

  Эти списки свойств или flag можно изменить для управления
  поведение H5Ocopy() следующее:

  - В списке свойств создания ссылок lcpl_id с помощью H5Pset_create_intermediate_group() установлен flag, управляющий созданием промежуточных групп, которые могут еще не существовать.

  — Копирование зафиксированных datatype можно настроить с помощью H5Pset_copy_object(), H5Padd_merge_committed_dtype_path(),
  H5Pset_mcdt_search_cb(),  и связанных с ним function.

  — flag, управляющие другими аспектами копирования object, устанавливаются в списке свойств копирования object `ocpypl_id` с помощью H5Pset_copy_object().

  H5Ocopy() всегда будет пытаться сделать копию object, указанного в `src_name.`.

  - Если object, указанный `src_name`, представляет собой группу, содержащую программную или внешнюю ссылку, по умолчанию новая копия будет содержать программную или внешнюю ссылку с тем же значением, что и оригинал. См. H5Pset_copy_object() для дополнительных настроек.

  - Если путь, указанный в `src_name`, является или содержит программную ссылку или внешнюю ссылку, H5Ocopy() скопирует целевой object.
  Используйте H5Lcopy(), если вы хотите создать новую программную или внешнюю ссылку с тем же значением, что и исходная ссылка.

  H5Ocopy() можно использовать для копирования object в файл HDF5. Если object был изменен с момента его открытия, его следует записать обратно в файл перед использованием H5Ocopy(). object можно записать обратно либо закрыв его (H5Gclose(), H5Oclose(), H5Dclose() или H5Tclose()), либо очистив файл HDF5 (H5Fflush()).

  См. также:
  - function для изменения поведения H5Ocopy():
  - H5Padd_merge_committed_dtype_path()
  - H5Pset_copy_object()
  - H5Pset_create_intermediate_group()
  - H5Pset_mcdt_search_cb()
  - `copying_committed` - A подробное обсуждение копирования зафиксированных datatype (PDF) в
  Дополнительные темы в подпрограмме HDF5

  1.8.9 Fortran, представленной в этом выпуске.

  -------------------------------------------------------------------------
  function: H5Ocopy

  Цель: скопировать object (группу или dataset) в место назначения в файле или в нескольких файлах. PLIST_ID — это список свойств, который используется для передачи пользовательских параметров и свойств в копию. Имя dst_name не должно быть занято каким-либо другим object в целевой группе.

  H5Ocopy() завершится ошибкой, если имя целевого object существует в целевой группе.  Например, H5Ocopy(fid_src, "/dset", fid_dst, "/dset", ...)
   завершится ошибкой, если "/dset" существует в целевом файле.

  OPTIONS, что HAVE BEEN IMPLEMENTED. H5O_COPY_SHALLOW_HIERARCHY_FLAG
  Если указан этот flag, копируются только непосредственные member группы. В противном случае (по умолчанию) будут рекурсивно копироваться все object ниже группы H5O_COPY_EXPAND_SOFT_LINK_FLAG.

  Если этот flag указан, будут копироваться object, на которые указывают программные ссылки. В противном случае (по умолчанию)
  скопирует программную ссылку в том виде, в каком она есть. H5O_COPY_WITHOUT_ATTR_FLAG.

  Если этот flag указан, object будет скопирован без копирования атрибутов. В противном случае (по умолчанию) он скопирует object вместе со всеми его атрибутами. H5O_COPY_EXPAND_REFERENCE_FLAG
  1) Скопируйте object между двумя разными файлами:
  Если указан этот flag, он будет копировать object, на которые указывают ссылки, и обновлять значения ссылок в целевом файле.

  В противном случае (по умолчанию) значения ссылок в месте назначения будут установлены на ноль. Текущая реализация не обрабатывает ссылки внутри других structure datatype. Например, если member составного datatype является ссылка, H5Ocopy() скопирует это field как есть.

  Он не будет устанавливать нулевое значение, поскольку используется значение по умолчанию, и не копировать object, указанный в этом field, установлен flag 2) Скопируйте object в тот же файл:
  Этот flag не оказывает никакого влияния на H5Ocopy().
  dataset или атрибуты ссылок копируются как есть, т.е. значения ссылок целевого object совпадают со значениями исходного object

  OPTIONS, что MAY APPLY TO COPY IN FUTURE.
  H5O_COPY_EXPAND_EXT_LINK_FLAG
  Если указан этот flag, внешние ссылки будут расширены на новые object. В противном случае (по умолчанию) внешние ссылки будут сохранены такими, какие они есть (по умолчанию).

  PROPERTIES, что MAY APPLY TO COPY IN FUTURE
  Измените structure данных, например размер фрагмента. Добавьте фильтр, например сжатие данных.
  Добавьте атрибут к скопированному object(ам) с указанием даты/времени.
  для копии или другой информации об исходном файле.

  Свойство создания промежуточной группы следует передавать с использованием lcpl вместо ocpypl.

  Использование: H5Ocopy(src_loc_id, src_name, dst_loc_id, dst_name, ocpypl_id, lcpl_id)
  hid_t src_loc_id         IN: Исходный файл или идентификатор группы.
  const char *src_name     IN: Имя исходного object для копирования hid_t dst_loc_id         IN: Идентификатор целевого файла или группы const char *dst_name     IN: Имя целевого object hid_t ocpypl_id          IN: Свойства, применимые к копии hid_t lcpl_id            IN: Свойства, применимые к новой жесткой ссылке

  с: 1.8.0

  </details>

  **Реализация C:** [H5O.c:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=ru#line-527)

  Источник: [H5O.c:452](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L452) · [H5Opublic.h:853](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L853)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_ef43d33d729d0710).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ocopy_async`](../../docs/core_catalog/bindings/document.lm2#L44407)

  ------------------------------------------------------------------------- function: H5Ocopy_async

  **Результат:** SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Форма вызова [`H5Ocopy_async`](../../docs/core_catalog/bindings/document.lm2#L44407):**

  ```lm2
  document\hdf5\hdf5\H5Ocopy_async(input_app_file input_app_func input_app_line input_src_loc_id input_src_name input_dst_loc_id input_dst_name input_ocpypl_id input_lcpl_id input_es_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: Асинхронная версия H5Ocopy.

  </details>

  **Реализация C:** [H5O.c:552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=ru#line-552)

  Источник: [H5O.c:542](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L542) · [H5Opublic.h:950](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L950)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_1232e2e5aeb30201).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Odecr_refcount`](../../docs/core_catalog/bindings/document.lm2#L42409)

  ------------------------------------------------------------------------- function: H5Odecr_refcount

  **Результат:** Успех: Неотрицательный
  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5Odecr_refcount`](../../docs/core_catalog/bindings/document.lm2#L42409):**

  ```lm2
  document\hdf5\hdf5\H5Odecr_refcount(input_object_id)
  ```

  <a id="worked-capi_cac2dd5d7b073388"></a>
  **Пример на LMX · `H5Odecr_refcount`**

  Проверим ответ HDF5 после `H5Odecr_refcount`.

  ```lm2
  document\hdf5\hdf5\herr_t: status document\hdf5\hdf5\H5Odecr_refcount(object_id)
  int: failed status < 0
  ```

  Отрицательный результат означает ошибку. Нулевой и положительный коды эту проверку проходят.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: Внимание! Эта function EXTREMELY DANGEROUS!
  Неправильное использование может привести к FILE CORRUPTION, INACCESSIBLE DATA,
   и другим VERY BAD THINGS!

  Эта function уменьшает reference count "hard link" для object. Его следует использовать при удалении пользовательских ссылок, ссылающихся на object по адресу, и только после того, как H5Oincr_refcount уже был использован.

  </details>

  **Реализация C:** [H5O.c:954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=ru#line-954)

  Источник: [H5O.c:936](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L936) · [H5Opublic.h:851](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L851)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_cac2dd5d7b073388).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Odisable_mdc_flushes`](../../docs/core_catalog/bindings/document.lm2#L42420)

  ------------------------------------------------------------------------- H5Odisable_mdc_flushes(), H5Oenable_mdc_flushes()  и связанные с ним function очистки могут использоваться для управления очисткой записей из cache метаданных файла.

  **Результат:** \herr_t

  Успех: Неотрицательный
  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5Odisable_mdc_flushes`](../../docs/core_catalog/bindings/document.lm2#L42420):**

  ```lm2
  document\hdf5\hdf5\H5Odisable_mdc_flushes(input_object_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function предотвращает удаление грязных записей метаданных object или cache из cache с помощью обычной политики вытеснения/очистки cache. Вместо этого пользователи должны вручную очищать cache или записи для отдельных object с помощью соответствующих вызовов H5Fflush(), H5Dflush(), H5Gflush(), H5Tflush() и H5Oflush().

  Записями cache метаданных можно управлять как на уровне отдельных object HDF5 (dataset, группы, зафиксированные datatype), так и на уровне всего cache метаданных.

  -------------------------------------------------------------------------
  function: H5Odisable_mdc_flushes

  Цель: "Cork" object, сохраняющий грязные записи, связанные с object, в cache метаданных.

  Примечание. object HDF5 включают dataset, группы и зафиксированные datatype. Только
  В function можно передать идентификаторы #hid_t, представляющие эти object. Передача идентификатора #hid_t, который представляет любой другой object HDF5, считается ошибкой.

  Передача идентификатора файла HDF5 (полученного из H5Fopen() или H5Fcreate()) в эту function является ошибкой. Неправильное использование этой function может привести к исчерпанию доступной memory cache.  object можно вернуть к режиму автоматической очистки по умолчанию с помощью H5Oenable_mdc_flushes(). Предотвращение очистки относится только к новым или измененным записям метаданных.

  Чистые записи можно удалить из cache. Вызов этой function для object, для которого уже отключена очистка, вернет ошибку.

  с: 1.10.0

  </details>

  **Реализация C:** [H5O.c:2022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=ru#line-2022)

  Источник: [H5O.c:2010](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L2010) · [H5Opublic.h:1456](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1456)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_7c3bfe7818211158).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oenable_mdc_flushes`](../../docs/core_catalog/bindings/document.lm2#L42431)

  ------------------------------------------------------------------------- H5Oenable_mdc_flushes(), H5Odisable_mdc_flushes()  и связанные с ним function очистки могут использоваться для управления очисткой записей из cache метаданных файла.

  **Результат:** \herr_t

  Успех: Неотрицательный
  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5Oenable_mdc_flushes`](../../docs/core_catalog/bindings/document.lm2#L42431):**

  ```lm2
  document\hdf5\hdf5\H5Oenable_mdc_flushes(input_object_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function позволяет удалять из cache ненужные записи метаданных object или cache с помощью обычной политики вытеснения/очистки cache.

  Записями cache метаданных можно управлять как на уровне отдельных object HDF5 (dataset, группы, зафиксированные datatype), так и на уровне всего cache метаданных.

  -------------------------------------------------------------------------
  function: H5Oenable_mdc_flushes

  Назначение: "Uncork" object, позволяющий удалять ненужные записи, связанные с object.

  Примечание. object HDF5 включают dataset, группы и зафиксированные datatype. Только
  В function можно передать идентификаторы #hid_t, представляющие эти object. Передача идентификатора #hid_t, который представляет любой другой object HDF5, считается ошибкой.

  Передача идентификатора файла HDF5 (полученного из H5Fopen() или H5Fcreate()) в эту function является ошибкой. Использование этой function для object, для которого не отключена очистка, считается ошибкой. Состояние object можно определить с помощью H5Oare_mdc_flushes_disabled().  object будет возвращен к алгоритму очистки по умолчанию при его закрытии.

  Все object будут возвращены к алгоритму очистки по умолчанию при закрытии файла. Записи object не обязательно будут сброшены в результате вызова этой function.

  с: 1.10.0

  </details>

  **Реализация C:** [H5O.c:2092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=ru#line-2092)

  Источник: [H5O.c:2080](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L2080) · [H5Opublic.h:1499](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1499)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_edc88602ee9883b8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oexists_by_name`](../../docs/core_catalog/bindings/document.lm2#L49337)

  --------------------------------------------------------- H5Oexists_by_name() позволяет приложению определить, разрешается ли ссылка `name` в группе или файле, указанном с помощью `loc_id`, в object HDF5 для открытия или ссылка висит. Ссылка может быть любого type, но жесткие ссылки всегда преобразуются в object и не требуют проверки.

  **Результат:** Возвращает положительное значение, если object, на который указывает комбинация `loc_id` и `name`, существует.
  Возвращает 0, если object, на который указывает комбинация `loc_id` и `name`, не существует.
  Возвращает отрицательное значение в случае сбоя function.

  Успех: верно/неверно
  Ошибка: FAIL.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Oexists_by_name`](../../docs/core_catalog/bindings/document.lm2#L49337):**

  ```lm2
  document\hdf5\hdf5\H5Oexists_by_name(input_loc_id input_name input_lapl_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обратите внимание, что H5Oexists_by_name() проверяет только существование целевого object. Если `name` включает относительный или абсолютный путь к целевой ссылке, необходимо проверить промежуточные шаги по пути, прежде чем можно будет безопасно проверить существование целевой ссылки. Если путь не проверен и промежуточный элемент пути не существует, H5Oexists_by_name() завершится ошибкой. Пример в следующем абзаце иллюстрирует один из пошаговых method проверки существования ссылки с относительным или абсолютным путем.

  Пример. Используйте следующие шаги, чтобы проверить существование ссылки `datasetD` в группе `group` group1/group2/softlink_to_group3/, где `group1` является member группы, указанной `loc_id`:

  - Сначала используйте H5Lexists(), чтобы убедиться, что ссылка с именем `group1` существует.
  - Если `group1` существует, используйте H5Oexists_by_name(), чтобы убедиться, что ссылка `group1` разрешается в object.
  - Если `group1` существует, снова используйте H5Lexists(), на этот раз с именем `group1`/group2, чтобы убедиться, что ссылка `group2` существует в `group1.`.
  - Если ссылка `group2` существует, используйте H5Oexists_by_name(), чтобы убедиться, что `group1`/group2 разрешается в object.
  - Если `group2` существует, снова используйте H5Lexists(), на этот раз с именем `group1`/group2/softlink_to_group3, чтобы убедиться, что ссылка `softlink_to_group3` существует в `group2.`.
  - Если ссылка `softlink_to_group3` существует, используйте H5Oexists_by_name(), чтобы убедиться, что `group1`/group2/softlink_to_group3 разрешается в object.
  - Если `softlink_to_group3` существует, теперь вы можете безопасно использовать H5Lexists с именем `group1`/group2/softlink_to_group3/datasetD , чтобы убедиться, что целевая ссылка `datasetD` существует.
  - И, наконец, если ссылка `datasetD` существует, используйте H5Oexists_by_name, чтобы убедиться, что `group1`/group2/softlink_to_group3/datasetD
   разрешается в object.

  Если для проверяемой ссылки указан абсолютный путь, следует использовать тот же подход, но начиная с первого
  ссылка в корневой группе файла. Например, если бы `datasetD` находился в \c /group1/group2/softlink_to_group3, при первом вызове H5Lexists() имя было бы установлено в \c /group1.

  Обратите внимание, что это схематично и не включает в себя все необходимые детали. Например, в зависимости от обстоятельств приложению может потребоваться также проверка type object.

  Подпрограмма 1.8.11 Fortran, представленная в этом выпуске.

  -------------------------------------------------------------------------
  function: H5Oexists_by_name

  Цель: определить, существует ли связанный object.

  предупреждение: \Bold{Режимы отказа:}
  предупреждение: если `loc_id` и `name` существуют, но комбинация не разрешается в object, function вернет 0 (ноль); в этом случае function не дает сбоя.
  предупреждение: если местоположение или ссылка, указанные комбинацией `loc_id` и `name`, не существует, function завершится ошибкой и вернет отрицательное значение.
  предупреждение: Обратите внимание, что проверка существования object в файле HDF5 представляет собой многоэтапный процесс.

  Приложение может быть уверено в том, что object не существует, только если H5Lexists() и H5Oexists_by_name() использовались для проверки существования ссылок и групп в иерархии над этим object. В приведенном выше примере в описании function представлено пошаговое описание процесса проверки.

  с: 1.8.5

  </details>

  **Реализация C:** [H5O.c:999](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=ru#line-999)

  Источник: [H5O.c:988](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L988) · [H5Opublic.h:379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L379)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_a3b340ab16c5b472).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oflush`](../../docs/core_catalog/bindings/document.lm2#L42377)

  ------------------------------------------------------------------------- function: H5Oflush

  **Результат:** Неотрицательный в случае успеха, отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Oflush`](../../docs/core_catalog/bindings/document.lm2#L42377):**

  ```lm2
  document\hdf5\hdf5\H5Oflush(input_obj_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: Сбрасывает на диск все buffer, связанные с object.

  </details>

  **Реализация C:** [H5O.c:632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=ru#line-632)

  Источник: [H5O.c:622](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L622) · [H5Opublic.h:1407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1407)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_83f00433a10bca4a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oflush_async`](../../docs/core_catalog/bindings/document.lm2#L44949)

  ------------------------------------------------------------------------- function: H5Oflush_async

  **Результат:** SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Форма вызова [`H5Oflush_async`](../../docs/core_catalog/bindings/document.lm2#L44949):**

  ```lm2
  document\hdf5\hdf5\H5Oflush_async(input_app_file input_app_func input_app_line input_obj_id input_es_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Назначение: Асинхронная версия H5Oflush.

  </details>

  **Реализация C:** [H5O.c:656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=ru#line-656)

  Источник: [H5O.c:646](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L646) · [H5Opublic.h:1414](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1414)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_9a9d2d789b418c14).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oget_comment`](../../docs/core_catalog/bindings/document.lm2#L53521)

  ------------------------------------------------------------------------- H5Oget_comment() извлекает комментарий для указанного object в buffer `comment.`

  **Результат:** В случае успеха возвращает количество символов в комментарии, не включая знак завершения `NULL`, или ноль (`0`), если у object нет комментариев. Возвращаемое значение может быть больше, чем `bufsize.`. В противном случае возвращается отрицательное значение.

  **Форма вызова [`H5Oget_comment`](../../docs/core_catalog/bindings/document.lm2#L53521):**

  ```lm2
  document\hdf5\hdf5\H5Oget_comment(input_obj_id input_comment input_bufsize)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Целевой object указывается идентификатором `object_id.`.

  Размер buffer `comment` в byte, включая терминатор `NULL`, указан в `bufsize.`. Если `bufsize` неизвестен, предварительный вызов H5Oget_comment() с pointer `comment`, установленным в `NULL`, вернет размер комментария без терминатор `NULL`.

  Если для `bufsize` установлено меньшее значение, чем описано выше, в `comment.` возвращаются только byte комментария `bufsize` без терминатора `NULL`.

  Если у object нет комментария, в подпрограмме `comment.`

  1.8.11 Fortran, представленной в этом выпуске, возвращается пустая string.

  с: 1.8.0

  </details>

  **Реализация C:** [H5O.c:1574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=ru#line-1574)

  Источник: [H5Opublic.h:1043](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1043) · [H5Opublic.h:1081](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1081)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_0815762e743e7333).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oget_comment_by_name`](../../docs/core_catalog/bindings/document.lm2#L50328)

  ------------------------------------------------------------------------- H5Oget_comment_by_name() извлекает комментарий для object в buffer `comment.`

  **Результат:** В случае успеха возвращает количество символов в комментарии, не включая знак завершения `NULL`, или ноль (`0`), если у object нет комментариев. Возвращаемое значение может быть больше `bufsize.`. В противном случае возвращается отрицательное значение.

  **Форма вызова [`H5Oget_comment_by_name`](../../docs/core_catalog/bindings/document.lm2#L50328):**

  ```lm2
  document\hdf5\hdf5\H5Oget_comment_by_name(input_loc_id input_name input_comment input_bufsize input_lapl_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Целевой object указывается `loc_id`, а `name.`
  loc_id  может указать любой object в файле.
  имя может быть одним из следующих:

  - Имя object относительно `loc_id`
  - Абсолютное имя object, начиная с \c /, корневой группы файла.
  - Точка (`.`), если `loc_id` полностью определяет object.

  Размер комментария в byte, включая терминатор `NULL`, указывается в `bufsize.`. Если `bufsize` неизвестен, предварительный вызов H5Oget_comment_by_name() с pointer `comment`, установленным в `NULL`, вернет размер комментария без Терминатор `NULL`.

  Если для `bufsize` установлено меньшее значение, чем описано выше, в `comment.` возвращаются только byte комментария `bufsize` без терминатора `NULL`.

  Если у object нет комментария, в `comment.`

  lapl_id  возвращается пустая string, содержащая идентификатор списка свойств доступа по ссылке. Список свойств доступа к ссылке может использоваться при переходе по ссылкам для доступа к object.

  Подпрограмма 1.8.11 Fortran, представленная в этом выпуске.

  с: 1.8.0

  </details>

  **Реализация C:** [H5O.c:1627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=ru#line-1627)

  Источник: [H5Opublic.h:1083](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1083) · [H5Opublic.h:1133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1133)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_12861e848a603282).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oget_info1`](../../docs/core_catalog/bindings/document.lm2#L53084)

  ------------------------------------------------------------------------- H5Oget_info1() определяет object по его идентификатору `loc_id` и извлекает метаданные, описывающие этот object в `oinfo.`.

  **Результат:** \herr_t

  **Форма вызова [`H5Oget_info1`](../../docs/core_catalog/bindings/document.lm2#L53084):**

  ```lm2
  document\hdf5\hdf5\H5Oget_info1(input_loc_id input_oinfo)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  1.10.5  Макрос #H5Oget_info был удален, а function H5Oget_info1() была скопирована в H5Oget_info().
  1.10.3 . function H5Oget_info() была скопирована в H5Oget_info1(), и был создан макрос #H5Oget_info.
  1.8.15 Добавлено примечание о допустимых значениях field `version` в structure H5O_hdr_info_t.
  Подпрограмма 1.8.11 Fortran, представленная в этом выпуске.
  1.8.10 Добавлена ​​structure #H5O_type_t в раздел «Описание». \n structure H5O_hdr_info_t отделена от #H5O_info_t в разделе «Описание». \n Уточнено определение и реализация field времени.

  устарела: Начиная с HDF5-1.12 , эта function устарела в пользу function H5Oget_info3() или макроса #H5Oget_info.

  Примечание. Если вы перебираете множество различных object для получения информации с помощью подпрограмм семейства H5Oget_info(), вы можете наблюдать увеличение memory. Это может быть связано с memory allocation для метаданных, таких как заголовки object и сообщения, когда итерированные object помещаются в cache метаданных.
  примечание:
  Если наращивание memory нежелательно, вы можете настроить cache меньшего размера с помощью H5Fset_mdc_config() или установить список свойств доступа к файлам с помощью H5Pset_mdc_config(). cache меньшего размера приведет к принудительному удалению записей метаданных из cache, тем самым освобождая memory, связанную с записями.

  с: 1.8.0

  </details>

  **Реализация C:** [H5Odeprec.c:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Odeprec.c&lang=ru#line-418)

  Источник: [H5Opublic.h:1825](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1825) · [H5Opublic.h:1869](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1869)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_c9a13f51b0d192b4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oget_info2`](../../docs/core_catalog/bindings/document.lm2#L53103)

  ------------------------------------------------------------------------ H5Oget_info2() определяет object по его идентификатору `loc_id` и извлекает метаданные, описывающие этот object в `oinfo` , H5O_info1_t `struct.` . Этот type `struct` описан в H5Oget_info1().

  **Результат:** \herr_t

  **Форма вызова [`H5Oget_info2`](../../docs/core_catalog/bindings/document.lm2#L53103):**

  ```lm2
  document\hdf5\hdf5\H5Oget_info2(input_loc_id input_oinfo input_fields)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter `fields` содержит flag, определяющие, какие field будут заполнены в H5O_info1_t `struct` , возвращаемом в `oinfo.`. Эти flag определены в файле H5Opublic.h:

  \obj_info_fields

  устарела: Начиная с HDF5-1.12 , эта function устарела в пользу function H5Oget_info3() или макроса H5Oget_info().

  Примечание. Если вы перебираете множество различных object для получения информации с помощью подпрограмм семейства H5Oget_info(), вы можете наблюдать увеличение memory. Это может быть связано с memory allocation для метаданных, таких как заголовки object и сообщения, когда итерированные object помещаются в cache метаданных.
  примечание:
  Если наращивание memory нежелательно, вы можете настроить cache меньшего размера с помощью H5Fset_mdc_config() или установить список свойств доступа к файлам с помощью H5Pset_mdc_config(). cache меньшего размера приведет к принудительному удалению записей метаданных из cache, тем самым освобождая memory, связанную с записями.

  с: 1.10.3

  </details>

  **Реализация C:** [H5Odeprec.c:595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Odeprec.c&lang=ru#line-595)

  Источник: [H5Opublic.h:1955](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1955) · [H5Opublic.h:1995](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1995)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_b5988cd436d6e301).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oget_info3`](../../docs/core_catalog/bindings/document.lm2#L53121)

  ------------------------------------------------------------------------- H5Oget_info3() определяет object по его идентификатору `loc_id` и извлекает метаданные, описывающие этот object в `oinfo.`.

  **Результат:** \herr_t

  **Форма вызова [`H5Oget_info3`](../../docs/core_catalog/bindings/document.lm2#L53121):**

  ```lm2
  document\hdf5\hdf5\H5Oget_info3(input_loc_id input_oinfo input_fields)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter `fields` содержит flag, определяющие, какие field будут заполнены в H5O_info2_t `struct` , возвращаемом в `oinfo.`. Эти flag определены в файле H5Opublic.h:

  \obj_info_fields

  Пример. Фрагмент примера из файла example/h5_attribute.c:

  h5_attribute.c H5Oget_info3_snip

  Примечание. Если вы перебираете множество различных object для получения информации с помощью подпрограмм семейства H5Oget_info(), вы можете наблюдать увеличение memory. Это может быть связано с memory allocation для метаданных, таких как заголовки object и сообщения, когда итерированные object помещаются в cache метаданных.
  примечание:
  Если наращивание memory нежелательно, вы можете настроить cache меньшего размера с помощью H5Fset_mdc_config() или установить список свойств доступа к файлам с помощью H5Pset_mdc_config(). cache меньшего размера приведет к принудительному удалению записей метаданных из cache, тем самым освобождая memory, связанную с записями.

  с: 1.12.0

  </details>

  **Реализация C:** [H5O.c:1056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=ru#line-1056)

  Источник: [H5Opublic.h:472](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L472) · [H5Opublic.h:513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L513)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_3d94c463d9bbb77c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oget_info_by_idx1`](../../docs/core_catalog/bindings/document.lm2#L48010)

  -------------------------------------------------------------------------

  **Результат:** \herr_t

  **Форма вызова [`H5Oget_info_by_idx1`](../../docs/core_catalog/bindings/document.lm2#L48010):**

  ```lm2
  document\hdf5\hdf5\H5Oget_info_by_idx1(input_loc_id input_group_name input_idx_type input_order input_n input_oinfo input_lapl_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  H5Oget_info_by_idx1() извлекает метаданные, описывающие object в `struct` `oinfo`, as, заданные местоположением, loc_id, именем группы, `group_name`, index, по которому отслеживаются object в этой группе, `idx_type`, порядком, в котором должен проходить index, `order` и позиция object n внутри этого index.

  Если `loc_id` полностью определяет группу, в которой находится object, group_name может быть точкой (`.`).

  Список свойств доступа по ссылке `lapl_id` в настоящее время не используется; его следует передать как #H5P_DEFAULT.

  1.10.5 . Макрос #H5Oget_info_by_idx был удален, а function H5Oget_info_by_idx() была скопирована в H5Oget_info_by_idx1().
  1.10.3 . function H5Oget_info_by_idx() была скопирована в H5Oget_info_by_idx1(), и был создан макрос #H5Oget_info_by_idx.
  Подпрограмма 1.8.11 Fortran, представленная в этом выпуске.

  устарела: Начиная с HDF5-1.12 , эта function устарела в пользу function H5Oget_info_by_idx3() или макроса H5Oget_info_by_idx().

  с: 1.8.0

  </details>

  **Реализация C:** [H5Odeprec.c:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Odeprec.c&lang=ru#line-529)

  Источник: [H5Opublic.h:1910](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1910) · [H5Opublic.h:1952](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1952)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_9b6e86efbae1a570).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oget_info_by_idx2`](../../docs/core_catalog/bindings/document.lm2#L48037)

  -------------------------------------------------------------------------

  **Результат:** \herr_t

  **Форма вызова [`H5Oget_info_by_idx2`](../../docs/core_catalog/bindings/document.lm2#L48037):**

  ```lm2
  document\hdf5\hdf5\H5Oget_info_by_idx2(input_loc_id input_group_name input_idx_type input_order input_n input_oinfo input_fields input_lapl_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  H5Oget_info_by_idx2() извлекает метаданные, описывающие object в `struct` `oinfo`, as, заданные местоположением, loc_id, именем группы, `group_name`, index, по которому отслеживаются object в этой группе, `idx_type`, порядком, в котором index должен проходиться, `order` и позиция object n внутри этого index.

  oinfo, в котором возвращается информация об object, представляет собой `struct` type H5O_info1_t.  Этот и другие type `struct`, используемые H5Oget_info_by_idx2(), описаны в H5Oget_info_by_idx1().

  Если `loc_id` полностью определяет группу, в которой находится object, i`group_name` может быть точкой (`.`).

  parameter `fields` содержит flag, определяющие, какие field будут заполнены в H5O_info1_t `struct` , возвращаемом в `oinfo.`. Эти flag определены в файле H5Opublic.h:
  \obj_info_fields

  Список свойств доступа по ссылке `lapl_id` в настоящее время не используется; его следует передать как #H5P_DEFAULT.

  устарела: Начиная с HDF5-1.12 , эта function устарела в пользу function H5Oget_info_by_idx3() или макроса #H5Oget_info_by_idx.

  с: 1.10.3

  </details>

  **Реализация C:** [H5Odeprec.c:710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Odeprec.c&lang=ru#line-710)

  Источник: [H5Opublic.h:2037](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L2037) · [H5Opublic.h:2083](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L2083)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_125c821ecda578eb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oget_info_by_idx3`](../../docs/core_catalog/bindings/document.lm2#L48064)

  -------------------------------------------------------------------------

  **Результат:** \herr_t

  **Форма вызова [`H5Oget_info_by_idx3`](../../docs/core_catalog/bindings/document.lm2#L48064):**

  ```lm2
  document\hdf5\hdf5\H5Oget_info_by_idx3(input_loc_id input_group_name input_idx_type input_order input_n input_oinfo input_fields input_lapl_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  H5Oget_info_by_idx3() извлекает метаданные, описывающие object в `struct` `oinfo`, as, заданные местоположением, loc_id, именем группы, `group_name`, index, по которому отслеживаются object в этой группе, `idx_type`, порядком, в котором index должен проходиться, `order` и позиция object n внутри этого index.

  Если `loc_id` полностью определяет группу, в которой находится object, group_name может быть точкой (`.`).

  parameter `fields` содержит flag, определяющие, какие field будут заполнены в H5O_info2_t `struct` , возвращаемом в `oinfo.`. Эти flag определены в файле H5Opublic.h:
  \obj_info_fields

  Список свойств доступа по ссылке `lapl_id` в настоящее время не используется; его следует передать как #H5P_DEFAULT.

  Пример Пример фрагмента файла test/titerate.c:
  titerate.c H5Oget_info_by_idx3_snip

  с: 1.12.0

  </details>

  **Реализация C:** [H5O.c:1218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=ru#line-1218)

  Источник: [H5Opublic.h:566](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L566) · [H5Opublic.h:609](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L609)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_cf8a053a0b36357c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oget_info_by_name1`](../../docs/core_catalog/bindings/document.lm2#L50157)

  ------------------------------------------------------------------------ H5Oget_info_by_name1() определяет местоположение и имя object, `loc_id` и `name` соответственно, и извлекает метаданные, описывающие этот object в `oinfo`, H5O_info1_t `struct.`.

  **Результат:** \herr_t

  **Форма вызова [`H5Oget_info_by_name1`](../../docs/core_catalog/bindings/document.lm2#L50157):**

  ```lm2
  document\hdf5\hdf5\H5Oget_info_by_name1(input_loc_id input_name input_oinfo input_lapl_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  `struct` H5O_info1_t  определен в H5Opublic.h и описан в записи function H5Oget_info1().

  Список свойств доступа по ссылке `lapl_id` в настоящее время не используется; его следует передать как #H5P_DEFAULT.

  1.10.5 . Макрос #H5Oget_info_by_name был удален, а function H5Oget_info_by_name1() была скопирована в H5Oget_info_by_name().
  1.10.3 . function H5Oget_info_by_name() была скопирована в H5Oget_info_by_name1(), и был создан макрос #H5Oget_info_by_name.
  Подпрограмма 1.8.8 Fortran 2003 и производный type `h5o_info_t`, представленные в этом выпуске.

  устарела: Начиная с HDF5-1.12 , эта function устарела в пользу function H5Oget_info_by_name2() или макроса #H5Oget_info_by_name.

  с: 1.8.0

  </details>

  **Реализация C:** [H5Odeprec.c:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Odeprec.c&lang=ru#line-468)

  Источник: [H5Opublic.h:1871](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1871) · [H5Opublic.h:1908](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1908)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_1847d993ceb21a99).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oget_info_by_name2`](../../docs/core_catalog/bindings/document.lm2#L50180)

  ------------------------------------------------------------------------ H5Oget_info_by_name2() определяет местоположение и имя object, `loc_id` и имя соответственно, и извлекает метаданные, описывающие этот object в `oinfo`, H5O_info1_t `struct.`.

  **Результат:** \herr_t

  **Форма вызова [`H5Oget_info_by_name2`](../../docs/core_catalog/bindings/document.lm2#L50180):**

  ```lm2
  document\hdf5\hdf5\H5Oget_info_by_name2(input_loc_id input_name input_oinfo input_fields input_lapl_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  `struct` H5O_info1_t  определен в H5Opublic.h и описан в записи function H5Oget_info1().

  parameter `fields` содержит flag, определяющие, какие field будут заполнены в H5O_info1_t `struct` , возвращаемом в oinfo. Эти flag определены в файле H5Opublic.h:

  \obj_info_fields

  Список свойств доступа по ссылке `lapl_id` в настоящее время не используется; его следует передать как #H5P_DEFAULT.

  устарела: Начиная с HDF5-1.12 , эта function устарела в пользу function H5Oget_info_by_name3() или макроса H5Oget_info_by_name().

  с: 1.10.3

  </details>

  **Реализация C:** [H5Odeprec.c:646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Odeprec.c&lang=ru#line-646)

  Источник: [H5Opublic.h:1997](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1997) · [H5Opublic.h:2034](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L2034)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_fe8e5af23855db88).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oget_info_by_name3`](../../docs/core_catalog/bindings/document.lm2#L50203)

  ------------------------------------------------------------------------ H5Oget_info_by_name3() определяет местоположение и имя object, loc_id и `name` соответственно, и извлекает метаданные, описывающие этот object, в `oinfo`, структуре H5O_info2_t.

  **Результат:** \herr_t

  **Форма вызова [`H5Oget_info_by_name3`](../../docs/core_catalog/bindings/document.lm2#L50203):**

  ```lm2
  document\hdf5\hdf5\H5Oget_info_by_name3(input_loc_id input_name input_oinfo input_fields input_lapl_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter `fields` содержит flag, определяющие, какие field будут заполнены в H5O_info2_t `struct` , возвращаемом в `oinfo.`. Эти flag определены в файле H5Opublic.h:

  \obj_info_fields

  Список свойств доступа по ссылке `lapl_id` в настоящее время не используется; его следует передать как #H5P_DEFAULT.

  Пример Пример фрагмента из test/vol.c:
  том c H5Oget_info_by_name3_snip

  с: 1.12.0

  </details>

  **Реализация C:** [H5O.c:1150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=ru#line-1150)

  Источник: [H5Opublic.h:515](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L515) · [H5Opublic.h:550](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L550)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_f52c6e782c20e662).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oget_info_by_name_async`](../../docs/core_catalog/bindings/document.lm2#L44691)

  **Форма вызова [`H5Oget_info_by_name_async`](../../docs/core_catalog/bindings/document.lm2#L44691):**

  ```lm2
  document\hdf5\hdf5\H5Oget_info_by_name_async(input_app_file input_app_func input_app_line input_loc_id input_name input_oinfo input_fields input_lapl_id input_es_id)
  ```

  **Реализация C:** [H5O.c:1175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=ru#line-1175)

  Источник: [H5Opublic.h:558](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L558) · [H5Opublic.h:1676](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1676)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_bacc3378e0e24800).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oget_native_info`](../../docs/core_catalog/bindings/document.lm2#L53156)

  ------------------------------------------------------------------------- H5Oget_native_info() извлекает информацию о собственном format файла для object, указанного `loc_id.`.

  **Результат:** \herr_t

  **Форма вызова [`H5Oget_native_info`](../../docs/core_catalog/bindings/document.lm2#L53156):**

  ```lm2
  document\hdf5\hdf5\H5Oget_native_info(input_loc_id input_oinfo input_fields)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter `fields` указывает, какие field заполнять в H5O_native_info_t. Возможные значения, определенные в H5Opublic.h:

  это H5O_native_info_fields_snip

  Пример Пример фрагмента файла test/tfile.c:

  tfile.c H5Oget_native_info_snip

  с: 1.12.0

  </details>

  **Реализация C:** [H5O.c:1281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=ru#line-1281)

  Источник: [H5Opublic.h:613](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L613) · [H5Opublic.h:641](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L641)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_457fc4ac49df69fe).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oget_native_info_by_idx`](../../docs/core_catalog/bindings/document.lm2#L48091)

  -------------------------------------------------------------------------

  **Результат:** \herr_t

  **Форма вызова [`H5Oget_native_info_by_idx`](../../docs/core_catalog/bindings/document.lm2#L48091):**

  ```lm2
  document\hdf5\hdf5\H5Oget_native_info_by_idx(input_loc_id input_group_name input_idx_type input_order input_n input_oinfo input_fields input_lapl_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  H5Oget_native_info_by_idx() извлекает информацию о собственном format файла для object, указанного `loc_id`, имени группы `group_name`, index, по которому отслеживаются object в группе, `idx_type`, порядка перемещения index `order` и позиции object n внутри этого index.

  parameter `fields` указывает, какие field заполнять в H5O_native_info_t.
  Возможные значения, определенные в H5Opublic.h:
  это H5O_native_info_fields_snip

  Список свойств доступа по ссылке `lapl_id` в настоящее время не используется; его следует передать как #H5P_DEFAULT.

  с: 1.12.0

  </details>

  **Реализация C:** [H5O.c:1394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=ru#line-1394)

  Источник: [H5Opublic.h:676](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L676) · [H5Opublic.h:710](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L710)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_a52864e69c845ef2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oget_native_info_by_name`](../../docs/core_catalog/bindings/document.lm2#L50225)

  ------------------------------------------------------------------------- H5Oget_native_info_by_name() извлекает информацию о собственном format файла для object, указанного `loc_id`, и имени \p name.

  **Результат:** \herr_t

  **Форма вызова [`H5Oget_native_info_by_name`](../../docs/core_catalog/bindings/document.lm2#L50225):**

  ```lm2
  document\hdf5\hdf5\H5Oget_native_info_by_name(input_loc_id input_name input_oinfo input_fields input_lapl_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter `fields` какие field заполнять в H5O_native_info_t.
  Возможные значения, определенные в H5Opublic.h:

  это H5O_native_info_fields_snip

  Пример Пример фрагмента файла test/tfile.c:
  tfile.c H5Oget_native_info_by_name_snip

  с: 1.12.0

  </details>

  **Реализация C:** [H5O.c:1331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=ru#line-1331)

  Источник: [H5Opublic.h:643](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L643) · [H5Opublic.h:673](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L673)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_e25029acc1a6d278).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oincr_refcount`](../../docs/core_catalog/bindings/document.lm2#L42440)

  ------------------------------------------------------------------------- function: H5Oincr_refcount

  **Результат:** Успех: Неотрицательный
  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5Oincr_refcount`](../../docs/core_catalog/bindings/document.lm2#L42440):**

  ```lm2
  document\hdf5\hdf5\H5Oincr_refcount(input_object_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: Внимание! Эта function EXTREMELY DANGEROUS!
  Неправильное использование может привести к FILE CORRUPTION, INACCESSIBLE DATA,
   и другим VERY BAD THINGS!

  Эта function увеличивает reference count "hard link" для object. Его следует использовать при создании определяемой пользователем ссылки, которая ссылается на object по адресу. При удалении ссылки следует использовать H5Odecr_refcount.

  </details>

  **Реализация C:** [H5O.c:902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=ru#line-902)

  Источник: [H5O.c:884](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L884) · [H5Opublic.h:816](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L816)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_5b1ce120d7ea4f8e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Olink`](../../docs/core_catalog/bindings/document.lm2#L51010)

  ------------------------------------------------------------------------- H5Olink() создает новую жесткую ссылку на object в файле HDF5. new_loc_id и \p `new_link_name` указывают расположение и имя новой ссылки, а `object_id` идентифицирует object, на который указывает ссылка.

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Пример из документации:**

  ```c

       // Creates a link creation property list (LCPL).
       hid_t lcpl_id = H5Pcreate(H5P_LINK_CREATE);

       // Sets "create missing intermediate groups" property in that LCPL.
       int status = H5Pset_create_intermediate_group(lcpl_id, true);

       // Creates a group without linking it into the file structure.
       hid_t gid  = H5Gcreate_anon(file_id, H5P_DEFAULT, H5P_DEFAULT);

       // Links group into file structure.
       status = H5Olink(gid, file_id, "/A/B01/C", lcpl_id, H5P_DEFAULT);

  ```

  **Форма вызова [`H5Olink`](../../docs/core_catalog/bindings/document.lm2#L51010):**

  ```lm2
  document\hdf5\hdf5\H5Olink(input_obj_id input_new_loc_id input_new_name input_lcpl_id input_lapl_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  H5Olink() предназначен для двух целей:
  - Чтобы создать первую жесткую ссылку на object, который только что был создан с помощью H5Dcreate_anon(), H5Gcreate_anon(),  или H5Tcommit_anon().
  - Чтобы добавить дополнительную structure к существующему файлу, чтобы, например, object мог использоваться несколькими группами.

  lcpl и `lapl` — это списки свойств создания и доступа к новой ссылке.

  Пример:
  Чтобы создать новую ссылку на object и одновременно создать отсутствующие промежуточные группы: Предположим, что приложение должно создать группу C с путем /A/B01/C, но во время выполнения может не знать, существуют ли группы A и B01. Следующий код гарантирует, что эти группы будут созданы, если они отсутствуют:

  Обратите внимание: если object не предназначен для временного использования, вызов H5O_LINK является обязательным, если object, созданный с помощью одной из function H5*_CREATE_ANON  (или с помощью H5T_COMMIT_ANON), должен быть сохранен в файле; без вызова H5O_LINK object не будет связан с файловой structure HDF5 и будет удален при закрытии файла.

  Подпрограмма 1.8.1 Fortran, представленная в этом выпуске.

  -------------------------------------------------------------------------
  function: H5Olink

  Цель: Создает жесткую ссылку из NEW_NAME на object, указанный OBJ_ID, используя свойства, определенные в списке свойств создания ссылки LCPL.

  Эту function следует использовать для связи только что созданных object.

  NEW_NAME интерпретируется относительно NEW_LOC_ID, который представляет собой либо файл ID, либо группу ID.

  с: 1.8.0

  </details>

  **Реализация C:** [H5O.c:805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=ru#line-805)

  Источник: [H5O.c:786](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L786) · [H5Opublic.h:714](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L714)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_89b3bdb19e326fab).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oopen`](../../docs/core_catalog/bindings/document.lm2#L49286)

  --------------------------------------------------------- H5Oopen() открывает группу, dataset или зафиксированный (именованный) datatype, указанный местоположением `loc_id` и именем пути `name`, в файле HDF5.

  **Результат:** \hid_ti{object}

  Успех: идентификатор открытого object.

  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Oopen`](../../docs/core_catalog/bindings/document.lm2#L49286):**

  ```lm2
  document\hdf5\hdf5\H5Oopen(input_loc_id input_name input_lapl_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function открывает object таким же образом, как H5Gopen(), H5Topen() и H5Dopen().
  Однако H5Oopen() не требует предварительного знания type object.
  Это может быть полезно для пользовательских ссылок, например, когда может быть известен только путь.

  H5Oopen() нельзя использовать для открытия dataspace, атрибута, списка свойств или файла.

  После того, как object неизвестного type был открыт с помощью H5Oopen(), type этого object можно определить с помощью вызова H5Iget_type().

  loc_id может быть файлом, группой, dataset, именованным datatype или атрибутом.
  Если для `loc_id` указан атрибут, то будет доступен object, к которому прикреплен атрибут.

  имя должно быть путем к этому object относительно `loc_id.`

  lapl_id  — это список свойств доступа к ссылке, связанный со ссылкой, указывающей на object.  Если свойства доступа к ссылке по умолчанию подходят, их можно передать как #H5P_DEFAULT.

  Когда он больше не нужен, открытый object следует закрыть с помощью H5Oclose(), H5Gclose(), H5Tclose() или H5Dclose().

  Подпрограмма 1.8.1 Fortran, представленная в этом выпуске.

  -------------------------------------------------------------------------
  function: H5Oopen

  Цель: открывает object в файле HDF5.

  Эта function открывает object так же, как это делают H5Gopen2, H5Topen2 и H5Dopen2. Однако H5Oopen не требует предварительного знания type object. Это может быть полезно в определяемых пользователем ссылках, например, когда известен только путь.

  Открытый object следует снова закрыть с помощью H5Oclose или H5Gclose, H5Tclose или H5Dclose.

  с: 1.8.0

  </details>

  **Реализация C:** [H5O.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=ru#line-150)

  Источник: [H5O.c:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L129) · [H5Opublic.h:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L234)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_b49676ff35e602c7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oopen_async`](../../docs/core_catalog/bindings/document.lm2#L44520)

  ------------------------------------------------------------------------- function: H5Oopen_async

  **Результат:** Успех: идентификатор открытого object.
  Ошибка: H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Форма вызова [`H5Oopen_async`](../../docs/core_catalog/bindings/document.lm2#L44520):**

  ```lm2
  document\hdf5\hdf5\H5Oopen_async(input_app_file input_app_func input_app_line input_loc_id input_name input_lapl_id input_es_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Назначение: Асинхронная версия H5Oopen.

  </details>

  **Реализация C:** [H5O.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=ru#line-175)

  Источник: [H5O.c:164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L164) · [H5Opublic.h:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L283)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_4476a9829db0f5c7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oopen_by_addr`](../../docs/core_catalog/bindings/document.lm2#L50884)

  --------------------------------------------------------- H5Oopen_by_addr() открывает группу, dataset или зафиксированный (именованный) datatype, используя его адрес в файле HDF5, `addr.` Результирующий открытый object идентичен object, открытому с помощью H5Oopen(), и должен быть закрыт с помощью H5Oclose() или function закрытия, зависящей от type object (например, H5Gclose()), когда он больше не нужен.

  **Результат:** \hid_ti{object}

  Успех: идентификатор открытого object.
  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Oopen_by_addr`](../../docs/core_catalog/bindings/document.lm2#L50884):**

  ```lm2
  document\hdf5\hdf5\H5Oopen_by_addr(input_loc_id input_addr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  loc_id — идентификатор местоположения в файле.

  Адрес object в файле `addr` представляет собой offset первого byte заголовка object от начала файлового пространства HDF5, т. е. от начала суперблока (см. раздел «Модель хранения HDF5» главы Модель данных и structure файла HDF5 руководства). HDF5 Руководство пользователя .)

  addr можно получить с помощью любого из двух вызовов function. H5Gget_objinfo() возвращает адрес object в field `objno` в H5G_stat_t `struct`;
  H5Lget_info()  возвращает адрес в field `address` в #H5L_info_t `struct.`

  Адрес файла HDF5 на физическом устройстве не влияет на H5Oopen_by_addr() и не влияет использование любого файлового драйвера. Как указано выше, адрес object — это его offset внутри файла HDF5; Файловые драйверы HDF5 прозрачно сопоставят это с адресом на устройстве хранения.

  В этом выпуске добавлена ​​подпрограмма 1.8.4 Fortran.

  -------------------------------------------------------------------------
  function: H5Oopen_by_addr

  Цель: Внимание! Эта function EXTREMELY DANGEROUS!
  Неправильное использование может привести к FILE CORRUPTION, INACCESSIBLE DATA,
   и другим VERY BAD THINGS!

  Эта function открывает object, используя его адрес в файле HDF5, аналогично жесткой ссылке HDF5. Открытый object идентичен object, открытому с помощью H5Oopen(), и должен закрываться с помощью H5Oclose() или function закрытия, зависящей от type (например, H5Gclose()).

  Эта function очень опасна, если вызывается по неверному адресу. По этой причине H5Oincr_refcount() следует использовать, чтобы предотвратить удаление HDF5 любого object, на который ссылается адрес (например, определяемая пользователем ссылка).
  H5Odecr_refcount() следует использовать, когда на object больше не ссылаются по адресу (например, когда ссылка UD удалена).

  Адрес файла HDF5 на диске не влияет на H5Oopen_by_addr(), равно как и использование каких-либо необычных файлов.
  водители. "address" на самом деле является offset внутри файла HDF5, и файловые драйверы HDF5 прозрачно сопоставят его с адресом на диске файловой системы.

  устарела: Начиная с HDF5-1.12 , эта function устарела в пользу function H5Oopen_by_token().

  Предупреждение: Эту function следует использовать с осторожностью!
  предупреждение: неправильное использование может привести к недоступности данных, потере места в файле или повреждению файла.
  предупреждение: эта function опасна, если вызывается по неверному адресу. Риск можно безопасно преодолеть, получив адрес object с помощью H5Gget_objinfo() или H5Lget_info() непосредственно перед вызовом H5Oopen_by_addr(). Незамедлительность операции может иметь важное значение; если по истечении времени object был удален из файла, адрес станет недействительным, что может привести к повреждению файла.

  с: 1.8.0

  </details>

  **Реализация C:** [H5Odeprec.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Odeprec.c&lang=ru#line-349)

  Источник: [H5Odeprec.c:316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Odeprec.c#L316) · [H5Opublic.h:1774](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1774)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_3b1bf348a5dee933).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oopen_by_idx`](../../docs/core_catalog/bindings/document.lm2#L47811)

  -------------------------------------------------------------------------

  **Результат:** \hid_ti{object}

  Успех: идентификатор открытого object.
  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Oopen_by_idx`](../../docs/core_catalog/bindings/document.lm2#L47811):**

  ```lm2
  document\hdf5\hdf5\H5Oopen_by_idx(input_loc_id input_group_name input_idx_type input_order input_n input_lapl_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  H5Oopen_by_idx() открывает n-й object в группе, указанной `loc_id`, а `group_name.`

  loc_id  указывает идентификатор местоположения.
  group_name указывает группу относительно `loc_id`, в которой можно найти object.
  Если `loc_id` полностью определяет группу, в которой находится object, group_name может быть точкой (.).

  Конкретный object, который будет открыт внутри группы, определяется тремя parameter:
  idx_type, `order`  и `n.`

  idx_type  указывают type index, по которому упорядочиваются object.
  Допустимые type index включают следующее:

  order определяет порядок, в котором следует ссылаться на object для целей этой function.  К действительным заказам относятся следующие:

  Обратите внимание, что #H5_ITER_NATIVE не подразумевает определенный порядок, а указывает библиотеке HDF5 перебирать object в самом быстром доступном порядке, то есть в естественном порядке.

  n определяет положение object в index.  Обратите внимание, что этот счетчик отсчитывается от нуля; 0 (ноль) указывает, что function вернет значение первого object; если `n` равен 5, function вернет значение шестого object; и т. д.

  lapl_id определяет список свойств доступа по ссылке, который будет использоваться при доступе к object.

  object, открытый с помощью этой function, должен быть закрыт, когда он больше не нужен, чтобы не возникло утечек ресурсов.  H5Oclose() можно использовать для закрытия групп, dataset или зафиксированных datatype.

  Подпрограмма 1.8.1 Fortran, представленная в этом выпуске.

  -------------------------------------------------------------------------
  function: H5Oopen_by_idx

  Назначение: открывает object в файле HDF5 в соответствии со offset внутри index.

  Эта function открывает object так же, как это делают H5Gopen, H5Topen и H5Dopen. Однако H5Oopen не требует предварительного знания type object. Это может быть
  полезно в определяемых пользователем ссылках, например, когда известен только путь.

  Открытый object следует снова закрыть с помощью H5Oclose или H5Gclose, H5Tclose или H5Dclose.

  с: 1.8.0

  </details>

  **Реализация C:** [H5O.c:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=ru#line-273)

  Источник: [H5O.c:252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L252) · [H5Opublic.h:308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L308)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_af2b16373e91b905).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oopen_by_idx_async`](../../docs/core_catalog/bindings/document.lm2#L43926)

  ------------------------------------------------------------------------- function: H5Oopen_by_idx_async

  **Результат:** Успех: идентификатор открытого object.
  Ошибка: H5I_INVALID_HID

  -------------------------------------------------------------------------

  **Форма вызова [`H5Oopen_by_idx_async`](../../docs/core_catalog/bindings/document.lm2#L43926):**

  ```lm2
  document\hdf5\hdf5\H5Oopen_by_idx_async(input_app_file input_app_func input_app_line input_loc_id input_group_name input_idx_type input_order input_n input_lapl_id input_es_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Назначение: Асинхронная версия H5Oopen_by_idx.

  </details>

  **Реализация C:** [H5O.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=ru#line-300)

  Источник: [H5O.c:289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L289) · [H5Opublic.h:371](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L371)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_91617250828870a8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oopen_by_token`](../../docs/core_catalog/bindings/document.lm2#L46351)

  ------------------------------------------------------------------------ H5Oopen_by_token() открывает object, указанный идентификатором object `loc_id` и token object `token.`.

  **Результат:** \hid_ti{object}

  Успех: идентификатор открытого object.
  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Oopen_by_token`](../../docs/core_catalog/bindings/document.lm2#L46351):**

  ```lm2
  document\hdf5\hdf5\H5Oopen_by_token(input_loc_id input_token)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5Oopen_by_token

  Назначение: то же, что и H5Oopen_by_addr, но использует независимые от VOL token.

  с: 1.12.0

  </details>

  **Реализация C:** [H5O.c:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=ru#line-346)

  Источник: [H5O.c:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L335) · [H5Opublic.h:289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L289)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_88d47aa921d34aee).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Orefresh`](../../docs/core_catalog/bindings/document.lm2#L42453)

  ------------------------------------------------------------------------- function: H5Orefresh

  **Результат:** Неотрицательный в случае успеха, отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Orefresh`](../../docs/core_catalog/bindings/document.lm2#L42453):**

  ```lm2
  document\hdf5\hdf5\H5Orefresh(input_oid)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: обновляет все buffer, связанные с object.

  </details>

  **Реализация C:** [H5O.c:733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=ru#line-733)

  Источник: [H5O.c:723](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L723) · [H5Opublic.h:1443](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1443)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_8c7dfc68ec594289).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Orefresh_async`](../../docs/core_catalog/bindings/document.lm2#L44994)

  ------------------------------------------------------------------------- function: H5Orefresh_async

  **Результат:** SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Форма вызова [`H5Orefresh_async`](../../docs/core_catalog/bindings/document.lm2#L44994):**

  ```lm2
  document\hdf5\hdf5\H5Orefresh_async(input_app_file input_app_func input_app_line input_oid input_es_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: Асинхронная версия H5Orefresh.

  </details>

  **Реализация C:** [H5O.c:757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=ru#line-757)

  Источник: [H5O.c:747](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L747) · [H5Opublic.h:1450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1450)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_801f3410be3e948d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oset_comment`](../../docs/core_catalog/bindings/document.lm2#L47435)

  ------------------------------------------------------------------------- H5Oset_comment() устанавливает комментарий для указанного object в содержимое `comment.` Любой ранее существовавший комментарий перезаписывается.

  **Результат:** \herr_t

  SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Форма вызова [`H5Oset_comment`](../../docs/core_catalog/bindings/document.lm2#L47435):**

  ```lm2
  document\hdf5\hdf5\H5Oset_comment(input_obj_id input_comment)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Целевой object указывается идентификатором `obj_id.`. Если `comment` представляет собой пустую string или null pointer, любое существующее сообщение комментария удаляется из object.

  Комментарии должны представлять собой относительно короткие string ASCII с нулевым завершением.

  Комментарии могут быть прикреплены к любому object, имеющему заголовок object. dataset, группы и зафиксированные (именованные) datatype имеют заголовки object. Символические ссылки не имеют заголовков object.

  Если к атрибуту object добавляется комментарий, этот комментарий будет прикреплен к object, которому принадлежит атрибут, а не к самому атрибуту.

  В этом выпуске представлена ​​подпрограмма 1.8.11 Fortran.

  -------------------------------------------------------------------------
  function: H5Oset_comment

  Назначение: дает указанному object комментарий.  string COMMENT должна быть string с нулевым завершением.  object может иметь только один комментарий одновременно.  Передача NULL в качестве argument COMMENT приведет к удалению свойства комментария из object.

  Примечание. Устарело в пользу использования атрибутов object.

  с: 1.8.0

  </details>

  **Реализация C:** [H5O.c:1465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=ru#line-1465)

  Источник: [H5O.c:1450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L1450) · [H5Opublic.h:958](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L958)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_1aa524728fdec25b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Oset_comment_by_name`](../../docs/core_catalog/bindings/document.lm2#L48733)

  ------------------------------------------------------------------------- H5Oset_comment_by_name() устанавливает комментарий для указанного object в содержимое `comment.` Любой ранее существовавший комментарий перезаписывается.

  **Результат:** \herr_t

  SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Форма вызова [`H5Oset_comment_by_name`](../../docs/core_catalog/bindings/document.lm2#L48733):**

  ```lm2
  document\hdf5\hdf5\H5Oset_comment_by_name(input_loc_id input_name input_comment input_lapl_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Целевой object указывается `loc_id`, а `name.`
  loc_id  может указать любой object в файле.
  имя может быть одним из следующих:

  - Имя object, указанное в виде пути относительно `loc_id`.
  - Абсолютное имя object, начиная с \c /, корневой группы файла.
  - Точка (`.`), если `loc_id` полностью определяет object.

  Если `comment` — пустая string или null pointer, любое существующее сообщение комментария удаляется из object.

  Комментарии должны представлять собой относительно короткие string ASCII с нулевым завершением.

  Комментарии могут быть прикреплены к любому object, имеющему заголовок object. dataset, группы и зафиксированные (именованные) datatype имеют заголовки object. Символические ссылки не имеют заголовков object.

  Если к атрибуту object добавляется комментарий, этот комментарий будет прикреплен к object, которому принадлежит атрибут, а не к самому атрибуту.

  lapl_id содержит идентификатор списка свойств доступа к ссылке. Список свойств доступа к ссылке может использоваться при переходе по ссылкам для доступа к object.

  Подпрограмма 1.8.11 Fortran, представленная в этом выпуске.

  -------------------------------------------------------------------------
  function: H5Oset_comment_by_name

  Назначение: дает указанному object комментарий.  string COMMENT должна быть string с нулевым завершением.  object может иметь только один комментарий одновременно.  Передача NULL в качестве argument COMMENT приведет к удалению свойства комментария из object.

  Примечание. Устарело в пользу использования атрибутов object.

  с: 1.8.0

  </details>

  **Реализация C:** [H5O.c:1517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=ru#line-1517)

  Источник: [H5O.c:1502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L1502) · [H5Opublic.h:994](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L994)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_b9c318b6b1739e58).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Otoken_cmp`](../../docs/core_catalog/bindings/document.lm2#L53679)

  --------------------------------------------------------- H5Otoken_cmp() сравнивает два token object соединителя VOL, `token1` и `token2`, для идентификатора файла или группы, указанного `loc_id.`. Оба token object должны относиться к одному и тому же class соединителя VOL.

  **Результат:** \herr_t

  Успех: неотрицательный, с *cmp_value, установленным в положительное значение, если token1 больше, чем token2, отрицательное, если token2 больше, чем token1, и ноль, если token1 и token2 равны.
  Неудача: отрицательная

  ---------------------------------------------------------------------------

  **Форма вызова [`H5Otoken_cmp`](../../docs/core_catalog/bindings/document.lm2#L53679):**

  ```lm2
  document\hdf5\hdf5\H5Otoken_cmp(input_loc_id input_token1 input_token2 input_cmp_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  H5O_token_t определен в H5public.h следующим образом:
  H5public.h H5O_token_t_snip

  Возвращается значение сравнения `cmp_value`, которое указывает результат сравнения:

  <table>
  <tr>
  <th>cmp_value</th>
  <th>Result</th>
  </tr>
  <tr>
  <td> > 0</td>
  <td> `token1` > `token2`</td>
  </tr>
  <tr>
  <td> < 0</td>
  <td>`token1` < `token2`</td>
  </tr>
  <tr>
  <td>0</td>
  <td>`token1` = `token2`</td>
  </tr>
  </table>

  Example Пример фрагмента из файла test/links.c:
  ссылки.c H5Otoken_cmp_snip

  ---------------------------------------------------------------------------
  function: H5Otoken_cmp

  Цель: Сравнивает два token object соединителя VOL.

  Примечание. Оба token object должны относиться к одному и тому же class соединителя VOL.

  с: 1.12.0

  </details>

  **Реализация C:** [H5O.c:2224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=ru#line-2224)

  Источник: [H5O.c:2208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L2208) · [H5Opublic.h:1575](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1575)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_aafac30717fbe8f2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Otoken_from_str`](../../docs/core_catalog/bindings/document.lm2#L50245)

  ------------------------------------------------------------------------ H5Otoken_from_str() десериализует string `token_str` в token object соединителя `token` для object, указанного идентификатором местоположения `loc_id.`

  **Результат:** \herr_t

  Успех: Неотрицательный
  Неудача: отрицательная

  ---------------------------------------------------------------------------

  **Форма вызова [`H5Otoken_from_str`](../../docs/core_catalog/bindings/document.lm2#L50245):**

  ```lm2
  document\hdf5\hdf5\H5Otoken_from_str(input_loc_id input_token_str input_token)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ---------------------------------------------------------------------------
  function: H5Otoken_from_str

  Цель: десериализовать string в token object соединителя.

  с: 1.12.0

  </details>

  **Реализация C:** [H5O.c:2295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=ru#line-2295)

  Источник: [H5O.c:2284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L2284) · [H5Opublic.h:1648](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1648)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_84f0eb3c5c55c54d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Otoken_to_str`](../../docs/core_catalog/bindings/document.lm2#L53699)

  ------------------------------------------------------------------------- H5Otoken_to_str() сериализует token object соединителя, указанный token и идентификатором местоположения object `loc_id`, в string `token_str.`

  **Результат:** \herr_t

  Успех: Неотрицательный
  Неудача: отрицательная

  ---------------------------------------------------------------------------

  **Форма вызова [`H5Otoken_to_str`](../../docs/core_catalog/bindings/document.lm2#L53699):**

  ```lm2
  document\hdf5\hdf5\H5Otoken_to_str(input_loc_id input_token input_token_str)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ---------------------------------------------------------------------------
  function: H5Otoken_to_str

  Цель: Сериализация token object соединителя в string.

  с: 1.12.0

  </details>

  **Реализация C:** [H5O.c:2256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=ru#line-2256)

  Источник: [H5O.c:2245](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L2245) · [H5Opublic.h:1627](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1627)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_d988d4ee553955de).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ovisit1`](../../docs/core_catalog/bindings/document.lm2#L46991)

  -------------------------------------------------------------------------

  **Результат:** В случае успеха возвращает return value первого operator, который возвращает положительное значение или ноль, если все элементы были обработаны без operator, возвращающего ненулевое значение.

  В случае сбоя возвращает отрицательное значение, если в библиотеке что-то идет не так, или первое отрицательное значение, возвращенное operator.

  Успех: return value первого operator, который возвращает ненулевое значение или ноль, если все элементы были обработаны без operator, возвращающего ненулевое значение.

  Ошибка: отрицательное значение, если в библиотеке что-то идет не так, или отрицательное значение, возвращаемое одним из operator.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Ovisit1`](../../docs/core_catalog/bindings/document.lm2#L46991):**

  ```lm2
  document\hdf5\hdf5\H5Ovisit1(input_obj_id input_idx_type input_order input_op input_op_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  H5Ovisit1() — это рекурсивная итерационная function для посещения object `obj_id` и, если `obj_id` — группа, всех object внутри и ниже в файле HDF5, тем самым предоставляя приложению механизм выполнения общего набора операций над всеми этими object или динамически выбранным подмножеством. Для нерекурсивного обхода member группы см. H5Literate1().

  Если `obj_id` — идентификатор группы, эта группа служит корнем рекурсивной итерации. Если `obj_id` — идентификатор файла, корневая группа этого файла служит корнем рекурсивной итерации.  Если `obj_id` является идентификатором атрибута, то будет повторяться object, к которому прикреплен атрибут.
  Если `obj_id` — object любого другого type, например dataset или именованный datatype, итерация не выполняется.

  Для установления итерации используются два parameter: `idx_type` и `order.`

  idx_type  указывают index, который будет использоваться. Если ссылки в
  группа не была проиндексирована по type index, сначала они будут отсортированы по этому index, а затем начнется итерация; если ссылки были проиндексированы таким образом, этап сортировки станет ненужным, поэтому итерация может начаться быстрее.

  Обратите внимание, что type index, передаваемый в `idx_type`, является наилучшей настройкой. Если приложение передает значение, указывающее итерацию в порядке создания, и обнаруживается группа, порядок создания которой не отслеживался, эта группа
  будет повторяться в буквенно-цифровом порядке по имени или в порядке имени.  (Порядок имен — это собственный порядок, используемый библиотекой HDF5, и он всегда доступен.)

  order определяет порядок, в котором object должны быть проверены по index, указанному в `idx_type.`.

  H5Lvisit1() и H5Ovisit1() — сопутствующие function: одна для проверки и работы со ссылками; другой — для проверки и работы с object, на которые указывают эти ссылки. Оба
  function гарантируют, что к моменту успешного завершения function каждая ссылка или object ниже указанной точки в файле будет представлена приложению для любой обработки, которая требуется приложению. Эти function предполагают, что членство в перебираемой группе остается неизменным в течение итерации; если какая-либо из ссылок в группе изменится во время итерации, результирующее поведение будет неопределенным.

  1.10.5 Удален макрос #H5Ovisit и function
  H5Ovisit1() был скопирован в H5Ovisit().
  1.10.3 function H5Ovisit() была скопирована в H5Ovisit1(), и был создан макрос #H5Ovisit.
  Подпрограмма 1.8.8 Fortran, представленная в этом выпуске.

  -------------------------------------------------------------------------
  function: H5Ovisit1

  Цель: Рекурсивно посетить object и все object, доступные из него.  Если начальным object является группа, будут посещены все object, связанные с этой группой.  Ссылки внутри
  каждая группа посещается в соответствии с порядком внутри указанного index (если указанный index не существует для конкретной группы, то используется index "name").

  Примечание. Во время этой операции программные ссылки и пользовательские ссылки игнорируются.

  примечание: каждый _object_, доступный из начальной группы, будет посещен только один раз.  Если несколько жестких ссылок указывают на один и тот же object, первая ссылка на путь к object (согласно
  указанный index итерации и порядок итерации) будут использоваться в callback object.

  устарела: Начиная с HDF5-1.12 , эта function устарела в пользу function H5Ovisit3() или макроса #H5Ovisit.

  с: 1.8.0

  </details>

  **Реализация C:** [H5Odeprec.c:794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Odeprec.c&lang=ru#line-794)

  Источник: [H5Odeprec.c:764](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Odeprec.c#L764) · [H5Opublic.h:2087](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L2087)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_22f8ea0d7cf02773).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ovisit2`](../../docs/core_catalog/bindings/document.lm2#L47020)

  -------------------------------------------------------------------------

  **Результат:** В случае успеха возвращает return value первого operator, который возвращает положительное значение или ноль, если все элементы были обработаны без operator, возвращающего ненулевое значение.

  В случае сбоя возвращает отрицательное значение, если в библиотеке что-то идет не так, или первое отрицательное значение, возвращенное operator.

  Успех: return value первого operator, который возвращает ненулевое значение или ноль, если все элементы были обработаны без operator, возвращающего ненулевое значение.

  Ошибка: отрицательное значение, если в библиотеке что-то идет не так, или отрицательное значение, возвращаемое одним из operator.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Ovisit2`](../../docs/core_catalog/bindings/document.lm2#L47020):**

  ```lm2
  document\hdf5\hdf5\H5Ovisit2(input_obj_id input_idx_type input_order input_op input_op_data input_fields)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  H5Ovisit2() — это рекурсивная итерационная function для посещения object `obj_id` и, если `obj_id` — группа, всех object внутри и ниже в файле HDF5, тем самым предоставляя приложению механизм выполнения общего набора операций над всеми этими object или динамически выбранным подмножеством. Для нерекурсивного обхода member группы см. H5Literate1().

  Если `obj_id` — идентификатор группы, эта группа служит корнем рекурсивной итерации. Если `obj_id` — идентификатор файла, корневая группа этого файла служит корнем рекурсивной итерации.  Если `obj_id` является идентификатором атрибута, то будет повторяться object, к которому прикреплен атрибут.
  Если `obj_id` — object любого другого type, например dataset или именованный datatype, итерация не выполняется.

  Для установления итерации используются два parameter: `idx_type` и `order.`

  idx_type  указывают index, который будет использоваться. Если ссылки в
  группа не была проиндексирована по type index, сначала они будут отсортированы по этому index, а затем начнется итерация; если ссылки были проиндексированы таким образом, этап сортировки станет ненужным, поэтому итерация может начаться быстрее.

  Обратите внимание, что type index, передаваемый в `idx_type`, является наилучшей настройкой. Если приложение передает значение, указывающее итерацию в порядке создания, и обнаруживается группа, порядок создания которой не отслеживался, эта группа
  будет повторяться в алфавитно-цифровом порядке по имени или по порядку имен.  (Порядок имен — это собственный порядок, используемый библиотекой HDF5, и он всегда доступен.)

  order определяет порядок, в котором object должны быть проверены по index, указанному в `idx_type.`.

  parameter `fields` содержит flag, определяющие, какие field будут получены callback `op`. Эти flag определены в файле H5Opublic.h:
  \obj_info_fields

  H5Lvisit() и H5Ovisit() — сопутствующие function: одна для проверки и работы со ссылками; другой — для проверки и работы с object, на которые указывают эти ссылки. Обе function гарантируют, что к моменту успешного завершения function каждая ссылка или object ниже указанной точки в файле будет представлена ​​приложению для любой обработки, которая требуется приложению. Эти function предполагают, что членство в группе, по которой выполняется итерация, остается
  неизменяемый в ходе итерации; если какая-либо из ссылок в группе изменится во время итерации, результирующее поведение будет неопределенным.

  \callback_note

  -------------------------------------------------------------------------
  function: H5Ovisit2

  Цель: Рекурсивно посетить object и все object, доступные из него.  Если начальным object является группа, будут посещены все object, связанные с этой группой.  Ссылки внутри каждой группы посещаются в порядке, указанном внутри группы.
  указанный index (если указанный index не существует для конкретной группы, то используется index "name").

  Примечание. Во время этой операции программные ссылки и пользовательские ссылки игнорируются.

  примечание: каждый _object_, доступный из начальной группы, будет посещен только один раз.  Если несколько жестких ссылок указывают на один и тот же object, первая ссылка на путь к object (в соответствии с заданным index итерации и порядком итерации) будет использоваться в callback об object.

  Примечание. Добавьте parameter "fields", чтобы указать выбор информации об object, которая будет получена в callback "op".

  устарела: Начиная с HDF5-1.12 , эта function устарела в пользу function H5Ovisit3() или макроса #H5Ovisit.

  с: 1.10.3

  </details>

  **Реализация C:** [H5Odeprec.c:986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Odeprec.c&lang=ru#line-986)

  Источник: [H5Odeprec.c:953](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Odeprec.c#L953) · [H5Opublic.h:2282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L2282)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_43aa59222ebe92b2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ovisit3`](../../docs/core_catalog/bindings/document.lm2#L47049)

  -------------------------------------------------------------------------

  **Результат:** В случае успеха возвращает return value первого operator, который возвращает положительное значение или ноль, если все элементы были обработаны без operator, возвращающего ненулевое значение.

  В случае сбоя возвращает отрицательное значение, если в библиотеке что-то идет не так, или первое отрицательное значение, возвращенное operator.

  Успех: return value первого operator, который возвращает ненулевое значение или ноль, если все элементы были обработаны без operator, возвращающего ненулевое значение.

  Ошибка: отрицательное значение, если в библиотеке что-то идет не так, или отрицательное значение, возвращаемое одним из operator.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Ovisit3`](../../docs/core_catalog/bindings/document.lm2#L47049):**

  ```lm2
  document\hdf5\hdf5\H5Ovisit3(input_obj_id input_idx_type input_order input_op input_op_data input_fields)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  H5Ovisit3() — это рекурсивная итерационная function для посещения object `obj_id` и, если `obj_id` — группа, всех object внутри и ниже в файле HDF5, тем самым предоставляя приложению механизм выполнения общего набора операций над всеми этими object или динамически выбранным подмножеством.
  Для нерекурсивного обхода member группы см. H5Literate2().

  Если `obj_id` — идентификатор группы, эта группа служит корнем рекурсивной итерации. Если `obj_id` — идентификатор файла, корневая группа этого файла служит корнем рекурсивной итерации.  Если `obj_id` является идентификатором атрибута, то будет повторяться object, к которому прикреплен атрибут.
  Если `obj_id` — object любого другого type, например dataset или именованный datatype, итерация не выполняется.

  Для установления итерации используются два parameter: `idx_type` и `order.`

  idx_type  указывают index, который будет использоваться. Если ссылки в
  группа не была проиндексирована по type index, сначала они будут отсортированы по этому index, а затем начнется итерация; если ссылки были проиндексированы таким образом, этап сортировки станет ненужным, поэтому итерация может начаться быстрее.

  Обратите внимание, что type index, передаваемый в `idx_type`, является наилучшей настройкой. Если приложение передает значение, указывающее итерацию в порядке создания, и обнаруживается группа, порядок создания которой не отслеживался, эта группа
  будет повторяться в алфавитно-цифровом порядке по имени или по порядку имен.  (Порядок имен — это собственный порядок, используемый библиотекой HDF5, и он всегда доступен.)

  order определяет порядок, в котором object должны быть проверены по index, указанному в `idx_type.`.

  parameter H5Ovisit3() `op_data` — это определяемый пользователем pointer на данные, необходимые для обработки object в ходе итерации. Этот pointer передается обратно на каждый шаг итерации в callback.
  parameter function `op_data`.

  parameter `fields` содержит flag, определяющие, какие field будут получены callback `op`. Эти flag определены в файле H5Opublic.h:
  \obj_info_fields

  H5Lvisit2() и H5Ovisit3() — сопутствующие function: одна для проверки и работы со ссылками; другой — для проверки и работы с object, на которые указывают эти ссылки. Обе function гарантируют, что к моменту завершения function
  успешно, каждая ссылка или object ниже указанной точки в файле были представлены приложению для любой обработки, необходимой приложению. Эти function предполагают, что членство в перебираемой группе остается неизменным в течение итерации; если какая-либо из ссылок в группе изменится во время итерации, результирующее поведение будет неопределенным.

  \callback_note

  Пример Пример фрагмента из test/links.c:
  ссылки.c H5Ovisit3_snip

  -------------------------------------------------------------------------
  function: H5Ovisit3

  Цель: Рекурсивно посетить object и все object, доступные из него.  Если начальным object является группа, будут посещены все object, связанные с этой группой.  Ссылки внутри каждой группы посещаются в соответствии с порядком внутри указанного index (если указанный index не существует для конкретной группы, то используется index "name").

  Примечание. Во время этой операции программные ссылки и пользовательские ссылки игнорируются.

  примечание: каждый _object_, доступный из начальной группы, будет посещен только один раз.  Если несколько жестких ссылок указывают на один и тот же object, первая ссылка на путь к object (в соответствии с заданным index итерации и порядком итерации) будет использоваться в callback об object.

  Примечание. Добавьте parameter "fields", чтобы указать выбор информации об object, которая будет получена в callback "op".

  с: 1.12.0

  </details>

  **Реализация C:** [H5O.c:1709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=ru#line-1709)

  Источник: [H5O.c:1676](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L1676) · [H5Opublic.h:1136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1136)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_655d5d3ed8e9ee48).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ovisit_by_name1`](../../docs/core_catalog/bindings/document.lm2#L47719)

  ------------------------------------------------------------------------- loc_id, который будет корнем итерации \idx_type

  **Результат:** В случае успеха возвращает return value первого operator, который возвращает положительное значение или ноль, если все элементы были обработаны без operator, возвращающего ненулевое значение.

  В случае сбоя возвращает отрицательное значение, если в библиотеке что-то идет не так, или первое отрицательное значение, возвращенное operator.

  Успех: return value первого operator, который возвращает ненулевое значение или ноль, если все элементы были обработаны без operator, возвращающего ненулевое значение.

  Ошибка: отрицательное значение, если в библиотеке что-то идет не так, или отрицательное значение, возвращаемое одним из operator.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Ovisit_by_name1`](../../docs/core_catalog/bindings/document.lm2#L47719):**

  ```lm2
  document\hdf5\hdf5\H5Ovisit_by_name1(input_loc_id input_obj_name input_idx_type input_order input_op input_op_data input_lapl_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  H5Ovisit_by_name1() — это рекурсивная итерационная function для посещения object, указанного парой parameter `loc_id` / `obj_name` , и, если этот object является группой, всех object внутри и ниже в файле HDF5, тем самым предоставляя приложению механизм выполнения общего набора операций над всеми этими object или динамически выбранным подмножеством. Для нерекурсивного обхода member группы см. H5Literate1().

  Указывается object, служащий корнем итерации.
  по паре parameter `loc_id` / `obj_name` . `loc_id` указывает файл или object в файле;  если `loc_id` является идентификатором атрибута, будет использоваться object, к которому прикреплен атрибут.
  obj_name указывает либо object в файле (с абсолютным именем, основанным на корневой группе файла), либо имя object относительно `loc_id.`.

  Если `loc_id` полностью определяет object, который должен служить корнем итерации, `obj_name` должен быть «`.`» (точка).
  (Обратите внимание, что когда `loc_id` полностью определяет object, который будет служить корнем итерации, пользователь может рассмотреть возможность использования H5Ovisit1() вместо H5Ovisit_by_name1().)

  Для установления итерации используются два parameter: `idx_type` и `order.`

  idx_type  указывают index, который будет использоваться. Если ссылки в группе не были проиндексированы по type index, они сначала будут отсортированы по этому index, а затем начнется итерация; если ссылки были проиндексированы таким образом, этап сортировки будет
  ненужно, поэтому итерация может начаться быстрее.

  Обратите внимание, что type index, передаваемый в `idx_type`, является наилучшей настройкой. Если приложение передает значение, указывающее итерацию в порядке создания, и обнаруживается группа, которая не отслеживалась в порядке создания, эта группа будет повторяться в буквенно-цифровом порядке по имени или по порядку имен.  (Порядок имен — это собственный порядок, используемый библиотекой HDF5, и он всегда доступен.)

  order определяет порядок, в котором object должны быть проверены по index, указанному в `idx_type.`.

  callback `op` и влияние return value callback на приложение описаны в H5Ovisit1().

  H5O_info1_t `struct`  определен в H5Opublic.h и описан в записи function H5Oget_info1().

  parameter H5Ovisit_by_name1() `op_data`  — это определяемый пользователем pointer на данные, необходимые для обработки object в ходе итерации. Этот pointer передается обратно на каждый шаг итерации в parameter `op_data` callback.

  lapl_id — это список свойств доступа по ссылке. В общем случае, когда свойства доступа по ссылке по умолчанию приемлемы, их можно передать как #H5P_DEFAULT. Примером ситуации, когда требуется список свойств доступа к ссылке, отличный от заданного по умолчанию, является ситуация, когда ссылка является внешней ссылкой; для внешней ссылки может потребоваться установка префикса ссылки в списке свойств доступа к ссылке.
  (см. H5Pset_elink_prefix()).

  H5Lvisit_by_name1()  и H5Ovisit_by_name1() являются сопутствующими
  function: один для проверки и работы со ссылками; другой — для проверки и работы с object, на которые указывают эти ссылки.
  Обе function гарантируют, что к моменту успешного завершения function каждая ссылка или object ниже указанной точки в файле будет представлена приложению для любой обработки, которая требуется приложению.

  \callback_note

  1.10.5 Макрос #H5Ovisit_by_name был удален, и function
  H5Ovisit_by_name1() был скопирован в #H5Ovisit_by_name.
  1.10.3 . function H5Ovisit_by_name() была переименована в H5Ovisit_by_name1(), и был создан макрос #H5Ovisit_by_name.
  В этом выпуске представлена подпрограмма 1.8.11 Fortran.

  -------------------------------------------------------------------------
  function: H5Ovisit_by_name1

  Цель: Рекурсивно посетить object и все object, доступные из него.  Если начальным object является группа, будут посещены все object, связанные с этой группой.  Ссылки внутри
  каждая группа посещается в соответствии с порядком внутри указанного index (если указанный index не существует для конкретной группы, то используется index "name").

  Примечание. Во время этой операции программные ссылки и пользовательские ссылки игнорируются.

  примечание: каждый _object_, доступный из начальной группы, будет посещен только один раз.  Если несколько жестких ссылок указывают на один и тот же object, первая ссылка на путь к object (согласно
  указанный index итерации и порядок итерации) будут использоваться в callback object.

  устарела: Начиная с HDF5-1.12 , эта function устарела в пользу function H5Ovisit_by_name3() или макроса #H5Ovisit_by_name.

  с: 1.8.0

  </details>

  **Реализация C:** [H5Odeprec.c:883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Odeprec.c&lang=ru#line-883)

  Источник: [H5Odeprec.c:853](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Odeprec.c#L853) · [H5Opublic.h:2172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L2172)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_1913ce2a42f0d512).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ovisit_by_name2`](../../docs/core_catalog/bindings/document.lm2#L47753)

  ------------------------------------------------------------------------- loc_id, который будет корнем итерации \idx_type

  **Результат:** В случае успеха возвращает return value первого operator, который возвращает положительное значение или ноль, если все элементы были обработаны без operator, возвращающего ненулевое значение.

  В случае сбоя возвращает отрицательное значение, если в библиотеке что-то идет не так, или первое отрицательное значение, возвращенное operator.

  Успех: return value первого operator, который возвращает ненулевое значение или ноль, если все элементы были обработаны без operator, возвращающего ненулевое значение.

  Ошибка: отрицательное значение, если в библиотеке что-то идет не так, или отрицательное значение, возвращаемое одним из operator.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Ovisit_by_name2`](../../docs/core_catalog/bindings/document.lm2#L47753):**

  ```lm2
  document\hdf5\hdf5\H5Ovisit_by_name2(input_loc_id input_obj_name input_idx_type input_order input_op input_op_data input_fields input_lapl_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  H5Ovisit_by_name2() — это рекурсивная итерационная function для посещения object, указанного парой parameter `loc_id` / `obj_name` , и, если этот object является группой, всех object внутри и ниже в файле HDF5, тем самым предоставляя приложению механизм выполнения общего набора операций над всеми этими object или динамически выбранным подмножеством. Информацию о нерекурсивном обходе member группы см. в разделе #H5Literate.

  Указывается object, служащий корнем итерации.
  по паре parameter `loc_id` / `obj_name` . `loc_id` указывает файл или object в файле;  если `loc_id` является идентификатором атрибута, будет использоваться object, к которому прикреплен атрибут.
  obj_name указывает либо object в файле (с абсолютным именем, основанным на корневой группе файла), либо имя object относительно `loc_id.`.

  Если `loc_id` полностью определяет object, который должен служить корнем итерации, `obj_name` должен быть «`.`» (точка).
  (Обратите внимание, что когда `loc_id` полностью определяет object, который будет служить корнем итерации, пользователь может рассмотреть возможность использования H5Ovisit2() вместо #H5Ovisit_by_name.)

  Для установления итерации используются два parameter: `idx_type` и `order.`

  idx_type  указывают index, который будет использоваться. Если ссылки в группе не были проиндексированы по type index, они сначала будут отсортированы по этому index, а затем начнется итерация; если ссылки были проиндексированы таким образом, этап сортировки будет
  ненужно, поэтому итерация может начаться быстрее.

  Обратите внимание, что type index, передаваемый в `idx_type`, является наилучшей настройкой. Если приложение передает значение, указывающее итерацию в порядке создания, и обнаруживается группа, которая не отслеживалась в порядке создания, эта группа будет повторяться в буквенно-цифровом порядке по имени или по порядку имен.  (Порядок имен — это собственный порядок, используемый библиотекой HDF5, и он всегда доступен.)

  order определяет порядок, в котором object должны быть проверены по index, указанному в `idx_type.`.

  callback `op` и влияние return value callback на приложение описаны в H5Ovisit2().

  H5O_info1_t `struct`  определен в H5Opublic.h и описан в записи function H5Oget_info1().

  parameter H5Ovisit_by_name2() `op_data`  — это определяемый пользователем pointer на данные, необходимые для обработки object в ходе итерации. Этот pointer передается обратно на каждый шаг итерации в parameter `op_data` callback.

  lapl_id — это список свойств доступа по ссылке. В общем случае, когда свойства доступа по ссылке по умолчанию приемлемы, их можно передать как #H5P_DEFAULT. Примером ситуации, когда требуется список свойств доступа к ссылке, отличный от заданного по умолчанию, является ситуация, когда ссылка является внешней ссылкой; для внешней ссылки может потребоваться установка префикса ссылки в списке свойств доступа к ссылке (см. H5Pset_elink_prefix()).

  parameter `fields` содержит flag, определяющие, какие field будут получены callback `op`. Эти flag определены в файле H5Opublic.h:
  \obj_info_fields

  #H5Lvisit_by_name и #H5Ovisit_by_name являются сопутствующими.
  function: один для проверки и работы со ссылками; другой — для проверки и работы с object, на которые указывают эти ссылки.
  Обе function гарантируют, что к моменту успешного завершения function каждая ссылка или object ниже указанной точки
  в файле был предоставлен приложению для любой обработки, необходимой приложению.

  \callback_note

  -------------------------------------------------------------------------
  function: H5Ovisit_by_name2

  Цель: Рекурсивно посетить object и все object, доступные из него.  Если начальным object является группа, будут посещены все object, связанные с этой группой.  Ссылки внутри каждой группы посещаются в порядке, указанном внутри группы.
  указанный index (если указанный index не существует для конкретной группы, то используется index "name").

  Примечание. Во время этой операции программные ссылки и пользовательские ссылки игнорируются.

  примечание: каждый _object_, доступный из начальной группы, будет посещен только один раз.  Если несколько жестких ссылок указывают на один и тот же object, первая ссылка на путь к object (в соответствии с заданным index итерации и порядком итерации) будет использоваться в callback об object.

  Примечание. Добавьте parameter "fields", чтобы указать выбор информации об object, которая будет получена в callback "op".

  устарела: Начиная с HDF5-1.12 , эта function устарела в пользу function H5Ovisit_by_name3() или макроса #H5Ovisit_by_name.

  с: 1.10.3

  </details>

  **Реализация C:** [H5Odeprec.c:1080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Odeprec.c&lang=ru#line-1080)

  Источник: [H5Odeprec.c:1047](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Odeprec.c#L1047) · [H5Opublic.h:2370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L2370)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_7506c65d8b7907f9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ovisit_by_name3`](../../docs/core_catalog/bindings/document.lm2#L47787)

  ------------------------------------------------------------------------- loc_id, который будет корнем итерации \idx_type

  **Результат:** В случае успеха возвращает return value первого operator, который возвращает положительное значение или ноль, если все элементы были обработаны без operator, возвращающего ненулевое значение.

  В случае сбоя возвращает отрицательное значение, если в библиотеке что-то идет не так, или первое отрицательное значение, возвращенное operator.

  Успех: return value первого operator, который возвращает ненулевое значение или ноль, если все элементы были обработаны без operator, возвращающего ненулевое значение.

  Ошибка: отрицательное значение, если в библиотеке что-то идет не так, или отрицательное значение, возвращаемое одним из operator.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Ovisit_by_name3`](../../docs/core_catalog/bindings/document.lm2#L47787):**

  ```lm2
  document\hdf5\hdf5\H5Ovisit_by_name3(input_loc_id input_obj_name input_idx_type input_order input_op input_op_data input_fields input_lapl_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  H5Ovisit_by_name3() — это рекурсивная итерационная function для посещения object, указанного парой parameter `loc_id` / `obj_name` , и, если этот object является группой, всех object внутри и ниже в файле HDF5, тем самым предоставляя приложению механизм выполнения общего набора операций над всеми этими object или динамически выбранным подмножеством. Для нерекурсивного обхода member группы см. H5Literate2().

  Указывается object, служащий корнем итерации.
  по паре parameter `loc_id` / `obj_name` . `loc_id` указывает файл или object в файле;  если `loc_id` является идентификатором атрибута, будет использоваться object, к которому прикреплен атрибут.
  obj_name указывает либо object в файле (с абсолютным именем, основанным на корневой группе файла), либо имя object относительно `loc_id.`.

  Если `loc_id` полностью определяет object, который должен служить корнем итерации, `obj_name` должен быть «`.`» (точка).
  (Обратите внимание, что когда `loc_id` полностью определяет object, который будет служить корнем итерации, пользователь может рассмотреть возможность использования H5Ovisit3() вместо H5Ovisit_by_name3().)

  Для установления итерации используются два parameter: `idx_type` и `order.`

  idx_type  указывают index, который будет использоваться. Если ссылки в группе не были проиндексированы по type index, они сначала будут отсортированы по этому index, а затем начнется итерация; если ссылки были проиндексированы таким образом, этап сортировки будет
  ненужно, поэтому итерация может начаться быстрее.

  Обратите внимание, что type index, передаваемый в `idx_type`, является наилучшей настройкой. Если приложение передает значение, указывающее итерацию в порядке создания, и обнаруживается группа, которая не отслеживалась в порядке создания, эта группа будет повторяться в буквенно-цифровом порядке по имени или по порядку имен.  (Порядок имен — это собственный порядок, используемый библиотекой HDF5, и он всегда доступен.)

  order определяет порядок, в котором object должны быть проверены по index, указанному в `idx_type.`.

  parameter H5Ovisit_by_name3() `op_data`  — это определяемый пользователем pointer на данные, необходимые для обработки object в ходе итерации. Этот pointer передается обратно на каждый шаг итерации в parameter `op_data` callback.

  lapl_id — это список свойств доступа по ссылке. В общем случае, когда свойства доступа по ссылке по умолчанию приемлемы, их можно передать как #H5P_DEFAULT. Примером ситуации, когда требуется список свойств доступа к ссылке, отличный от заданного по умолчанию, является ситуация, когда ссылка является внешней ссылкой; для внешней ссылки может потребоваться установка префикса ссылки в списке свойств доступа к ссылке (см. H5Pset_elink_prefix()).

  parameter `fields` содержит flag, определяющие, какие field будут получены callback `op`. Эти flag определены в файле H5Opublic.h:
  \obj_info_fields

  H5Lvisit_by_name2()  и H5Ovisit_by_name3() являются компаньонами.
  function: один для проверки и работы со ссылками; другой — для проверки и работы с object, на которые указывают эти ссылки.
  Обе function гарантируют, что к моменту успешного завершения function каждая ссылка или object ниже указанной точки в файле будет представлена ​​приложению для любой обработки, которая требуется приложению.

  \callback_note

  Пример Пример фрагмента из test/links.c:
  ссылки.c H5Ovisit_by_name3_snip

  -------------------------------------------------------------------------
  function: H5Ovisit_by_name3

  Цель: Рекурсивно посетить object и все object, доступные из него.  Если начальным object является группа, будут посещены все object, связанные с этой группой.  Ссылки внутри каждой группы посещаются в соответствии с порядком внутри указанного index (если указанный index не существует для конкретной группы, то используется index "name").

  Примечание. Во время этой операции программные ссылки и пользовательские ссылки игнорируются.

  примечание: каждый _object_, доступный из начальной группы, будет посещен только один раз.  Если несколько жестких ссылок указывают на один и тот же object, первая ссылка на путь к object (в соответствии с заданным index итерации и порядком итерации) будет использоваться в callback об object.

  Примечание. Добавьте parameter "fields", чтобы указать выбор информации об object, которая будет получена в callback "op".

  с: 1.12.0

  </details>

  **Реализация C:** [H5O.c:1788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5O.c&lang=ru#line-1788)

  Источник: [H5O.c:1755](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5O.c#L1755) · [H5Opublic.h:1230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Opublic.h#L1230)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_b9a9549fa5cba494).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5open`](../../docs/core_catalog/bindings/document.lm2#L58822)

  ------------------------------------------------------------------------- function: H5open

  **Результат:** Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5open`](../../docs/core_catalog/bindings/document.lm2#L58822):**

  ```lm2
  document\hdf5\hdf5\H5open()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: Инициализировать библиотеку.  Обычно она вызывается автоматически, но если вы обнаружите, что библиотечная function HDF5 необъяснимым образом дает сбой, попробуйте сначала вызвать эту function.

  </details>

  **Реализация C:** [H5.c:1060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5.c&lang=ru#line-1060)

  Источник: [H5.c:1047](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5.c#L1047) · [H5public.h:521](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5public.h#L521)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_0cf92d0ab7df8823).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

### Короткие операции с атрибутами

| Аргументы | Назначение и использование |
| --- | --- |
| `loc_id` | Идентификатор открытого объекта HDF5. Loc_id задаёт объект, относительно которого разрешается имя; остальные идентификаторы выбирают файл, dataset, атрибут или группу напрямую. |
| `obj_name`, `attr_name`, `name` | Имя объекта/атрибута или путь; src/dst и old/new различают исходное и новое имя. Имя задаётся относительно соответствующего loc_id. |
| `mem_type_id` | Идентификатор типа значения. Mem_type_id описывает представление в памяти, отдельно от типа хранения dataset. |
| `dims`, `rank` | Dataspace и выборка: rank/dims задают форму, start/stride/count/block — hyperslab. Mem_space_id и file_space_id сопоставляют выбранные элементы памяти и файла. |
| `size` | Вид индекса, порядок обхода и позиция n выбирают объект. Структура info или буфер заданной ёмкости получает его метаданные/имя; fields выбирает состав сведений. |
| `data`, `buffer`, `attr_data`, `type_size`, `type_class` | Данные атрибута/dataset или текстовое описание типа. Буфер get/read принимает значения; set/make получает исходные значения. Type_size/type_class возвращают описание элемента. |

- [`document\hdf5\H5LTfind_attribute`](../../docs/core_catalog/bindings/document.lm2#L47372)

  ------------------------------------------------------------------------- H5LTfind_attribute() определяет, существует ли атрибут с именем name, прикрепленный к object, указанному `loc_id.`.

  **Результат:** \htri_t

  Значение htri_t, приведенное к herr_t.
  Существует: Положительный Не существует: 0
  Ошибка: отрицательный
  -------------------------------------------------------------------------

  **Форма вызова [`H5LTfind_attribute`](../../docs/core_catalog/bindings/document.lm2#L47372):**

  ```lm2
  document\hdf5\hdf5\H5LTfind_attribute(input_loc_id input_name)
  ```

  <a id="worked-capi_49844accc28ae356"></a>
  **Пример на LMX · `H5LTfind_attribute`**

  Проверим ответ HDF5 после `H5LTfind_attribute`.

  ```lm2
  document\hdf5\hdf5\H5HL_DLL_herr_t: status document\hdf5\hdf5\H5LTfind_attribute(loc_id name)
  int: failed status < 0
  ```

  Отрицательный результат означает ошибку. Нулевой и положительный коды эту проверку проходят.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  loc_id должен быть идентификатором object, а `name` должен указывать атрибут, который, как ожидается, будет прикреплен к этому object.

  -------------------------------------------------------------------------
  function: H5LTfind_attribute

  Цель: Проверяет, существует ли атрибут с именем attr_name, прикрепленный к object loc_id

  TODO:     . Перегрузка herr_t — не лучшая идея. Эту function либо необходимо переписать, чтобы она принимала boolean выходной parameter в HDF5 2.0 , либо, возможно, даже полностью исключить, поскольку она просто оборачивает H5Aexists.

  </details>

  **Реализация C:** [H5LT.c:1719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-1719)

  Источник: [H5LT.c:1701](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L1701) · [H5LTpublic.h:1477](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L1477)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_49844accc28ae356).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTget_attribute`](../../docs/core_catalog/bindings/document.lm2#L48841)

  ------------------------------------------------------------------------- H5LTget_attribute() считывает атрибут с именем attr_name с type memory `mem_type_id.`

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  Комментарии: Частная function

  -------------------------------------------------------------------------

  **Форма вызова [`H5LTget_attribute`](../../docs/core_catalog/bindings/document.lm2#L48841):**

  ```lm2
  document\hdf5\hdf5\H5LTget_attribute(input_loc_id input_obj_name input_attr_name input_mem_type_id input_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5LTget_attribute

  Цель: Считывает атрибут с именем attr_name с type memory mem_type_id.

  </details>

  **Реализация C:** [H5LT.c:3213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-3213)

  Источник: [H5LT.c:3200](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L3200) · [H5LTpublic.h:1002](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L1002)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_a9db66a5540eb44b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTget_attribute_char`](../../docs/core_catalog/bindings/document.lm2#L48909)

  --------------------------------------------------------- H5LTget_attribute_char() считывает атрибут с именем attr_name, который прикреплен к object, указанному именем `obj_name.`. datatype атрибута — #H5T_NATIVE_CHAR.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  Комментарии:

  -------------------------------------------------------------------------

  **Форма вызова [`H5LTget_attribute_char`](../../docs/core_catalog/bindings/document.lm2#L48909):**

  ```lm2
  document\hdf5\hdf5\H5LTget_attribute_char(input_loc_id input_obj_name input_attr_name input_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5LTget_attribute_char

  Цель: Считывает атрибут с именем attr_name.

  </details>

  **Реализация C:** [H5LT.c:2958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-2958)

  Источник: [H5LT.c:2946](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L2946) · [H5LTpublic.h:1054](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L1054)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_2d301b7ee27059bd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTget_attribute_double`](../../docs/core_catalog/bindings/document.lm2#L48943)

  ------------------------------------------------------------------------ H5LTget_attribute_double() считывает атрибут с именем attr_name, который прикреплен к object, указанному именем `obj_name.`. datatype HDF5 атрибута — #H5T_NATIVE_DOUBLE.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  Комментарии:

  -------------------------------------------------------------------------

  **Форма вызова [`H5LTget_attribute_double`](../../docs/core_catalog/bindings/document.lm2#L48943):**

  ```lm2
  document\hdf5\hdf5\H5LTget_attribute_double(input_loc_id input_obj_name input_attr_name input_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5LTget_attribute_double

  Цель: Считывает атрибут с именем attr_name.

  </details>

  **Реализация C:** [H5LT.c:3191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-3191)

  Источник: [H5LT.c:3178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L3178) · [H5LTpublic.h:1312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L1312)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_00c8ba705d509402).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTget_attribute_float`](../../docs/core_catalog/bindings/document.lm2#L48964)

  ------------------------------------------------------------------------ H5LTget_attribute_float() считывает атрибут с именем attr_name, который прикреплен к object, указанному именем `obj_name.`. datatype HDF5 атрибута — #H5T_NATIVE_FLOAT.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  Комментарии:

  -------------------------------------------------------------------------

  **Форма вызова [`H5LTget_attribute_float`](../../docs/core_catalog/bindings/document.lm2#L48964):**

  ```lm2
  document\hdf5\hdf5\H5LTget_attribute_float(input_loc_id input_obj_name input_attr_name input_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5LTget_attribute_float

  Цель: Считывает атрибут с именем attr_name.

  </details>

  **Реализация C:** [H5LT.c:3169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-3169)

  Источник: [H5LT.c:3156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L3156) · [H5LTpublic.h:1288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L1288)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_d3e86e52d91d5025).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTget_attribute_info`](../../docs/core_catalog/bindings/document.lm2#L48989)

  --------------------------------------------------------- H5LTget_attribute_info() получает информацию об атрибуте с именем `attr_name`, прикрепленном к object, указанному именем `obj_name.`.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  -------------------------------------------------------------------------

  **Форма вызова [`H5LTget_attribute_info`](../../docs/core_catalog/bindings/document.lm2#L48989):**

  ```lm2
  document\hdf5\hdf5\H5LTget_attribute_info(input_loc_id input_obj_name input_attr_name input_dims input_type_class input_type_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Пример H5LT_examples.c get_attribute_info

  -------------------------------------------------------------------------
  function: H5LTget_attribute_info

  Цель: Получает информацию об атрибуте.

  </details>

  **Реализация C:** [H5LT.c:1796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-1796)

  Источник: [H5LT.c:1785](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L1785) · [H5LTpublic.h:1365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L1365)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_30c19df4bb348ee7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTget_attribute_int`](../../docs/core_catalog/bindings/document.lm2#L49010)

  ------------------------------------------------------------------------ H5LTget_attribute_int() считывает атрибут с именем attr_name, который прикреплен к object, указанному именем `obj_name.`. datatype HDF5 атрибута — #H5T_NATIVE_INT.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  Комментарии:

  -------------------------------------------------------------------------

  **Форма вызова [`H5LTget_attribute_int`](../../docs/core_catalog/bindings/document.lm2#L49010):**

  ```lm2
  document\hdf5\hdf5\H5LTget_attribute_int(input_loc_id input_obj_name input_attr_name input_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5LTget_attribute_int

  Цель: Считывает атрибут с именем attr_name.

  </details>

  **Реализация C:** [H5LT.c:3042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-3042)

  Источник: [H5LT.c:3030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L3030) · [H5LTpublic.h:1149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L1149)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_0e12a23197838e81).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTget_attribute_long`](../../docs/core_catalog/bindings/document.lm2#L49051)

  ------------------------------------------------------------------------ H5LTget_attribute_long() считывает атрибут с именем attr_name, который прикреплен к object, указанному именем `obj_name.`. datatype HDF5 атрибута — #H5T_NATIVE_LONG.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  Комментарии:

  -------------------------------------------------------------------------

  **Форма вызова [`H5LTget_attribute_long`](../../docs/core_catalog/bindings/document.lm2#L49051):**

  ```lm2
  document\hdf5\hdf5\H5LTget_attribute_long(input_loc_id input_obj_name input_attr_name input_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5LTget_attribute_long

  Цель: Считывает атрибут с именем attr_name.

  </details>

  **Реализация C:** [H5LT.c:3084](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-3084)

  Источник: [H5LT.c:3072](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L3072) · [H5LTpublic.h:1196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L1196)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_c8652be12e5178c6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTget_attribute_long_long`](../../docs/core_catalog/bindings/document.lm2#L49071)

  ------------------------------------------------------------------------- H5LTget_attribute_long_long() считывает атрибут, указанный `loc_id` и `obj_name.`.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  Комментарии: Эта function добавлена для поддержки type INTEGER*8 Fortran.

  -------------------------------------------------------------------------

  **Форма вызова [`H5LTget_attribute_long_long`](../../docs/core_catalog/bindings/document.lm2#L49071):**

  ```lm2
  document\hdf5\hdf5\H5LTget_attribute_long_long(input_loc_id input_obj_name input_attr_name input_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5LTget_attribute_long_long

  Цель: Считывает атрибут с именем attr_name.

  </details>

  **Реализация C:** [H5LT.c:3105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-3105)

  Источник: [H5LT.c:3093](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L3093) · [H5LTpublic.h:1219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L1219)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_2eb4769470dac858).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTget_attribute_ndims`](../../docs/core_catalog/bindings/document.lm2#L49030)

  ------------------------------------------------------------------------- H5LTget_attribute_ndims() получает размерность атрибута с именем `attr_name`, который прикреплен к object, указанному именем `obj_name.`.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  -------------------------------------------------------------------------

  **Форма вызова [`H5LTget_attribute_ndims`](../../docs/core_catalog/bindings/document.lm2#L49030):**

  ```lm2
  document\hdf5\hdf5\H5LTget_attribute_ndims(input_loc_id input_obj_name input_attr_name input_rank)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5LTget_attribute_ndims

  Цель: Получает размерность атрибута.

  </details>

  **Реализация C:** [H5LT.c:1735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-1735)

  Источник: [H5LT.c:1724](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L1724) · [H5LTpublic.h:1343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L1343)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_f80d89350f3ba01b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTget_attribute_short`](../../docs/core_catalog/bindings/document.lm2#L49092)

  ------------------------------------------------------------------------ H5LTget_attribute_short() считывает атрибут с именем attr_name, который прикреплен к object, указанному именем `obj_name.`. datatype HDF5 атрибута — #H5T_NATIVE_SHORT.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  Комментарии:

  -------------------------------------------------------------------------

  **Форма вызова [`H5LTget_attribute_short`](../../docs/core_catalog/bindings/document.lm2#L49092):**

  ```lm2
  document\hdf5\hdf5\H5LTget_attribute_short(input_loc_id input_obj_name input_attr_name input_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5LTget_attribute_short

  Цель: Считывает атрибут с именем attr_name.

  </details>

  **Реализация C:** [H5LT.c:3000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-3000)

  Источник: [H5LT.c:2988](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L2988) · [H5LTpublic.h:1101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L1101)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_d5692f652873efb0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTget_attribute_string`](../../docs/core_catalog/bindings/document.lm2#L48922)

  --------------------------------------------------------- H5LTget_attribute_string() считывает атрибут с именем attr_name, который прикреплен к object, указанному именем `obj_name.`. datatype — string.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  Комментарии:

  -------------------------------------------------------------------------

  **Форма вызова [`H5LTget_attribute_string`](../../docs/core_catalog/bindings/document.lm2#L48922):**

  ```lm2
  document\hdf5\hdf5\H5LTget_attribute_string(input_loc_id input_obj_name input_attr_name input_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  1.8.9 Содержимое buffer, возвращаемого function Фортрана, в этом выпуске изменилось:\n Если возвращаемый buffer требует заполнения, h5ltget_attribute_string_f() теперь использует заполнение пробелами; этот buffer ранее возвращался с терминатором C NULL.

  -------------------------------------------------------------------------
  function: H5LTget_attribute_string

  Цель: Считывает атрибут с именем attr_name.

  </details>

  **Реализация C:** [H5LT.c:2918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-2918)

  Источник: [H5LT.c:2905](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L2905) · [H5LTpublic.h:1025](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L1025)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_358af2c73d634372).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTget_attribute_uchar`](../../docs/core_catalog/bindings/document.lm2#L49113)

  ------------------------------------------------------------------------ H5LTget_attribute_uchar() считывает атрибут с именем attr_name, который прикреплен к object, указанному именем `obj_name.`. datatype HDF5 атрибута — #H5T_NATIVE_UCHAR.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  Комментарии:

  -------------------------------------------------------------------------

  **Форма вызова [`H5LTget_attribute_uchar`](../../docs/core_catalog/bindings/document.lm2#L49113):**

  ```lm2
  document\hdf5\hdf5\H5LTget_attribute_uchar(input_loc_id input_obj_name input_attr_name input_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5LTget_attribute_uchar

  Цель: Считывает атрибут с именем attr_name.

  </details>

  **Реализация C:** [H5LT.c:2979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-2979)

  Источник: [H5LT.c:2967](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L2967) · [H5LTpublic.h:1077](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L1077)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_78d863ae25dcc299).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTget_attribute_uint`](../../docs/core_catalog/bindings/document.lm2#L49134)

  ------------------------------------------------------------------------ H5LTget_attribute_uint() считывает атрибут с именем attr_name, который прикреплен к object, указанному именем `obj_name.`. datatype HDF5 атрибута — #H5T_NATIVE_INT.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  Комментарии:

  -------------------------------------------------------------------------

  **Форма вызова [`H5LTget_attribute_uint`](../../docs/core_catalog/bindings/document.lm2#L49134):**

  ```lm2
  document\hdf5\hdf5\H5LTget_attribute_uint(input_loc_id input_obj_name input_attr_name input_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5LTget_attribute_uint

  Цель: Считывает атрибут с именем attr_name.

  </details>

  **Реализация C:** [H5LT.c:3063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-3063)

  Источник: [H5LT.c:3051](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L3051) · [H5LTpublic.h:1172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L1172)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_17fef9c184677078).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTget_attribute_ullong`](../../docs/core_catalog/bindings/document.lm2#L49176)

  ------------------------------------------------------------------------ H5LTget_attribute_ullong() считывает атрибут с именем attr_name, который прикреплен к object, указанному именем `obj_name.`. datatype HDF5 атрибута — #H5T_NATIVE_ULLONG.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  Комментарии:

  -------------------------------------------------------------------------

  **Форма вызова [`H5LTget_attribute_ullong`](../../docs/core_catalog/bindings/document.lm2#L49176):**

  ```lm2
  document\hdf5\hdf5\H5LTget_attribute_ullong(input_loc_id input_obj_name input_attr_name input_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5LTget_attribute_ullong

  Цель: Считывает атрибут с именем attr_name.

  </details>

  **Реализация C:** [H5LT.c:3147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-3147)

  Источник: [H5LT.c:3135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L3135) · [H5LTpublic.h:1264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L1264)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_25607b0246e7b4a0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTget_attribute_ulong`](../../docs/core_catalog/bindings/document.lm2#L49155)

  ------------------------------------------------------------------------ H5LTget_attribute_ulong() считывает атрибут с именем attr_name, который прикреплен к object, указанному именем `obj_name.`. datatype HDF5 атрибута — #H5T_NATIVE_ULONG.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  Комментарии:

  -------------------------------------------------------------------------

  **Форма вызова [`H5LTget_attribute_ulong`](../../docs/core_catalog/bindings/document.lm2#L49155):**

  ```lm2
  document\hdf5\hdf5\H5LTget_attribute_ulong(input_loc_id input_obj_name input_attr_name input_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5LTget_attribute_ulong

  Цель: Считывает атрибут с именем attr_name.

  </details>

  **Реализация C:** [H5LT.c:3126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-3126)

  Источник: [H5LT.c:3114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L3114) · [H5LTpublic.h:1240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L1240)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_ffd77b2375352322).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTget_attribute_ushort`](../../docs/core_catalog/bindings/document.lm2#L49197)

  ------------------------------------------------------------------------ H5LTget_attribute_ushort() считывает атрибут с именем attr_name, который прикреплен к object, указанному именем `obj_name.`. datatype HDF5 атрибута — #H5T_NATIVE_USHORT.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  Комментарии:

  -------------------------------------------------------------------------

  **Форма вызова [`H5LTget_attribute_ushort`](../../docs/core_catalog/bindings/document.lm2#L49197):**

  ```lm2
  document\hdf5\hdf5\H5LTget_attribute_ushort(input_loc_id input_obj_name input_attr_name input_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5LTget_attribute_ushort

  Цель: Считывает атрибут с именем attr_name.

  </details>

  **Реализация C:** [H5LT.c:3021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-3021)

  Источник: [H5LT.c:3009](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L3009) · [H5LTpublic.h:1125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L1125)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_fad2765401dc32bb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTset_attribute_char`](../../docs/core_catalog/bindings/document.lm2#L48451)

  --------------------------------------------------------- H5LTset_attribute_char() создает и записывает числовой атрибут с именем `attr_name` и присоединяет его к object, указанному именем `obj_name.`. Атрибут имеет размерность 1. datatype HDF5 атрибута — #H5T_NATIVE_CHAR.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  Комментарии:

  -------------------------------------------------------------------------

  **Форма вызова [`H5LTset_attribute_char`](../../docs/core_catalog/bindings/document.lm2#L48451):**

  ```lm2
  document\hdf5\hdf5\H5LTset_attribute_char(input_loc_id input_obj_name input_attr_name input_buffer input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5LTset_attribute_char

  Цель: Создать и записать атрибут.

  </details>

  **Реализация C:** [H5LT.c:1441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-1441)

  Источник: [H5LT.c:1428](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L1428) · [H5LTpublic.h:678](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L678)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_8a4553cc69046b51).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTset_attribute_double`](../../docs/core_catalog/bindings/document.lm2#L48475)

  --------------------------------------------------------- H5LTset_attribute_double() создает и записывает числовой атрибут с именем `attr_name` и присоединяет его к object, указанному именем `obj_name.`. Атрибут имеет размерность 1. datatype HDF5 атрибута — #H5T_NATIVE_DOUBLE.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  Комментарии:

  -------------------------------------------------------------------------

  **Форма вызова [`H5LTset_attribute_double`](../../docs/core_catalog/bindings/document.lm2#L48475):**

  ```lm2
  document\hdf5\hdf5\H5LTset_attribute_double(input_loc_id input_obj_name input_attr_name input_buffer input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5LTset_attribute_double

  Цель: Создать и записать атрибут.

  </details>

  **Реализация C:** [H5LT.c:1691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-1691)

  Источник: [H5LT.c:1678](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L1678) · [H5LTpublic.h:968](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L968)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_43b17b62d58dec84).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTset_attribute_float`](../../docs/core_catalog/bindings/document.lm2#L48500)

  --------------------------------------------------------- H5LTset_attribute_float() создает и записывает числовой атрибут с плавающей запятой с именем `attr_name` и присоединяет его к object, указанному именем `obj_name.`. Атрибут имеет размерность 1. datatype HDF5 атрибута — #H5T_NATIVE_FLOAT.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  Комментарии:

  -------------------------------------------------------------------------

  **Форма вызова [`H5LTset_attribute_float`](../../docs/core_catalog/bindings/document.lm2#L48500):**

  ```lm2
  document\hdf5\hdf5\H5LTset_attribute_float(input_loc_id input_obj_name input_attr_name input_buffer input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5LTset_attribute_float

  Цель: Создать и записать атрибут.

  </details>

  **Реализация C:** [H5LT.c:1668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-1668)

  Источник: [H5LT.c:1655](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L1655) · [H5LTpublic.h:941](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L941)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_c31cfcb19c140482).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTset_attribute_int`](../../docs/core_catalog/bindings/document.lm2#L48524)

  --------------------------------------------------------- H5LTset_attribute_int() создает и записывает числовой integer атрибут с именем `attr_name` и присоединяет его к object, указанному именем `obj_name.`. Атрибут имеет размерность 1. datatype HDF5 атрибута — #H5T_NATIVE_INT.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  Комментарии:

  -------------------------------------------------------------------------

  **Форма вызова [`H5LTset_attribute_int`](../../docs/core_catalog/bindings/document.lm2#L48524):**

  ```lm2
  document\hdf5\hdf5\H5LTset_attribute_int(input_loc_id input_obj_name input_attr_name input_buffer input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5LTset_attribute_int

  Цель: Создать и записать атрибут.

  </details>

  **Реализация C:** [H5LT.c:1533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-1533)

  Источник: [H5LT.c:1520](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L1520) · [H5LTpublic.h:782](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L782)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_04d0369a77f20e2d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTset_attribute_long`](../../docs/core_catalog/bindings/document.lm2#L48548)

  --------------------------------------------------------- H5LTset_attribute_long() создает и записывает числовой атрибут с именем `attr_name` и присоединяет его к object, указанному именем `obj_name.`. Атрибут имеет размерность 1. datatype HDF5 атрибута — #H5T_NATIVE_LONG.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  Комментарии:

  -------------------------------------------------------------------------

  **Форма вызова [`H5LTset_attribute_long`](../../docs/core_catalog/bindings/document.lm2#L48548):**

  ```lm2
  document\hdf5\hdf5\H5LTset_attribute_long(input_loc_id input_obj_name input_attr_name input_buffer input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5LTset_attribute_long

  Цель: Создать и записать атрибут.

  </details>

  **Реализация C:** [H5LT.c:1578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-1578)

  Источник: [H5LT.c:1565](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L1565) · [H5LTpublic.h:835](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L835)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_385d4bc0f13193ba).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTset_attribute_long_long`](../../docs/core_catalog/bindings/document.lm2#L48571)

  --------------------------------------------------------- H5LTset_attribute_long_long() создает и записывает числовой атрибут с именем `attr_name` и присоединяет его к object, указанному именем `obj_name.`.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  Комментарии: Эта function была добавлена для поддержки атрибутов type long long.

  -------------------------------------------------------------------------

  **Форма вызова [`H5LTset_attribute_long_long`](../../docs/core_catalog/bindings/document.lm2#L48571):**

  ```lm2
  document\hdf5\hdf5\H5LTset_attribute_long_long(input_loc_id input_obj_name input_attr_name input_buffer input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Атрибут имеет размерность 1, а его datatype HDF5 — #H5T_NATIVE_LLONG.

  -------------------------------------------------------------------------
  function: H5LTset_attribute_long_long

  Цель: Создать и записать атрибут.

  </details>

  **Реализация C:** [H5LT.c:1600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-1600)

  Источник: [H5LT.c:1587](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L1587) · [H5LTpublic.h:862](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L862)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_5f21180f7bdc0339).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTset_attribute_short`](../../docs/core_catalog/bindings/document.lm2#L48595)

  --------------------------------------------------------- H5LTset_attribute_short() создает и записывает числовой атрибут с именем `attr_name` и присоединяет его к object, указанному именем `obj_name.`. Атрибут имеет размерность 1. datatype HDF5 атрибута — #H5T_NATIVE_SHORT.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  Комментарии:

  -------------------------------------------------------------------------

  **Форма вызова [`H5LTset_attribute_short`](../../docs/core_catalog/bindings/document.lm2#L48595):**

  ```lm2
  document\hdf5\hdf5\H5LTset_attribute_short(input_loc_id input_obj_name input_attr_name input_buffer input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5LTset_attribute_short

  Цель: Создать и записать атрибут.

  </details>

  **Реализация C:** [H5LT.c:1487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-1487)

  Источник: [H5LT.c:1474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L1474) · [H5LTpublic.h:730](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L730)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_2e6e8f2ed5f6dd0d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTset_attribute_string`](../../docs/core_catalog/bindings/document.lm2#L48404)

  ------------------------------------------------------------------------ H5LTset_attribute_string() создает и записывает строковый атрибут с именем `attr_name` и присоединяет его к object, указанному именем `obj_name.`. Если атрибут уже существует, он перезаписывается.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  Комментарии: Если атрибут уже существует, он перезаписывается.

  -------------------------------------------------------------------------

  **Форма вызова [`H5LTset_attribute_string`](../../docs/core_catalog/bindings/document.lm2#L48404):**

  ```lm2
  document\hdf5\hdf5\H5LTset_attribute_string(input_loc_id input_obj_name input_attr_name input_attr_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5LTset_attribute_string

  Цель: Создает и записывает строковый атрибут с именем attr_name и присоединяет его к object, указанному именем obj_name.

  </details>

  **Реализация C:** [H5LT.c:1287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-1287)

  Источник: [H5LT.c:1274](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L1274) · [H5LTpublic.h:655](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L655)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_d0855886ff5c1c42).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTset_attribute_uchar`](../../docs/core_catalog/bindings/document.lm2#L48619)

  --------------------------------------------------------- H5LTset_attribute_uchar() создает и записывает числовой атрибут с именем `attr_name` и присоединяет его к object, указанному именем `obj_name.`. Атрибут имеет размерность 1. datatype HDF5 атрибута — #H5T_NATIVE_UCHAR.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  Комментарии:

  -------------------------------------------------------------------------

  **Форма вызова [`H5LTset_attribute_uchar`](../../docs/core_catalog/bindings/document.lm2#L48619):**

  ```lm2
  document\hdf5\hdf5\H5LTset_attribute_uchar(input_loc_id input_obj_name input_attr_name input_buffer input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5LTset_attribute_uchar

  Цель: Создать и записать атрибут.

  </details>

  **Реализация C:** [H5LT.c:1464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-1464)

  Источник: [H5LT.c:1451](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L1451) · [H5LTpublic.h:704](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L704)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_1ec740e4a4a024f4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTset_attribute_uint`](../../docs/core_catalog/bindings/document.lm2#L48643)

  --------------------------------------------------------- H5LTset_attribute_uint() создает и записывает числовой integer атрибут с именем `attr_name` и присоединяет его к object, указанному именем `obj_name.`. Атрибут имеет размерность 1. datatype HDF5 атрибута — #H5T_NATIVE_UINT.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  Комментарии:

  -------------------------------------------------------------------------

  **Форма вызова [`H5LTset_attribute_uint`](../../docs/core_catalog/bindings/document.lm2#L48643):**

  ```lm2
  document\hdf5\hdf5\H5LTset_attribute_uint(input_loc_id input_obj_name input_attr_name input_buffer input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5LTset_attribute_uint

  Цель: Создать и записать атрибут.

  </details>

  **Реализация C:** [H5LT.c:1555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-1555)

  Источник: [H5LT.c:1542](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L1542) · [H5LTpublic.h:809](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L809)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_08440ccf5aea15ba).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTset_attribute_ullong`](../../docs/core_catalog/bindings/document.lm2#L48689)

  --------------------------------------------------------- H5LTset_attribute_ullong() создает и записывает числовой атрибут с именем `attr_name` и присоединяет его к object, указанному именем `obj_name.`.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  Комментарии:

  -------------------------------------------------------------------------

  **Форма вызова [`H5LTset_attribute_ullong`](../../docs/core_catalog/bindings/document.lm2#L48689):**

  ```lm2
  document\hdf5\hdf5\H5LTset_attribute_ullong(input_loc_id input_obj_name input_attr_name input_buffer input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Атрибут имеет размерность 1, а его datatype HDF5 — #H5T_NATIVE_ULLONG.

  -------------------------------------------------------------------------
  function: H5LTset_attribute_ullong

  Цель: Создать и записать атрибут.

  </details>

  **Реализация C:** [H5LT.c:1645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-1645)

  Источник: [H5LT.c:1633](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L1633) · [H5LTpublic.h:915](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L915)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_8e26f285dddd21ee).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTset_attribute_ulong`](../../docs/core_catalog/bindings/document.lm2#L48667)

  --------------------------------------------------------- H5LTset_attribute_ulong() создает и записывает числовой атрибут с именем `attr_name` и присоединяет его к object, указанному именем `obj_name.`. Атрибут имеет размерность 1. datatype HDF5 атрибута — #H5T_NATIVE_ULONG.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  Комментарии:

  -------------------------------------------------------------------------

  **Форма вызова [`H5LTset_attribute_ulong`](../../docs/core_catalog/bindings/document.lm2#L48667):**

  ```lm2
  document\hdf5\hdf5\H5LTset_attribute_ulong(input_loc_id input_obj_name input_attr_name input_buffer input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5LTset_attribute_ulong

  Цель: Создать и записать атрибут.

  </details>

  **Реализация C:** [H5LT.c:1623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-1623)

  Источник: [H5LT.c:1610](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L1610) · [H5LTpublic.h:888](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L888)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_5c873a38ad47bf80).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTset_attribute_ushort`](../../docs/core_catalog/bindings/document.lm2#L48713)

  --------------------------------------------------------- H5LTset_attribute_ushort() создает и записывает числовой атрибут с именем `attr_name` и присоединяет его к object, указанному именем `obj_name.`. Атрибут имеет размерность 1. datatype HDF5 атрибута — #H5T_NATIVE_USHORT.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  Комментарии:

  -------------------------------------------------------------------------

  **Форма вызова [`H5LTset_attribute_ushort`](../../docs/core_catalog/bindings/document.lm2#L48713):**

  ```lm2
  document\hdf5\hdf5\H5LTset_attribute_ushort(input_loc_id input_obj_name input_attr_name input_buffer input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5LTset_attribute_ushort

  Цель: Создать и записать атрибут.

  </details>

  **Реализация C:** [H5LT.c:1510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-1510)

  Источник: [H5LT.c:1497](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L1497) · [H5LTpublic.h:756](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L756)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_e7710ac339adc921).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

### Ссылки на объекты и области

| Аргументы | Назначение и использование |
| --- | --- |
| `loc_id`, `obj_id` | Идентификатор открытого объекта HDF5. Loc_id задаёт объект, относительно которого разрешается имя; остальные идентификаторы выбирают файл, dataset, атрибут или группу напрямую. |
| `name`, `attr_name` | Имя объекта/атрибута или путь; src/dst и old/new различают исходное и новое имя. Имя задаётся относительно соответствующего loc_id. |
| `space_id` | Dataspace и выборка: rank/dims задают форму, start/stride/count/block — hyperslab. Mem_space_id и file_space_id сопоставляют выбранные элементы памяти и файла. |
| `aapl_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `size` | Вид индекса, порядок обхода и позиция n выбирают объект. Структура info или буфер заданной ёмкости получает его метаданные/имя; fields выбирает состав сведений. |
| `ref_ptr`, `oapl_id`, `rapl_id`, `ref`, `ref_type`, `src_ref_ptr`, `dst_ref_ptr`, `ref1_ptr` | HDF5 reference на объект, атрибут или область. Ref_type задаёт вид ссылки; src/dst используются при копировании, две ref — при сравнении, access lists — при открытии цели. |

- [`document\hdf5\H5Rcopy`](../../docs/core_catalog/bindings/document.lm2#L58483)

  -------------------------------------------------------------------------- H5Rcopy() создает копию существующей ссылки. src_ref_ptr указывает на ссылку для копирования, а `dst_ref_ptr` — pointer на ссылку назначения.

  **Результат:** \herr_t

  Неотрицательный в случае успеха / Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Rcopy`](../../docs/core_catalog/bindings/document.lm2#L58483):**

  ```lm2
  document\hdf5\hdf5\H5Rcopy(input_src_ref_ptr input_dst_ref_ptr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function возвращает pointer `dst_ref_ptr`, который необходимо освободить с помощью H5Rdestroy(), чтобы избежать утечек ресурсов и возможных проблем с завершением работы библиотеки HDF5.

  -------------------------------------------------------------------------
  function: H5Rcopy

  Цель: скопировать ссылку

  с: 1.12.0

  </details>

  **Реализация C:** [H5R.c:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5R.c&lang=ru#line-459)

  Источник: [H5R.c:449](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5R.c#L449) · [H5Rpublic.h:308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L308)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_6412a7822293f74f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Rcreate`](../../docs/core_catalog/bindings/document.lm2#L57424)

  ------------------------------------------------------------------------- H5Rcreate() создает ссылку `ref` type, указанного в ref_type, указывающую на object `name`, расположенный по адресу `loc_id.`.

  **Результат:** \herr_t

  Неотрицательный в случае успеха / отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Rcreate`](../../docs/core_catalog/bindings/document.lm2#L57424):**

  ```lm2
  document\hdf5\hdf5\H5Rcreate(input_ref input_loc_id input_name input_ref_type input_space_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Библиотека HDF5 сопоставляет type void, указанный выше для `ref`, с type, указанным в `ref_type`, который будет одним из следующих:
  это H5R_type_t_snip

  parameter `loc_id` и `name` используются для определения местоположения object.

  parameter `space_id` идентифицирует регион dataset, на который указывает ссылка на регион dataset. Этот parameter используется только со ссылками на регион dataset, и ему должно быть присвоено значение -1, если ссылка является ссылкой на object, #H5R_OBJECT.

  -------------------------------------------------------------------------
  function: H5Rcreate

  Цель: Создает ссылку определенного type, указанную с помощью REF_TYPE, в пространстве, на которое указывает REF. LOC_ID и NAME используются для поиска object, на который указывает, а SPACE_ID используется для выбора указанного региона (для ссылок на регион dataset).

  устарела: Начиная с HDF5-1.12, , эта function устарела в пользу H5Rcreate_object(), H5Rcreate_region()  и H5Rcreate_attr().

  с: 1.0.0

  </details>

  **Реализация C:** [H5Rdeprec.c:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Rdeprec.c&lang=ru#line-393)

  Источник: [H5Rdeprec.c:380](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rdeprec.c#L380) · [H5Rpublic.h:738](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L738)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_bc854e55f93d7a87).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Rcreate_attr`](../../docs/core_catalog/bindings/document.lm2#L48865)

  ------------------------------------------------------------------------- H5Rcreate_attr() создает ссылку `ref_ptr`, указывающую на атрибут с именем `attr_name` и прикрепленную к object с именем `name`, расположенному по адресу `loc_id.`.

  **Результат:** \herr_t

  Неотрицательный в случае успеха / Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Rcreate_attr`](../../docs/core_catalog/bindings/document.lm2#L48865):**

  ```lm2
  document\hdf5\hdf5\H5Rcreate_attr(input_loc_id input_name input_attr_name input_oapl_id input_ref_ptr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter `loc_id` и `name` определяют местоположение object. parameter `attr_name` указывает атрибут внутри object.

  parameter `oapl_id` — это идентификатор списка свойств доступа к object для object, к которому прикреплен указанный атрибут. Список свойств доступа должен быть того же type, что и этот object, то есть список свойств группы, dataset или зафиксированного datatype.

  H5R_ref_t определен в H5Rpublic.h как:
  это H5R_ref_t_snip

  function возвращает pointer `ref_ptr`, который необходимо освободить с помощью H5Rdestroy(), чтобы избежать утечек ресурсов и возможных проблем с завершением работы библиотеки HDF5.

  -------------------------------------------------------------------------
  function: H5Rcreate_attr

  Цель: Создает ссылку на атрибут. LOC_ID, NAME  и ATTR_NAME используются для поиска указанного атрибута.

  с: 1.12.0

  </details>

  **Реализация C:** [H5R.c:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5R.c&lang=ru#line-273)

  Источник: [H5R.c:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5R.c#L262) · [H5Rpublic.h:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L192)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_4bfd163260c03c5a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Rcreate_object`](../../docs/core_catalog/bindings/document.lm2#L49846)

  ------------------------------------------------------------------------- H5Rcreate_object() создает ссылку, указывающую на object с именем `name`, расположенный по адресу `loc_id.` parameter \p loc_id и `name` используются для поиска object.

  **Результат:** \herr_t

  Неотрицательный в случае успеха / Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Rcreate_object`](../../docs/core_catalog/bindings/document.lm2#L49846):**

  ```lm2
  document\hdf5\hdf5\H5Rcreate_object(input_loc_id input_name input_oapl_id input_ref_ptr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter `oapl_id` представляет собой идентификатор списка свойств доступа к object для object, на который указывает ссылка. Список свойств доступа должен быть того же type, что и object, на который ссылается, то есть список свойств группы, dataset или зафиксированного datatype.

  H5R_ref_t определен в H5Rpublic.h как:
  это H5R_ref_t_snip

  function возвращает pointer `ref_ptr`, который необходимо освободить с помощью H5Rdestroy(), чтобы избежать утечек ресурсов и возможных проблем с завершением работы библиотеки HDF5.

  -------------------------------------------------------------------------
  function: H5Rcreate_object

  Цель: Создает ссылку на object. LOC_ID и NAME используются для поиска object, на который указывает.

  с: 1.12.0

  </details>

  **Реализация C:** [H5R.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5R.c&lang=ru#line-78)

  Источник: [H5R.c:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5R.c#L67) · [H5Rpublic.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L118)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_a7566a7d5c6d5edb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Rcreate_region`](../../docs/core_catalog/bindings/document.lm2#L49759)

  ------------------------------------------------------------------------- H5Rcreate_region() создает ссылку `ref_ptr`, указывающую на область, представленную `space_id` внутри object с именем name, расположенного по адресу `loc_id.`.

  **Результат:** \herr_t

  Неотрицательный в случае успеха / Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Rcreate_region`](../../docs/core_catalog/bindings/document.lm2#L49759):**

  ```lm2
  document\hdf5\hdf5\H5Rcreate_region(input_loc_id input_name input_space_id input_oapl_id input_ref_ptr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter `loc_id` и `name` используются для определения местоположения object. parameter `space_id` идентифицирует регион dataset, на который указывает ссылка на регион dataset.

  parameter `oapl_id` представляет собой идентификатор списка свойств доступа к object для object, на который указывает ссылка. Список свойств доступа должен быть того же type, что и object, на который ссылаются, то есть в данном случае это список свойств dataset.

  H5R_ref_t определен в H5Rpublic.h как:
  это H5R_ref_t_snip

  function возвращает pointer `ref_ptr`, который необходимо освободить с помощью H5Rdestroy(), чтобы избежать утечек ресурсов и возможных проблем с завершением работы библиотеки HDF5.

  -------------------------------------------------------------------------
  function: H5Rcreate_region

  Цель: Создает ссылку на регион. LOC_ID и NAME используются для поиска object, на который указывает, а SPACE_ID используется для выбора указанной области.

  с: 1.12.0

  </details>

  **Реализация C:** [H5R.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5R.c&lang=ru#line-173)

  Источник: [H5R.c:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5R.c#L161) · [H5Rpublic.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L152)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_8291f651bb445c63).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Rdereference1`](../../docs/core_catalog/bindings/document.lm2#L46422)

  ------------------------------------------------------------------------- Учитывая ссылку `ref` на object или область в object, H5Rdereference1() открывает этот object и возвращает идентификатор.

  **Результат:** Возвращает идентификатор object, на который ссылаются, в случае успеха; в противном случае возвращает отрицательное значение.

  Успех: действительный ID.
  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Rdereference1`](../../docs/core_catalog/bindings/document.lm2#L46422):**

  ```lm2
  document\hdf5\hdf5\H5Rdereference1(input_obj_id input_ref_type input_ref)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter `obj_id` должен быть допустимым идентификатором object в файле HDF5, содержащем указанный object, включая идентификатор файла.

  parameter `ref_type` указывает type ссылки. `ref.` `ref_type`  может содержать одно из следующих значений.
  значения:
  - #H5R_OBJECT
  - #H5R_DATASET_REGION

  object, открытый с помощью этой function, должен быть закрыт, когда он больше не нужен, чтобы не развивались утечки ресурсов. Используйте соответствующую function закрытия, например H5Oclose() или H5Dclose() для dataset.

  1.10.0 function H5Rdereference() переименована в H5Rdereference1() и устарела в этом выпуске.

  -------------------------------------------------------------------------
  function: H5Rdereference1

  Цель: Учитывая ссылку на какой-либо object, откройте этот object и верните ID для этого object.

  устарела: эта function была переименована из H5Rdereference() и устарела в пользу макроса H5Rdereference() или function H5Rdereference2().

  с: 1.0.0

  </details>

  **Реализация C:** [H5Rdeprec.c:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Rdeprec.c&lang=ru#line-318)

  Источник: [H5Rdeprec.c:306](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rdeprec.c#L306) · [H5Rpublic.h:694](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L694)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_bfcb930f0f3a3811).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Rdereference2`](../../docs/core_catalog/bindings/document.lm2#L50942)

  -------------------------------------------------------------------------- Учитывая ссылку `ref` на object или область в object, H5Rdereference2() открывает этот object и возвращает идентификатор.

  **Результат:** Возвращает идентификатор object, на который ссылаются, в случае успеха; в противном случае возвращает отрицательное значение.

  Успех: действительный ID.
  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Rdereference2`](../../docs/core_catalog/bindings/document.lm2#L50942):**

  ```lm2
  document\hdf5\hdf5\H5Rdereference2(input_obj_id input_oapl_id input_ref_type input_ref)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter `obj_id` должен быть допустимым идентификатором файла HDF5, содержащего указанный object, или любого object в этом файле HDF5.

  parameter `oapl_id` представляет собой идентификатор списка свойств доступа к object для object, на который указывает ссылка. Список свойств доступа должен быть того же type, что и object, на который ссылается, то есть список свойств группы, dataset или datatype.

  parameter `ref_type` указывает type ссылки. `ref.` `ref_type`  может содержать одно из следующих значений.
  значения:
  - #H5R_OBJECT
  - #H5R_DATASET_REGION

  object, открытый с помощью этой function, должен быть закрыт, когда он больше не нужен, чтобы не развивались утечки ресурсов. Используйте соответствующую function закрытия, например H5Oclose() или H5Dclose() для dataset.

  -------------------------------------------------------------------------
  function: H5Rdereference2

  Цель: Учитывая ссылку на какой-либо object, откройте этот object и верните ID для этого object.

  устарела: Начиная с HDF5-1.12, , эта function и H5Rdereference1() устарели в пользу H5Ropen_attr(), H5Ropen_object()
   и H5Ropen_region().

  с: 1.10.0

  </details>

  **Реализация C:** [H5Rdeprec.c:585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Rdeprec.c&lang=ru#line-585)

  Источник: [H5Rdeprec.c:573](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rdeprec.c#L573) · [H5Rpublic.h:832](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L832)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_b081152554744744).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Rdestroy`](../../docs/core_catalog/bindings/document.lm2#L58947)

  -------------------------------------------------------------------------- Учитывая ссылку `ref_ptr` на object, регион или атрибут, прикрепленный к object, H5Rdestroy() освобождает выделенные ресурсы из предыдущего вызова создания.

  **Результат:** \herr_t

  Неотрицательный в случае успеха / Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Rdestroy`](../../docs/core_catalog/bindings/document.lm2#L58947):**

  ```lm2
  document\hdf5\hdf5\H5Rdestroy(input_ref_ptr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  H5R_ref_t определен в H5Rpublic.h как:
  это H5R_ref_t_snip

  -------------------------------------------------------------------------
  function: H5Rdestroy

  Цель: Уничтожить reference и освободить ресурсы, выделенные во время H5Rcreate.

  с: 1.12.0

  </details>

  **Реализация C:** [H5R.c:370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5R.c&lang=ru#line-370)

  Источник: [H5R.c:359](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5R.c#L359) · [H5Rpublic.h:232](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L232)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_0fd38889d2bf4573).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Requal`](../../docs/core_catalog/bindings/document.lm2#L59008)

  ---------------------------------------------------------- H5Requal() определяет, указывают ли две ссылки на один и тот же object, регион или атрибут.

  **Результат:** Возвращает положительное значение, если ссылки равны. Возвращает 0, если ссылки не равны. Возвращает отрицательное значение в случае сбоя function.

  true, если равно, false, если не равно, FAIL, если ошибка

  -------------------------------------------------------------------------

  **Форма вызова [`H5Requal`](../../docs/core_catalog/bindings/document.lm2#L59008):**

  ```lm2
  document\hdf5\hdf5\H5Requal(input_ref1_ptr input_ref2_ptr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  H5R_ref_t определен в H5Rpublic.h как:
  это H5R_ref_t_snip

  -------------------------------------------------------------------------
  function: H5Requal

  Цель: Сравнить две ссылки

  с: 1.12.0

  </details>

  **Реализация C:** [H5R.c:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5R.c&lang=ru#line-431)

  Источник: [H5R.c:421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5R.c#L421) · [H5Rpublic.h:284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L284)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_1d20f3ce33258087).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Rget_attr_name`](../../docs/core_catalog/bindings/document.lm2#L58500)

  -------------------------------------------------------------------------- H5Rget_attr_name() извлекает имя атрибута для ссылки на атрибут, на которую указывает `ref_ptr.`.

  **Результат:** Возвращает длину имени в случае успеха, в противном случае — отрицательное значение.

  **Форма вызова [`H5Rget_attr_name`](../../docs/core_catalog/bindings/document.lm2#L58500):**

  ```lm2
  document\hdf5\hdf5\H5Rget_attr_name(input_ref_ptr input_name input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  \details_namelen{атрибут,H5Rget_attr_name}

  с: 1.12.0

  </details>

  **Реализация C:** [H5R.c:1204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5R.c&lang=ru#line-1204)

  Источник: [H5Rpublic.h:577](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L577) · [H5Rpublic.h:597](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L597)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_1ae3cd88f7b0bf04).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Rget_file_name`](../../docs/core_catalog/bindings/document.lm2#L58511)

  ------------------------------------------------------------------------- H5Rget_file_name() извлекает имя файла для object, региона или ссылки на атрибут, на которую указывает `ref_ptr.`.

  **Результат:** Возвращает длину имени в случае успеха, в противном случае — отрицательное значение.

  **Форма вызова [`H5Rget_file_name`](../../docs/core_catalog/bindings/document.lm2#L58511):**

  ```lm2
  document\hdf5\hdf5\H5Rget_file_name(input_ref_ptr input_name input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  \details_namelen{файл,H5Rget_file_name}

  с: 1.12.0

  </details>

  **Реализация C:** [H5R.c:1038](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5R.c&lang=ru#line-1038)

  Источник: [H5Rpublic.h:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L514) · [H5Rpublic.h:535](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L535)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_bdb2731ef5017844).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Rget_name`](../../docs/core_catalog/bindings/document.lm2#L46466)

  ------------------------------------------------------------------------- H5Rget_name() извлекает имя object, идентифицированного `ref.`\n loc_id используется для идентификации файла, содержащего ссылку. Это может быть идентификатор файла, содержащего ссылку, или идентификатор любого object в этом файле.

  **Результат:** В случае успеха возвращает длину имени, возвращая 0 (ноль), если с идентификатором не связано имя. В противном случае возвращает отрицательное значение.

  **Форма вызова [`H5Rget_name`](../../docs/core_catalog/bindings/document.lm2#L46466):**

  ```lm2
  document\hdf5\hdf5\H5Rget_name(input_loc_id input_ref_type input_ref input_name input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  H5R_type_t — это ссылочный type `ref.`. Допустимые значения включают следующее:
  это H5R_type_t_snip

  ref — это ссылка, для которой ищется имя целевого object.

  Если `ref` является ссылкой на object, `name` будет возвращен с именем object, на который ссылается. Если `ref` является ссылкой на регион dataset, `name` будет содержать имя object, содержащего указанный регион.

  \details_namelen{,H5Rget_name}

  устарела: Начиная с HDF5-1.12, , эта function устарела в пользу H5Rget_file_name(), H5Rget_obj_name()  и H5Rget_attr_name().

  Примечание. object в файле HDF5 может иметь несколько путей, если на него указывают несколько ссылок. Эта function может возвращать любой из этих путей.

  с: 1.8.0

  </details>

  **Реализация C:** [H5Rdeprec.c:764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Rdeprec.c&lang=ru#line-764)

  Источник: [H5Rpublic.h:911](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L911) · [H5Rpublic.h:958](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L958)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_dc5f83ecef2bd77b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Rget_obj_name`](../../docs/core_catalog/bindings/document.lm2#L57193)

  ------------------------------------------------------------------------- H5Rget_obj_name() извлекает имя object для object, региона или ссылки на атрибут, на которую указывает `ref_ptr.`.

  **Результат:** В случае успеха возвращает длину имени, возвращая 0 (ноль), если с идентификатором не связано имя. В противном случае возвращает отрицательное значение.

  **Форма вызова [`H5Rget_obj_name`](../../docs/core_catalog/bindings/document.lm2#L57193):**

  ```lm2
  document\hdf5\hdf5\H5Rget_obj_name(input_ref_ptr input_rapl_id input_name input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter `rapl_id` представляет собой идентификатор списка свойств доступа к ссылке. Список свойств доступа можно использовать для доступа к внешним файлам, на которые указывает ссылка (через список свойств доступа к файлам).

  \details_namelen{object,H5Rget_obj_name}

  Если `ref_ptr` является ссылкой на object, `name` будет возвращен с именем object, на который ссылается. Если `ref_ptr` является ссылкой на регион dataset, `name` будет содержать имя object, содержащего указанный регион. Если `ref_ptr` является ссылкой на атрибут, \p name будет содержать имя object, к которому прикреплен атрибут. Обратите внимание, что object в файле HDF5 может иметь несколько путей, если на него указывают несколько ссылок. Эта function может возвращать любой из этих путей.

  с: 1.12.0

  </details>

  **Реализация C:** [H5R.c:1117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5R.c&lang=ru#line-1117)

  Источник: [H5Rpublic.h:537](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L537) · [H5Rpublic.h:575](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L575)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_5294e94946740633).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Rget_obj_type1`](../../docs/core_catalog/bindings/document.lm2#L46405)

  -------------------------------------------------------------------------- Учитывая ссылку на object, `ref`, H5Rget_obj_type1()  возвращает type object, на который ссылается.

  **Результат:** Возвращает допустимый type object в случае успеха; в противном случае возвращает отрицательное значение (`H5G_UNKNOWN`).

  Успех: type object (как определено в H5Gpublic.h).
  Ошибка: H5G_UNKNOWN.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Rget_obj_type1`](../../docs/core_catalog/bindings/document.lm2#L46405):**

  ```lm2
  document\hdf5\hdf5\H5Rget_obj_type1(input_id input_ref_type input_ref)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  \Emph{type ссылки} — это type ссылки: ссылка на object или ссылка на область dataset. \Emph{ссылка на object} указывает на object HDF5, а \Emph{ссылка на область dataset} указывает на определенную область в dataset.

  \Emph{object, на который ссылаются} — это object, на который указывает ссылка. \Emph{type object, на который ссылается}, или type object, на который ссылаются, — это type object, на который указывает ссылка.

  Идентификатор местоположения `id` — это идентификатор либо dataset, содержащего ссылку на object, либо группы, содержащей этот dataset.

  Допустимые ссылочные type, которые можно передать как `ref_type`, включают
  следующее:
  это H5R_type_t_snip

  Если приложению еще не известен type ссылки на object, это можно определить с помощью трех предварительных вызовов:

  Вызовите H5Dget_type() для dataset, содержащего ссылку, чтобы получить идентификатор datatype для datatype dataset.
  Используя этот идентификатор datatype, H5Tget_class() возвращает class datatype.\n Если class datatype #H5T_REFERENCE, затем можно использовать H5Tequal(), чтобы определить, является ли datatype ссылки
  #H5T_STD_REF_OBJ или #H5T_STD_REF_DSETREG:
  - Если datatype — #H5T_STD_REF_OBJ, type ссылочного object — #H5R_OBJECT.
  - Если datatype — #H5T_STD_REF_DSETREG, type ссылочного object — #H5R_DATASET_REGION.

  При успешном завершении function она возвращает одно из следующих допустимых значений type object (определенных в H5Gpublic.h):
  H5Gpublic.h H5G_obj_t_snip

  1.8.0 function H5Rget_obj_type() переименована в H5Rget_obj_type1() и устарела в этом выпуске.

  -------------------------------------------------------------------------
  function: H5Rget_obj_type1

  Цель: Получает type object, на который указывает ссылка.

  устарела: эта function была переименована в H5Rget_obj_type() и устарела в пользу макроса H5Rget_obj_type() или function H5Rget_obj_type2().

  с: 1.2.0

  </details>

  **Реализация C:** [H5Rdeprec.c:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Rdeprec.c&lang=ru#line-244)

  Источник: [H5Rdeprec.c:233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rdeprec.c#L233) · [H5Rpublic.h:630](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L630)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_f839787971986d15).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Rget_obj_type2`](../../docs/core_catalog/bindings/document.lm2#L46441)

  -------------------------------------------------------------------------- По ссылке на object `ref` функция H5Rget_obj_type2() определяет type этого object и записывает его в `obj_type.`

  **Результат:** \herr_t

  **Форма вызова [`H5Rget_obj_type2`](../../docs/core_catalog/bindings/document.lm2#L46441):**

  ```lm2
  document\hdf5\hdf5\H5Rget_obj_type2(input_id input_ref_type input_ref input_obj_type)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  \Emph{type ссылки} — это type ссылки: ссылка на object или ссылка на область dataset. \Emph{ссылка на object} указывает на object HDF5, а \Emph{ссылка на область dataset} указывает на определенную область в dataset.

  \Emph{object, на который ссылаются} — это object, на который указывает ссылка. \Emph{type object, на который ссылается}, или type object, на который ссылаются, — это type object, на который указывает ссылка.

  Идентификатор местоположения `id` — это идентификатор либо dataset, содержащего ссылку на object, либо группы, содержащей этот dataset.

  Допустимые ссылочные type, которые можно передать как `ref_type`, включают
  следующее:
  это H5R_type_t_snip

  Если приложению еще не известен type ссылки на object, это можно определить с помощью трех предварительных вызовов:

  Вызовите H5Dget_type() для dataset, содержащего ссылку, чтобы получить идентификатор datatype для datatype dataset.
  Используя этот идентификатор datatype, H5Tget_class() возвращает class datatype.\n Если class datatype #H5T_REFERENCE, затем можно использовать H5Tequal(), чтобы определить, является ли datatype ссылки
  #H5T_STD_REF_OBJ или #H5T_STD_REF_DSETREG:
  - Если datatype — #H5T_STD_REF_OBJ, type ссылочного object — #H5R_OBJECT.
  - Если datatype — #H5T_STD_REF_DSETREG, type ссылочного object — #H5R_DATASET_REGION.

  При успешном завершении function она возвращает одно из следующих допустимых значений type object (определенных в H5Opublic.h):
  H5Opublic.h H5O_type_t_snip

  с: 1.8.0

  </details>

  **Реализация C:** [H5Rdeprec.c:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Rdeprec.c&lang=ru#line-515)

  Источник: [H5Rpublic.h:775](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L775) · [H5Rpublic.h:830](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L830)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_201a048f199d1443).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Rget_obj_type3`](../../docs/core_catalog/bindings/document.lm2#L57172)

  -------------------------------------------------------------------------- Учитывая ссылку, `ref_ptr`, H5Rget_obj_type3()  извлекает type object, на который ссылается, в `obj_type.`.

  **Результат:** \herr_t

  **Форма вызова [`H5Rget_obj_type3`](../../docs/core_catalog/bindings/document.lm2#L57172):**

  ```lm2
  document\hdf5\hdf5\H5Rget_obj_type3(input_ref_ptr input_rapl_id input_obj_type)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter `rapl` id представляет собой идентификатор списка свойств доступа к ссылке. Список свойств доступа можно использовать для доступа к внешним файлам, на которые указывает ссылка (через список свойств доступа к файлам).

  В случае успеха function возвращает в `obj_type` type object, на который указывает ссылка.  Допустимые значения для этого type object, на который ссылаются, следующие (определены в H5Opublic.h):
  H5Opublic.h H5O_type_t_snip

  с: 1.12.0

  </details>

  **Реализация C:** [H5R.c:960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5R.c&lang=ru#line-960)

  Источник: [H5Rpublic.h:482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L482) · [H5Rpublic.h:510](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L510)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_2b3c2f66cc3db421).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Rget_region`](../../docs/core_catalog/bindings/document.lm2#L46387)

  ------------------------------------------------------------------------- H5Rget_region() создает копию dataspace dataset, на который указывает ссылка на регион, `ref`, и определяет выборку, соответствующую выборке, на которую указывает ссылка, в копии dataspace.

  **Результат:** В случае успеха возвращает действительный идентификатор dataspace; в противном случае возвращает отрицательное значение.

  Успех: действительный ID.
  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Rget_region`](../../docs/core_catalog/bindings/document.lm2#L46387):**

  ```lm2
  document\hdf5\hdf5\H5Rget_region(input_dataset input_ref_type input_ref)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  dataset используется для идентификации файла, содержащего указанную область; это может быть идентификатор файла или идентификатор любого object в файле.

  parameter `ref_type` указывает ссылочный type `ref` и должен содержать значение #H5R_DATASET_REGION.

  Используйте H5Sclose(), чтобы освободить идентификатор dataspace, возвращаемый этой function, когда идентификатор больше не нужен.

  -------------------------------------------------------------------------
  function: H5Rget_region

  Цель: при наличии ссылки на какой-либо object создается копия dataset, на которую указывает указанное dataspace, и определяется выделение в копии, которое является областью, на которую указывает.

  с: 1.0.0

  </details>

  **Реализация C:** [H5Rdeprec.c:664](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Rdeprec.c&lang=ru#line-664)

  Источник: [H5Rdeprec.c:651](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rdeprec.c#L651) · [H5Rpublic.h:878](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L878)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_8137866d34dcd668).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Rget_type`](../../docs/core_catalog/bindings/document.lm2#L59021)

  -------------------------------------------------------------------------- Учитывая ссылку, `ref_ptr`, H5Rget_type()  возвращает type ссылки.

  **Результат:** Возвращает допустимый ссылочный type в случае успеха; в противном случае возвращается #H5R_BADTYPE.

  type ссылки / H5R_BADTYPE при сбое

  -------------------------------------------------------------------------

  **Форма вызова [`H5Rget_type`](../../docs/core_catalog/bindings/document.lm2#L59021):**

  ```lm2
  document\hdf5\hdf5\H5Rget_type(input_ref_ptr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Допустимые возвращаемые ссылочные type:
  это H5R_type_t_snip

  Обратите внимание, что #H5R_OBJECT1 и #H5R_DATASET_REGION1 никогда не могут быть связаны со ссылкой `H5R_ref_t` и, следовательно, никогда не могут быть возвращены через эту function.

  H5R_ref_t определен в H5Rpublic.h как:
  это H5R_ref_t_snip

  -------------------------------------------------------------------------
  function: H5Rget_type

  Цель: Учитывая ссылку на какой-либо object, вернуть type этой ссылки.

  с: 1.12.0

  </details>

  **Реализация C:** [H5R.c:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5R.c&lang=ru#line-402)

  Источник: [H5R.c:391](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5R.c#L391) · [H5Rpublic.h:256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L256)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_65f24dde11a8fc54).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ropen_attr`](../../docs/core_catalog/bindings/document.lm2#L57125)

  -------------------------------------------------------------------------- Учитывая ссылку `ref_ptr` на атрибут, прикрепленный к object, H5Ropen_attr() открывает атрибут, прикрепленный к этому object, и возвращает идентификатор.

  **Результат:** \hid_t{атрибут}

  Действителен ID в случае успеха / H5I_INVALID_HID в случае сбоя.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Ropen_attr`](../../docs/core_catalog/bindings/document.lm2#L57125):**

  ```lm2
  document\hdf5\hdf5\H5Ropen_attr(input_ref_ptr input_rapl_id input_aapl_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter `rapl` id представляет собой идентификатор списка свойств доступа к ссылке. Список свойств доступа можно использовать для доступа к внешним файлам, на которые указывает ссылка (через список свойств доступа к файлам).

  parameter `aapl_id` представляет собой идентификатор списка свойств доступа к атрибуту для указанного атрибута.

  Атрибут, открытый с помощью этой function, должен быть закрыт с помощью H5Aclose(), когда он больше не нужен.

  -------------------------------------------------------------------------
  function: H5Ropen_attr

  Цель: Учитывая ссылку на какой-либо атрибут, откройте этот атрибут и верните ID для этого атрибута.

  с: 1.12.0

  </details>

  **Реализация C:** [H5R.c:891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5R.c&lang=ru#line-891)

  Источник: [H5R.c:880](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5R.c#L880) · [H5Rpublic.h:434](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L434)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_39f9bce49d23b9ea).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ropen_attr_async`](../../docs/core_catalog/bindings/document.lm2#L45368)

  ------------------------------------------------------------------------- function: H5Ropen_attr_async

  **Результат:** Атрибут ID в случае успеха/H5I_INVALID_HID в случае неудачи.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Ropen_attr_async`](../../docs/core_catalog/bindings/document.lm2#L45368):**

  ```lm2
  document\hdf5\hdf5\H5Ropen_attr_async(input_app_file input_app_func input_app_line input_ref_ptr input_rapl_id input_aapl_id input_es_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Назначение: Асинхронная версия H5Ropen_attr.

  </details>

  **Реализация C:** [H5R.c:915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5R.c&lang=ru#line-915)

  Источник: [H5R.c:905](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5R.c#L905) · [H5Rpublic.h:474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L474)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_d4cf496cbe6a4e76).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ropen_object`](../../docs/core_catalog/bindings/document.lm2#L57143)

  -------------------------------------------------------------------------- Учитывая ссылку `ref_ptr` на object, область в object или атрибут, прикрепленный к object, H5Ropen_object() открывает этот object и возвращает идентификатор.

  **Результат:** \hid_t{object}

  Действителен ID в случае успеха / H5I_INVALID_HID в случае сбоя.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Ropen_object`](../../docs/core_catalog/bindings/document.lm2#L57143):**

  ```lm2
  document\hdf5\hdf5\H5Ropen_object(input_ref_ptr input_rapl_id input_oapl_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter `oapl_id` представляет собой идентификатор списка свойств доступа к object для object, на который указывает ссылка. Список свойств доступа должен быть того же type, что и object, на который делается ссылка, то есть список свойств группы или dataset.

  H5R_ref_t определен в H5Rpublic.h как:
  это H5R_ref_t_snip

  object, открытый с помощью этой function, должен быть закрыт, когда он больше не нужен, чтобы не возникло утечек ресурсов. Используйте соответствующую function закрытия, например H5Oclose() или H5Dclose() для dataset.

  -------------------------------------------------------------------------
  function: H5Ropen_object

  Цель: Учитывая ссылку на какой-либо object, откройте этот object и верните ID для этого object.

  с: 1.12.0

  </details>

  **Реализация C:** [H5R.c:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5R.c&lang=ru#line-556)

  Источник: [H5R.c:545](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5R.c#L545) · [H5Rpublic.h:334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L334)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_47749eeedef0073e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ropen_object_async`](../../docs/core_catalog/bindings/document.lm2#L45395)

  ------------------------------------------------------------------------- function: H5Ropen_object_async

  **Результат:** Действителен ID в случае успеха / H5I_INVALID_HID в случае неудачи.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Ropen_object_async`](../../docs/core_catalog/bindings/document.lm2#L45395):**

  ```lm2
  document\hdf5\hdf5\H5Ropen_object_async(input_app_file input_app_func input_app_line input_ref_ptr input_rapl_id input_oapl_id input_es_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Назначение: Асинхронная версия H5Ropen_object.

  </details>

  **Реализация C:** [H5R.c:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5R.c&lang=ru#line-580)

  Источник: [H5R.c:570](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5R.c#L570) · [H5Rpublic.h:377](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L377)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_070c439cde390186).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ropen_region`](../../docs/core_catalog/bindings/document.lm2#L57155)

  ---------------------------------------------------------- H5Ropen_region() создает копию dataspace dataset, на который указывает ссылка на регион, `ref_ptr`, и определяет выборку, соответствующую выборке, на которую указывает `ref_ptr`, в копии dataspace.

  **Результат:** \hid_t{dataspace}

  Действителен ID в случае успеха / H5I_INVALID_HID в случае сбоя.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Ropen_region`](../../docs/core_catalog/bindings/document.lm2#L57155):**

  ```lm2
  document\hdf5\hdf5\H5Ropen_region(input_ref_ptr input_rapl_id input_oapl_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter `rapl` id представляет собой идентификатор списка свойств доступа к ссылке. Список свойств доступа можно использовать для доступа к внешним файлам, на которые указывает ссылка (через список свойств доступа к файлам).

  parameter `oapl` id — это идентификатор списка свойств доступа к object для object, на который указывает ссылка. Список свойств доступа должен быть того же type, что и object, на который ссылается, то есть в данном случае это список свойств dataset.

  Используйте H5Sclose(), чтобы освободить идентификатор dataspace, возвращаемый этой function, когда идентификатор больше не нужен.

  -------------------------------------------------------------------------
  function: H5Ropen_region

  Цель: при наличии ссылки на какой-либо object создается копия dataset, на которую указывает указанное dataspace, и определяется выделение в копии, которое является областью, на которую указывает.

  с: 1.12.0

  </details>

  **Реализация C:** [H5R.c:722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5R.c&lang=ru#line-722)

  Источник: [H5R.c:710](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5R.c#L710) · [H5Rpublic.h:384](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L384)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_8bcb422f308af5f1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Ropen_region_async`](../../docs/core_catalog/bindings/document.lm2#L45412)

  ------------------------------------------------------------------------- function: H5Ropen_region_async

  **Результат:** Действителен ID в случае успеха / H5I_INVALID_HID в случае неудачи.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Ropen_region_async`](../../docs/core_catalog/bindings/document.lm2#L45412):**

  ```lm2
  document\hdf5\hdf5\H5Ropen_region_async(input_app_file input_app_func input_app_line input_ref_ptr input_rapl_id input_oapl_id input_es_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Назначение: Асинхронная версия H5Ropen_region.

  </details>

  **Реализация C:** [H5R.c:746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5R.c&lang=ru#line-746)

  Источник: [H5R.c:736](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5R.c#L736) · [H5Rpublic.h:428](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5Rpublic.h#L428)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_60c00ea7607d48b2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5resize_memory`](../../docs/core_catalog/bindings/document.lm2#L58434)

  H5resize_memory() принимает pointer на существующий buffer и изменяет его размер в соответствии со значением в `size.`. При необходимости buffer перераспределяется. Если `size` равен 0, buffer освобождается.

  **Результат:** В случае успеха возвращает pointer на измененный или перераспределенный buffer или возвращает NULL, если размер равен 0 (ноль).\n Возвращает NULL в случае ошибки.

  Успех: pointer на buffer измененного размера.

  Ошибка: NULL (input buffer не изменится)

  -------------------------------------------------------------------------

  **Форма вызова [`H5resize_memory`](../../docs/core_catalog/bindings/document.lm2#L58434):**

  ```lm2
  document\hdf5\hdf5\H5resize_memory(input_mem input_size)
  ```

  <a id="worked-capi_c6bb82898f4ec092"></a>
  **Пример на LMX · `H5resize_memory`**

  Сохраним адрес, возвращённый `H5resize_memory`, и проверим его перед обращением к данным.

  ```lm2
  @: address document\hdf5\hdf5\H5resize_memory(mem size)
  int: hasAddress address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  input buffer должен быть либо NULL, либо быть выделен H5allocate_memory(), поскольку input buffer может быть освобожден библиотекой.

  Для определенных вариантов поведения pointer `mem` может быть передан как NULL.

  Эта function имеет семантику realloc():

  <table>
  <tr><td>\TText{H5resize_memory(buffer, size)}</td>
  <td>Resizesuffer. Возвращает pointer на buffer с измененным размером.</td></tr>
  <tr><td>\TText{H5resize_memory(NULL, size)}</td>
  <td>Выделяет memory с помощью allocator библиотеки HDF5.
  Возвращает pointer на новый buffer</td></tr>
  <tr><td>\TText{H5resize_memory(buffer, 0)}</td>
  <td>Освобождает memory с помощью allocator библиотеки HDF5.
  Возвращает NULL.</td></tr>
  <tr><td>\TText{H5resize_memory(NULL, 0)}</td>
  <td>Returns NULL (не определено в стандарте C).</td></tr>
  </table>

  В отличие от realloc(), который позволяет возвращать «специальный pointer вместо NULL, эта function всегда возвращает NULL в случае сбоя или когда размер равен 0 (ноль).

  -------------------------------------------------------------------------
  function: H5resize_memory

  Цель: изменить размер buffer memory с помощью семантики realloc().

  Примечание. Эта function предназначена для использования с плагинами фильтров, чтобы все операции выделения и освобождения memory использовали один и тот же memory allocator. Он не предназначен для использования в качестве общего memory allocator в приложениях.

  Эта function является thread-safe и не использует lock API.

  parameter:

  Примечание. В настоящее время единственное предполагаемое использование этой function — изменение размера или перераспределение memory, которая будет возвращена библиотеке (и, в конечном итоге, пользователю) в качестве buffer данных из стороннего фильтра HDF5.

  Примечание. Эта function не использует глобальную lock thread и может выполняться одновременно.

  внимание: во избежание повреждения heap выделенную memory следует освобождать с использованием той же библиотеки, которая изначально ее выделила. В большинстве случаев HDF5 API  использует ресурсы, которые выделяются и освобождаются либо полностью пользователем, либо полностью библиотекой, поэтому это не проблема. Однако в редких случаях вызовы HDF5 API  освобождают memory, выделенную пользователем.

  Эта function позволяет пользователю безопасно выделять эту memory.\n Особенно важно использовать эту function для изменения размера memory в системах Microsoft Windows. В Windows стандартная библиотека C реализована в динамически подключаемых библиотеках (DLL), известных как среда выполнения C (CRT).

  Каждая версия Visual Studio поставляется с несколькими версиями библиотек DLL CRT (отладка, выпуск и т. д.), а выделение и освобождение memory через границы DLL может привести к утечкам ресурсов и тонким ошибкам из-за повреждения heap.\n Даже при использовании этой function все равно лучше убедиться, что все компоненты приложения C созданы с использованием одной и той же версии Visual Studio и одинаковой конфигурации (отладка или выпуск) и, таким образом, связаны между собой. против того же CRT.\n Используйте эту function только для изменения размера memory внутри сторонних фильтров HDF5.

  Обычно небезопасно использовать эту function для изменения размера memory для каких-либо других целей.

  см.: H5allocate_memory(), H5free_memory()

  начиная с: 1.8.15

  </details>

  **Реализация C:** [H5.c:1209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5.c&lang=ru#line-1209)

  Источник: [H5.c:1181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5.c#L1181) · [H5public.h:901](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/src/H5public.h#L901)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_c6bb82898f4ec092).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

### Короткие операции с данными и типами

| Аргументы | Назначение и использование |
| --- | --- |
| `loc_id` | Идентификатор открытого объекта HDF5. Loc_id задаёт объект, относительно которого разрешается имя; остальные идентификаторы выбирают файл, dataset, атрибут или группу напрямую. |
| `dset_name`, `name`, `path` | Имя объекта/атрибута или путь; src/dst и old/new различают исходное и новое имя. Имя задаётся относительно соответствующего loc_id. |
| `type_id` | Идентификатор типа значения. Mem_type_id описывает представление в памяти, отдельно от типа хранения dataset. |
| `dims`, `rank` | Dataspace и выборка: rank/dims задают форму, start/stride/count/block — hyperslab. Mem_space_id и file_space_id сопоставляют выбранные элементы памяти и файла. |
| `buf` | Вид индекса, порядок обхода и позиция n выбирают объект. Структура info или буфер заданной ёмкости получает его метаданные/имя; fields выбирает состав сведений. |
| `buffer`, `buf`, `lang_type`, `type_size`, `type_class`, `str`, `len`, `text` | Данные атрибута/dataset или текстовое описание типа. Буфер get/read принимает значения; set/make получает исходные значения. Type_size/type_class возвращают описание элемента. |

- [`document\hdf5\H5LTdtype_to_text`](../../docs/core_catalog/bindings/document.lm2#L53391)

  --------------------------------------------------------- Учитывая идентификатор datatype HDF5, эта function создает описание этого datatype в format языка `lang_type`. Предварительный вызов H5LTdtype_to_text() может быть выполнен для определения размера необходимого buffer с помощью NULL, переданного для `str.`. Это значение возвращается как `len.`. Это значение затем можно присвоить len для второго вызова H5Ttype_to_text(), который получит фактическое текстовое описание для datatype.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  Комментарии:

  -------------------------------------------------------------------------

  **Форма вызова [`H5LTdtype_to_text`](../../docs/core_catalog/bindings/document.lm2#L53391):**

  ```lm2
  document\hdf5\hdf5\H5LTdtype_to_text(input_dtype input_str input_lang_type input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если `len` недостаточно велик для описания, текстовое описание будет обрезано, чтобы поместиться в buffer.

  В настоящее время для `lang_type.` поддерживается только DDL (#H5LT_DDL). Полное определение DDL datatype HDF5 можно найти в главе `SPEC` Руководства пользователя HDF5</a>.

  Пример Ниже показан пример определения DDL type `enum`.
  Перечисление H5LT_examples.c

  -------------------------------------------------------------------------
  function: H5LTdtype_to_text

  Цель: Преобразовать datatype HDF5 в описание DDL.

  </details>

  **Реализация C:** [H5LT.c:2170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-2170)

  Источник: [H5LT.c:2158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L2158) · [H5LTpublic.h:1433](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L1433)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_76e76a58f8573b0f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTfind_dataset`](../../docs/core_catalog/bindings/document.lm2#L47381)

  ------------------------------------------------------------------------- H5LTfind_dataset() определяет, существует ли dataset с именем name в группе, указанной `loc_id.`.

  **Результат:** \htri_t

  **Форма вызова [`H5LTfind_dataset`](../../docs/core_catalog/bindings/document.lm2#L47381):**

  ```lm2
  document\hdf5\hdf5\H5LTfind_dataset(input_loc_id input_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  loc_id должен быть идентификатором группы, а `name` должен указывать dataset, который является member этой группы.

  H5Literate хочет неконстантный pointer, но у нас есть константный pointer в вызове API. Это можно спокойно игнорировать, потому что мы контролируем callback, не изменяем buffer op_data (т. е.: dset_name) во время обхода, и библиотека никогда не изменяет этот buffer.

  </details>

  **Реализация C:** [H5LT.c:1261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-1261)

  Источник: [H5LT.c:1254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L1254) · [H5LTpublic.h:628](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L628)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_ced92ca3a309c0dc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTget_dataset_info`](../../docs/core_catalog/bindings/document.lm2#L50419)

  ------------------------------------------------------------------------- H5LTget_dataset_info() извлекает информацию о dataset с именем `dset_name`, прикрепленном к object `loc_id.`

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.
  -------------------------------------------------------------------------

  **Форма вызова [`H5LTget_dataset_info`](../../docs/core_catalog/bindings/document.lm2#L50419):**

  ```lm2
  document\hdf5\hdf5\H5LTget_dataset_info(input_loc_id input_dset_name input_dims input_type_class input_type_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5LTget_dataset_info

  Цель: Получает информацию о dataset.

  </details>

  **Реализация C:** [H5LT.c:1139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-1139)

  Источник: [H5LT.c:1129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L1129) · [H5LTpublic.h:604](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L604)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_05ab50527db9faa1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTget_dataset_ndims`](../../docs/core_catalog/bindings/document.lm2#L50455)

  ------------------------------------------------------------------------- H5LTget_dataset_ndims() получает размерность dataset с именем `dset_name`, который существует и прикреплен к object `loc_id.`.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  -------------------------------------------------------------------------

  **Форма вызова [`H5LTget_dataset_ndims`](../../docs/core_catalog/bindings/document.lm2#L50455):**

  ```lm2
  document\hdf5\hdf5\H5LTget_dataset_ndims(input_loc_id input_dset_name input_rank)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5LTget_dataset_ndims

  Цель: Получает размерность dataset.

  </details>

  **Реализация C:** [H5LT.c:1088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-1088)

  Источник: [H5LT.c:1077](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L1077) · [H5LTpublic.h:585](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L585)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_80dc1dcb031e24da).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTmake_dataset`](../../docs/core_catalog/bindings/document.lm2#L50002)

  ------------------------------------------------------------------------- H5LTmake_dataset() создает и записывает dataset с именем dset_name, прикрепленный к object, указанному идентификатором `loc_id.`.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  Комментарии:

  -------------------------------------------------------------------------

  **Форма вызова [`H5LTmake_dataset`](../../docs/core_catalog/bindings/document.lm2#L50002):**

  ```lm2
  document\hdf5\hdf5\H5LTmake_dataset(input_loc_id input_dset_name input_rank input_dims input_type_id input_buffer)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter `type_id` может быть любым допустимым HDF5, заданным заранее `PDTNAT`; Например, установка для `type_id` значения #H5T_NATIVE_INT приведет к созданию dataset подписанного datatype `integer`.

  1.10.0 Fortran 2003 добавлена ​​function приема C-адреса buffer данных.
  Подпрограмма 1.8.7 Fortran изменена в этом выпуске для поддержки array с более чем тремя измерениями.

  -------------------------------------------------------------------------
  function: H5LTmake_dataset

  Цель: Создает и записывает dataset type tid.

  </details>

  **Реализация C:** [H5LT.c:568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-568)

  Источник: [H5LT.c:555](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L555) · [H5LTpublic.h:196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L196)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_6eda2c5be4da28c2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTmake_dataset_char`](../../docs/core_catalog/bindings/document.lm2#L49868)

  ------------------------------------------------------------------------- H5LTmake_dataset_char() создает и записывает dataset с именем `dset_name`, прикрепленный к object, указанному идентификатором `loc_id.`.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  Комментарии:

  -------------------------------------------------------------------------

  **Форма вызова [`H5LTmake_dataset_char`](../../docs/core_catalog/bindings/document.lm2#L49868):**

  ```lm2
  document\hdf5\hdf5\H5LTmake_dataset_char(input_loc_id input_dset_name input_rank input_dims input_buffer)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  datatype dataset будет `character`, #H5T_NATIVE_CHAR.

  -------------------------------------------------------------------------
  function: H5LTmake_dataset_char

  Цель: Создает и записывает dataset type H5T_NATIVE_CHAR.

  </details>

  **Реализация C:** [H5LT.c:587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-587)

  Источник: [H5LT.c:574](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L574) · [H5LTpublic.h:227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L227)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_fa8d161b7159f7fc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTmake_dataset_double`](../../docs/core_catalog/bindings/document.lm2#L49890)

  ------------------------------------------------------------------------- H5LTmake_dataset_double() создает и записывает dataset с именем `dset_name`, прикрепленный к object, указанному идентификатором `loc_id.`.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  Комментарии:

  -------------------------------------------------------------------------

  **Форма вызова [`H5LTmake_dataset_double`](../../docs/core_catalog/bindings/document.lm2#L49890):**

  ```lm2
  document\hdf5\hdf5\H5LTmake_dataset_double(input_loc_id input_dset_name input_rank input_dims input_buffer)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  datatype dataset будет собственным datatype с плавающей запятой double , #H5T_NATIVE_DOUBLE.

  1.8.7 Fortran, модифицированным в этом выпуске для поддержки array с более чем тремя измерениями.

  -------------------------------------------------------------------------
  function: H5LTmake_dataset_double

  Цель: Создает и записывает dataset type H5T_NATIVE_DOUBLE.

  </details>

  **Реализация C:** [H5LT.c:677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-677)

  Источник: [H5LT.c:664](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L664) · [H5LTpublic.h:357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L357)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_848dfc13a3d020fa).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTmake_dataset_float`](../../docs/core_catalog/bindings/document.lm2#L49912)

  ------------------------------------------------------------------------- H5LTmake_dataset_float() создает и записывает dataset с именем `dset_name`, прикрепленный к object, указанному идентификатором `loc_id.`.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  Комментарии:

  -------------------------------------------------------------------------

  **Форма вызова [`H5LTmake_dataset_float`](../../docs/core_catalog/bindings/document.lm2#L49912):**

  ```lm2
  document\hdf5\hdf5\H5LTmake_dataset_float(input_loc_id input_dset_name input_rank input_dims input_buffer)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  datatype dataset будет собственным с плавающей запятой,
  #H5T_NATIVE_FLOAT.

  1.8.7 Fortran В этом выпуске изменена function для работы с array, имеющими более трех измерений.

  -------------------------------------------------------------------------
  function: H5LTmake_dataset_float

  Цель: Создает и записывает dataset type H5T_NATIVE_FLOAT.

  </details>

  **Реализация C:** [H5LT.c:659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-659)

  Источник: [H5LT.c:646](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L646) · [H5LTpublic.h:329](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L329)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_5fa14e7bd95198f3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTmake_dataset_int`](../../docs/core_catalog/bindings/document.lm2#L49934)

  ------------------------------------------------------------------------- H5LTmake_dataset_int() создает и записывает dataset с именем `dset_name`, прикрепленный к object, указанному идентификатором `loc_id.`.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  Комментарии:

  -------------------------------------------------------------------------

  **Форма вызова [`H5LTmake_dataset_int`](../../docs/core_catalog/bindings/document.lm2#L49934):**

  ```lm2
  document\hdf5\hdf5\H5LTmake_dataset_int(input_loc_id input_dset_name input_rank input_dims input_buffer)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  datatype dataset будет собственным integer со знаком.
  #H5T_NATIVE_INT.

  В этом выпуске function Fortran изменена для работы с array, имеющими более трех измерений.

  -------------------------------------------------------------------------
  function: H5LTmake_dataset_int

  Цель: Создает и записывает dataset type H5T_NATIVE_INT.

  </details>

  **Реализация C:** [H5LT.c:623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-623)

  Источник: [H5LT.c:610](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L610) · [H5LTpublic.h:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L276)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_f1527de2a930f5f4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTmake_dataset_long`](../../docs/core_catalog/bindings/document.lm2#L49956)

  ------------------------------------------------------------------------- H5LTmake_dataset_long() создает и записывает dataset с именем `dset_name`, прикрепленный к object, указанному идентификатором `loc_id.`.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  Комментарии:

  -------------------------------------------------------------------------

  **Форма вызова [`H5LTmake_dataset_long`](../../docs/core_catalog/bindings/document.lm2#L49956):**

  ```lm2
  document\hdf5\hdf5\H5LTmake_dataset_long(input_loc_id input_dset_name input_rank input_dims input_buffer)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  datatype dataset будет длинным integer со знаком.
  #H5T_NATIVE_LONG.

  -------------------------------------------------------------------------
  function: H5LTmake_dataset_long

  Цель: Создает и записывает dataset type H5T_NATIVE_LONG.

  </details>

  **Реализация C:** [H5LT.c:641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-641)

  Источник: [H5LT.c:628](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L628) · [H5LTpublic.h:304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L304)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_68943f2e03b7ca89).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTmake_dataset_short`](../../docs/core_catalog/bindings/document.lm2#L49978)

  ------------------------------------------------------------------------- H5LTmake_dataset_short() создает и записывает dataset с именем `dset_name`, прикрепленный к object, указанному идентификатором `loc_id.`.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  Комментарии:

  -------------------------------------------------------------------------

  **Форма вызова [`H5LTmake_dataset_short`](../../docs/core_catalog/bindings/document.lm2#L49978):**

  ```lm2
  document\hdf5\hdf5\H5LTmake_dataset_short(input_loc_id input_dset_name input_rank input_dims input_buffer)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  datatype dataset будет коротким integer со знаком,
  #H5T_NATIVE_SHORT.

  -------------------------------------------------------------------------
  function: H5LTmake_dataset_short

  Цель: Создает и записывает dataset type H5T_NATIVE_SHORT.

  </details>

  **Реализация C:** [H5LT.c:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-605)

  Источник: [H5LT.c:592](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L592) · [H5LTpublic.h:251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L251)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_1b49e2cd8bef478f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTmake_dataset_string`](../../docs/core_catalog/bindings/document.lm2#L48311)

  ------------------------------------------------------------------------- H5LTmake_dataset_string() создает и записывает dataset с именем `dset_name`, прикрепленный к object, указанному идентификатором `loc_id.`.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  Комментарии:

  -------------------------------------------------------------------------

  **Форма вызова [`H5LTmake_dataset_string`](../../docs/core_catalog/bindings/document.lm2#L48311):**

  ```lm2
  document\hdf5\hdf5\H5LTmake_dataset_string(input_loc_id input_dset_name input_buf)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  datatype dataset будет string C, #H5T_C_S1.

  -------------------------------------------------------------------------
  function: H5LTmake_dataset_string

  Цель: Создает и записывает dataset type H5T_C_S1.

  </details>

  **Реализация C:** [H5LT.c:696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-696)

  Источник: [H5LT.c:683](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L683) · [H5LTpublic.h:385](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L385)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_d3c935d2809ba84e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTopen_file_image`](../../docs/core_catalog/bindings/document.lm2#L58454)

  --------------------------------------------------------- H5LTopen_file_image() открывает образ файла HDF5, расположенный в системной memory по адресу, указанному buf_ptr, размером `buf_size.` H5LTopen_file_image() открывает образ файла с драйвером ядра #H5FD_CORE.

  **Результат:** Возвращает идентификатор файла в случае успеха; в противном случае возвращает отрицательное значение.

  Идентификатор файла, ошибка: -1.

  -------------------------------------------------------------------------

  **Форма вызова [`H5LTopen_file_image`](../../docs/core_catalog/bindings/document.lm2#L58454):**

  ```lm2
  document\hdf5\hdf5\H5LTopen_file_image(input_buf_ptr input_buf_size input_flags)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Значение NULL для `buf_ptr` недопустимо и приведет к сбою function.

  Значение 0 для `buf_size` недопустимо и приведет к сбою function.

  flag, передаваемые в `flags`, указывают, следует ли открывать образ read-only или для чтения/записи, должен ли HDF5 взять на себя управление buffer, а также инструкции по освобождению buffer.
  Допустимые значения:
  - #H5LT_FILE_IMAGE_OPEN_RW
  - Указывает открытие образа файла в режиме чтения/записи.
  - По умолчанию без этого flag: изображение файла будет открыто read-only.

  - #H5LT_FILE_IMAGE_DONT_COPY
  - Указывает, что не следует копировать предоставленный buffer изображения файла; buffer будет использоваться напрямую. HDF5 выпустит образ файла после завершения.
  - По умолчанию без этого flag: скопируйте buffer изображения файла и откройте скопированный файл изображения.

  - #H5LT_FILE_IMAGE_DONT_RELEASE
  - Указывает, что HDF5 не освобождает buffer при закрытии файла, открытого с помощью H5LTopen_file_image(); освобождение buffer будет оставлено на усмотрение приложения.
  - По умолчанию без этого flag: HDF5 автоматически освобождает buffer изображения файла после закрытия изображения файла.  Этот flag действителен только при использовании с
  #H5LT_FILE_IMAGE_DONT_COPY.

  H5FIM_UG перед использованием этого набора function.\n См. раздел «См. также» ниже, где приведены ссылки на другие элементы операций с файлами HDF5.

  Раздела "See Also" нет???

  -------------------------------------------------------------------------
  function: H5LTopen_file_image

  Цель: открыть предоставленный пользователем образ файла с помощью драйвера основного файла.

  предупреждение: \Bold{Режимы отказа:}
  предупреждение: H5LTopen_file_image() завершится ошибкой, если `buf_ptr` равен NULL или `buf_size` равен 0 (ноль).

  примечание: **Мотивация:**
  примечание: H5LTopen_file_image() и другие элементы HDF5 используются для загрузки образа файла HDF5 в системную memory и открытия этого изображения как обычного файла HDF5. Затем приложение может использовать файл без дополнительных затрат на дисковый ввод-вывод.

  примечание: **Рекомендуемая литература:**
  Примечание. Эта function является частью набора function операций с файлами и изображениями.
  Настоятельно рекомендуется изучить руководство
  с: 1.8.9

  </details>

  **Реализация C:** [H5LT.c:763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-763)

  Источник: [H5LT.c:753](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L753) · [H5LTpublic.h:1595](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L1595)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_a5cef3082d4434b9).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTpath_valid`](../../docs/core_catalog/bindings/document.lm2#L50024)

  --------------------------------------------------------- H5LTpath_valid() проверяет достоверность `path` относительно идентификатора object `loc_id.`. Дополнительно можно установить check_object_valid, чтобы определить, разрешается ли конечный компонент `path` в object HDF5; в противном случае последний компонент представляет собой висячую ссылку.

  **Результат:** В случае успеха:
  Если для `check_object_valid` установлено значение `FALSE`:
  Возвращает `TRUE`, если путь действителен; в противном случае возвращается `FALSE.`. Если для `check_object_valid` установлено значение `TRUE`:
  Возвращает `TRUE`, если путь действителен и разрешается в object HDF5; в противном случае возвращается `FALSE.`.

  В случае ошибки возвращает отрицательное значение.

  **Форма вызова [`H5LTpath_valid`](../../docs/core_catalog/bindings/document.lm2#L50024):**

  ```lm2
  document\hdf5\hdf5\H5LTpath_valid(input_loc_id input_path input_check_object_valid)
  ```

  <a id="worked-capi_bc10a94b9eb508c7"></a>
  **Пример на LMX · `H5LTpath_valid`**

  Соберём входные данные для `H5LTpath_valid` в одном описании метода.

  ```lm2
  ReadH5LTpathValid:
      document\hdf5\hdf5\hid_t: loc_id
      const_char_ptr: path
      native_bool: check_object_valid
      return: document\hdf5\hdf5\H5HL_DLL_htri_t
      run:
          return: document\hdf5\hdf5\H5LTpath_valid(loc_id path check_object_valid)
  ```

  При вызове `run` получим значение типа `H5HL_DLL_htri_t`. Его можно передать следующему методу с таким же типом входа.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Смысл return value function зависит от значения `check_object_valid`:

  Если для `check_object_valid` установлено значение `FALSE`, H5LTpath_valid()
  , будут проверены все ссылки в `path`, чтобы убедиться в их существовании.
  Если все ссылки в `path` существуют, function вернет `TRUE`; в противном случае function вернет `FALSE.`.

  Если для `check_object_valid` установлено значение `TRUE`,
  H5LTpath_valid() , сначала проверятся ссылки в `path`, как описано выше. Если все ссылки существуют, check_object_valid определит, разрешается ли конечный компонент `path` в реальный object HDF5.
  H5LTpath_valid() вернет `TRUE`, если все ссылки в пути существуют и конечный компонент разрешается в реальный object; в противном случае он вернет `FALSE.`.

  путь может быть любым из следующих:

  - Абсолютный путь, который начинается с косой черты (\c /), указывающей корневую группу файла, за которой следуют member.
  - Относительный путь относительно `loc_id`.
  - Точка (`.`), если `loc_id` является идентификатором самого object.

  Если `path` — абсолютный путь, то `loc_id` может быть идентификатором любого object в файле, поскольку он используется только для идентификации файла. Если `path` — относительный путь, то loc_id должен быть идентификатором файла или группы.

  Для check_object_valid установлено значение true или false.
  Вызов H5LTpath_valid() с argument `loc_id`, «/» и `check_object_valid` возвращает положительное значение; другими словами, H5LTpath_valid(loc_id, "/", check_object_valid)
   возвращает положительное значение.
  В версии HDF5 1.8.16,  эта function возвращает 0.
  - Пусть «root» обозначает действительный идентификатор группы HDF5, который относится к корневой группе файла HDF5, и пусть для `check_object_valid` установлено значение true или false.
  Вызов H5LTpath_valid() с argument «root», «/» и check_object_valid возвращает положительное значение; другими словами, H5LTpath_valid(root, "/", check_object_valid)
   возвращает положительное значение.
  В версии HDF5 1.8.16,  эта function возвращает 0.

  1.10.0 . Поведение function изменено в этом выпуске.
  См. раздел «Примечание об изменении поведения» выше.

  примечание:
  Примечание об изменении поведения:
  Поведение H5LTpath_valid() было изменено в версии 1.10.0  в случае, когда корневая группа «/» является значением пути.
  Это изменение описано ниже:
  - Пусть `loc_id` обозначает действительный идентификатор файла HDF5, и пусть

  </details>

  **Реализация C:** [H5LT.c:3403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-3403)

  Источник: [H5LTpublic.h:1500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L1500) · [H5LTpublic.h:1586](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L1586)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_bc10a94b9eb508c7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTread_dataset`](../../docs/core_catalog/bindings/document.lm2#L49824)

  --------------------------------------------------------- H5LTread_dataset() считывает dataset с именем `dset_name`, прикрепленный к object, указанному идентификатором `loc_id.`.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  -------------------------------------------------------------------------

  **Форма вызова [`H5LTread_dataset`](../../docs/core_catalog/bindings/document.lm2#L49824):**

  ```lm2
  document\hdf5\hdf5\H5LTread_dataset(input_loc_id input_dset_name input_type_id input_buffer)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  1.10.0  Fortran 2003 добавлена function приема C-адреса buffer данных.
  Подпрограмма 1.8.7   Fortran изменена в этом выпуске для поддержки array с более чем тремя измерениями.

  -------------------------------------------------------------------------
  function: H5LTread_dataset

  Цель: Считывает dataset с диска.

  </details>

  **Реализация C:** [H5LT.c:927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-927)

  Источник: [H5LT.c:916](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L916) · [H5LTpublic.h:413](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L413)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_d57659bc48ceda35).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTread_dataset_char`](../../docs/core_catalog/bindings/document.lm2#L50304)

  --------------------------------------------------------- H5LTread_dataset_char() считывает dataset с именем `dset_name`, прикрепленный к object, указанному идентификатором `loc_id.`. datatype HDF5 — #H5T_NATIVE_CHAR.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  -------------------------------------------------------------------------

  **Форма вызова [`H5LTread_dataset_char`](../../docs/core_catalog/bindings/document.lm2#L50304):**

  ```lm2
  document\hdf5\hdf5\H5LTread_dataset_char(input_loc_id input_dset_name input_buffer)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5LTread_dataset_char

  Цель: Считывает dataset с диска.

  </details>

  **Реализация C:** [H5LT.c:943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-943)

  Источник: [H5LT.c:932](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L932) · [H5LTpublic.h:438](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L438)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_bba673e5a4e2b9ad).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTread_dataset_double`](../../docs/core_catalog/bindings/document.lm2#L50347)

  --------------------------------------------------------- H5LTread_dataset_double() считывает dataset с именем `dset_name`, прикрепленный к object, указанному идентификатором `loc_id.`. datatype HDF5 — #H5T_NATIVE_DOUBLE.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  -------------------------------------------------------------------------

  **Форма вызова [`H5LTread_dataset_double`](../../docs/core_catalog/bindings/document.lm2#L50347):**

  ```lm2
  document\hdf5\hdf5\H5LTread_dataset_double(input_loc_id input_dset_name input_buffer)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Подпрограмма 1.8.7 Fortran изменена в этом выпуске для поддержки array с более чем тремя измерениями.

  -------------------------------------------------------------------------
  function: H5LTread_dataset_double

  Цель: Считывает dataset с диска.

  </details>

  **Реализация C:** [H5LT.c:1023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-1023)

  Источник: [H5LT.c:1012](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L1012) · [H5LTpublic.h:538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L538)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_abff021d2f55fd41).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTread_dataset_float`](../../docs/core_catalog/bindings/document.lm2#L50366)

  --------------------------------------------------------- H5LTread_dataset_float() считывает dataset с именем `dset_name`, прикрепленный к object, указанному идентификатором `loc_id.`. datatype HDF5 — #H5T_NATIVE_FLOAT.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  -------------------------------------------------------------------------

  **Форма вызова [`H5LTread_dataset_float`](../../docs/core_catalog/bindings/document.lm2#L50366):**

  ```lm2
  document\hdf5\hdf5\H5LTread_dataset_float(input_loc_id input_dset_name input_buffer)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Подпрограмма 1.8.7 Fortran изменена в этом выпуске для поддержки array с более чем тремя измерениями.

  -------------------------------------------------------------------------
  function: H5LTread_dataset_float

  Цель: Считывает dataset с диска.

  </details>

  **Реализация C:** [H5LT.c:1007](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-1007)

  Источник: [H5LT.c:996](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L996) · [H5LTpublic.h:517](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L517)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_592ac9f53696884a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTread_dataset_int`](../../docs/core_catalog/bindings/document.lm2#L50438)

  --------------------------------------------------------- H5LTread_dataset_int() считывает dataset с именем `dset_name`, прикрепленный к object, указанному идентификатором `loc_id.`. datatype HDF5 — #H5T_NATIVE_INT.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  -------------------------------------------------------------------------

  **Форма вызова [`H5LTread_dataset_int`](../../docs/core_catalog/bindings/document.lm2#L50438):**

  ```lm2
  document\hdf5\hdf5\H5LTread_dataset_int(input_loc_id input_dset_name input_buffer)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Подпрограмма 1.8.7 Fortran изменена в этом выпуске для поддержки array с более чем тремя измерениями.

  -------------------------------------------------------------------------
  function: H5LTread_dataset_int

  Цель: Считывает dataset с диска.

  </details>

  **Реализация C:** [H5LT.c:975](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-975)

  Источник: [H5LT.c:964](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L964) · [H5LTpublic.h:476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L476)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_3b9981bbd1536d56).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTread_dataset_long`](../../docs/core_catalog/bindings/document.lm2#L50500)

  --------------------------------------------------------- H5LTread_dataset_long() считывает dataset с именем `dset_name`, прикрепленный к object, указанному идентификатором `loc_id.`. datatype HDF5 — #H5T_NATIVE_LONG.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  -------------------------------------------------------------------------

  **Форма вызова [`H5LTread_dataset_long`](../../docs/core_catalog/bindings/document.lm2#L50500):**

  ```lm2
  document\hdf5\hdf5\H5LTread_dataset_long(input_loc_id input_dset_name input_buffer)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5LTread_dataset_long

  Цель: Считывает dataset с диска.

  </details>

  **Реализация C:** [H5LT.c:991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-991)

  Источник: [H5LT.c:980](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L980) · [H5LTpublic.h:498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L498)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_ee4c7fd88887449e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTread_dataset_short`](../../docs/core_catalog/bindings/document.lm2#L50519)

  --------------------------------------------------------- H5LTread_dataset_short() считывает dataset с именем `dset_name`, прикрепленный к object, указанному идентификатором `loc_id.`. datatype HDF5 — #H5T_NATIVE_SHORT.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  -------------------------------------------------------------------------

  **Форма вызова [`H5LTread_dataset_short`](../../docs/core_catalog/bindings/document.lm2#L50519):**

  ```lm2
  document\hdf5\hdf5\H5LTread_dataset_short(input_loc_id input_dset_name input_buffer)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5LTread_dataset_short

  Цель: Считывает dataset с диска.

  </details>

  **Реализация C:** [H5LT.c:959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-959)

  Источник: [H5LT.c:948](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L948) · [H5LTpublic.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L457)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_f3d16f9eb41757bd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTread_dataset_string`](../../docs/core_catalog/bindings/document.lm2#L50286)

  --------------------------------------------------------- H5LTread_dataset_string() считывает dataset с именем `dset_name`, прикрепленный к object, указанному идентификатором `loc_id.`. datatype HDF5 — #H5T_C_S1.

  **Результат:** \herr_t

  Успех: 0, Ошибка: -1.

  -------------------------------------------------------------------------

  **Форма вызова [`H5LTread_dataset_string`](../../docs/core_catalog/bindings/document.lm2#L50286):**

  ```lm2
  document\hdf5\hdf5\H5LTread_dataset_string(input_loc_id input_dset_name input_buf)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5LTread_dataset_string

  Цель: Считывает dataset.

  </details>

  **Реализация C:** [H5LT.c:1039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-1039)

  Источник: [H5LT.c:1028](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L1028) · [H5LTpublic.h:559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L559)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_4c45d6cd9120afc6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5LTtext_to_dtype`](../../docs/core_catalog/bindings/document.lm2#L43659)

  --------------------------------------------------------- Учитывая текстовое описание datatype, эта function создает datatype HDF5 и возвращает идентификатор datatype. Текстовое описание datatype должно соответствовать определению lang_type datatype HDF5. В настоящее время поддерживается только DDL(#H5LT_DDL). Полное определение datatype DDL HDF5 можно найти в главе `SPEC` Руководства пользователя HDF5</a>.

  **Результат:** Возвращает идентификатор datatype (неотрицательный) в случае успеха; в противном случае возвращает отрицательное значение.

  Успех: 0, Ошибка: -1.

  Комментарии:

  -------------------------------------------------------------------------

  **Форма вызова [`H5LTtext_to_dtype`](../../docs/core_catalog/bindings/document.lm2#L43659):**

  ```lm2
  document\hdf5\hdf5\H5LTtext_to_dtype(input_text input_lang_type)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Пример Ниже показан пример определения DDL type `enum`.
  Перечисление H5LT_examples.c

  -------------------------------------------------------------------------
  function: H5LTtext_to_dtype

  Цель: Преобразовать описание DDL в datatype HDF5.

  </details>

  **Реализация C:** [H5LT.c:1874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fhl%2Fsrc%2FH5LT.c&lang=ru#line-1874)

  Источник: [H5LT.c:1862](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LT.c#L1862) · [H5LTpublic.h:1402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/hdf5/hl/src/H5LTpublic.h#L1402)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_8ef6f99b43fffd97).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

[Все группы операторов](../operators.ru.md) · [Иерархические научные данные](document-hdf5.ru.md)
