# Файлы и драйверы

Файлы и драйверы — библиотека HDF5.

[Все группы операторов](../operators.ru.md) · [Иерархические научные данные](document-hdf5.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\hdf5`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| HDF5 | [Справка](../../docs/core_catalog/bindings/scientific_formats_hdf5.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L39623) | Чтение и запись иерархических наборов данных, многомерных массивов и метаданных. |

<a id="purpose-files"></a>
## Файлы и драйверы

Файл открывают или создают, выполняют операции и закрывают. VFD определяет физический доступ к данным, а VOL соединяет интерфейс объектов HDF5 с выбранным способом хранения.

### Открытые файлы и их свойства

| Аргументы | Назначение и использование |
| --- | --- |
| `file_id`, `obj_id`, `loc_id`, `object_id` | Идентификатор открытого объекта HDF5. Loc_id задаёт объект, относительно которого разрешается имя; остальные идентификаторы выбирают файл, dataset, атрибут или группу напрямую. |
| `filename`, `name` | Имя объекта/атрибута или путь; src/dst и old/new различают исходное и новое имя. Имя задаётся относительно соответствующего loc_id. |
| `fapl_id`, `fcpl_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `es_id` | Event set или запрос асинхронной операции; wait/cancel возвращают состояние и число ещё выполняемых/неотменённых операций. Timeout задаёт предел ожидания по API HDF5. |
| `flags`, `scope`, `file_info`, `config_ptr`, `intent`, `buf_ptr`, `buf_len` | Режим открытия/flush, сведения о файле и настройки cache. Буфер образа файла передают вместе с длиной. |

- [`document\hdf5\H5Fclear_elink_file_cache`](../../docs/core_catalog/bindings/document.lm2#L42033)

  ------------------------------------------------------------------------- function: H5Fclear_elink_file_cache

  **Результат:** Успех: Неотрицательный
  Неудача: отрицательная
  -------------------------------------------------------------------------

  **Форма вызова [`H5Fclear_elink_file_cache`](../../docs/core_catalog/bindings/document.lm2#L42033):**

  ```lm2
  document\hdf5\hdf5\H5Fclear_elink_file_cache(input_file_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: Освобождает внешний cache файлов, связанный с предоставленным файлом, потенциально закрывая любые кэшированные файлы, если они не остаются открытыми откуда-то еще.

  </details>

  **Реализация C:** [H5F.c:2194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=ru#line-2194)

  Источник: [H5F.c:2182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=ru#line-2182) · [H5Fpublic.h:1465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=ru#line-1465) · [Адаптер LMX: document.lm2:42025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-42025)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_2b44b6325e8a2c0d).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fclose`](../../docs/core_catalog/bindings/document.lm2#L42041)

  file_id), сбросив все данные в storage.

  **Результат:** Успех: Неотрицательный
  Неудача: отрицательная
  -------------------------------------------------------------------------

  **Форма вызова [`H5Fclose`](../../docs/core_catalog/bindings/document.lm2#L42041):**

  ```lm2
  document\hdf5\hdf5\H5Fclose(input_file_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если это последний идентификатор файла, открытый для файла, и никакой другой идентификатор доступа не открыт (например, идентификатор dataset, идентификатор группы или идентификатор общего datatype), файл будет полностью закрыт, и доступ прекратится.

  Пример H5F_examples.c минимальный

  data_sample открывается, когда H5Fclose() вызывается для содержащего его файла, `data_sample` останется открытым и доступным (в том числе доступным для записи) до тех пор, пока он не будет явно закрыт. Файл будет автоматически закрыт после закрытия всех object в файле.\n Однако имейте в виду, что в некоторых случаях закрытие файла невозможно отложить. Например, закрытие файла MPI-IO  является коллективным вызовом; все процессы, открывающие файл, должны закрыть его коллективно.

  Файл не может быть закрыт в какой-то момент в будущем каждым процессом независимо. Другой пример: приложение, использующее привилегию доступа к файлу на основе token AFS, может уничтожить свой token AFS после успешного возврата H5Fclose(). Это сделает любой будущий доступ к файлу или любому object внутри него незаконным.\n В таких ситуациях приложения должны закрыть все открытые object в файле перед вызовом H5Fclose.

  Обычно рекомендуется делать это во всех случаях.

  -------------------------------------------------------------------------
  function: H5Fclose

  Цель: Эта function закрывает файл, указанный FILE_ID, сбрасывая все данные в storage и прекращая доступ к файлу через FILE_ID.  Если в файле открыты object (например, dataset, группы и т. д.), то базовое storage не закрывается до тех пор, пока эти object не будут закрыты; однако все данные файла и открытых object сбрасываются.

  note: \Bold{Закрытие с задержкой:} Обратите внимание на следующее отклонение от описанного выше поведения. Если для файла вызывается H5Fclose(), но один или несколько object в файле остаются открытыми, эти object останутся доступными до тех пор, пока они не будут закрыты по отдельности. Таким образом, если dataset
  с: 1.0.0

  см.: H5Fopen()

  </details>

  **Реализация C:** [H5F.c:1027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=ru#line-1027)

  Источник: [H5F.c:1012](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=ru#line-1012) · [H5Fpublic.h:603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=ru#line-603) · [Адаптер LMX: document.lm2:42025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-42025)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_0179c80ef62e70c2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fclose_async`](../../docs/core_catalog/bindings/document.lm2#L44878)

  ------------------------------------------------------------------------- function: H5Fclose_async

  **Результат:** SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Форма вызова [`H5Fclose_async`](../../docs/core_catalog/bindings/document.lm2#L44878):**

  ```lm2
  document\hdf5\hdf5\H5Fclose_async(input_app_file input_app_func input_app_line input_file_id input_es_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: асинхронная версия H5Fclose.

  </details>

  **Реализация C:** [H5F.c:1057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=ru#line-1057)

  Источник: [H5F.c:1047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=ru#line-1047) · [H5Fpublic.h:658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=ru#line-658) · [Адаптер LMX: document.lm2:44860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-44860)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_5aa970d2990ba3d1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fcreate`](../../docs/core_catalog/bindings/document.lm2#L45724)

  H5Fcreate() — основная function для создания файлов HDF5; он создает новый файл HDF5 с указанным именем и списками свойств.

  **Результат:** \hid_t{файл}

  Успех: файл ID.

  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Fcreate`](../../docs/core_catalog/bindings/document.lm2#L45724):**

  ```lm2
  document\hdf5\hdf5\H5Fcreate(input_filename input_flags input_fcpl_id input_fapl_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter `filename` указывает имя нового файла.

  parameter `flags` указывает, следует ли перезаписывать существующий файл. Для него должно быть установлено значение #H5F_ACC_TRUNC, чтобы перезаписать существующий файл, или #H5F_ACC_EXCL, указывая function на сбой, если файл уже существует.

  Новые файлы всегда создаются в режиме чтения-записи, поэтому flag чтения-записи и только чтения #H5F_ACC_RDWR и #H5F_ACC_RDONLY соответственно не имеют значения в этой function. Также обратите внимание, что спецификация #H5F_ACC_RDONLY будет игнорироваться; в любом случае файл будет создан в режиме чтения-записи.

  Более сложные способы создания файлов и доступа к ним контролируются с помощью списков свойств создания файлов и доступа к файлам, fcpl_id и `fapl_id` соответственно. Значение #H5P_DEFAULT для любого значения списка свойств указывает, что библиотека должна использовать значения по умолчанию для этого соответствующего списка свойств.

  return value — это идентификатор вновь созданного файла; этот идентификатор файла следует закрыть, вызвав H5Fclose(), когда он больше не нужен.

  Пример H5F_examples.c минимальный

  {он не тестировался и не поддерживается для использования в приложениях}.

  \unicode_filename_note

  -------------------------------------------------------------------------
  function: H5Fcreate

  Назначение: это основная function для создания файлов HDF5. parameter flags определяет, будет ли существующий файл перезаписан или нет.  Все вновь созданные файлы открываются как для чтения, так и для записи.  Все flag можно комбинировать с побитовым operator OR (`|'), чтобы изменить поведение вызова создания файла.

  Более сложное поведение создания файла и доступа к нему контролируется с помощью списков свойств создания файла и доступа к файлу.  Значение H5P_DEFAULT для значения шаблона указывает, что библиотека должна использовать значения по умолчанию для соответствующего шаблона.

  См. также: H5Fpublic.h для получения списка поддерживаемых flag. H5Ppublic.h для списка свойств создания файлов и доступа к ним.

  примечание: #H5F_ACC_TRUNC и #H5F_ACC_EXCL являются взаимоисключающими; используйте ровно один.
  Примечание. Дополнительный flag #H5F_ACC_DEBUG выводит отладочную информацию. Этот flag можно комбинировать с одним из приведенных выше значений с помощью побитового operator OR (\c |), но он используется только разработчиками библиотеки HDF5;
  внимание: \Bold{Особый случай — Создание файла в случае уже открытого файла:} Если создаваемый файл уже открыт, либо предыдущим
  H5Fopen() или H5Fcreate() библиотека HDF5 может обнаружить или не обнаружить, что открытый файл и новый файл являются одним и тем же физическим файлом. (См. H5Fopen() относительно ограничений при обнаружении повторного открытия уже открытого файла.)\n Если библиотека обнаруживает, что файл уже открыт, H5Fcreate() вернет ошибку, независимо от использования
  #H5F_ACC_TRUNC.\n Если библиотека не обнаруживает, что файл уже открыт и #H5F_ACC_TRUNC не используется, H5Fcreate() вернет ошибку.
  потому что файл уже существует. Обратите внимание, что это правильное поведение.\n Но если библиотека не обнаруживает, что файл уже открыт и используется #H5F_ACC_TRUNC, H5Fcreate() усекает существующий файл и возвращает действительный идентификатор файла. Такое усечение открытого в данный момент файла почти наверняка приведет к ошибкам. Хотя это маловероятно, библиотека HDF5 может быть не в состоянии обнаружить такие ошибки и, следовательно, сообщить о них.\n Приложениям следует избегать вызова H5Fcreate() с уже
  открытый файл.

  начиная с: 1.0.0

  см.: H5Fopen(), H5Fclose()

  </details>

  **Реализация C:** [H5F.c:638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=ru#line-638)

  Источник: [H5F.c:612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=ru#line-612) · [H5Fpublic.h:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=ru#line-295) · [Адаптер LMX: document.lm2:45707](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-45707)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_f5e10402092aaacd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fcreate_async`](../../docs/core_catalog/bindings/document.lm2#L43815)

  ------------------------------------------------------------------------- function: H5Fcreate_async

  **Результат:** Успех: файл ID.
  Ошибка: H5I_INVALID_HID.
  -------------------------------------------------------------------------

  **Форма вызова [`H5Fcreate_async`](../../docs/core_catalog/bindings/document.lm2#L43815):**

  ```lm2
  document\hdf5\hdf5\H5Fcreate_async(input_app_file input_app_func input_app_line input_filename input_flags input_fcpl_id input_fapl_id input_es_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: асинхронная версия H5Fcreate.

  См. также: H5Fpublic.h, где приведен список возможных значений для FLAGS.

  </details>

  **Реализация C:** [H5F.c:673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=ru#line-673)

  Источник: [H5F.c:661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=ru#line-661) · [H5Fpublic.h:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=ru#line-391) · [Адаптер LMX: document.lm2:43790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-43790)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_90c3074b6fc58128).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fflush`](../../docs/core_catalog/bindings/document.lm2#L46263)

  H5Fflush() заставляет все buffer, связанные с файлом, немедленно сбрасываться в storage без удаления данных из cache.

  **Результат:** \herr_t

  Успех: Неотрицательный
  Неудача: отрицательная
  -------------------------------------------------------------------------

  **Форма вызова [`H5Fflush`](../../docs/core_catalog/bindings/document.lm2#L46263):**

  ```lm2
  document\hdf5\hdf5\H5Fflush(input_object_id input_scope)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  object_id может быть любым object, связанным с файлом, включая сам файл, dataset, группу, атрибут или именованный datatype.

  Область определяет, является ли область действия сброса глобальной или локальной. Допустимые значения:

  Пример сброса H5F_examples.c

  -------------------------------------------------------------------------
  function: H5Fflush

  Цель: Сбрасывает все оставшиеся buffer файла на диск, но не удаляет их из cache.  OBJECT_ID может быть файлом, dataset, группой, атрибутом или именованным datatype.

  внимание: HDF5 не обладает полным контролем над буферизацией. H5Fflush() очищает внутренние buffer HDF5, а затем просит операционную систему (OS) очистить системные buffer для открытых файлов. После этого OS отвечает за то, чтобы данные действительно были сброшены на диск.

  с: 1.0.0

  </details>

  **Реализация C:** [H5F.c:957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=ru#line-957)

  Источник: [H5F.c:945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=ru#line-945) · [H5Fpublic.h:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=ru#line-554) · [Адаптер LMX: document.lm2:46252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-46252)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_bf28aff92288c49d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fflush_async`](../../docs/core_catalog/bindings/document.lm2#L43841)

  ------------------------------------------------------------------------- function: H5Fflush_async

  **Результат:** Успех: Неотрицательный
  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5Fflush_async`](../../docs/core_catalog/bindings/document.lm2#L43841):**

  ```lm2
  document\hdf5\hdf5\H5Fflush_async(input_app_file input_app_func input_app_line input_object_id input_scope input_es_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Назначение: Асинхронная версия H5Fflush.

  </details>

  **Реализация C:** [H5F.c:982](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=ru#line-982)

  Источник: [H5F.c:971](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=ru#line-971) · [H5Fpublic.h:598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=ru#line-598) · [Адаптер LMX: document.lm2:43820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-43820)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_095c461150917489).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fformat_convert`](../../docs/core_catalog/bindings/document.lm2#L41991)

  Внутренние процедуры API

  **Результат:** Успех: Неотрицательный
  Неудача: отрицательная
  -------------------------------------------------------------------------

  **Форма вызова [`H5Fformat_convert`](../../docs/core_catalog/bindings/document.lm2#L41991):**

  ```lm2
  document\hdf5\hdf5\H5Fformat_convert(input_fid)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5Fformat_convert (внутренняя)

  Цель: Понизить версию суперблока до v2 и понизить постоянное файловое пространство до непостоянного для библиотеки 1.8.

  </details>

  **Реализация C:** [H5F.c:2447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=ru#line-2447)

  Источник: [H5F.c:2435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=ru#line-2435) · [H5Fpublic.h:1875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=ru#line-1875) · [Адаптер LMX: document.lm2:41983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-41983)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_f21d069568a1b6fd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fget_access_plist`](../../docs/core_catalog/bindings/document.lm2#L42003)

  ------------------------------------------------------------------------- function: H5Fget_access_plist

  **Результат:** Успех: object ID для копии списка свойств доступа к файлу.

  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Fget_access_plist`](../../docs/core_catalog/bindings/document.lm2#L42003):**

  ```lm2
  document\hdf5\hdf5\H5Fget_access_plist(input_file_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Назначение: Возвращает копию списка свойств доступа к файлу указанного файла.

  Примечание. Убедитесь, что если вы собираетесь перезаписать информацию в скопированном списке свойств, который был ранее открыт и назначен списку свойств, вам необходимо закрыть его перед перезаписью значений.

  </details>

  **Реализация C:** [H5F.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=ru#line-152)

  Источник: [H5F.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=ru#line-133) · [H5Fpublic.h:726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=ru#line-726) · [Адаптер LMX: document.lm2:41995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-41995)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_54b1e1963ed19e3d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fget_create_plist`](../../docs/core_catalog/bindings/document.lm2#L42011)

  ------------------------------------------------------------------------- function: H5Fget_create_plist

  **Результат:** Успех: object ID для копии списка свойств создания файла.

  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Fget_create_plist`](../../docs/core_catalog/bindings/document.lm2#L42011):**

  ```lm2
  document\hdf5\hdf5\H5Fget_create_plist(input_file_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: Получить ID для копии списка свойств создания файла для этого файла. Эта function возвращает ID с копией свойств, использованных для создания файла.

  </details>

  **Реализация C:** [H5F.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=ru#line-106)

  Источник: [H5F.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=ru#line-91) · [H5Fpublic.h:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=ru#line-706) · [Адаптер LMX: document.lm2:41995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-41995)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_c4ac45640f56b4e6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fget_dset_no_attrs_hint`](../../docs/core_catalog/bindings/document.lm2#L54290)

  H5Fget_dset_no_attrs_hint() извлекает настройку подсказки об отсутствии атрибутов dataset для файла, указанного идентификатором файла \p file_id. Этот параметр используется для информирования библиотеки о необходимости создания минимизированных заголовков object dataset, когда `true.`

  **Результат:** \herr_t

  **Форма вызова [`H5Fget_dset_no_attrs_hint`](../../docs/core_catalog/bindings/document.lm2#L54290):**

  ```lm2
  document\hdf5\hdf5\H5Fget_dset_no_attrs_hint(input_file_id input_minimize)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Значение параметра возвращается в минимизированном boolean pointer.

  с: 1.10.5

  </details>

  **Реализация C:** [H5F.c:2683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=ru#line-2683)

  Источник: [H5Fpublic.h:1728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=ru#line-1728) · [Адаптер LMX: document.lm2:54278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-54278) · [H5Fpublic.h:1750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=ru#line-1750) · [Адаптер LMX: document.lm2:54278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-54278)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_96dfa0f0d2d037a9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fget_eoa`](../../docs/core_catalog/bindings/document.lm2#L53895)

  H5Fget_eoa() извлекает EOA файла и возвращает его в parameter eoa.

  **Результат:** \herr_t

  **Форма вызова [`H5Fget_eoa`](../../docs/core_catalog/bindings/document.lm2#L53895):**

  ```lm2
  document\hdf5\hdf5\H5Fget_eoa(input_file_id input_eoa)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: 1.10.2

  </details>

  **Реализация C:** [H5F.c:2606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=ru#line-2606)

  Источник: [H5Fpublic.h:999](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=ru#line-999) · [Адаптер LMX: document.lm2:53886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53886) · [H5Fpublic.h:1015](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=ru#line-1015) · [Адаптер LMX: document.lm2:53886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53886)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_a1ebf2a970d08f18).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fget_file_image`](../../docs/core_catalog/bindings/document.lm2#L53406)

  H5Fget_file_image() извлекает копию изображения существующего открытого файла. Эту процедуру можно использовать с файлами, открытыми с помощью драйверов виртуальных файлов (VFD) SEC2 (или POSIX), STDIO, and Core (или Memory)).

  **Результат:** ssize_t

  **Форма вызова [`H5Fget_file_image`](../../docs/core_catalog/bindings/document.lm2#L53406):**

  ```lm2
  document\hdf5\hdf5\H5Fget_file_image(input_file_id input_buf_ptr input_buf_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если return value H5Fget_file_image() является положительным значением, это будет длина в byte buffer, необходимого для хранения изображения файла. Поэтому, если размер файла неизвестен, его можно безопасно определить с помощью начального вызова H5Fget_file_image() с buf_ptr, установленным в NULL. Затем изображение файла можно получить с помощью второго вызова H5Fget_file_image() с `buf_len`, установленным в return value первоначального вызова.

  Хотя текущий размер файла также можно получить с помощью H5Fget_filesize(), этот вызов может дать большее значение, чем необходимо. Значение, возвращаемое функцией H5Fget_filesize(), включает пользовательский блок, если он существует, и любое нераспределенное пространство в конце файла. Во всех ситуациях безопасно получить размер файла с помощью H5Fget_file_image(), и он часто дает значение, которое более соответствует размеру buffer изображения файла.

  H5FIM_UG перед использованием этого набора функций.

  примечание: \Bold{Рекомендуется к прочтению:} Эта function является частью набора function операций с изображениями файлов. Настоятельно рекомендуется изучить руководство
  внимание: H5Pget_file_image() завершится ошибкой и вернет отрицательное значение, если файл слишком велик для предоставленного buffer.

  см.: H5LTopen_file_image(), H5Pset_file_image(), H5Pget_file_image(),
  H5Pset_file_image_callbacks(), H5Pget_file_image_callbacks()

  начиная с: 1.8.0

  </details>

  **Реализация C:** [H5F.c:1725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=ru#line-1725)

  Источник: [H5Fpublic.h:1035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=ru#line-1035) · [Адаптер LMX: document.lm2:53392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53392) · [H5Fpublic.h:1084](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=ru#line-1084) · [Адаптер LMX: document.lm2:53392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53392)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_eb92882fddcbd555).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fget_fileno`](../../docs/core_catalog/bindings/document.lm2#L55347)

  H5Fget_fileno() извлекает номер файла для файла, указанного идентификатором файла `file_id` и pointer `fnumber` на номер файла.

  **Результат:** \herr_t

  **Форма вызова [`H5Fget_fileno`](../../docs/core_catalog/bindings/document.lm2#L55347):**

  ```lm2
  document\hdf5\hdf5\H5Fget_fileno(input_file_id input_fileno)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Этот номер файла одинаков для всех открытых instance одного и того же файла, если он равен 1. Активный VFD реализует operator сравнения файлов, а 2. Текущая файловая система способна определить, открыт ли один и тот же файл более одного раза. Если эти условия не выполняются, приложение обязано избегать открытия нескольких handle одного и того же файла, что приводит к неопределенному поведению.

  с: 1.12.0

  </details>

  **Реализация C:** [H5F.c:1579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=ru#line-1579)

  Источник: [H5Fpublic.h:771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=ru#line-771) · [Адаптер LMX: document.lm2:55337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55337) · [H5Fpublic.h:795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=ru#line-795) · [Адаптер LMX: document.lm2:55337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55337)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_7b5991f02a95d264).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fget_filesize`](../../docs/core_catalog/bindings/document.lm2#L54009)

  H5Fget_filesize() возвращает размер файла HDF5, указанный в file_id.

  **Результат:** \herr_t

  **Форма вызова [`H5Fget_filesize`](../../docs/core_catalog/bindings/document.lm2#L54009):**

  ```lm2
  document\hdf5\hdf5\H5Fget_filesize(input_file_id input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращаемый размер — это размер всего файла, а не только его части HDF5. То есть размер включает в себя пользовательский блок, если таковой имеется, часть файла HDF5 и любые данные, которые могли быть добавлены помимо данных, записанных через библиотеку HDF5.

  с: 1.6.3

  </details>

  **Реализация C:** [H5F.c:1659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=ru#line-1659)

  Источник: [H5Fpublic.h:977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=ru#line-977) · [Адаптер LMX: document.lm2:54000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-54000) · [H5Fpublic.h:998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=ru#line-998) · [Адаптер LMX: document.lm2:54000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-54000)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_a1c158e948175af0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fget_free_sections`](../../docs/core_catalog/bindings/document.lm2#L46247)

  H5Fget_free_sections() извлекает информацию о разделе свободного пространства для менеджера свободного пространства с type, связанным с файлом file_id. Если type — #H5FD_MEM_DEFAULT, эта процедура извлекает информацию о разделах свободного пространства для всех менеджеров свободного пространства в файле.

  **Результат:** Возвращает количество разделов свободного пространства для указанного менеджера свободного пространства в файле; в противном случае возвращает отрицательное значение.

  **Форма вызова [`H5Fget_free_sections`](../../docs/core_catalog/bindings/document.lm2#L46247):**

  ```lm2
  document\hdf5\hdf5\H5Fget_free_sections(input_file_id input_type input_nsects input_sect_info)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Допустимые значения для `type`:
  \mem_types

  H5F_sect_info_t  определяется следующим образом (в H5Fpublic.h):
  это H5F_sect_info_t_snip

  Эта процедура извлекает информацию о разделах свободного пространства для разделов `nsects` или, самое большее, о максимальном количестве разделов в указанном менеджере свободного пространства. Если количество разделов неизвестно, можно выполнить предварительный вызов H5Fget_free_sections(), установив для \p sect_info значение NULL, и будет возвращено общее количество разделов свободного пространства для указанного менеджера свободного пространства. Затем пользователи могут выделить место для записей в `sect_info`, каждая из которых определена как H5F_sect_info_t `struct.`

  . Библиотеке не удается получить список свойств создания файла, связанный с `file_id.`, если parameter `sect_info` не равен нулю, но parameter nsects равен 0.
  Библиотеке не удается получить информацию о разделе свободного пространства для файла.

  внимание: \Bold{Режимы сбоя:} Эта процедура завершится ошибкой, если выполняется следующее:
  с: 1.10.0

  </details>

  **Реализация C:** [H5F.c:2147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=ru#line-2147)

  Источник: [H5Fpublic.h:1416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=ru#line-1416) · [Адаптер LMX: document.lm2:46230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-46230) · [H5Fpublic.h:1463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=ru#line-1463) · [Адаптер LMX: document.lm2:46230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-46230)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_6d0414ea3de0a5f3).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fget_freespace`](../../docs/core_catalog/bindings/document.lm2#L42097)

  ------------------------------------------------------------------------- function: H5Fget_freespace

  **Результат:** Успех: объем свободного места для type.
  Ошибка: -1
  -------------------------------------------------------------------------

  **Форма вызова [`H5Fget_freespace`](../../docs/core_catalog/bindings/document.lm2#L42097):**

  ```lm2
  document\hdf5\hdf5\H5Fget_freespace(input_file_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: Получает объем свободного места в файле.

  </details>

  **Реализация C:** [H5F.c:1617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=ru#line-1617)

  Источник: [H5F.c:1607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=ru#line-1607) · [H5Fpublic.h:953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=ru#line-953) · [Адаптер LMX: document.lm2:42089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-42089)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_a7c1eedb96395364).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fget_info1`](../../docs/core_catalog/bindings/document.lm2#L53001)

  H5Fget_info1() возвращает глобальную информацию для файла, связанного с идентификатором object `obj_id` в H5F_info1_t `struct`  с именем `file_info.`.

  **Результат:** \herr_t

  **Форма вызова [`H5Fget_info1`](../../docs/core_catalog/bindings/document.lm2#L53001):**

  ```lm2
  document\hdf5\hdf5\H5Fget_info1(input_obj_id input_file_info)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  obj_id — идентификатор любого object в интересующем файле.

  Структура H5F_info1_t определена в H5Fpublic.h следующим образом:
  этот H5F_info1_t_snip

  super_ext_size  — это размер расширения суперблока.

  Подструктура `sohm` содержит следующую информацию о сообщении заголовка общего object:
  `hdr_size` — это размер сообщения заголовка общего object.
  `msgs_info` — это структура H5_ih_info_t, определенная в H5public.h как
  следующий: \snippet H5public.h H5_ih_info_t_snip

  `index_size`  — это суммарный размер index заголовков всех общих object. Каждый index может быть либо B-деревом, либо списком.

  1.10.0 function H5Fget_info() переименована в H5Fget_info1() и устарела в этом выпуске.

  устарела: эта function была переименована в H5Fget_info() и устарела в пользу макроса #H5Fget_info или function H5Fget_info2().

  с: 1.8.0

  </details>

  **Реализация C:** [H5Fdeprec.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fdeprec.c&lang=ru#line-86)

  Источник: [H5Fpublic.h:1926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=ru#line-1926) · [Адаптер LMX: document.lm2:52990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-52990) · [H5Fpublic.h:1967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=ru#line-1967) · [Адаптер LMX: document.lm2:52990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-52990)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_978780a7ee6f913d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fget_info2`](../../docs/core_catalog/bindings/document.lm2#L53017)

  H5Fget_info2() возвращает глобальную информацию для файла, связанного с идентификатором object `obj_id` в H5F_info2_t `struct`  с именем `file_info.`.

  **Результат:** \herr_t

  **Форма вызова [`H5Fget_info2`](../../docs/core_catalog/bindings/document.lm2#L53017):**

  ```lm2
  document\hdf5\hdf5\H5Fget_info2(input_obj_id input_file_info)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  obj_id — идентификатор любого object в интересующем файле.

  Структура H5F_info2_t определена в H5Fpublic.h следующим образом:
  это H5F_info2_t_snip

  Подструктура `super` содержит следующую информацию:
  `vers` — номер версии суперблока.
  `super_size` — размер суперблока.
  `super_ext_size` — размер расширения суперблока.

  Подструктура `free` содержит следующую информацию:
  vers — номер версии менеджера свободного пространства.
  `hdr_size` — размер заголовка менеджера свободного пространства.
  `tot_space` — общий объем свободного места в файле.

  Подструктура `sohm` содержит следующую информацию о сообщении заголовка общего object:
  `vers` — это номер версии информации заголовка общего object.
  `hdr_size` — это размер сообщения заголовка общего object.
  `msgs_info` — это структура H5_ih_info_t, определенная в H5public.h как
  следует: \snippet H5public.h H5_ih_info_t_snip
  `index_size`  — это суммарный размер index заголовков всех общих object. Каждый index может быть либо B-деревом, либо списком.
  `heap_size` — размер heap.

  с: 1.10.0

  </details>

  **Реализация C:** [H5F.c:2055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=ru#line-2055)

  Источник: [H5Fpublic.h:1253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=ru#line-1253) · [Адаптер LMX: document.lm2:53006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53006) · [H5Fpublic.h:1297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=ru#line-1297) · [Адаптер LMX: document.lm2:53006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53006)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_f31808ec218a2b06).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fget_intent`](../../docs/core_catalog/bindings/document.lm2#L54945)

  Учитывая идентификатор открытого файла, `file_id`, H5Fget_intent()  извлекает flag предполагаемого режима доступа, передаваемый с помощью H5Fopen() при открытии файла.

  **Результат:** \herr_t

  **Форма вызова [`H5Fget_intent`](../../docs/core_catalog/bindings/document.lm2#L54945):**

  ```lm2
  document\hdf5\hdf5\H5Fget_intent(input_file_id input_intent)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Значение flag возвращается в формате `intent.`. Допустимые значения:
  следует:
  \file_access

  1.10.0 Function улучшен для работы с функциональностью SWMR.

  примечание: function не вернет ошибку, если намерением является NULL; это просто ничего не сделает.

  с: 1.8.0

  </details>

  **Реализация C:** [H5F.c:1540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=ru#line-1540)

  Источник: [H5Fpublic.h:744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=ru#line-744) · [Адаптер LMX: document.lm2:54935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-54935) · [H5Fpublic.h:770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=ru#line-770) · [Адаптер LMX: document.lm2:54935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-54935)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_293099838c7f0f79).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fget_mdc_config`](../../docs/core_catalog/bindings/document.lm2#L52435)

  H5AC-cache-config-t "here". H5Fget_mdc_config()  загружает текущую конфигурацию cache метаданных в instance H5AC_cache_config_t, на который указывает parameter `config_ptr`.\n field structure H5AC_cache_config_t показаны ниже: H5ACpublic.h H5AC_cache_config_t_snip \click4more

  **Результат:** \herr_t

  **Форма вызова [`H5Fget_mdc_config`](../../docs/core_catalog/bindings/document.lm2#L52435):**

  ```lm2
  document\hdf5\hdf5\H5Fget_mdc_config(input_file_id input_config_ptr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Направление `in` применяется только к field H5AC_cache_config_t::version. Все остальные field являются parameter.

  с: 1.8.0

  </details>

  **Реализация C:** [H5F.c:1772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=ru#line-1772)

  Источник: [H5Fpublic.h:1085](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=ru#line-1085) · [Адаптер LMX: document.lm2:52423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-52423) · [H5Fpublic.h:1110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=ru#line-1110) · [Адаптер LMX: document.lm2:52423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-52423)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_5b17ea7bb213051c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fget_mdc_hit_rate`](../../docs/core_catalog/bindings/document.lm2#L53863)

  hit_rate_ptr не определен, если вызов API завершается неудачно. H5Fget_mdc_hit_rate() запрашивает cache метаданных целевого файла, чтобы получить его частоту попаданий {(попадания в cache / (попадания в cache + промахи в cache))} с момента последнего сброса статистики частоты попаданий. Если к cache не обращались с момента последнего сброса статистики попадания, то частота попаданий определяется как 0.0.

  **Результат:** \herr_t

  **Форма вызова [`H5Fget_mdc_hit_rate`](../../docs/core_catalog/bindings/document.lm2#L53863):**

  ```lm2
  document\hdf5\hdf5\H5Fget_mdc_hit_rate(input_file_id input_hit_rate_ptr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Статистика попаданий может быть сброшена либо вручную (через H5Freset_mdc_hit_rate_stats()), либо автоматически. Если включен код адаптивного изменения размера cache, статистика попадания будет сбрасываться один раз в эпоху. Если они также сбрасываются вручную, cache может вести себя странно.

  Подробную информацию о cache метаданных и его алгоритмах адаптивного изменения размера см. в обзоре cache метаданных в разделе «Специальные темы» руководства пользователя.

  с: 1.8.0

  </details>

  **Реализация C:** [H5F.c:1853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=ru#line-1853)

  Источник: [H5Fpublic.h:1132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=ru#line-1132) · [Адаптер LMX: document.lm2:53851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53851) · [H5Fpublic.h:1157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=ru#line-1157) · [Адаптер LMX: document.lm2:53851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53851)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_0732832a0de3447a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fget_mdc_image_info`](../../docs/core_catalog/bindings/document.lm2#L53911)

  H5Fget_mdc_image_info() возвращает информацию об образе cache, если он существует.

  **Результат:** \herr_t

  **Форма вызова [`H5Fget_mdc_image_info`](../../docs/core_catalog/bindings/document.lm2#L53911):**

  ```lm2
  document\hdf5\hdf5\H5Fget_mdc_image_info(input_file_id input_image_addr input_image_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Когда файл HDF5 открывается в режиме чтения/записи, любое изображение cache метаданных будет прочитано и удалено из файла при первом доступе к cache метаданных (или, если постоянные менеджеры свободного пространства включены, при первом выделении/освобождении файлового пространства или при чтении статуса менеджера свободного пространства, в зависимости от того, что наступит раньше).

  Таким образом, если файл открыт для чтения/записи, H5Fget_mdc_image_info() следует вызывать сразу после открытия файла и перед любой другой операцией. Если H5Fget_mdc_image_info() вызывается после загрузки изображения cache, он правильно сообщит, что изображение cache не существует, поскольку изображение уже будет прочитано и удалено из файла. В случае «Только чтение» function можно вызвать в любое время, поскольку изображение cache не будет удалено из файла.

  с: 1.10.1

  </details>

  **Реализация C:** [H5F.c:2567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=ru#line-2567)

  Источник: [H5Fpublic.h:1697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=ru#line-1697) · [Адаптер LMX: document.lm2:53900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53900) · [H5Fpublic.h:1727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=ru#line-1727) · [Адаптер LMX: document.lm2:53900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_a83e1f550ec89891).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fget_mdc_logging_status`](../../docs/core_catalog/bindings/document.lm2#L54481)

  cache метаданных — это центральная часть библиотеки HDF5, с помощью которой выполняются все операции чтения и записи \Emph{метаданных файла}. Метаданные файла обычно невидимы для пользователя и используются библиотекой для таких целей, как поиск и индексирование данных. Метаданные файла не следует путать с метаданными пользователя, которые состоят из атрибутов, созданных пользователями и прикрепленных к object HDF5, таким как dataset, с помощью вызовов H5A API .

  **Результат:** \herr_t

  **Форма вызова [`H5Fget_mdc_logging_status`](../../docs/core_catalog/bindings/document.lm2#L54481):**

  ```lm2
  document\hdf5\hdf5\H5Fget_mdc_logging_status(input_file_id input_is_enabled input_is_currently_logging)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Из-за сложности cache была создана function трассировки/регистрации, которую разработчики HDF5 могут использовать для отладки и анализа производительности. function, управляющие этой функциональностью, обычно будут полезны очень ограниченному числу разработчиков за пределами группы HDF.
  function были задокументированы, чтобы помочь пользователям создавать журналы, которые можно отправлять с отчетами об ошибках.

  Управление функциональностью журнала является простым. Ведение журнала включается с помощью function H5Pset_mdc_log_options(), которая изменяет список свойств доступа к файлу, используемый для открытия или создания файла. Эта function имеет flag, определяющий, начинается ли ведение журнала при открытии файла или начинается в состоянии паузы. Сообщения журнала затем можно контролировать с помощью function H5Fstart_mdc_logging() и H5Fstop_mdc_logging().
  H5Pget_mdc_log_options() можно использовать для проверки списка свойств доступа к файлу, а H5Fget_mdc_logging_status() вернет текущее состояние flag журналирования.

  format журнала описан в документе \ref_rfc20140224.

  Примечание. В отличие от H5Fstart_mdc_logging() и H5Fstop_mdc_logging(), эту function можно вызвать для любого идентификатора открытого файла.

  с: 1.10.0

  </details>

  **Реализация C:** [H5F.c:2364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=ru#line-2364)

  Источник: [H5Fpublic.h:1609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=ru#line-1609) · [Адаптер LMX: document.lm2:54467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-54467) · [H5Fpublic.h:1651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=ru#line-1651) · [Адаптер LMX: document.lm2:54467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-54467)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_21a02e824fb35fe2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fget_mdc_size`](../../docs/core_catalog/bindings/document.lm2#L54852)

  H5Fget_mdc_size() запрашивает в cache метаданных целевого файла информацию о желаемом размере и возвращает эту информацию в местах, указанных parameter pointer. Если какой-либо parameter pointer равен NULL, связанные данные не возвращаются.

  **Результат:** \herr_t

  **Форма вызова [`H5Fget_mdc_size`](../../docs/core_catalog/bindings/document.lm2#L54852):**

  ```lm2
  document\hdf5\hdf5\H5Fget_mdc_size(input_file_id input_max_size_ptr input_min_clean_size_ptr input_cur_size_ptr input_cur_num_entries_ptr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если вызов API завершается неудачно, значения, возвращаемые через parameter pointer, не определены.

  Если включено адаптивное изменение размера cache, максимальный размер cache и минимальный чистый размер могут меняться в конце каждой эпохи. Текущий размер и текущее количество записей могут меняться при каждом доступе к cache.

  Текущий размер может превышать максимальный размер при определенных условиях. Для обсуждения этого вопроса см. обзор cache метаданных в разделе «Специальные темы» руководства пользователя.

  с: 1.8.0

  </details>

  **Реализация C:** [H5F.c:1895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=ru#line-1895)

  Источник: [H5Fpublic.h:1158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=ru#line-1158) · [Адаптер LMX: document.lm2:54831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-54831) · [H5Fpublic.h:1190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=ru#line-1190) · [Адаптер LMX: document.lm2:54831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-54831)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_b5561c4998af8dfa).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fget_metadata_read_retry_info`](../../docs/core_catalog/bindings/document.lm2#L53050)

  \Bold{Режимы сбоя:} Когда входной идентификатор не является идентификатором файла. Когда pointer на выходную structure равен NULL. Когда не удалось выделить memory для `retries`.

  **Результат:** \herr_t\n

  **Форма вызова [`H5Fget_metadata_read_retry_info`](../../docs/core_catalog/bindings/document.lm2#L53050):**

  ```lm2
  document\hdf5\hdf5\H5Fget_metadata_read_retry_info(input_file_id input_info)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  H5Fget_metadata_read_retry_info() извлекает информацию о количестве повторных попыток чтения record метаданных с контрольной суммой для файла `file_id.`. Эта информация сообщается в структуре H5F_retry_info_t, определенной в H5Fpublic.h, следующим образом:
  это H5F_retry_info_t_snip nbins — это количество ячеек для каждого `retries`[i] record метаданных `i.`. Оно рассчитывается на основе текущего количества попыток чтения, используемых в библиотеке, и логарифмической базы 10.

  Если для record метаданных `i` происходят повторные попытки чтения, библиотека выделит memory для \TText{retries[i] (nbins * sizeof(uint32_t)} и сохранит там коллекцию повторных попыток. Если повторных попыток для record метаданных i нет, \TText{retries[i]} будет NULL. После вызова этой подпрограммы пользователи должны освободить каждую \TText{retries[i]}, отличный от NULL, иначе произойдет утечка ресурсов.

  Для попыток чтения библиотеки по умолчанию 100 для доступа к SWMR nbins будет 2, как показано ниже:
  \TText{retries[i][0]} — количество повторных попыток чтения от 1 до 9.
  \TText{retries[i][1]} — количество повторных попыток чтения от 10 до 99.
  Для попыток чтения библиотеки по умолчанию 1 для доступа, отличного от SWMR, `nbins` будет 0, а каждый \TText{retries[i]} будет NULL.

  В следующей таблице перечислены record метаданных 21 \TText{retries[]}:
  <table>
  <tr>
  <th>Index для \TText{retries[]}</th>
  <th>record метаданных<sup>*</sup></th>
  </tr>
  <tr><td>0</td><td>Заголовок object (версия 2)</td></tr>
  <tr><td>1</td><td>Чанк заголовка object (версия 2)</td></tr>
  <tr><td>2</td><td>B-заголовок дерева (версия 2)</td></tr>
  <tr><td>3</td><td>B-дерево внутренний узел (версия)) 2)</td></tr>
  <tr><td>4</td><td>B-листовой узел дерева (версия 2)</td></tr>
  <tr><td>5</td><td>Заголовок фрактальной heap</td></tr>
  <tr><td>6</td><td>Прямой блок фрактальной heap (необязательная контрольная сумма)</td></tr>
  <tr><td>7</td><td>Непрямой блок фрактальной heap</td></tr>
  <tr><td>8</td><td>Заголовок в свободном пространстве</td></tr>
  <tr><td>9</td><td>Свободное пространство разделы</td></tr>
  <tr><td>10</td><td>Таблица сообщений заголовка общего object</td></tr>
  <tr><td>11</td><td>Список record общего сообщения</td></tr>
  <tr><td>12</td><td>Расширенный заголовок array</td></tr>
  <tr><td>13</td><td>Блок расширенного index array</td></tr>
  <tr><td>14</td><td>Суперблок расширенного array</td></tr>
  <tr><td>15</td><td>Блок данных расширенного array</td></tr>
  <tr><td>16</td><td>Блок данных расширенного array page</td></tr>
  <tr><td>17</td><td>Суперблок фиксированного array</td></tr>
  <tr><td>18</td><td>Блок данных фиксированного array</td></tr>
  <tr><td>19</td><td>Блок данных фиксированного array page</td></tr>
  <tr><td>20</td><td>Суперблок файла (версия 2)</td></tr>
  <tr><td colspan=2><sup>*</sup> Все record имеют версию 0 (нулевая), если не указано иное.</td></tr>
  </table>

  Примечание. В неатомарной системе библиотека может считывать противоречивые метаданные с контрольной суммой при выполнении операций с одной записью/множественным чтением (SWMR) для файла HDF5. При возникновении таких ситуаций библиотека попытается снова прочитать метаданные заданное количество раз, чтобы попытаться получить согласованные данные.

  Максимальное количество попыток чтения, используемых библиотекой, будет либо значением, установленным с помощью H5Pset_metadata_read_attempts(), либо значением библиотеки по умолчанию, если значение не установлено.\n Если текущее количество попыток чтения метаданных, используемых в библиотеке, не может исправить чтение противоречивых метаданных в системе, пользователь может оценить информацию, полученную с помощью этой процедуры, чтобы получить другое максимальное значение.

  Эта информация также может быть полезна в целях отладки для выявления потенциальных проблем с зависимостями очистки метаданных и реализацией SWMR в целом.

  с: 1.10.0

  </details>

  **Реализация C:** [H5F.c:2104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=ru#line-2104)

  Источник: [H5Fpublic.h:1298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=ru#line-1298) · [Адаптер LMX: document.lm2:53039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53039) · [H5Fpublic.h:1382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=ru#line-1382) · [Адаптер LMX: document.lm2:53039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53039)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_82c3c8e2c791a08d).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fget_mpi_atomicity`](../../docs/core_catalog/bindings/document.lm2#L54274)

  1 -- MPI доступ к файлу установлен в atomic режиме. 0 -- MPI доступ к файлу установлен в неатомарном режиме. H5Fget_mpi_atomicity() извлекает текущий режим семантики согласованности для доступа к данным для файла `file_id.`.

  **Результат:** \herr_t

  **Форма вызова [`H5Fget_mpi_atomicity`](../../docs/core_catalog/bindings/document.lm2#L54274):**

  ```lm2
  document\hdf5\hdf5\H5Fget_mpi_atomicity(input_file_id input_flag)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  После успешного возврата `flag` будет установлен в `1`, если доступ к файлу установлен в atomic режим, и `0`, если доступ к файлу установлен в неатомарный режим.

  см.: \ref_cons_semantics

  с: 1.8.9

  </details>

  **Реализация C:** [H5Fmpi.c:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fmpi.c&lang=ru#line-320)

  Источник: [H5Fpublic.h:1849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=ru#line-1849) · [Адаптер LMX: document.lm2:54264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-54264) · [H5Fpublic.h:1871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=ru#line-1871) · [Адаптер LMX: document.lm2:54264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-54264)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_d73e42eaccf71cb5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fget_name`](../../docs/core_catalog/bindings/document.lm2#L53576)

  H5Fget_name() извлекает имя файла, которому принадлежит object \p obj_id. object может быть файл, группа, dataset, атрибут или именованный datatype.

  **Результат:** Возвращает длину имени файла в случае успеха; в противном случае возвращает отрицательное значение.

  **Форма вызова [`H5Fget_name`](../../docs/core_catalog/bindings/document.lm2#L53576):**

  ```lm2
  document\hdf5\hdf5\H5Fget_name(input_obj_id input_name input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  В `name` возвращается до `size` символов имени файла; дополнительные символы, если таковые имеются, не возвращаются пользовательскому приложению.

  \details_namelen{файл,H5Fget_name}

  В случае возникновения ошибки buffer, на который указывает `name`, не изменяется, и function возвращает отрицательное значение.

  с: 1.6.3

  </details>

  **Реализация C:** [H5F.c:1999](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=ru#line-1999)

  Источник: [H5Fpublic.h:1222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=ru#line-1222) · [Адаптер LMX: document.lm2:53563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53563) · [H5Fpublic.h:1252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=ru#line-1252) · [Адаптер LMX: document.lm2:53563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53563)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_4ef7a37741466731).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fget_obj_count`](../../docs/core_catalog/bindings/document.lm2#L56003)

  Учитывая идентификатор открытого файла file_id и желаемые type и type object, H5Fget_obj_count() возвращает количество идентификаторов открытых object для файла.

  **Результат:** Возвращает количество открытых object в случае успеха; в противном случае возвращает отрицательное значение.

  Успех: количество открытых object IDs.

  Ошибка: -1

  -------------------------------------------------------------------------

  **Форма вызова [`H5Fget_obj_count`](../../docs/core_catalog/bindings/document.lm2#L56003):**

  ```lm2
  document\hdf5\hdf5\H5Fget_obj_count(input_file_id input_types)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Чтобы получить количество открытых идентификаторов для открытых object во всех файлах приложения HDF5, которые в данный момент открыты, а также object временного datatype, которые не связаны ни с одним файлом, передайте значение
  #H5F_OBJ_ALL в `file_id.`

  type object, подлежащих подсчету, указываются в type как
  следует:
  \obj_types

  Несколько type object можно объединить с помощью логического operator `OR` (|). Например, выражение (#H5F_OBJ_DATASET|#H5F_OBJ_GROUP) будет вызывать dataset и группы.

  1.6.8, 1.8.2 type возвращаемого значения function изменен на `ssize_t.`
  1.6.5 #H5F_OBJ_LOCAL добавлен в качестве квалификатора type подсчитываемых object. #H5F_OBJ_LOCAL ограничивает поиск object, открытыми по текущему идентификатору файла.

  -------------------------------------------------------------------------
  function: H5Fget_obj_count

  Назначение: открытая function, возвращающая количество открытых ID object (файлов, dataset, групп и datatype) в одном файле.

  с: 1.6.0

  </details>

  **Реализация C:** [H5F.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=ru#line-216)

  Источник: [H5F.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=ru#line-203) · [H5Fpublic.h:796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=ru#line-796) · [Адаптер LMX: document.lm2:55991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55991)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_548dcee9e495addc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fget_obj_ids`](../../docs/core_catalog/bindings/document.lm2#L56600)

  ------------------------------------------------------------------------ obj_id_list Учитывая идентификатор файла `file_id` и type идентифицируемых object, type, H5Fget_obj_ids() возвращает список идентификаторов для всех открытых object HDF5, соответствующих указанным критериям.

  **Результат:** В случае успеха возвращает количество object, помещенных в `obj_id_list`; в противном случае возвращает отрицательное значение.

  **Форма вызова [`H5Fget_obj_ids`](../../docs/core_catalog/bindings/document.lm2#L56600):**

  ```lm2
  document\hdf5\hdf5\H5Fget_obj_ids(input_file_id input_types input_max_objs input_obj_id_list)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Чтобы получить идентификаторы открытых object во всех файлах приложения HDF5, которые в данный момент открыты, передайте значение #H5F_OBJ_ALL в file_id.

  type идентификаторов object, которые необходимо получить, указываются в type с использованием кодов, перечисленных для того же parameter в H5Fget_obj_count().

  Чтобы получить количество открытых object, используйте function H5Fget_obj_count(). Этот счетчик можно использовать для установки parameter `max_objs`.

  type возвращаемого значения function 1.8.2  изменен на `ssize_t`, datatype parameter \p max_objs изменен на `size_t.`
  1.6.8  type возвращаемого значения function изменен на `ssize_t`, а datatype parameter \p max_objs изменен на `size_t.`

  с: 1.6.0

  </details>

  **Реализация C:** [H5F.c:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=ru#line-333)

  Источник: [H5Fpublic.h:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=ru#line-834) · [Адаптер LMX: document.lm2:56585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-56585) · [H5Fpublic.h:872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=ru#line-872) · [Адаптер LMX: document.lm2:56585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-56585)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_7be5834c5b4abfc2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fget_page_buffering_stats`](../../docs/core_catalog/bindings/document.lm2#L56341)

  H5Fget_page_buffering_stats() извлекает статистику буферизации страниц, такую как количество обращений к метаданным и необработанным данным (`accesses`), попаданий (`hits`), промахов (`misses`), вытеснений (`evictions`) и обращений в обход страничного buffer (`bypasses`).

  **Результат:** \herr_t

  **Форма вызова [`H5Fget_page_buffering_stats`](../../docs/core_catalog/bindings/document.lm2#L56341):**

  ```lm2
  document\hdf5\hdf5\H5Fget_page_buffering_stats(input_file_id input_accesses input_hits input_misses input_evictions input_bypasses)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: 1.10.1

  </details>

  **Реализация C:** [H5F.c:2519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=ru#line-2519)

  Источник: [H5Fpublic.h:1668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=ru#line-1668) · [Адаптер LMX: document.lm2:56318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-56318) · [H5Fpublic.h:1695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=ru#line-1695) · [Адаптер LMX: document.lm2:56318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-56318)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_24277aa8f56d16e5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fget_vfd_handle`](../../docs/core_catalog/bindings/document.lm2#L51520)

  Учитывая идентификатор файла `file_id` и список свойств доступа к файлу, `fapl_id`, H5Fget_vfd_handle()  возвращает pointer на file handle из низкоуровневого драйвера файла, который в настоящее время используется библиотекой HDF5 для файлового ввода-вывода.

  **Результат:** \herr_t

  **Форма вызова [`H5Fget_vfd_handle`](../../docs/core_catalog/bindings/document.lm2#L51520):**

  ```lm2
  document\hdf5\hdf5\H5Fget_vfd_handle(input_file_id input_fapl input_file_handle)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Драйвер FAMILY и H5Pset_multi_type() для драйвера `MULTI`.

  Примечание. Для большинства драйверов значение `fapl_id` будет #H5P_DEFAULT. Для драйверов `FAMILY` или `MULTI` это значение должно быть определено с помощью function списка свойств: H5Pset_family_offset() для
  с: 1.6.0

  </details>

  **Реализация C:** [H5F.c:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=ru#line-422)

  Источник: [H5Fpublic.h:873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=ru#line-873) · [Адаптер LMX: document.lm2:51508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-51508) · [H5Fpublic.h:898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=ru#line-898) · [Адаптер LMX: document.lm2:51508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-51508)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_87c9fbbf74e7ac55).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fincrement_filesize`](../../docs/core_catalog/bindings/document.lm2#L51765)

  H5Fincrement_filesize() устанавливает для EOA файла максимальное значение (EOA, EOF) + `increment.` . EOA — это адрес конца файла, хранящийся в суперблоке файла, а EOF — это фактический конец файла.

  **Результат:** \herr_t

  Успех: Неотрицательный
  Неудача: отрицательная
  -------------------------------------------------------------------------

  **Форма вызова [`H5Fincrement_filesize`](../../docs/core_catalog/bindings/document.lm2#L51765):**

  ```lm2
  document\hdf5\hdf5\H5Fincrement_filesize(input_file_id input_increment)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5Fincrement_filesize

  Цель: Установить для EOA для файла максимальное значение (EOA, EOF) + increment

  с: 1.10.2

  </details>

  **Реализация C:** [H5F.c:2646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=ru#line-2646)

  Источник: [H5F.c:2636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=ru#line-2636) · [H5Fpublic.h:1016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=ru#line-1016) · [Адаптер LMX: document.lm2:51754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-51754)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_0edb165397e99a80).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fis_accessible`](../../docs/core_catalog/bindings/document.lm2#L45552)

  H5Fis_accessible() проверяет, можно ли открыть файл, указанный \p container_name, с помощью списка свойств доступа к файлу fapl_id.

  **Результат:** \htri_t

  Успех: верно/неверно
  Ошибка: -1 (включаемый файл не существует)

  -------------------------------------------------------------------------

  **Форма вызова [`H5Fis_accessible`](../../docs/core_catalog/bindings/document.lm2#L45552):**

  ```lm2
  document\hdf5\hdf5\H5Fis_accessible(input_container_name input_fapl_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  \unicode_filename_note

  -------------------------------------------------------------------------
  function: H5Fis_accessible

  Цель: Проверить, можно ли открыть файл данным фаплом.

  Примечание. function H5Fis_accessible() позволяет проверять файлы с заданным списком свойств доступа к файлу, в отличие от H5Fis_hdf5(), который использует только файловый драйвер по умолчанию при открытии файла.
  с: 1.12.0

  </details>

  **Реализация C:** [H5F.c:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=ru#line-464)

  Источник: [H5F.c:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=ru#line-453) · [H5Fpublic.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=ru#line-266) · [Адаптер LMX: document.lm2:45541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-45541)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_3a7da4f202853f2c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fis_hdf5`](../../docs/core_catalog/bindings/document.lm2#L41447)

  H5Fis_hdf5() определяет, находится ли файл в format HDF5.

  **Результат:** \htri_t

  правда/ложь/FAIL

  -------------------------------------------------------------------------

  **Форма вызова [`H5Fis_hdf5`](../../docs/core_catalog/bindings/document.lm2#L41447):**

  ```lm2
  document\hdf5\hdf5\H5Fis_hdf5(input_file_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  \unicode_filename_note

  -------------------------------------------------------------------------
  function: H5Fis_hdf5

  Цель: проверить подпись файла, чтобы обнаружить файл HDF5.

  Ошибки: Эта function не является надежной: она использует только файловый драйвер по умолчанию при попытке открыть файл, хотя на самом деле она должна использовать все известные файловые драйверы.

  с: 1.0.0
   устарел: 1.12.0  Устарел в пользу function H5Fis_accessible()

  </details>

  **Реализация C:** [H5Fdeprec.c:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fdeprec.c&lang=ru#line-144)

  Источник: [H5Fdeprec.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fdeprec.c&lang=ru#line-130) · [H5Fpublic.h:1983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=ru#line-1983) · [Адаптер LMX: document.lm2:41440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-41440)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_b98dd3332971455f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fmount`](../../docs/core_catalog/bindings/document.lm2#L49596)

  H5Fmount() монтирует файл, указанный `child`, к object, указанному `loc` и `name`, используя свойства монтирования `plist`. Если object, указанный `loc`, является dataset, именованным datatype или атрибутом, то файл будет смонтирован в том месте, где прикреплен атрибут, dataset или именованный datatype.

  **Результат:** \herr_t

  SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Форма вызова [`H5Fmount`](../../docs/core_catalog/bindings/document.lm2#L49596):**

  ```lm2
  document\hdf5\hdf5\H5Fmount(input_loc_id input_name input_child input_plist)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Пример монтирования H5F_examples.c

  -------------------------------------------------------------------------
  function: H5Fmount

  Цель: смонтировать файл CHILD_ID в группу, указанную LOC_ID и NAME, используя свойства монтирования PLIST_ID.

  Примечание. На сегодняшний день в HDF5 не определены свойства монтирования файлов. Правильное значение для `plist` — #H5P_DEFAULT, указывающее список свойств монтирования файлов по умолчанию.

  с: 1.0.0

  </details>

  **Реализация C:** [H5F.c:1183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=ru#line-1183)

  Источник: [H5F.c:1172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=ru#line-1172) · [H5Fpublic.h:899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=ru#line-899) · [Адаптер LMX: document.lm2:49580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-49580)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_ef3ff4d8979966b3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fopen`](../../docs/core_catalog/bindings/document.lm2#L45683)

  {он не тестировался и не поддерживается} для использования в приложениях. \fapl_id H5Fopen() — это основная function для доступа к существующим файлам HDF5. Эта function открывает указанный файл в указанном режиме доступа и с указанным списком свойств доступа.

  **Результат:** \hid_t{файл}

  Успех: файл ID.

  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Fopen`](../../docs/core_catalog/bindings/document.lm2#L45683):**

  ```lm2
  document\hdf5\hdf5\H5Fopen(input_filename input_flags input_fapl_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Обратите внимание, что H5Fopen() не создает файл, если он еще не существует; см. H5Fcreate().

  parameter `filename` указывает имя файла, который нужно открыть.

  parameter `fapl_id` указывает список свойств доступа к файлу.
  Использование #H5P_DEFAULT указывает, что должны использоваться свойства доступа к вводу-выводу по умолчанию.

  parameter `flags` указывает, будет ли файл открыт в режиме чтения-записи или read-only, #H5F_ACC_RDWR или #H5F_ACC_RDONLY соответственно. Более сложные способы доступа к файлам контролируются с помощью списка свойств доступа к файлам.

  return value — это идентификатор открытого файла; этот идентификатор файла следует закрыть, вызвав H5Fclose(), когда он больше не нужен.

  Пример открытия файла H5F_examples.c

  \unicode_filename_note

  1.10.0 Добавлены flag #H5F_ACC_SWMR_WRITE и #H5F_ACC_SWMR_READ.

  -------------------------------------------------------------------------
  function: H5Fopen

  Цель: это основная function для доступа к существующим файлам HDF5.  argument FLAGS определяет, будет ли разрешена запись в существующий файл или нет.  Все flag можно комбинировать с побитовым operator OR (`|'), чтобы изменить поведение вызова открытия файла.  Более сложные способы доступа к файлу контролируются с помощью списка свойств доступа к файлу.

  См. также: H5Fpublic.h для получения списка возможных значений для FLAGS.

  примечание: #H5F_ACC_RDWR и #H5F_ACC_RDONLY являются взаимоисключающими; используйте ровно один.
  внимание: \Bold{Особые случаи — множественные открытия:} Файл часто можно открыть с помощью нового вызова H5Fopen() без закрытия уже открытого идентификатора, установленного в предыдущем вызове H5Fopen() или H5Fcreate(). Каждый такой вызов H5Fopen() будет возвращать уникальный идентификатор, и доступ к файлу можно получить через любой из этих идентификаторов, пока идентификатор остается действительным.

  В таких случаях многократного открытия вызовы open должны использовать один и тот же argument flags, а списки свойств доступа к файлу должны использовать одну и ту же настройку свойства степени закрытия файла (см. обсуждение внешней ссылки ниже и H5Pset_fclose_degree()).\n В некоторых случаях, например, с файлами в локальной файловой системе Unix, библиотека HDF5 может обнаружить, что файл многократно открыт, и будет поддерживать согласованный доступ среди идентификаторов файлов.\n Но во многих других случаях, например, при параллельном файловых системах или сетевых файловых системах, не всегда возможно обнаружить несколько открытий одного и того же физического файла.

  В таких случаях HDF5 будет обрабатывать идентификаторы файлов так, как будто они обращаются к разным файлам, и не сможет поддерживать согласованный доступ. В этих случаях вероятны ошибки. Хотя это маловероятно, библиотека HDF5 может быть не в состоянии обнаружить такие ошибки и, следовательно, сообщить о них.\n Обычно приложениям рекомендуется избегать многократного открытия одного и того же файла.

  внимание: \Bold{Специальное ограничение на многократное открытие файла, впервые открытого по внешней ссылке:} При переходе по внешней ссылке внешний файл всегда открывается с настройкой свойства степени слабого закрытия файла, #H5F_CLOSE_WEAK (см. H5Lcreate_external() и H5Pset_fclose_degree()). Если файл повторно открывается с помощью H5Fopen, хотя он остается открытым из-за такого вызова внешней ссылки, список свойств доступа к файлу, используемый в открытом вызове, должен включать настройку степени закрытия файла.
  #H5F_CLOSE_WEAK, иначе открытие не удастся.

  с: 1.0.0

  см.: H5Fclose()

  </details>

  **Реализация C:** [H5F.c:812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=ru#line-812)

  Источник: [H5F.c:792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=ru#line-792) · [H5Fpublic.h:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=ru#line-396) · [Адаптер LMX: document.lm2:45664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-45664)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_8e666fdf2acb650f).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fopen_async`](../../docs/core_catalog/bindings/document.lm2#L43785)

  ------------------------------------------------------------------------- function: H5Fopen_async

  **Результат:** Успех: файл ID.
  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Fopen_async`](../../docs/core_catalog/bindings/document.lm2#L43785):**

  ```lm2
  document\hdf5\hdf5\H5Fopen_async(input_app_file input_app_func input_app_line input_filename input_flags input_access_plist input_es_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Назначение: Асинхронная версия H5Fopen.

  См. также: H5Fpublic.h, где приведен список возможных значений для FLAGS.

  </details>

  **Реализация C:** [H5F.c:848](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=ru#line-848)

  Источник: [H5F.c:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=ru#line-835) · [H5Fpublic.h:507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=ru#line-507) · [Адаптер LMX: document.lm2:43765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-43765)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_c2aab4eb3725b1b4).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Freopen`](../../docs/core_catalog/bindings/document.lm2#L42021)

  H5Freopen() возвращает новый идентификатор файла для уже открытого файла HDF5, как указано в `file_id.`. Оба идентификатора совместно используют cache и другую информацию. Единственное отличие идентификаторов в том, что новый идентификатор никуда не монтируется и к нему не монтируются никакие файлы.

  **Результат:** \hid_t{файл}

  Успех: новый файл ID.

  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Freopen`](../../docs/core_catalog/bindings/document.lm2#L42021):**

  ```lm2
  document\hdf5\hdf5\H5Freopen(input_file_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Новый идентификатор файла следует закрыть, вызвав H5Fclose(), когда он больше не нужен.

  file_id затем используйте H5Freopen() для `file_id`, чтобы снова открыть его.

  -------------------------------------------------------------------------
  function: H5Freopen

  Цель: повторно открыть файл.  Возвращаемый новый file handle указывает на тот же файл, что и указанный file handle.  Оба handle совместно используют cache и другую информацию.  Единственное отличие хэндлов в том, что новый хэндл никуда не монтируется и на него не монтируются никакие файлы.

  Примечание. Обратите внимание: не существует обстоятельств, при которых H5Freopen() может фактически открыть закрытый файл; файл уже должен быть открыт и иметь активный `file_id.`. Например, невозможно закрыть файл с помощью H5Fclose() в
  с: 1.0.0

  </details>

  **Реализация C:** [H5F.c:1440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=ru#line-1440)

  Источник: [H5F.c:1424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=ru#line-1424) · [H5Fpublic.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=ru#line-512) · [Адаптер LMX: document.lm2:41995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-41995)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_e8707c2b8d3af2ce).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Freopen_async`](../../docs/core_catalog/bindings/document.lm2#L44901)

  ------------------------------------------------------------------------- function: H5Freopen_async

  **Результат:** Успех: файл ID.
  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5Freopen_async`](../../docs/core_catalog/bindings/document.lm2#L44901):**

  ```lm2
  document\hdf5\hdf5\H5Freopen_async(input_app_file input_app_func input_app_line input_file_id input_es_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: Асинхронная версия H5Freopen.

  См. также: H5Fpublic.h, где приведен список возможных значений для FLAGS.

  </details>

  **Реализация C:** [H5F.c:1477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=ru#line-1477)

  Источник: [H5F.c:1464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=ru#line-1464) · [H5Fpublic.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=ru#line-549) · [Адаптер LMX: document.lm2:44882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-44882)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_23c8460eff981adf).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Freset_mdc_hit_rate_stats`](../../docs/core_catalog/bindings/document.lm2#L42050)

  H5Freset_mdc_hit_rate_stats() сбрасывает счетчики статистики частоты попаданий в cache метаданных, связанном с указанным файлом.

  **Результат:** Успех: Неотрицательный
  Неудача: отрицательная
  -------------------------------------------------------------------------

  **Форма вызова [`H5Freset_mdc_hit_rate_stats`](../../docs/core_catalog/bindings/document.lm2#L42050):**

  ```lm2
  document\hdf5\hdf5\H5Freset_mdc_hit_rate_stats(input_file_id)
  ```

  <a id="worked-capi_32ea39a0d9208496"></a>
  **Пример на LMX · `H5Freset_mdc_hit_rate_stats`**

  Проверим ответ HDF5 после `H5Freset_mdc_hit_rate_stats`.

  ```lm2
  document\hdf5\hdf5\herr_t: status := document\hdf5\hdf5\H5Freset_mdc_hit_rate_stats(file_id)
  int: failed := status < 0
  ```

  Отрицательный результат означает ошибку. Нулевой и положительный коды эту проверку проходят.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если включен код адаптивного изменения размера cache, статистика частоты попаданий сбрасывается в начале каждой эпохи. Этот вызов API позволяет вам сделать то же самое из вашей программы.

  Код адаптивного изменения размера cache может вести себя странно, если вы используете этот вызов, когда адаптивное изменение размера cache включено. Однако этот вызов должен быть полезен, если вы решите управлять размером cache метаданных из вашей программы.

  См. `TNMDC` для получения подробной информации о cache метаданных и алгоритмах изменения размера адаптивного cache. Если вы не прочитали, не поняли и не обдумали материал, представленный в этой документации, вам не следует использовать этот вызов API.

  -------------------------------------------------------------------------
  function: H5Freset_mdc_hit_rate_stats

  Цель: Сбросить статистику частоты попаданий, текущее значение которой можно получить с помощью вызова H5Fget_mdc_hit_rate().  Обратите внимание, что эта статистика также будет сбрасываться один раз в эпоху с помощью кода автоматического изменения размера cache, если он включен.

  Вероятно, вызывать эту function — плохая идея, если только вы не управляете размером cache из своей программы вместо использования нашего кода управления размером cache.

  с: 1.8.0

  </details>

  **Реализация C:** [H5F.c:1947](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=ru#line-1947)

  Источник: [H5F.c:1930](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=ru#line-1930) · [H5Fpublic.h:1192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=ru#line-1192) · [Адаптер LMX: document.lm2:42025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-42025)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_32ea39a0d9208496).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Freset_page_buffering_stats`](../../docs/core_catalog/bindings/document.lm2#L42059)

  ------------------------------------------------------------------------- function: H5Freset_page_buffering_stats

  **Результат:** Успех: Неотрицательный
  Неудача: отрицательная
  -------------------------------------------------------------------------

  **Форма вызова [`H5Freset_page_buffering_stats`](../../docs/core_catalog/bindings/document.lm2#L42059):**

  ```lm2
  document\hdf5\hdf5\H5Freset_page_buffering_stats(input_file_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Назначение: Сбрасывает статистику для уровня страничного buffer.

  </details>

  **Реализация C:** [H5F.c:2485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=ru#line-2485)

  Источник: [H5F.c:2475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=ru#line-2475) · [H5Fpublic.h:1652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=ru#line-1652) · [Адаптер LMX: document.lm2:42025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-42025)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_9041e9f960c041f7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fset_dset_no_attrs_hint`](../../docs/core_catalog/bindings/document.lm2#L52238)

  H5Fset_dset_no_attrs_hint() устанавливает настройку подсказки об отсутствии атрибутов dataset для файла, указанного идентификатором файла `file_id.`.

  **Результат:** \herr_t

  Успех: Неотрицательный
  Неудача: отрицательная
  -------------------------------------------------------------------------

  **Форма вызова [`H5Fset_dset_no_attrs_hint`](../../docs/core_catalog/bindings/document.lm2#L52238):**

  ```lm2
  document\hdf5\hdf5\H5Fset_dset_no_attrs_hint(input_file_id input_minimize)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  H5Fset_dset_no_attrs_hint() устанавливает настройку подсказки об отсутствии атрибутов dataset для файла, указанного идентификатором файла `file_id.`. Если boolean flag `minimize` установлен в `true`, то библиотека создаст в файле минимизированные заголовки object dataset. На {все} файлы, которые ссылаются на один и тот же файл на диске, будет действовать самая последняя настройка, независимо от идентификатора/handle файла (например, возвращаемого функцией H5Fopen()). Установив для flag минимизации значение `true`, библиотека ожидает, что в dataset не будут добавлены атрибуты — атрибуты можно добавлять, но они добавляются с сообщением продолжения, что может снизить производительность.

  -------------------------------------------------------------------------
  function: H5Fset_dset_no_attrs_hint

  Цель: Установите настройку на уровне файла для создания минимизированных заголовков object dataset.

  внимание: этот параметр взаимодействует с H5Pset_dset_no_attrs_hint(): если для любого из них установлено значение `true`, то заголовок object созданного dataset будет свернут.

  с: 1.10.5

  </details>

  **Реализация C:** [H5F.c:2722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=ru#line-2722)

  Источник: [H5F.c:2711](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=ru#line-2711) · [H5Fpublic.h:1751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=ru#line-1751) · [Адаптер LMX: document.lm2:52224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-52224)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_cda2da06944673d4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fset_latest_format`](../../docs/core_catalog/bindings/document.lm2#L52220)

  ------------------------------------------------------------------------- function: H5Fset_latest_format

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5Fset_latest_format`](../../docs/core_catalog/bindings/document.lm2#L52220):**

  ```lm2
  document\hdf5\hdf5\H5Fset_latest_format(input_file_id input_latest_format)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: включить переключение между последним и не последним format, когда файл открыт.
  Начиная с версии 1.10.2 , эта функция устарела и изменена для вызова частной функции H5F_set_libver_bounds() для установки границ.

  До выпуска 1.10.2,  библиотека поддерживала только две комбинации нижних/верхних границ:
  (самый ранний, самый последний) (самый последний, последний) Таким образом, эта общедоступная процедура выполняет переключение между двумя комбинациями, перечисленными выше.

  Начиная с выпуска 1.10.2, , мы добавляем v18 к перечисленному определению H5F_libver_t, и библиотека поддерживает пять комбинаций, как показано ниже:
  (самая ранняя, v18) (самая ранняя, v10) (v18, v18) (v18, v10) (v10, v10) Итак, мы вводим новую общедоступную процедуру H5Fset_libver_bounds() вместо H5Fset_latest_format().
  См. также RFC: Установка границ для создания object в HDF5 1.10.0..

  с: 1.10.1
   устарел: 1.10.2  Устарел в пользу function H5Fset_libver_bounds()

  </details>

  **Реализация C:** [H5Fdeprec.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fdeprec.c&lang=ru#line-206)

  Источник: [H5Fdeprec.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fdeprec.c&lang=ru#line-173) · [H5Fpublic.h:1968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=ru#line-1968) · [Адаптер LMX: document.lm2:52210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-52210)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_1783cf5d672cd339).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fset_libver_bounds`](../../docs/core_catalog/bindings/document.lm2#L46207)

  H5Fset_libver_bounds() позволяет переключить настройку границ версии для открытого файла, связанного с `file_id.`.

  **Результат:** \herr_t

  Успех: Неотрицательный
  Неудача: отрицательная
  -------------------------------------------------------------------------

  **Форма вызова [`H5Fset_libver_bounds`](../../docs/core_catalog/bindings/document.lm2#L46207):**

  ```lm2
  document\hdf5\hdf5\H5Fset_libver_bounds(input_file_id input_low input_high)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  parameter `low` и `high` см. в описании H5Pset_libver_bounds().

  Пример H5F_examples.c libver_bounds

  -------------------------------------------------------------------------
  function: H5Fset_libver_bounds

  Цель: установить разные нижнюю и верхнюю границы, пока файл открыт.
  Эта общедоступная процедура введена вместо H5Fset_latest_format(), начиная с выпуска 1.10.2.
  . См. объяснение H5Fset_latest_format() в H5Fdeprec.c.

  с: 1.10.2

  </details>

  **Реализация C:** [H5F.c:2404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=ru#line-2404)

  Источник: [H5F.c:2391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=ru#line-2391) · [H5Fpublic.h:1488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=ru#line-1488) · [Адаптер LMX: document.lm2:46195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-46195)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_656ec2b81e9be546).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fset_mdc_config`](../../docs/core_catalog/bindings/document.lm2#L53625)

  H5AC-cache-config-t "here". H5Fset_mdc_config()  пытается настроить cache метаданных файла в соответствии с конфигурацией, указанной в `config_ptr.` H5ACpublic.h H5AC_cache_config_t_snip \click4more

  **Результат:** \herr_t

  Успех: Неотрицательный
  Неудача: отрицательная
  -------------------------------------------------------------------------

  **Форма вызова [`H5Fset_mdc_config`](../../docs/core_catalog/bindings/document.lm2#L53625):**

  ```lm2
  document\hdf5\hdf5\H5Fset_mdc_config(input_file_id input_config_ptr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5Fset_mdc_config

  Назначение: устанавливает текущую конфигурацию автоматического изменения размера cache метаданных, используя содержимое instance H5AC_cache_config_t, на который указывает config_ptr.

  с: 1.8.0

  </details>

  **Реализация C:** [H5F.c:1814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=ru#line-1814)

  Источник: [H5F.c:1802](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=ru#line-1802) · [H5Fpublic.h:1111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=ru#line-1111) · [Адаптер LMX: document.lm2:53613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53613)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_a41738113054e937).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fset_mpi_atomicity`](../../docs/core_catalog/bindings/document.lm2#L52206)

  `1` — устанавливает доступ к файлу MPI в atomic режиме. `0` — устанавливает доступ к файлу MPI в неатомарном режиме. Мотивация H5Fset_mpi_atomicity() применима только в параллельных средах, использующих ввод-вывод MPI. function является одним из инструментов, используемых для обеспечения последовательной согласованности. Это означает, что набор операций будет вести себя так, как если бы они выполнялись в последовательном порядке, соответствующем порядку программы.

  **Результат:** \herr_t

  Успех: Неотрицательный
  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5Fset_mpi_atomicity`](../../docs/core_catalog/bindings/document.lm2#L52206):**

  ```lm2
  document\hdf5\hdf5\H5Fset_mpi_atomicity(input_file_id input_flag)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  H5Fset_mpi_atomicity() устанавливает семантику согласованности MPI для доступа к данным в файле file_id.

  Если для `flag` установлено значение `1`, все операции доступа к файлам будут atomic, что гарантирует последовательную согласованность. Если для `flag` установлено значение `0`, принудительное использование atomic доступа к файлам будет отключено.

  H5Fset_mpi_atomicity() — это коллективная function, и все участвующие процессы должны передавать одинаковые значения для `file_id` и `flag.`.

  Эта function доступна только в том случае, если библиотека HDF5 настроена с поддержкой параллельного режима (\TText{HDF5_ENABLE_PARALLEL}). Это полезно только при использовании с драйвером #H5FD_MPIO (см. H5Pset_fapl_mpio()).

  H5Fset_mpi_atomicity() calls \TText{MPI_File_set_atomicity} ниже и не поддерживается, если платформа выполнения не поддерживает \TText{MPI_File_set_atomicity}. Когда он поддерживается и используется, производительность операций доступа к данным может значительно снизиться.

  В некоторых сценариях, даже если поддерживается \TText{MPI_File_set_atomicity}, установка atomic с помощью H5Fset_mpi_atomicity() и `flag`, установленного на 1, не всегда приводит к строго atomic обновлениям. Например, некоторые вызовы H5Dwrite() преобразуются в несколько вызовов {MPI_File_write_at}. Это происходит во всех случаях, когда процедура доступа к файлу высокого уровня преобразуется в несколько процедур доступа к файлам более низкого уровня.

  Следующие сценарии поднимут эту проблему:
  Доступ к несмежным файлам с использованием независимого ввода-вывода. Частичный коллективный ввод-вывод с использованием фрагментированного доступа. Коллективный ввод-вывод с использованием фильтров или когда требуется преобразование данных.

  Эта проблема возникает из-за того, что atomic MPI связана с операциями доступа к файлу MPI, а не с операциями доступа HDF5. Но пользователь обычно ищет atomic на уровне HDF5.
  Для этого приложение должно установить барьер после записи H5Dwrite(), но перед следующим чтением H5Dread(), в дополнение к вызову H5Fset_mpi_atomicity(). Барьер будет
  гарантировать, что все базовые операции записи выполняются atomic до начала операций чтения. Это обеспечивает дополнительную семантику упорядочивания и обычно приводит к желаемому поведению.

  -------------------------------------------------------------------------
  function: H5Fset_mpi_atomicity

  Цель: устанавливает режим atomic.

  внимание:
  см.: \ref_cons_semantics

  с: 1.8.9

  </details>

  **Реализация C:** [H5Fmpi.c:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fmpi.c&lang=ru#line-250)

  Источник: [H5Fmpi.c:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fmpi.c&lang=ru#line-239) · [H5Fpublic.h:1784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=ru#line-1784) · [Адаптер LMX: document.lm2:52193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-52193)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_6dcfc9f4334ee38d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fstart_mdc_logging`](../../docs/core_catalog/bindings/document.lm2#L42067)

  ------------------------------------------------------------------------- function: H5Fstart_mdc_logging

  **Результат:** Успех: Неотрицательный
  Неудача: отрицательная
  -------------------------------------------------------------------------

  **Форма вызова [`H5Fstart_mdc_logging`](../../docs/core_catalog/bindings/document.lm2#L42067):**

  ```lm2
  document\hdf5\hdf5\H5Fstart_mdc_logging(input_file_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: Запустить операции регистрации cache метаданных для файла.
  - Логирование должно быть настроено через фапл.

  </details>

  **Реализация C:** [H5F.c:2292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=ru#line-2292)

  Источник: [H5F.c:2281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=ru#line-2281) · [H5Fpublic.h:1514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=ru#line-1514) · [Адаптер LMX: document.lm2:42025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-42025)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_4391d80aec1cb003).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fstart_swmr_write`](../../docs/core_catalog/bindings/document.lm2#L42077)

  Убедитесь, что файл открыт с доступом на запись (#H5F_ACC_RDWR).

  **Результат:** Успех: Неотрицательный
  Неудача: отрицательная
  -------------------------------------------------------------------------

  **Форма вызова [`H5Fstart_swmr_write`](../../docs/core_catalog/bindings/document.lm2#L42077):**

  ```lm2
  document\hdf5\hdf5\H5Fstart_swmr_write(input_file_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Убедитесь, что файл открыт с доступом на запись (#H5F_ACC_RDWR). Убедитесь, что файл открыт в последнем format библиотеки, чтобы гарантировать использование structure данных с метаданными с контрольной суммой. Убедитесь, что файл еще не отмечен в режиме записи SWMR. Включите повторные попытки чтения метаданных с контрольной суммой, чтобы исправить возможные сбои контрольной суммы из-за чтения противоречивых метаданных в неатомарной системе. Отключите использование аккумулятора библиотеки, чтобы избежать возможных проблем с упорядочиванием в неатомарной системе. Выполните очистку buffer данных и метаданных файла, чтобы установить согласованное состояние для запуска операций записи SWMR.

  object библиотеки — это группы, dataset и зафиксированные datatype. В текущей реализации группы и dataset могут оставаться открытыми при активации режима записи SWMR, но не зафиксированные datatype. Атрибуты, прикрепленные к object, также не могут оставаться открытыми.

  -------------------------------------------------------------------------
  function: H5Fstart_swmr_write

  Цель: Включить режим записи SWMR для файла.

  1) Обновить открытые object: часть 1
  2) Очистить и сбросить аккумулятор 3) Отметить файл в режиме записи SWMR 4) Установить информацию о попытках чтения метаданных и повторных попытках 5) Отключить аккумулятор 6) Удалить все записи cache, кроме суперблока 7) Обновить открытые object (часть 2)
  8) Разблокировать файл

  Предварительные условия:

  1) Открываемый файл имеет суперблок v3
  2) Файл открывается с помощью H5F_ACC_RDWR
  3) Файл еще не помечен для записи SWMR 4) Текущая реализация для открытых object:
  --разрешить только dataset и группы без атрибутов
  --запретить именованный datatype с атрибутами или без них
  --запретить открытие атрибутов, прикрепленных к object

  Примечание. В настоящее время при включении SWMR через H5Fstart_swmr_write() разрешены только открытые группы и dataset.
  Позже реализуем другой подход -
  настройте флеш-зависимость/прокси даже для файла, открытого без SWMR, чтобы решить проблемы с открытыми object.

  с: 1.10.0

  </details>

  **Реализация C:** [H5F.c:2253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=ru#line-2253)

  Источник: [H5F.c:2218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=ru#line-2218) · [H5Fpublic.h:1383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=ru#line-1383) · [Адаптер LMX: document.lm2:42025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-42025)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_3c70323210d5de4d).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fstop_mdc_logging`](../../docs/core_catalog/bindings/document.lm2#L42085)

  ------------------------------------------------------------------------- function: H5Fstop_mdc_logging

  **Результат:** Успех: Неотрицательный
  Неудача: отрицательная
  -------------------------------------------------------------------------

  **Форма вызова [`H5Fstop_mdc_logging`](../../docs/core_catalog/bindings/document.lm2#L42085):**

  ```lm2
  document\hdf5\hdf5\H5Fstop_mdc_logging(input_file_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: Остановить операции регистрации cache метаданных для файла.
  - Не закрывает файл журнала.
  - Логирование должно быть настроено через фапл.

  </details>

  **Реализация C:** [H5F.c:2328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=ru#line-2328)

  Источник: [H5F.c:2316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=ru#line-2316) · [H5Fpublic.h:1564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=ru#line-1564) · [Адаптер LMX: document.lm2:42025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-42025)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_b8fb12453a6f20c7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Funmount`](../../docs/core_catalog/bindings/document.lm2#L47433)

  Учитывая точку монтирования, H5Funmount() отделяет файл точки монтирования от файла, смонтированного там. Эта function не закрывает ни один файл.

  **Результат:** \herr_t

  SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Форма вызова [`H5Funmount`](../../docs/core_catalog/bindings/document.lm2#L47433):**

  ```lm2
  document\hdf5\hdf5\H5Funmount(input_loc_id input_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Точкой монтирования может быть либо родительская группа, либо корневая группа смонтированного файла (обе группы имеют одинаковое имя). Если точка монтирования была открыта до монтирования, то это родительская группа; если она была открыта после монтирования, то это корневая группа дочернего элемента.

  -------------------------------------------------------------------------
  function: H5Funmount

  Цель: Учитывая точку монтирования, отсоединить файл точки монтирования от файла, смонтированного там. Не закрывайте ни один файл.

  Точкой монтирования может быть либо родительская группа, либо корневая группа смонтированного файла (обе группы имеют одинаковое имя). Если точка монтирования была открыта до монтирования, то это группа родительского элемента, но если она была открыта после монтирования, то это корневая группа дочернего элемента.

  с: 1.0.0

  </details>

  **Реализация C:** [H5F.c:1301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=ru#line-1301)

  Источник: [H5F.c:1284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=ru#line-1284) · [H5Fpublic.h:929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=ru#line-929) · [Адаптер LMX: document.lm2:47423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-47423)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_ac96a1295b377f36).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5free_memory`](../../docs/core_catalog/bindings/document.lm2#L58986)

  H5free_memory() освобождает memory, выделенную вызывающей стороной с помощью H5allocate_memory() или библиотекой HDF5 от имени вызывающей стороны.

  **Результат:** \herr_t

  SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Форма вызова [`H5free_memory`](../../docs/core_catalog/bindings/document.lm2#L58986):**

  ```lm2
  document\hdf5\hdf5\H5free_memory(input_mem)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  H5Tget_member_name() предоставляет пример memory allocation от имени вызывающего объекта: function возвращает buffer, содержащий имя member составного datatype. Ответственность за освобождение этого buffer с помощью H5free_memory() лежит на вызывающей стороне.

  -------------------------------------------------------------------------
  function: H5free_memory

  Цель: Освобождает memory, выделенную библиотекой, за освобождение которой несет ответственность пользователь.  Гарантирует, что та же библиотека, которая использовалась для memory allocation, освобождает ее.  Передача pointer NULL разрешена.

  Эта function является thread-safe и не использует lock API.

  Примечание. Эта function не использует глобальную lock thread и может выполняться одновременно.

  внимание: особенно важно использовать эту function для освобождения memory, выделенной библиотекой в ​​Windows. Стандартная библиотека C реализована в динамически подключаемых библиотеках (DLL), известных как среда выполнения C (CRT). Каждая версия Visual Studio поставляется с двумя DLL CRT (отладочная и выпускная), а выделение и освобождение за пределами границ DLL может привести к утечкам ресурсов и тонким ошибкам из-за повреждения heap.\n Используйте эту function только для освобождения memory, выделенной библиотекой HDF5.

  Как правило, использовать эту function для освобождения memory, выделенной любым другим способом, небезопасно.\n Даже при использовании этой function все равно лучше убедиться, что все компоненты приложения C созданы с использованием одной и той же версии Visual Studio и сборки (отладки или выпуска) и, таким образом, связаны с одним и тем же CRT.

  см.: H5allocate_memory(), H5resize_memory()

  начиная с: 1.8.13

  </details>

  **Реализация C:** [H5.c:1236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5.c&lang=ru#line-1236)

  Источник: [H5.c:1220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5.c&lang=ru#line-1220) · [H5public.h:802](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5public.h&lang=ru#line-802) · [Адаптер LMX: document.lm2:58978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-58978)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_056ad555201a3663).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

### Файловые драйверы

| Аргументы | Назначение и использование |
| --- | --- |
| `file_id` | Идентификатор открытого объекта HDF5. Loc_id задаёт объект, относительно которого разрешается имя; остальные идентификаторы выбирают файл, dataset, атрибут или группу напрямую. |
| `name`, `filename` | Имя объекта/атрибута или путь; src/dst и old/new различают исходное и новое имя. Имя задаётся относительно соответствующего loc_id. |
| `dxpl_id`, `fapl_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `file`, `bufs`, `count`, `offsets`, `element_sizes`, `size`, `addr`, `buf` | Объект файлового драйвера и диапазоны физического I/O. Vector-варианты получают параллельные массивы адресов, размеров и буферов с общим count. |

- [`document\hdf5\H5FDalloc`](../../docs/core_catalog/bindings/document.lm2#L56888)

  ------------------------------------------------------------------------- function: H5FDalloc

  **Результат:** Успех: адрес format новой файловой memory.

  Ошибка: неопределенный адрес HADDR_UNDEF.

  -------------------------------------------------------------------------

  **Форма вызова [`H5FDalloc`](../../docs/core_catalog/bindings/document.lm2#L56888):**

  ```lm2
  document\hdf5\hdf5\H5FDalloc(input_file input_type input_dxpl_id input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: Выделяет SIZE byte memory из FILE. memory будет использоваться в соответствии с class распределения TYPE. Сначала мы пытаемся удовлетворить запрос одного из свободных списков, согласно карте свободного списка, предоставленной драйвером. array списка свободных мест имеет одну запись для каждого type запроса, и значение этого элемента array может быть одним из четырех вариантов:

  Это может быть константа H5FD_MEM_DEFAULT (или ноль), указывающая, что используется сопоставление идентификаторов. Другими словами, type запроса сопоставляется со своим собственным свободным списком.

  Это может быть сам type запроса, который имеет тот же эффект, что и значение H5FD_MEM_DEFAULT, указанное выше.

  Это может быть ID для другого type запроса, который указывает, что вместо этого следует использовать список свободных мест для указанного type.

  Это может быть константа H5FD_MEM_NOLIST, что означает, что для этого type запроса не следует использовать список свободных мест.

  Если запрос не может быть удовлетворен из свободного списка, то либо вызывается callback драйвера 'alloc' (если он был предоставлен), либо расширяется маркер конца адреса. callback 'alloc' всегда вызывается с теми же argument, что и H5FDalloc().

  </details>

  **Реализация C:** [H5FD.c:1277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=ru#line-1277)

  Источник: [H5FD.c:1240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=ru#line-1240) · [H5FDdevelop.h:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDdevelop.h&lang=ru#line-378) · [Адаптер LMX: document.lm2:56873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-56873)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_8d72f55d46fa088f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5FDclose`](../../docs/core_catalog/bindings/document.lm2#L59027)

  ------------------------------------------------------------------------- function: H5FDclose

  **Результат:** Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5FDclose`](../../docs/core_catalog/bindings/document.lm2#L59027):**

  ```lm2
  document\hdf5\hdf5\H5FDclose(input_file)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: Закрывает файл, вызывая callback драйвера 'close', который должен освободить все личные данные драйвера и структуру файла.
  Обратите внимание, что общедоступная часть файловой структуры (часть H5FD_t) будет равна нулю во время callback закрытия драйвера, как и во время callback 'open'.

  </details>

  **Реализация C:** [H5FD.c:1023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=ru#line-1023)

  Источник: [H5FD.c:1009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=ru#line-1009) · [H5FDdevelop.h:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDdevelop.h&lang=ru#line-375) · [Адаптер LMX: document.lm2:59019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-59019)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_89439e4e14e4e91a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5FDcmp`](../../docs/core_catalog/bindings/document.lm2#L59081)

  ------------------------------------------------------------------------- function: H5FDcmp

  **Результат:** Успех: значение типа strcmp().

  Неудача: Никогда не должна потерпеть неудачу. Если оба file handle недействительны, они сравниваются равными. Если один file handle недействителен, он сравнивается меньше, чем другой.  Если оба файла принадлежат одному и тому же драйверу и драйвер не обеспечивает callback сравнения, сравниваются сами pointer файлов.

  -------------------------------------------------------------------------

  **Форма вызова [`H5FDcmp`](../../docs/core_catalog/bindings/document.lm2#L59081):**

  ```lm2
  document\hdf5\hdf5\H5FDcmp(input_f1 input_f2)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: сравнить ключи двух файлов с помощью callback драйвера файла, если файлы принадлежат одному и тому же драйверу, в противном случае отсортировать файлы по значению pointer class драйвера.

  </details>

  **Реализация C:** [H5FD.c:1106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=ru#line-1106)

  Источник: [H5FD.c:1086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=ru#line-1086) · [H5FDdevelop.h:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDdevelop.h&lang=ru#line-376) · [Адаптер LMX: document.lm2:59069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-59069)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_73579fbfae4b5cb4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5FDctl`](../../docs/core_catalog/bindings/document.lm2#L57187)

  ------------------------------------------------------------------------- function: H5FDctl

  **Результат:** Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5FDctl`](../../docs/core_catalog/bindings/document.lm2#L57187):**

  ```lm2
  document\hdf5\hdf5\H5FDctl(input_file input_op_code input_flags input_input input_output)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: выполнить операцию CTL.

  Желаемая операция определяется parameter op_code.

  parameter flags управляет управлением op_codes, которые неизвестны callback.

  Входные и выходные parameter позволяют использовать специфический ввод и вывод op_code.

  </details>

  **Реализация C:** [H5FD.c:2722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=ru#line-2722)

  Источник: [H5FD.c:2703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=ru#line-2703) · [H5FDdevelop.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDdevelop.h&lang=ru#line-415) · [Адаптер LMX: document.lm2:57171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-57171)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_c4480abfd5fdf4fc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5FDdelete`](../../docs/core_catalog/bindings/document.lm2#L45580)

  ------------------------------------------------------------------------- function: H5FDdelete

  **Результат:** Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5FDdelete`](../../docs/core_catalog/bindings/document.lm2#L45580):**

  ```lm2
  document\hdf5\hdf5\H5FDdelete(input_name input_fapl_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: Удаляет файл

  </details>

  **Реализация C:** [H5FD.c:3022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=ru#line-3022)

  Источник: [H5FD.c:3012](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=ru#line-3012) · [H5FDdevelop.h:414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDdevelop.h&lang=ru#line-414) · [Адаптер LMX: document.lm2:45570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-45570)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_236b9e2e48942316).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5FDdriver_query`](../../docs/core_catalog/bindings/document.lm2#L55333)

  Запрашивает драйвер виртуального файла (VFD) для получения flag функций. Требуется VFD hid_t , чтобы его можно было использовать до открытия файла. Например, это можно использовать для проверки того, поддерживает ли VFD SWMR.

  **Результат:** \herr_t

  **Форма вызова [`H5FDdriver_query`](../../docs/core_catalog/bindings/document.lm2#L55333):**

  ```lm2
  document\hdf5\hdf5\H5FDdriver_query(input_driver_id input_flags)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Полученные здесь flag относятся только к базовому драйверу и не учитывают никаких параметров конфигурации (например, установленных с помощью вызова fapl).

  с: 1.10.2

  </details>

  **Реализация C:** [H5FD.c:2991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=ru#line-2991)

  Источник: [H5FDpublic.h:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDpublic.h&lang=ru#line-424) · [Адаптер LMX: document.lm2:55323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55323) · [H5FDpublic.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDpublic.h&lang=ru#line-444) · [Адаптер LMX: document.lm2:55323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55323)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_22058ec1ade45192).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5FDflush`](../../docs/core_catalog/bindings/document.lm2#L57079)

  ------------------------------------------------------------------------- function: H5FDflush

  **Результат:** Неотрицательный при успехе/Отрицательный при failureL

  -------------------------------------------------------------------------

  **Форма вызова [`H5FDflush`](../../docs/core_catalog/bindings/document.lm2#L57079):**

  ```lm2
  document\hdf5\hdf5\H5FDflush(input_file input_dxpl_id input_closing)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: уведомить драйвер о необходимости очистки всех кэшированных данных.  Если у драйвера нет method очистки, ничего не происходит.

  </details>

  **Реализация C:** [H5FD.c:2434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=ru#line-2434)

  Источник: [H5FD.c:2423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=ru#line-2423) · [H5FDdevelop.h:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDdevelop.h&lang=ru#line-410) · [Адаптер LMX: document.lm2:57067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-57067)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_048870132a5527bd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5FDfree`](../../docs/core_catalog/bindings/document.lm2#L56821)

  ------------------------------------------------------------------------- function: H5FDfree

  **Результат:** Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5FDfree`](../../docs/core_catalog/bindings/document.lm2#L56821):**

  ```lm2
  document\hdf5\hdf5\H5FDfree(input_file input_type input_dxpl_id input_addr input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: Освобождает address format, начинающиеся с ADDR и продолжающиеся до SIZE byte в файле FILE. type освобождаемого пространства определяется параметром TYPE, который отображается в список свободных мест, как описано выше для function H5FDalloc().  Если запрос не сопоставляется со списком свободных, то либо вызывается callback приложения 'free' (если он определен), либо происходит утечка memory.

  </details>

  **Реализация C:** [H5FD.c:1326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=ru#line-1326)

  Источник: [H5FD.c:1311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=ru#line-1311) · [H5FDdevelop.h:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDdevelop.h&lang=ru#line-379) · [Адаптер LMX: document.lm2:56804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-56804)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_f85278d81a2f60b7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5FDget_eoa`](../../docs/core_catalog/bindings/document.lm2#L56771)

  ------------------------------------------------------------------------- function: H5FDget_eoa

  **Результат:** Успех: первый byte после выделенной memory.
  Ошибка: HADDR_UNDEF

  -------------------------------------------------------------------------

  **Форма вызова [`H5FDget_eoa`](../../docs/core_catalog/bindings/document.lm2#L56771):**

  ```lm2
  document\hdf5\hdf5\H5FDget_eoa(input_file input_type)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Назначение: Возвращает адрес первого byte после последней выделенной memory в файле.

  </details>

  **Реализация C:** [H5FD.c:1368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=ru#line-1368)

  Источник: [H5FD.c:1356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=ru#line-1356) · [H5FDdevelop.h:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDdevelop.h&lang=ru#line-380) · [Адаптер LMX: document.lm2:56760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-56760)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_ced0e1a0ed05cfe4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5FDget_eof`](../../docs/core_catalog/bindings/document.lm2#L56781)

  ------------------------------------------------------------------------- function: H5FDget_eof

  **Результат:** Успех: адрес EOF.

  Ошибка: HADDR_UNDEF.

  -------------------------------------------------------------------------

  **Форма вызова [`H5FDget_eof`](../../docs/core_catalog/bindings/document.lm2#L56781):**

  ```lm2
  document\hdf5\hdf5\H5FDget_eof(input_file input_type)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Назначение: Возвращает адрес конца файла, который является большим из адреса конца format и фактического маркера EOF. Эта function вызывается после открытия существующего файла, чтобы библиотека могла узнать истинный размер базового файла и определить, были ли усечены данные hdf5.

  Он также используется при первом открытии файла, чтобы узнать, пуст он или нет.

  Драйверу разрешено возвращать максимальный адрес для размера файла, если файл не пуст.

  </details>

  **Реализация C:** [H5FD.c:1462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=ru#line-1462)

  Источник: [H5FD.c:1440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=ru#line-1440) · [H5FDdevelop.h:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDdevelop.h&lang=ru#line-382) · [Адаптер LMX: document.lm2:56760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-56760)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_c6edc12effab3793).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5FDget_vfd_handle`](../../docs/core_catalog/bindings/document.lm2#L57103)

  **Форма вызова [`H5FDget_vfd_handle`](../../docs/core_catalog/bindings/document.lm2#L57103):**

  ```lm2
  document\hdf5\hdf5\H5FDget_vfd_handle(input_file input_fapl input_file_handle)
  ```

  **Реализация C:** [H5FD.c:2842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=ru#line-2842)

  Источник: [H5FDdevelop.h:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDdevelop.h&lang=ru#line-383) · [Адаптер LMX: document.lm2:57094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-57094)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_d9ae5c7b7af512ca).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5FDis_driver_registered_by_name`](../../docs/core_catalog/bindings/document.lm2#L41436)

  ------------------------------------------------------------------------- function: H5FDis_driver_registered_by_name

  **Результат:** >0, если VFD с таким именем зарегистрирован 0, если VFD с таким именем не зарегистрирован <0 при ошибках

  -------------------------------------------------------------------------

  **Форма вызова [`H5FDis_driver_registered_by_name`](../../docs/core_catalog/bindings/document.lm2#L41436):**

  ```lm2
  document\hdf5\hdf5\H5FDis_driver_registered_by_name(input_driver_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: Проверяет, зарегистрирован ли class VFD в соответствии с указанным именем драйвера.

  </details>

  **Реализация C:** [H5FD.c:435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=ru#line-435)

  Источник: [H5FD.c:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=ru#line-422) · [H5FDdevelop.h:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDdevelop.h&lang=ru#line-371) · [Адаптер LMX: document.lm2:41427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-41427)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_8855a0a3fa85d7c4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5FDis_driver_registered_by_value`](../../docs/core_catalog/bindings/document.lm2#L40003)

  ------------------------------------------------------------------------- function: H5FDis_driver_registered_by_value

  **Результат:** >0, если VFD с таким значением был зарегистрирован 0, если VFD с этим значением не был зарегистрирован <0 при ошибках

  -------------------------------------------------------------------------

  **Форма вызова [`H5FDis_driver_registered_by_value`](../../docs/core_catalog/bindings/document.lm2#L40003):**

  ```lm2
  document\hdf5\hdf5\H5FDis_driver_registered_by_value(input_driver_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: Проверяет, зарегистрирован ли class VFD в соответствии с предоставленным значением драйвера (ID).

  </details>

  **Реализация C:** [H5FD.c:462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=ru#line-462)

  Источник: [H5FD.c:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=ru#line-449) · [H5FDdevelop.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDdevelop.h&lang=ru#line-372) · [Адаптер LMX: document.lm2:39994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-39994)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_43746ce6bc63729f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5FDlock`](../../docs/core_catalog/bindings/document.lm2#L57166)

  ------------------------------------------------------------------------- function: H5FDlock

  **Результат:** Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5FDlock`](../../docs/core_catalog/bindings/document.lm2#L57166):**

  ```lm2
  document\hdf5\hdf5\H5FDlock(input_file input_rw)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: Установить lock файла

  </details>

  **Реализация C:** [H5FD.c:2581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=ru#line-2581)

  Источник: [H5FD.c:2571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=ru#line-2571) · [H5FDdevelop.h:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDdevelop.h&lang=ru#line-412) · [Адаптер LMX: document.lm2:57156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-57156)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_2bba198e8043c43f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5FDonion_get_revision_count`](../../docs/core_catalog/bindings/document.lm2#L45634)

  -------------------------------------------------------------------------- H5FDonion_get_revision_count() возвращает количество ревизий лукового файла. Он принимает имя файла и список свойств доступа к файлу, установленный для драйвера onion VFD.

  **Результат:** \herr_t

  **Форма вызова [`H5FDonion_get_revision_count`](../../docs/core_catalog/bindings/document.lm2#L45634):**

  ```lm2
  document\hdf5\hdf5\H5FDonion_get_revision_count(input_filename input_fapl_id input_revision_count)
  ```

  <a id="worked-capi_9c739aa2e1a64c96"></a>
  **Пример на LMX · `H5FDonion_get_revision_count`**

  Проверим ответ HDF5 после `H5FDonion_get_revision_count`.

  ```lm2
  document\hdf5\hdf5\herr_t: status := document\hdf5\hdf5\H5FDonion_get_revision_count(filename fapl_id revision_count)
  int: failed := status < 0
  ```

  Отрицательный результат означает ошибку. Нулевой и положительный коды эту проверку проходят.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: 1.14.0

  </details>

  **Реализация C:** [H5FDonion.c:1651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDonion.c&lang=ru#line-1651)

  Источник: [H5FDonion.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDonion.h&lang=ru#line-163) · [Адаптер LMX: document.lm2:45621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-45621) · [H5FDonion.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDonion.h&lang=ru#line-182) · [Адаптер LMX: document.lm2:45621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-45621)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_9c739aa2e1a64c96).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5FDopen`](../../docs/core_catalog/bindings/document.lm2#L45702)

  ------------------------------------------------------------------------- function: H5FDopen

  **Результат:** Успех: pointer на новую структуру файлового драйвера.

  Ошибка: NULL

  -------------------------------------------------------------------------

  **Форма вызова [`H5FDopen`](../../docs/core_catalog/bindings/document.lm2#L45702):**

  ```lm2
  document\hdf5\hdf5\H5FDopen(input_name input_flags input_fapl_id input_maxaddr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: Открывает файл с именем NAME для type доступа, описанных битовым вектором FLAGS, в соответствии со списком свойств доступа к файлу FAPL_ID (который может быть константой H5P_DEFAULT). Файл должен обрабатывать address format в диапазоне [0,
  MAXADDR] (, если MAXADDR является неопределенным address, то вызывающую программу не волнует диапазон address).

  Возможные значения bit FLAGS:

  H5F_ACC_RDWR: откройте файл для доступа на чтение и запись. Если этот bit не установлен, откройте файл read-only. Разрешается открывать файл для доступа на чтение и запись, когда библиотека запрашивает только доступ на чтение (библиотека никогда не будет пытаться записать файл, который она открыла только с доступом на чтение).

  H5F_ACC_CREATE: Создайте файл, если он еще не существует.
  Однако см. H5F_ACC_EXCL ниже.

  H5F_ACC_TRUNC: Усечь файл, если он уже существует. Это эквивалентно удалению файла и последующему созданию нового пустого файла.

  H5F_ACC_EXCL: при использовании с H5F_ACC_CREATE, если файл уже существует, открытие должно завершиться неудачей.
  Обратите внимание, что это не поддерживается/не работает с некоторыми файловыми драйверами (например, sec2 через nfs) и будет содержать race condition при использовании для блокировки файлов.

  MAXADDR — это максимальный address, который будет запрошен библиотекой во время операции выделения. Обычно это то же значение, что и field MAXADDR structure class, но оно может быть меньше, если драйвер используется под каким-то другим драйвером.

  Обратите внимание: когда callback драйвера 'open' получает управление, общедоступная часть файловой structure (часть H5FD_t) будет неполной и будет заполнена после возврата callback.

  </details>

  **Реализация C:** [H5FD.c:848](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=ru#line-848)

  Источник: [H5FD.c:797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=ru#line-797) · [H5FDdevelop.h:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDdevelop.h&lang=ru#line-374) · [Адаптер LMX: document.lm2:45688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-45688)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_46ea8d48865d8beb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5FDquery`](../../docs/core_catalog/bindings/document.lm2#L58563)

  **Форма вызова [`H5FDquery`](../../docs/core_catalog/bindings/document.lm2#L58563):**

  ```lm2
  document\hdf5\hdf5\H5FDquery(input_f input_flags)
  ```

  **Реализация C:** [H5FD.c:1179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=ru#line-1179)

  Источник: [H5FDdevelop.h:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDdevelop.h&lang=ru#line-377) · [Адаптер LMX: document.lm2:58556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-58556)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_883daabd2fdc78ad).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5FDread`](../../docs/core_catalog/bindings/document.lm2#L56868)

  **Форма вызова [`H5FDread`](../../docs/core_catalog/bindings/document.lm2#L56868):**

  ```lm2
  document\hdf5\hdf5\H5FDread(input_file input_type input_dxpl_id input_addr input_size input_buf)
  ```

  **Реализация C:** [H5FD.c:1618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=ru#line-1618)

  Источник: [H5FDdevelop.h:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDdevelop.h&lang=ru#line-384) · [Адаптер LMX: document.lm2:56851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-56851)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_e78ecf989b7b253a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5FDread_from_selection`](../../docs/core_catalog/bindings/document.lm2#L57014)

  ------------------------------------------------------------------------- Цель: Это похоже на H5FDread_selection(), за исключением, указанным ниже.

  **Результат:** Успех: SUCCEED Все операции чтения завершились успешно, и результаты были записаны в предоставленные buffer.

  Ошибка: FAIL Содержимое предоставленных buffer не определено.

  -------------------------------------------------------------------------

  **Форма вызова [`H5FDread_from_selection`](../../docs/core_catalog/bindings/document.lm2#L57014):**

  ```lm2
  document\hdf5\hdf5\H5FDread_from_selection(input_file input_type input_dxpl_id input_count input_mem_space_ids input_file_space_ids input_offsets input_element_sizes input_bufs)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Выполните чтение счетчика из указанного файла в местах, выбранных в dataspace array file_spaces, причем каждое из этих dataspace начинается с адреса файла, указанного соответствующим элементом array offset, и с размером каждого элемента в dataspace, заданным соответствующим элементом array element_sizes.  type memory, предоставляемый type, одинаков для всех вариантов выбора.  Считанные данные возвращаются в местоположения, выбранные в dataspace array mem_spaces, в buffer, предусмотренных в соответствующих элементах array bufs.

  Если i > 0 и element_sizes[i] == 0, предположим, что element_sizes[n] = element_sizes[i-1] для всех n >= i и < count.

  Примечание:
  Он будет пропускать вызовы выбора и векторного чтения независимо от того, поддерживает ли базовый VFD выбор и векторное чтение или нет.

  Он преобразует чтение выделенного фрагмента в серию вызовов скалярного чтения.

  Все чтения выполняются в соответствии со списком свойств передачи данных dxpl_id (который может быть константой H5P_DEFAULT).

  </details>

  **Реализация C:** [H5FD.c:2273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=ru#line-2273)

  Источник: [H5FD.c:2232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=ru#line-2232) · [H5FDdevelop.h:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDdevelop.h&lang=ru#line-404) · [Адаптер LMX: document.lm2:56983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-56983)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_592c8ef2157c1ea5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5FDread_selection`](../../docs/core_catalog/bindings/document.lm2#L57044)

  **Форма вызова [`H5FDread_selection`](../../docs/core_catalog/bindings/document.lm2#L57044):**

  ```lm2
  document\hdf5\hdf5\H5FDread_selection(input_file input_type input_dxpl_id input_count input_mem_spaces input_file_spaces input_offsets input_element_sizes input_bufs)
  ```

  **Реализация C:** [H5FD.c:1884](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=ru#line-1884)

  Источник: [H5FDdevelop.h:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDdevelop.h&lang=ru#line-392) · [Адаптер LMX: document.lm2:57018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-57018)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_9acd78d64188d345).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5FDread_vector`](../../docs/core_catalog/bindings/document.lm2#L57127)

  **Форма вызова [`H5FDread_vector`](../../docs/core_catalog/bindings/document.lm2#L57127):**

  ```lm2
  document\hdf5\hdf5\H5FDread_vector(input_file input_dxpl_id input_count input_types input_addrs input_sizes input_bufs)
  ```

  **Реализация C:** [H5FD.c:1717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=ru#line-1717)

  Источник: [H5FDdevelop.h:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDdevelop.h&lang=ru#line-388) · [Адаптер LMX: document.lm2:57108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-57108)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_910504f3e5520467).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5FDread_vector_from_selection`](../../docs/core_catalog/bindings/document.lm2#L57062)

  **Форма вызова [`H5FDread_vector_from_selection`](../../docs/core_catalog/bindings/document.lm2#L57062):**

  ```lm2
  document\hdf5\hdf5\H5FDread_vector_from_selection(input_file input_type input_dxpl_id input_count input_mem_spaces input_file_spaces input_offsets input_element_sizes input_bufs)
  ```

  **Реализация C:** [H5FD.c:2080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=ru#line-2080)

  Источник: [H5FDdevelop.h:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDdevelop.h&lang=ru#line-398) · [Адаптер LMX: document.lm2:57018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-57018)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_6ab947ea5525b738).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5FDregister`](../../docs/core_catalog/bindings/document.lm2#L59064)

  ------------------------------------------------------------------------- function: H5FDregister

  **Результат:** Успех: файл драйвера ID, который действителен до тех пор, пока библиотека не будет закрыта или регистрация драйвера не будет отменена.

  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5FDregister`](../../docs/core_catalog/bindings/document.lm2#L59064):**

  ```lm2
  document\hdf5\hdf5\H5FDregister(input_cls)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: Регистрирует новый файловый драйвер как member class виртуального файлового драйвера.  Определенные field структуры class являются обязательными, и это проверяется здесь, поэтому их не нужно проверять каждый раз при доступе к field.

  </details>

  **Реализация C:** [H5FD.c:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=ru#line-334)

  Источник: [H5FD.c:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=ru#line-317) · [H5FDdevelop.h:370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDdevelop.h&lang=ru#line-370) · [Адаптер LMX: document.lm2:59055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-59055)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_db2f14d7e345ba5f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5FDset_eoa`](../../docs/core_catalog/bindings/document.lm2#L56799)

  ------------------------------------------------------------------------- function: H5FDset_eoa

  **Результат:** Успех: Неотрицательный
  Неудача: отрицательная, без побочных эффектов.

  -------------------------------------------------------------------------

  **Форма вызова [`H5FDset_eoa`](../../docs/core_catalog/bindings/document.lm2#L56799):**

  ```lm2
  document\hdf5\hdf5\H5FDset_eoa(input_file input_type input_eoa)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: установить маркер конца адреса файла. ADDR — это адрес первого byte после последнего выделенного byte файла. Эта function вызывается из двух мест:

  Он вызывается после открытия существующего файла, чтобы в "allocate" было достаточно места для чтения суперблока, а затем в "allocate" для всего файла hdf5 на основе содержимого суперблока.

  Он вызывается во время выделения файловой memory, если запрос на выделение не может быть удовлетворен из списка свободных и драйвер не предоставил callback выделения.

  </details>

  **Реализация C:** [H5FD.c:1415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=ru#line-1415)

  Источник: [H5FD.c:1393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=ru#line-1393) · [H5FDdevelop.h:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDdevelop.h&lang=ru#line-381) · [Адаптер LMX: document.lm2:56786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-56786)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_b72f079d62fd78ef).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5FDsubfiling_get_file_mapping`](../../docs/core_catalog/bindings/document.lm2#L54589)

  H5FDsubfiling_get_file_mapping() извлекает имена всех физических подфайлов, которые вместе составляют логический файл HDF5, используя драйвер виртуального файла подфайла (VFD). Подфайл VFD распределяет данные файла по нескольким подфайлам для повышения производительности параллельного ввода-вывода, особенно в системах, где операции с метаданными могут стать узким местом.

  **Результат:** \herr_t

  **Пример из документации:**

  ```c
  for (size_t i = 0; i < len; i++) {
      H5free_memory(filenames[i]);
  }
  H5free_memory(filenames);
  ```

  **Форма вызова [`H5FDsubfiling_get_file_mapping`](../../docs/core_catalog/bindings/document.lm2#L54589):**

  ```lm2
  document\hdf5\hdf5\H5FDsubfiling_get_file_mapping(input_file_id input_filenames input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function возвращает array имен подфайлов, соответствующих физическим файлам, хранящимся в файловой системе. Каждый ранг MPI может отвечать за разные субфайлы, и эта function обеспечивает видимость того, какие субфайлы связаны с вызывающим рангом.

  **Типичные случаи использования:**
  – **Управление файлами**: понимание структуры физического storage для резервного копирования и архивирования.
  - **Анализ производительности**: выявление закономерностей распределения подфайлов.
  - **Объединение файлов**: предоставление списков подфайлов таким инструментам, как h5fuse, для повторного объединения файлов.
  - **Отладка**: устранение неполадок конфигурации подфайлов и шаблонов ввода-вывода.
  - **Оптимизация storage**: анализ размеров и распределения подфайлов.

  **Управление memory**: вызывающая сторона должна вызвать H5free_memory() для каждой string в array имен файлов, а затем вызвать H5free_memory() для самого array `filenames`:

  **Требование VFD**: эта function работает только с файлами, использующими подпапку VFD.
  Вызов его для файлов, использующих другие VFD, приведет к ошибке. Эта function не будет доступна, если поддержка подфайла VFD недоступна или отключена.

  **context MPI**: function возвращает подфайлы, связанные с вызывающим рангом MPI.
  Разные ранги могут получать разные списки подфайлов в зависимости от конфигурации подфайлов и назначения концентратора ввода-вывода (IOC).

  Пример

  примечание:
  примечание:
  примечание:
  примечание:
  предупреждение:
  см.: H5Pset_fapl_subfiling()
  см.: H5Pget_fapl_subfiling()
  см.: H5free_memory()

  с: 2.0.0

  </details>

  **Реализация C:** [H5FDsubfiling.c:568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDsubfiling%2FH5FDsubfiling.c&lang=ru#line-568)

  Источник: [H5FDsubfiling.h:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDsubfiling%2FH5FDsubfiling.h&lang=ru#line-420) · [Адаптер LMX: document.lm2:54574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-54574) · [H5FDsubfiling.h:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDsubfiling%2FH5FDsubfiling.h&lang=ru#line-515) · [Адаптер LMX: document.lm2:54574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-54574)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_326f1b882268d986).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5FDtruncate`](../../docs/core_catalog/bindings/document.lm2#L57089)

  ------------------------------------------------------------------------- function: H5FDtruncate

  **Результат:** Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5FDtruncate`](../../docs/core_catalog/bindings/document.lm2#L57089):**

  ```lm2
  document\hdf5\hdf5\H5FDtruncate(input_file input_dxpl_id input_closing)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: уведомить драйвер об усечении файла до выделенного размера.

  </details>

  **Реализация C:** [H5FD.c:2508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=ru#line-2508)

  Источник: [H5FD.c:2498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=ru#line-2498) · [H5FDdevelop.h:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDdevelop.h&lang=ru#line-411) · [Адаптер LMX: document.lm2:57067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-57067)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_057798cd6caf3c27).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5FDunlock`](../../docs/core_catalog/bindings/document.lm2#L59035)

  ------------------------------------------------------------------------- function: H5FDunlock

  **Результат:** Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5FDunlock`](../../docs/core_catalog/bindings/document.lm2#L59035):**

  ```lm2
  document\hdf5\hdf5\H5FDunlock(input_file)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: снять lock файла

  </details>

  **Реализация C:** [H5FD.c:2647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=ru#line-2647)

  Источник: [H5FD.c:2637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=ru#line-2637) · [H5FDdevelop.h:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDdevelop.h&lang=ru#line-413) · [Адаптер LMX: document.lm2:59019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-59019)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_a21d64def91eb1fc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5FDunregister`](../../docs/core_catalog/bindings/document.lm2#L41763)

  ------------------------------------------------------------------------- function: H5FDunregister

  **Результат:** SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Форма вызова [`H5FDunregister`](../../docs/core_catalog/bindings/document.lm2#L41763):**

  ```lm2
  document\hdf5\hdf5\H5FDunregister(input_driver_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: Удалить драйвер ID из библиотеки. Это никоим образом не влияет на списки свойств доступа к файлам, которые были определены для использования этого драйвера, или файлы, которые уже открыты под этим драйвером.

  </details>

  **Реализация C:** [H5FD.c:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=ru#line-489)

  Источник: [H5FD.c:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=ru#line-476) · [H5FDdevelop.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDdevelop.h&lang=ru#line-373) · [Адаптер LMX: document.lm2:41756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-41756)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_e6173d185b0b6991).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5FDwrite`](../../docs/core_catalog/bindings/document.lm2#L56846)

  ------------------------------------------------------------------------- function: H5FDwrite

  **Результат:** Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5FDwrite`](../../docs/core_catalog/bindings/document.lm2#L56846):**

  ```lm2
  document\hdf5\hdf5\H5FDwrite(input_file input_type input_dxpl_id input_addr input_size input_buf)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: Записывает byte SIZE в FILE, начиная с адреса ADDR, в соответствии со списком свойств передачи данных DXPL_ID (который может быть константой H5P_DEFAULT). byte для записи берутся из buffer BUF.

  </details>

  **Реализация C:** [H5FD.c:1663](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=ru#line-1663)

  Источник: [H5FD.c:1650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=ru#line-1650) · [H5FDdevelop.h:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDdevelop.h&lang=ru#line-386) · [Адаптер LMX: document.lm2:56826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-56826)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_7f520bd8a62d2c30).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5FDwrite_from_selection`](../../docs/core_catalog/bindings/document.lm2#L56923)

  ------------------------------------------------------------------------- Цель: Это похоже на H5FDwrite_selection(), за исключением, указанным ниже.

  **Результат:** Успех: SUCCEED Все записи завершились успешно.

  Ошибка: FAIL Ошибка одной или нескольких операций записи.

  -------------------------------------------------------------------------

  **Форма вызова [`H5FDwrite_from_selection`](../../docs/core_catalog/bindings/document.lm2#L56923):**

  ```lm2
  document\hdf5\hdf5\H5FDwrite_from_selection(input_file input_type input_dxpl_id input_count input_mem_space_ids input_file_space_ids input_offsets input_element_sizes input_bufs)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Выполните подсчет записей в указанный файл в местах, выбранных в dataspace array file_spaces, причем каждое из этих dataspace начинается с адреса файла, указанного соответствующим элементом array offset, и с размером каждого элемента в dataspace, заданным соответствующим элементом array element_sizes.  type memory, предоставляемый type, одинаков для всех вариантов выбора.  Запись данных осуществляется из мест, выбранных в dataspace array mem_spaces, внутри buffer, предусмотренных в соответствующих элементах array bufs.

  Если i > 0 и element_sizes[i] == 0, предположим, что element_sizes[n] = element_sizes[i-1] для всех n >= i и < count.

  Примечание:
  Он будет пропускать вызовы выбора и векторной записи независимо от того, поддерживает ли базовый VFD выбор и векторную запись или нет.

  Он преобразует выбранную запись в серию скалярных вызовов записи.

  Все записи выполняются в соответствии со списком свойств передачи данных dxpl_id (который может быть константой H5P_DEFAULT).

  </details>

  **Реализация C:** [H5FD.c:2367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=ru#line-2367)

  Источник: [H5FD.c:2328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=ru#line-2328) · [H5FDdevelop.h:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDdevelop.h&lang=ru#line-407) · [Адаптер LMX: document.lm2:56893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-56893)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_08ef8ad352e33f12).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5FDwrite_selection`](../../docs/core_catalog/bindings/document.lm2#L56956)

  ------------------------------------------------------------------------- function: H5FDwrite_selection

  **Результат:** Успех: SUCCEED Все записи завершились успешно.

  Ошибка: FAIL Ошибка одной или нескольких операций записи.

  -------------------------------------------------------------------------

  **Форма вызова [`H5FDwrite_selection`](../../docs/core_catalog/bindings/document.lm2#L56956):**

  ```lm2
  document\hdf5\hdf5\H5FDwrite_selection(input_file input_type input_dxpl_id input_count input_mem_spaces input_file_spaces input_offsets input_element_sizes input_bufs)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: выполнить подсчет записей в указанный файл в местах, выбранных в dataspace array file_spaces, причем каждое из этих dataspace начинается с адреса файла, указанного соответствующим элементом array offset, и с размером каждого элемента в dataspace, заданным соответствующим элементом array element_sizes.  type memory, предоставляемый type, одинаков для всех вариантов выбора.  Запись данных осуществляется из мест, выбранных в dataspace array mem_spaces, внутри buffer, предусмотренных в соответствующих элементах array bufs.

  Если i > 0 и element_sizes[i] == 0, предположим, что element_sizes[n] = element_sizes[i-1] для всех n >= i и < count.

  Если базовый VFD поддерживает запись выбора, передайте вызов напрямую.

  Если это не так, преобразуйте выделенную запись в последовательность отдельных записей.

  Все записи выполняются в соответствии со списком свойств передачи данных dxpl_id (который может быть константой H5P_DEFAULT).

  </details>

  **Реализация C:** [H5FD.c:1979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=ru#line-1979)

  Источник: [H5FD.c:1942](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=ru#line-1942) · [H5FDdevelop.h:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDdevelop.h&lang=ru#line-395) · [Адаптер LMX: document.lm2:56927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-56927)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_a7cad08330af53f8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5FDwrite_vector`](../../docs/core_catalog/bindings/document.lm2#L57151)

  **Форма вызова [`H5FDwrite_vector`](../../docs/core_catalog/bindings/document.lm2#L57151):**

  ```lm2
  document\hdf5\hdf5\H5FDwrite_vector(input_file input_dxpl_id input_count input_types input_addrs input_sizes input_bufs)
  ```

  **Реализация C:** [H5FD.c:1792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=ru#line-1792)

  Источник: [H5FDdevelop.h:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDdevelop.h&lang=ru#line-390) · [Адаптер LMX: document.lm2:57132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-57132)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_8e999d714d25a40b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5FDwrite_vector_from_selection`](../../docs/core_catalog/bindings/document.lm2#L56978)

  ------------------------------------------------------------------------- Цель: Это похоже на H5FDwrite_selection(), за исключением, указанным ниже.

  **Результат:** Успех: SUCCEED Все записи завершились успешно.

  Ошибка: FAIL Ошибка одной или нескольких операций записи.

  -------------------------------------------------------------------------

  **Форма вызова [`H5FDwrite_vector_from_selection`](../../docs/core_catalog/bindings/document.lm2#L56978):**

  ```lm2
  document\hdf5\hdf5\H5FDwrite_vector_from_selection(input_file input_type input_dxpl_id input_count input_mem_spaces input_file_spaces input_offsets input_element_sizes input_bufs)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Выполните подсчет записей в указанный файл в местах, выбранных в dataspace array file_spaces, причем каждое из этих dataspace начинается с адреса файла, указанного соответствующим элементом array offset, и с размером каждого элемента в dataspace, заданным соответствующим элементом array element_sizes.  type memory, предоставляемый type, одинаков для всех вариантов выбора.  Запись данных осуществляется из мест, выбранных в dataspace array mem_spaces, внутри buffer, предусмотренных в соответствующих элементах array bufs.

  Если i > 0 и element_sizes[i] == 0, предположим, что element_sizes[n] = element_sizes[i-1] для всех n >= i и < count.

  Примечание:
  Он пропустит вызов записи выбора, независимо от того, поддерживает ли базовый VFD запись выбора или нет.

  Он преобразует запись выбора в вызов векторной записи, если поддерживается векторная запись, или в серию вызовов скалярной записи в противном случае.

  Все записи выполняются в соответствии со списком свойств передачи данных dxpl_id (который может быть константой H5P_DEFAULT).

  </details>

  **Реализация C:** [H5FD.c:2176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=ru#line-2176)

  Источник: [H5FD.c:2136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FD.c&lang=ru#line-2136) · [H5FDdevelop.h:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5FDdevelop.h&lang=ru#line-401) · [Адаптер LMX: document.lm2:56927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-56927)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_e78c44f68bfae609).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5Fdelete`](../../docs/core_catalog/bindings/document.lm2#L45566)

  H5Fdelete() удаляет файл HDF5 `filename` со списком свойств доступа к файлу `fapl_id.`. `fapl_id` должен быть настроен с тем же соединителем VOL или VFD, который использовался для открытия файла.

  **Результат:** \herr_t

  SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Форма вызова [`H5Fdelete`](../../docs/core_catalog/bindings/document.lm2#L45566):**

  ```lm2
  document\hdf5\hdf5\H5Fdelete(input_filename input_fapl_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Этот API был представлен для использования с уровнем виртуальных object (VOL). С помощью VOL, HDF5 "files"  можно сопоставить произвольные схемы хранения, такие как storage object и таблицы реляционных баз данных. Данные, созданные этими реализациями, может быть неудобно удалять пользователю без детального знания схемы хранения.
  H5Fdelete() дает авторам соединителей VOL возможность добавлять в свои соединители код удаления, специфичный для соединителя, чтобы пользователи могли удалять эти "files" без детального знания схемы хранения.

  Для соединителя VOL function H5Fdelete() удаляет файл способом, который имеет смысл для указанного соединителя VOL.

  Для встроенного соединителя HDF5 файлы HDF5 будут удалены через VFD, каждый из которых необходимо будет изменить для удаления создаваемых им файлов.

  Для всех реализаций H5Fdelete() сначала проверит, является ли файл файлом HDF5 с помощью H5Fis_accessible(). Это сделано для того, чтобы гарантировать, что H5Fdelete() не может использоваться в качестве произвольного вызова удаления файла.

  \unicode_filename_note

  -------------------------------------------------------------------------
  function: H5Fdelete

  Цель: Удаляет файл HDF5.

  с: 1.12.0

  </details>

  **Реализация C:** [H5F.c:1117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=ru#line-1117)

  Источник: [H5F.c:1107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5F.c&lang=ru#line-1107) · [H5Fpublic.h:663](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5Fpublic.h&lang=ru#line-663) · [Адаптер LMX: document.lm2:45556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-45556)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_d7164615be6ca19e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

### Передача операций с данными коннектору

| Аргументы | Назначение и использование |
| --- | --- |
| `dset_id`, `attr_id` | Идентификатор открытого объекта HDF5. Loc_id задаёт объект, относительно которого разрешается имя; остальные идентификаторы выбирают файл, dataset, атрибут или группу напрямую. |
| `name`, `attr_name` | Имя объекта/атрибута или путь; src/dst и old/new различают исходное и новое имя. Имя задаётся относительно соответствующего loc_id. |
| `type_id`, `dtype_id`, `mem_type_id` | Идентификатор типа значения. Mem_type_id описывает представление в памяти, отдельно от типа хранения dataset. |
| `space_id`, `mem_space_id`, `file_space_id` | Dataspace и выборка: rank/dims задают форму, start/stride/count/block — hyperslab. Mem_space_id и file_space_id сопоставляют выбранные элементы памяти и файла. |
| `dxpl_id`, `plist_id`, `dapl_id`, `lcpl_id`, `aapl_id`, `dcpl_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `ctx` | Callback обхода/преобразования и передаваемое ему пользовательское состояние. Callback получает сведения о текущем объекте по своему контракту. |
| `req`, `es_id` | Event set или запрос асинхронной операции; wait/cancel возвращают состояние и число ещё выполняемых/неотменённых операций. Timeout задаёт предел ожидания по API HDF5. |
| `connector_id`, `req`, `obj`, `args`, `loc_params`, `dset`, `attr`, `dt` | VOL-коннектор, его объект и параметры операции. Loc_params выбирает объект по принятому коннектором способу адресации; req получает асинхронный запрос там, где он создаётся. |

- [`document\hdf5\H5VLattr_close`](../../docs/core_catalog/bindings/document.lm2#L57650)

  **Форма вызова [`H5VLattr_close`](../../docs/core_catalog/bindings/document.lm2#L57650):**

  ```lm2
  document\hdf5\hdf5\H5VLattr_close(input_attr input_connector_id input_dxpl_id input_req)
  ```

  **Реализация C:** [H5VLcallback.c:1894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-1894)

  Источник: [H5VLconnector_passthru.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=ru#line-167) · [Адаптер LMX: document.lm2:57639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-57639)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_16f2938b032b2e8c).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLattr_create`](../../docs/core_catalog/bindings/document.lm2#L58209)

  Публичные оболочки для callback атрибутов

  **Форма вызова [`H5VLattr_create`](../../docs/core_catalog/bindings/document.lm2#L58209):**

  ```lm2
  document\hdf5\hdf5\H5VLattr_create(input_obj input_loc_params input_connector_id input_attr_name input_type_id input_space_id input_acpl_id input_aapl_id input_dxpl_id input_req)
  ```

  **Реализация C:** [H5VLcallback.c:1113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-1113)

  Источник: [H5VLconnector_passthru.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=ru#line-151) · [Адаптер LMX: document.lm2:58185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-58185) · [H5VLconnector_passthru.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=ru#line-152) · [Адаптер LMX: document.lm2:58185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-58185)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_80a4f9ff660220dd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLattr_get`](../../docs/core_catalog/bindings/document.lm2#L57728)

  **Форма вызова [`H5VLattr_get`](../../docs/core_catalog/bindings/document.lm2#L57728):**

  ```lm2
  document\hdf5\hdf5\H5VLattr_get(input_obj input_connector_id input_args input_dxpl_id input_req)
  ```

  **Реализация C:** [H5VLcallback.c:1530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-1530)

  Источник: [H5VLconnector_passthru.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=ru#line-161) · [Адаптер LMX: document.lm2:57715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-57715)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_2028bfb99efc3f68).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLattr_open`](../../docs/core_catalog/bindings/document.lm2#L58259)

  **Форма вызова [`H5VLattr_open`](../../docs/core_catalog/bindings/document.lm2#L58259):**

  ```lm2
  document\hdf5\hdf5\H5VLattr_open(input_obj input_loc_params input_connector_id input_name input_aapl_id input_dxpl_id input_req)
  ```

  **Реализация C:** [H5VLcallback.c:1221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-1221)

  Источник: [H5VLconnector_passthru.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=ru#line-155) · [Адаптер LMX: document.lm2:58242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-58242)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_4d26d1dac746dfac).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLattr_optional`](../../docs/core_catalog/bindings/document.lm2#L57920)

  **Форма вызова [`H5VLattr_optional`](../../docs/core_catalog/bindings/document.lm2#L57920):**

  ```lm2
  document\hdf5\hdf5\H5VLattr_optional(input_obj input_connector_id input_args input_dxpl_id input_req)
  ```

  **Реализация C:** [H5VLcallback.c:1745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-1745)

  Источник: [H5VLconnector_passthru.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=ru#line-165) · [Адаптер LMX: document.lm2:57906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-57906)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_008c4943c8cc8156).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLattr_optional_op`](../../docs/core_catalog/bindings/document.lm2#L45272)

  ------------------------------------------------------------------------- function: H5VLattr_optional_op

  **Результат:** Успех: Неотрицательный
  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5VLattr_optional_op`](../../docs/core_catalog/bindings/document.lm2#L45272):**

  ```lm2
  document\hdf5\hdf5\H5VLattr_optional_op(input_app_file input_app_func input_app_line input_attr_id input_args input_dxpl_id input_es_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: выполняет дополнительную операцию, специфичную для соединителя, над атрибутом.

  </details>

  **Реализация C:** [H5VLcallback.c:1779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-1779)

  Источник: [H5VLcallback.c:1768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-1768) · [H5VLconnector.h:1113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector.h&lang=ru#line-1113) · [Адаптер LMX: document.lm2:45251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-45251)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_988e3a5f46a37257).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLattr_read`](../../docs/core_catalog/bindings/document.lm2#L57634)

  **Форма вызова [`H5VLattr_read`](../../docs/core_catalog/bindings/document.lm2#L57634):**

  ```lm2
  document\hdf5\hdf5\H5VLattr_read(input_attr input_connector_id input_dtype_id input_buf input_dxpl_id input_req)
  ```

  **Реализация C:** [H5VLcallback.c:1324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-1324)

  Источник: [H5VLconnector_passthru.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=ru#line-157) · [Адаптер LMX: document.lm2:57618](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-57618)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_8b5250a9003afb85).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLattr_specific`](../../docs/core_catalog/bindings/document.lm2#L58363)

  **Форма вызова [`H5VLattr_specific`](../../docs/core_catalog/bindings/document.lm2#L58363):**

  ```lm2
  document\hdf5\hdf5\H5VLattr_specific(input_obj input_loc_params input_connector_id input_args input_dxpl_id input_req)
  ```

  **Реализация C:** [H5VLcallback.c:1639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-1639)

  Источник: [H5VLconnector_passthru.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=ru#line-163) · [Адаптер LMX: document.lm2:58348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-58348)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_9c89752ae5eb321d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLattr_write`](../../docs/core_catalog/bindings/document.lm2#L57613)

  **Форма вызова [`H5VLattr_write`](../../docs/core_catalog/bindings/document.lm2#L57613):**

  ```lm2
  document\hdf5\hdf5\H5VLattr_write(input_attr input_connector_id input_dtype_id input_buf input_dxpl_id input_req)
  ```

  **Реализация C:** [H5VLcallback.c:1427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-1427)

  Источник: [H5VLconnector_passthru.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=ru#line-159) · [Адаптер LMX: document.lm2:57597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-57597)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_5151426a08b28962).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLblob_get`](../../docs/core_catalog/bindings/document.lm2#L57527)

  **Форма вызова [`H5VLblob_get`](../../docs/core_catalog/bindings/document.lm2#L57527):**

  ```lm2
  document\hdf5\hdf5\H5VLblob_get(input_obj input_connector_id input_blob_id input_buf input_size input_ctx)
  ```

  **Реализация C:** [H5VLcallback.c:7570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-7570)

  Источник: [H5VLconnector_passthru.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=ru#line-277) · [Адаптер LMX: document.lm2:57511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-57511)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_a80559f02fda19df).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLblob_optional`](../../docs/core_catalog/bindings/document.lm2#L58039)

  ------------------------------------------------------------------------- function: H5VLblob_optional

  **Результат:** SUCCEED / FAIL

  -------------------------------------------------------------------------

  **Форма вызова [`H5VLblob_optional`](../../docs/core_catalog/bindings/document.lm2#L58039):**

  ```lm2
  document\hdf5\hdf5\H5VLblob_optional(input_obj input_connector_id input_blob_id input_args)
  ```

  <a id="worked-capi_dda2e41447b4a1c3"></a>
  **Пример на LMX · `H5VLblob_optional`**

  Проверим ответ HDF5 после `H5VLblob_optional`.

  ```lm2
  document\hdf5\hdf5\herr_t: status := document\hdf5\hdf5\H5VLblob_optional(obj connector_id blob_id givenArgs)
  int: failed := status < 0
  ```

  Отрицательный результат означает ошибку. Нулевой и положительный коды эту проверку проходят.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: дополнительная работа с большими двоичными объектами через VOL.

  </details>

  **Реализация C:** [H5VLcallback.c:7768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-7768)

  Источник: [H5VLcallback.c:7758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-7758) · [H5VLconnector_passthru.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=ru#line-281) · [Адаптер LMX: document.lm2:58025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-58025)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_dda2e41447b4a1c3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLblob_put`](../../docs/core_catalog/bindings/document.lm2#L57550)

  Открытые оболочки для callback больших двоичных объектов

  **Результат:** SUCCEED / FAIL

  -------------------------------------------------------------------------

  **Форма вызова [`H5VLblob_put`](../../docs/core_catalog/bindings/document.lm2#L57550):**

  ```lm2
  document\hdf5\hdf5\H5VLblob_put(input_obj input_connector_id input_buf input_size input_blob_id input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5VLblob_put

  Цель: Поместить каплю через VOL.

  </details>

  **Реализация C:** [H5VLcallback.c:7470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-7470)

  Источник: [H5VLcallback.c:7460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-7460) · [H5VLconnector_passthru.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=ru#line-274) · [Адаптер LMX: document.lm2:57532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-57532)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_703478808f3ca8eb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLblob_specific`](../../docs/core_catalog/bindings/document.lm2#L58020)

  ------------------------------------------------------------------------- function: H5VLblob_specific

  **Результат:** SUCCEED / FAIL

  -------------------------------------------------------------------------

  **Форма вызова [`H5VLblob_specific`](../../docs/core_catalog/bindings/document.lm2#L58020):**

  ```lm2
  document\hdf5\hdf5\H5VLblob_specific(input_obj input_connector_id input_blob_id input_args)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: конкретная операция с большими двоичными объектами через VOL.

  </details>

  **Реализация C:** [H5VLcallback.c:7669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-7669)

  Источник: [H5VLcallback.c:7659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-7659) · [H5VLconnector_passthru.h:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=ru#line-279) · [Адаптер LMX: document.lm2:58007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-58007)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_6beabd0d4531427a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLdataset_close`](../../docs/core_catalog/bindings/document.lm2#L57665)

  **Форма вызова [`H5VLdataset_close`](../../docs/core_catalog/bindings/document.lm2#L57665):**

  ```lm2
  document\hdf5\hdf5\H5VLdataset_close(input_dset input_connector_id input_dxpl_id input_req)
  ```

  **Реализация C:** [H5VLcallback.c:2842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-2842)

  Источник: [H5VLconnector_passthru.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=ru#line-187) · [Адаптер LMX: document.lm2:57654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-57654)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_c11a254bdf6cddf9).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLdataset_create`](../../docs/core_catalog/bindings/document.lm2#L58153)

  Публичные оболочки для callback dataset

  **Форма вызова [`H5VLdataset_create`](../../docs/core_catalog/bindings/document.lm2#L58153):**

  ```lm2
  document\hdf5\hdf5\H5VLdataset_create(input_obj input_loc_params input_connector_id input_name input_lcpl_id input_type_id input_space_id input_dcpl_id input_dapl_id input_dxpl_id input_req)
  ```

  **Реализация C:** [H5VLcallback.c:2003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-2003)

  Источник: [H5VLconnector_passthru.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=ru#line-169) · [Адаптер LMX: document.lm2:58127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-58127) · [H5VLconnector_passthru.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=ru#line-170) · [Адаптер LMX: document.lm2:58127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-58127)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_d049685aa3d907a2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLdataset_get`](../../docs/core_catalog/bindings/document.lm2#L57746)

  **Форма вызова [`H5VLdataset_get`](../../docs/core_catalog/bindings/document.lm2#L57746):**

  ```lm2
  document\hdf5\hdf5\H5VLdataset_get(input_dset input_connector_id input_args input_dxpl_id input_req)
  ```

  **Реализация C:** [H5VLcallback.c:2478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-2478)

  Источник: [H5VLconnector_passthru.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=ru#line-181) · [Адаптер LMX: document.lm2:57733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-57733)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_b312ac7a2a8152ff).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLdataset_open`](../../docs/core_catalog/bindings/document.lm2#L58280)

  **Форма вызова [`H5VLdataset_open`](../../docs/core_catalog/bindings/document.lm2#L58280):**

  ```lm2
  document\hdf5\hdf5\H5VLdataset_open(input_obj input_loc_params input_connector_id input_name input_dapl_id input_dxpl_id input_req)
  ```

  **Реализация C:** [H5VLcallback.c:2111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-2111)

  Источник: [H5VLconnector_passthru.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=ru#line-173) · [Адаптер LMX: document.lm2:58263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-58263)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_f4aadce73a8a414b).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLdataset_optional`](../../docs/core_catalog/bindings/document.lm2#L57930)

  **Форма вызова [`H5VLdataset_optional`](../../docs/core_catalog/bindings/document.lm2#L57930):**

  ```lm2
  document\hdf5\hdf5\H5VLdataset_optional(input_obj input_connector_id input_args input_dxpl_id input_req)
  ```

  **Реализация C:** [H5VLcallback.c:2687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-2687)

  Источник: [H5VLconnector_passthru.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=ru#line-185) · [Адаптер LMX: document.lm2:57906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-57906)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_6ac77dfd80656afa).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLdataset_optional_op`](../../docs/core_catalog/bindings/document.lm2#L45297)

  ------------------------------------------------------------------------- function: H5VLdataset_optional_op

  **Результат:** Успех: Неотрицательный
  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5VLdataset_optional_op`](../../docs/core_catalog/bindings/document.lm2#L45297):**

  ```lm2
  document\hdf5\hdf5\H5VLdataset_optional_op(input_app_file input_app_func input_app_line input_dset_id input_args input_dxpl_id input_es_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: выполняет дополнительную операцию, специфичную для соединителя, с dataset.

  </details>

  **Реализация C:** [H5VLcallback.c:2720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-2720)

  Источник: [H5VLcallback.c:2709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-2709) · [H5VLconnector.h:1115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector.h&lang=ru#line-1115) · [Адаптер LMX: document.lm2:45276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-45276)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_a6aa9e9744c9e12f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLdataset_read`](../../docs/core_catalog/bindings/document.lm2#L58823)

  **Форма вызова [`H5VLdataset_read`](../../docs/core_catalog/bindings/document.lm2#L58823):**

  ```lm2
  document\hdf5\hdf5\H5VLdataset_read(input_count input_dset input_connector_id input_mem_type_id input_mem_space_id input_file_space_id input_plist_id input_buf input_req)
  ```

  **Реализация C:** [H5VLcallback.c:2230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-2230)

  Источник: [H5VLconnector_passthru.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=ru#line-175) · [Адаптер LMX: document.lm2:58799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-58799)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_20fc279d7082dd23).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLdataset_specific`](../../docs/core_catalog/bindings/document.lm2#L57764)

  **Форма вызова [`H5VLdataset_specific`](../../docs/core_catalog/bindings/document.lm2#L57764):**

  ```lm2
  document\hdf5\hdf5\H5VLdataset_specific(input_obj input_connector_id input_args input_dxpl_id input_req)
  ```

  **Реализация C:** [H5VLcallback.c:2583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-2583)

  Источник: [H5VLconnector_passthru.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=ru#line-183) · [Адаптер LMX: document.lm2:57751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-57751)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_8d1e72dc69b3c77e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLdataset_write`](../../docs/core_catalog/bindings/document.lm2#L58794)

  **Форма вызова [`H5VLdataset_write`](../../docs/core_catalog/bindings/document.lm2#L58794):**

  ```lm2
  document\hdf5\hdf5\H5VLdataset_write(input_count input_dset input_connector_id input_mem_type_id input_mem_space_id input_file_space_id input_plist_id input_buf input_req)
  ```

  **Реализация C:** [H5VLcallback.c:2361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-2361)

  Источник: [H5VLconnector_passthru.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=ru#line-178) · [Адаптер LMX: document.lm2:58770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-58770)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_d8871261f657a035).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLdatatype_close`](../../docs/core_catalog/bindings/document.lm2#L57680)

  **Форма вызова [`H5VLdatatype_close`](../../docs/core_catalog/bindings/document.lm2#L57680):**

  ```lm2
  document\hdf5\hdf5\H5VLdatatype_close(input_dt input_connector_id input_dxpl_id input_req)
  ```

  **Реализация C:** [H5VLcallback.c:3564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-3564)

  Источник: [H5VLconnector_passthru.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=ru#line-201) · [Адаптер LMX: document.lm2:57669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-57669)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_56a9532cd2c2d501).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLdatatype_commit`](../../docs/core_catalog/bindings/document.lm2#L58237)

  Публичные оболочки для callback именованных datatype

  **Форма вызова [`H5VLdatatype_commit`](../../docs/core_catalog/bindings/document.lm2#L58237):**

  ```lm2
  document\hdf5\hdf5\H5VLdatatype_commit(input_obj input_loc_params input_connector_id input_name input_type_id input_lcpl_id input_tcpl_id input_tapl_id input_dxpl_id input_req)
  ```

  **Реализация C:** [H5VLcallback.c:2949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-2949)

  Источник: [H5VLconnector_passthru.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=ru#line-189) · [Адаптер LMX: document.lm2:58213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-58213) · [H5VLconnector_passthru.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=ru#line-190) · [Адаптер LMX: document.lm2:58213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-58213)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_e90b8f7f0868318a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLdatatype_get`](../../docs/core_catalog/bindings/document.lm2#L57782)

  **Форма вызова [`H5VLdatatype_get`](../../docs/core_catalog/bindings/document.lm2#L57782):**

  ```lm2
  document\hdf5\hdf5\H5VLdatatype_get(input_dt input_connector_id input_args input_dxpl_id input_req)
  ```

  **Реализация C:** [H5VLcallback.c:3162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-3162)

  Источник: [H5VLconnector_passthru.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=ru#line-195) · [Адаптер LMX: document.lm2:57769](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-57769)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_b7634c69313d77f5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLdatatype_open`](../../docs/core_catalog/bindings/document.lm2#L58322)

  **Форма вызова [`H5VLdatatype_open`](../../docs/core_catalog/bindings/document.lm2#L58322):**

  ```lm2
  document\hdf5\hdf5\H5VLdatatype_open(input_obj input_loc_params input_connector_id input_name input_tapl_id input_dxpl_id input_req)
  ```

  **Реализация C:** [H5VLcallback.c:3057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-3057)

  Источник: [H5VLconnector_passthru.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=ru#line-193) · [Адаптер LMX: document.lm2:58305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-58305)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_45c8981a7d2d22b3).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLdatatype_optional`](../../docs/core_catalog/bindings/document.lm2#L57940)

  **Форма вызова [`H5VLdatatype_optional`](../../docs/core_catalog/bindings/document.lm2#L57940):**

  ```lm2
  document\hdf5\hdf5\H5VLdatatype_optional(input_obj input_connector_id input_args input_dxpl_id input_req)
  ```

  **Реализация C:** [H5VLcallback.c:3415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-3415)

  Источник: [H5VLconnector_passthru.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=ru#line-199) · [Адаптер LMX: document.lm2:57906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-57906)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_9ad45cb88129047a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLdatatype_optional_op`](../../docs/core_catalog/bindings/document.lm2#L45372)

  ------------------------------------------------------------------------- function: H5VLdatatype_optional_op

  **Результат:** Успех: Неотрицательный
  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5VLdatatype_optional_op`](../../docs/core_catalog/bindings/document.lm2#L45372):**

  ```lm2
  document\hdf5\hdf5\H5VLdatatype_optional_op(input_app_file input_app_func input_app_line input_type_id input_args input_dxpl_id input_es_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Назначение: выполняет дополнительную операцию, специфичную для соединителя, с datatype.

  </details>

  **Реализация C:** [H5VLcallback.c:3448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-3448)

  Источник: [H5VLcallback.c:3437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-3437) · [H5VLconnector.h:1117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector.h&lang=ru#line-1117) · [Адаптер LMX: document.lm2:45351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-45351)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_8a225dce1d247a98).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLdatatype_specific`](../../docs/core_catalog/bindings/document.lm2#L57800)

  **Форма вызова [`H5VLdatatype_specific`](../../docs/core_catalog/bindings/document.lm2#L57800):**

  ```lm2
  document\hdf5\hdf5\H5VLdatatype_specific(input_obj input_connector_id input_args input_dxpl_id input_req)
  ```

  **Реализация C:** [H5VLcallback.c:3267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-3267)

  Источник: [H5VLconnector_passthru.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=ru#line-197) · [Адаптер LMX: document.lm2:57787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-57787)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_0ab1d67f260ea923).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

### Передача операций с файлами и деревом

| Аргументы | Назначение и использование |
| --- | --- |
| `loc_id`, `obj_id`, `file_id`, `group_id` | Идентификатор открытого объекта HDF5. Loc_id задаёт объект, относительно которого разрешается имя; остальные идентификаторы выбирают файл, dataset, атрибут или группу напрямую. |
| `name`, `src_name`, `dst_name` | Имя объекта/атрибута или путь; src/dst и old/new различают исходное и новое имя. Имя задаётся относительно соответствующего loc_id. |
| `dxpl_id`, `lapl_id`, `lcpl_id`, `fapl_id`, `gapl_id`, `fcpl_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `req`, `es_id` | Event set или запрос асинхронной операции; wait/cancel возвращают состояние и число ещё выполняемых/неотменённых операций. Timeout задаёт предел ожидания по API HDF5. |
| `req`, `connector_id`, `args`, `obj`, `loc_params`, `file`, `grp` | VOL-коннектор, его объект и параметры операции. Loc_params выбирает объект по принятому коннектором способу адресации; req получает асинхронный запрос там, где он создаётся. |

- [`document\hdf5\H5VLfile_close`](../../docs/core_catalog/bindings/document.lm2#L57695)

  **Форма вызова [`H5VLfile_close`](../../docs/core_catalog/bindings/document.lm2#L57695):**

  ```lm2
  document\hdf5\hdf5\H5VLfile_close(input_file input_connector_id input_dxpl_id input_req)
  ```

  **Реализация C:** [H5VLcallback.c:4382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-4382)

  Источник: [H5VLconnector_passthru.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=ru#line-213) · [Адаптер LMX: document.lm2:57684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-57684)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_c6b444feb6cd4609).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLfile_create`](../../docs/core_catalog/bindings/document.lm2#L45745)

  Публичные оболочки для callback файлов

  **Форма вызова [`H5VLfile_create`](../../docs/core_catalog/bindings/document.lm2#L45745):**

  ```lm2
  document\hdf5\hdf5\H5VLfile_create(input_name input_flags input_fcpl_id input_fapl_id input_dxpl_id input_req)
  ```

  **Реализация C:** [H5VLcallback.c:3664](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-3664)

  Источник: [H5VLconnector_passthru.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=ru#line-203) · [Адаптер LMX: document.lm2:45729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-45729) · [H5VLconnector_passthru.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=ru#line-204) · [Адаптер LMX: document.lm2:45729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-45729)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_bd0e7cc1d19e085e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLfile_get`](../../docs/core_catalog/bindings/document.lm2#L57818)

  **Форма вызова [`H5VLfile_get`](../../docs/core_catalog/bindings/document.lm2#L57818):**

  ```lm2
  document\hdf5\hdf5\H5VLfile_get(input_file input_connector_id input_args input_dxpl_id input_req)
  ```

  **Реализация C:** [H5VLcallback.c:3994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-3994)

  Источник: [H5VLconnector_passthru.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=ru#line-207) · [Адаптер LMX: document.lm2:57805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-57805)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_6e30359949e3d5c0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLfile_open`](../../docs/core_catalog/bindings/document.lm2#L45763)

  **Форма вызова [`H5VLfile_open`](../../docs/core_catalog/bindings/document.lm2#L45763):**

  ```lm2
  document\hdf5\hdf5\H5VLfile_open(input_name input_flags input_fapl_id input_dxpl_id input_req)
  ```

  **Реализация C:** [H5VLcallback.c:3890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-3890)

  Источник: [H5VLconnector_passthru.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=ru#line-206) · [Адаптер LMX: document.lm2:45750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-45750)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_a5c8f0516319148f).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLfile_optional`](../../docs/core_catalog/bindings/document.lm2#L57950)

  **Форма вызова [`H5VLfile_optional`](../../docs/core_catalog/bindings/document.lm2#L57950):**

  ```lm2
  document\hdf5\hdf5\H5VLfile_optional(input_obj input_connector_id input_args input_dxpl_id input_req)
  ```

  **Реализация C:** [H5VLcallback.c:4233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-4233)

  Источник: [H5VLconnector_passthru.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=ru#line-211) · [Адаптер LMX: document.lm2:57906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-57906)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_e5a8633e8522b655).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLfile_optional_op`](../../docs/core_catalog/bindings/document.lm2#L45322)

  ------------------------------------------------------------------------- function: H5VLfile_optional_op

  **Результат:** Успех: Неотрицательный
  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5VLfile_optional_op`](../../docs/core_catalog/bindings/document.lm2#L45322):**

  ```lm2
  document\hdf5\hdf5\H5VLfile_optional_op(input_app_file input_app_func input_app_line input_file_id input_args input_dxpl_id input_es_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Назначение: выполняет дополнительную операцию над файлом, специфичную для соединителя.

  </details>

  **Реализация C:** [H5VLcallback.c:4266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-4266)

  Источник: [H5VLcallback.c:4255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-4255) · [H5VLconnector.h:1119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector.h&lang=ru#line-1119) · [Адаптер LMX: document.lm2:45301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-45301)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_c75d0431f650dcd6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLfile_specific`](../../docs/core_catalog/bindings/document.lm2#L57836)

  **Форма вызова [`H5VLfile_specific`](../../docs/core_catalog/bindings/document.lm2#L57836):**

  ```lm2
  document\hdf5\hdf5\H5VLfile_specific(input_obj input_connector_id input_args input_dxpl_id input_req)
  ```

  **Реализация C:** [H5VLcallback.c:4132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-4132)

  Источник: [H5VLconnector_passthru.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=ru#line-209) · [Адаптер LMX: document.lm2:57823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-57823)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_f6106258e6a5d91c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLgroup_close`](../../docs/core_catalog/bindings/document.lm2#L57710)

  **Форма вызова [`H5VLgroup_close`](../../docs/core_catalog/bindings/document.lm2#L57710):**

  ```lm2
  document\hdf5\hdf5\H5VLgroup_close(input_grp input_connector_id input_dxpl_id input_req)
  ```

  **Реализация C:** [H5VLcallback.c:5057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-5057)

  Источник: [H5VLconnector_passthru.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=ru#line-227) · [Адаптер LMX: document.lm2:57699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-57699)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_d0d8a50fba89d752).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLgroup_create`](../../docs/core_catalog/bindings/document.lm2#L58180)

  Публичные оболочки для групповых callback

  **Форма вызова [`H5VLgroup_create`](../../docs/core_catalog/bindings/document.lm2#L58180):**

  ```lm2
  document\hdf5\hdf5\H5VLgroup_create(input_obj input_loc_params input_connector_id input_name input_lcpl_id input_gcpl_id input_gapl_id input_dxpl_id input_req)
  ```

  **Реализация C:** [H5VLcallback.c:4488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-4488)

  Источник: [H5VLconnector_passthru.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=ru#line-215) · [Адаптер LMX: document.lm2:58158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-58158) · [H5VLconnector_passthru.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=ru#line-216) · [Адаптер LMX: document.lm2:58158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-58158)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_00b8c9d9b071fa72).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLgroup_get`](../../docs/core_catalog/bindings/document.lm2#L57854)

  **Форма вызова [`H5VLgroup_get`](../../docs/core_catalog/bindings/document.lm2#L57854):**

  ```lm2
  document\hdf5\hdf5\H5VLgroup_get(input_obj input_connector_id input_args input_dxpl_id input_req)
  ```

  **Реализация C:** [H5VLcallback.c:4698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-4698)

  Источник: [H5VLconnector_passthru.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=ru#line-221) · [Адаптер LMX: document.lm2:57841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-57841)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_33d8c79328ad73b5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLgroup_open`](../../docs/core_catalog/bindings/document.lm2#L58301)

  **Форма вызова [`H5VLgroup_open`](../../docs/core_catalog/bindings/document.lm2#L58301):**

  ```lm2
  document\hdf5\hdf5\H5VLgroup_open(input_obj input_loc_params input_connector_id input_name input_gapl_id input_dxpl_id input_req)
  ```

  **Реализация C:** [H5VLcallback.c:4595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-4595)

  Источник: [H5VLconnector_passthru.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=ru#line-219) · [Адаптер LMX: document.lm2:58284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-58284)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_04acf8f6a76e2a3b).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLgroup_optional`](../../docs/core_catalog/bindings/document.lm2#L57960)

  **Форма вызова [`H5VLgroup_optional`](../../docs/core_catalog/bindings/document.lm2#L57960):**

  ```lm2
  document\hdf5\hdf5\H5VLgroup_optional(input_obj input_connector_id input_args input_dxpl_id input_req)
  ```

  **Реализация C:** [H5VLcallback.c:4907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-4907)

  Источник: [H5VLconnector_passthru.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=ru#line-225) · [Адаптер LMX: document.lm2:57906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-57906)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_55bd20f41a78305f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLgroup_optional_op`](../../docs/core_catalog/bindings/document.lm2#L45347)

  ------------------------------------------------------------------------- function: H5VLgroup_optional_op

  **Результат:** Успех: Неотрицательный
  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5VLgroup_optional_op`](../../docs/core_catalog/bindings/document.lm2#L45347):**

  ```lm2
  document\hdf5\hdf5\H5VLgroup_optional_op(input_app_file input_app_func input_app_line input_group_id input_args input_dxpl_id input_es_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Назначение: выполняет дополнительную операцию, специфичную для соединителя, в группе.

  </details>

  **Реализация C:** [H5VLcallback.c:4941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-4941)

  Источник: [H5VLcallback.c:4930](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-4930) · [H5VLconnector.h:1121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector.h&lang=ru#line-1121) · [Адаптер LMX: document.lm2:45326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-45326)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_321107113d5f9211).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLgroup_specific`](../../docs/core_catalog/bindings/document.lm2#L57872)

  **Форма вызова [`H5VLgroup_specific`](../../docs/core_catalog/bindings/document.lm2#L57872):**

  ```lm2
  document\hdf5\hdf5\H5VLgroup_specific(input_obj input_connector_id input_args input_dxpl_id input_req)
  ```

  **Реализация C:** [H5VLcallback.c:4801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-4801)

  Источник: [H5VLconnector_passthru.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=ru#line-223) · [Адаптер LMX: document.lm2:57859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-57859)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_da6239835f488c0e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLlink_copy`](../../docs/core_catalog/bindings/document.lm2#L58501)

  **Форма вызова [`H5VLlink_copy`](../../docs/core_catalog/bindings/document.lm2#L58501):**

  ```lm2
  document\hdf5\hdf5\H5VLlink_copy(input_src_obj input_loc_params1 input_dst_obj input_loc_params2 input_connector_id input_lcpl_id input_lapl_id input_dxpl_id input_req)
  ```

  **Реализация C:** [H5VLcallback.c:5287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-5287)

  Источник: [H5VLconnector_passthru.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=ru#line-232) · [Адаптер LMX: document.lm2:58480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-58480)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_d53a895324236cd5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLlink_create`](../../docs/core_catalog/bindings/document.lm2#L57299)

  Публичные оболочки для callback ссылок

  **Форма вызова [`H5VLlink_create`](../../docs/core_catalog/bindings/document.lm2#L57299):**

  ```lm2
  document\hdf5\hdf5\H5VLlink_create(input_args input_obj input_loc_params input_connector_id input_lcpl_id input_lapl_id input_dxpl_id input_req)
  ```

  **Реализация C:** [H5VLcallback.c:5176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-5176)

  Источник: [H5VLconnector_passthru.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=ru#line-229) · [Адаптер LMX: document.lm2:57279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-57279) · [H5VLconnector_passthru.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=ru#line-230) · [Адаптер LMX: document.lm2:57279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-57279)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_d871fff29ab39b01).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLlink_get`](../../docs/core_catalog/bindings/document.lm2#L58383)

  **Форма вызова [`H5VLlink_get`](../../docs/core_catalog/bindings/document.lm2#L58383):**

  ```lm2
  document\hdf5\hdf5\H5VLlink_get(input_obj input_loc_params input_connector_id input_args input_dxpl_id input_req)
  ```

  **Реализация C:** [H5VLcallback.c:5509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-5509)

  Источник: [H5VLconnector_passthru.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=ru#line-238) · [Адаптер LMX: document.lm2:58368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-58368)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_53f909a00e432d00).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLlink_move`](../../docs/core_catalog/bindings/document.lm2#L58514)

  **Форма вызова [`H5VLlink_move`](../../docs/core_catalog/bindings/document.lm2#L58514):**

  ```lm2
  document\hdf5\hdf5\H5VLlink_move(input_src_obj input_loc_params1 input_dst_obj input_loc_params2 input_connector_id input_lcpl_id input_lapl_id input_dxpl_id input_req)
  ```

  **Реализация C:** [H5VLcallback.c:5404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-5404)

  Источник: [H5VLconnector_passthru.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=ru#line-235) · [Адаптер LMX: document.lm2:58480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-58480)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_cf6529924ec851a8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLlink_optional`](../../docs/core_catalog/bindings/document.lm2#L58464)

  **Форма вызова [`H5VLlink_optional`](../../docs/core_catalog/bindings/document.lm2#L58464):**

  ```lm2
  document\hdf5\hdf5\H5VLlink_optional(input_obj input_loc_params input_connector_id input_args input_dxpl_id input_req)
  ```

  **Реализация C:** [H5VLcallback.c:5723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-5723)

  Источник: [H5VLconnector_passthru.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=ru#line-242) · [Адаптер LMX: document.lm2:58448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-58448)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_380c397aaaf9f143).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLlink_optional_op`](../../docs/core_catalog/bindings/document.lm2#L44280)

  ------------------------------------------------------------------------- function: H5VLlink_optional_op

  **Результат:** Успех: Неотрицательный
  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5VLlink_optional_op`](../../docs/core_catalog/bindings/document.lm2#L44280):**

  ```lm2
  document\hdf5\hdf5\H5VLlink_optional_op(input_app_file input_app_func input_app_line input_loc_id input_name input_lapl_id input_args input_dxpl_id input_es_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Назначение: выполняет дополнительную операцию, специфичную для соединителя, на канале.

  </details>

  **Реализация C:** [H5VLcallback.c:5756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-5756)

  Источник: [H5VLcallback.c:5745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-5745) · [H5VLconnector.h:1123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector.h&lang=ru#line-1123) · [Адаптер LMX: document.lm2:44255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-44255)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_e186570c77d33711).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLlink_specific`](../../docs/core_catalog/bindings/document.lm2#L58403)

  **Форма вызова [`H5VLlink_specific`](../../docs/core_catalog/bindings/document.lm2#L58403):**

  ```lm2
  document\hdf5\hdf5\H5VLlink_specific(input_obj input_loc_params input_connector_id input_args input_dxpl_id input_req)
  ```

  **Реализация C:** [H5VLcallback.c:5617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-5617)

  Источник: [H5VLconnector_passthru.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=ru#line-240) · [Адаптер LMX: document.lm2:58388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-58388)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_950952943543010c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLobject`](../../docs/core_catalog/bindings/document.lm2#L42426)

  --------------------------------------------------------------------------- function: H5VLobject

  **Результат:** Успех: pointer object
  Ошибка: NULL

  ---------------------------------------------------------------------------

  **Форма вызова [`H5VLobject`](../../docs/core_catalog/bindings/document.lm2#L42426):**

  ```lm2
  document\hdf5\hdf5\H5VLobject(input_obj_id)
  ```

  <a id="worked-capi_d60bf58590b56047"></a>
  **Пример на LMX · `H5VLobject`**

  Сохраним адрес, возвращённый `H5VLobject`, и проверим его перед обращением к данным.

  ```lm2
  @: address := document\hdf5\hdf5\H5VLobject(obj_id)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: Получить pointer object, связанный с hid_t, для object VOL.

  Примечание. Эта процедура в основном предназначена для развертывания object для тестирования.

  </details>

  **Реализация C:** [H5VL.c:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=ru#line-619)

  Источник: [H5VL.c:604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=ru#line-604) · [H5VLconnector.h:1100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector.h&lang=ru#line-1100) · [Адаптер LMX: document.lm2:42418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-42418)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_d60bf58590b56047).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLobject_copy`](../../docs/core_catalog/bindings/document.lm2#L58122)

  **Форма вызова [`H5VLobject_copy`](../../docs/core_catalog/bindings/document.lm2#L58122):**

  ```lm2
  document\hdf5\hdf5\H5VLobject_copy(input_src_obj input_loc_params1 input_src_name input_dst_obj input_loc_params2 input_dst_name input_connector_id input_ocpypl_id input_lcpl_id input_dxpl_id input_req)
  ```

  **Реализация C:** [H5VLcallback.c:6002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-6002)

  Источник: [H5VLconnector_passthru.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=ru#line-248) · [Адаптер LMX: document.lm2:58097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-58097)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_3f4c1536116a69d4).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLobject_get`](../../docs/core_catalog/bindings/document.lm2#L58423)

  **Форма вызова [`H5VLobject_get`](../../docs/core_catalog/bindings/document.lm2#L58423):**

  ```lm2
  document\hdf5\hdf5\H5VLobject_get(input_obj input_loc_params input_connector_id input_args input_dxpl_id input_req)
  ```

  **Реализация C:** [H5VLcallback.c:6109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-6109)

  Источник: [H5VLconnector_passthru.h:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=ru#line-251) · [Адаптер LMX: document.lm2:58408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-58408)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_d2189270d026e88d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLobject_is_native`](../../docs/core_catalog/bindings/document.lm2#L54304)

  -------------------------------------------------------------------------- function: H5VLobject_is_native

  **Результат:** \herr_t

  Неотрицательный в случае успеха/Отрицательный в случае неудачи

  ---------------------------------------------------------------------------

  **Форма вызова [`H5VLobject_is_native`](../../docs/core_catalog/bindings/document.lm2#L54304):**

  ```lm2
  document\hdf5\hdf5\H5VLobject_is_native(input_obj_id input_is_native)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: определяет, представляет ли object ID собственный object соединителя VOL.

  с: 1.12.2

  </details>

  **Реализация C:** [H5VL.c:644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=ru#line-644)

  Источник: [H5VL.c:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=ru#line-633) · [H5VLpublic.h:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLpublic.h&lang=ru#line-437) · [Адаптер LMX: document.lm2:54294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-54294)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_4463cb4502488f4c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLobject_open`](../../docs/core_catalog/bindings/document.lm2#L58343)

  Публичные оболочки для callback object

  **Форма вызова [`H5VLobject_open`](../../docs/core_catalog/bindings/document.lm2#L58343):**

  ```lm2
  document\hdf5\hdf5\H5VLobject_open(input_obj input_loc_params input_connector_id input_opened_type input_dxpl_id input_req)
  ```

  **Реализация C:** [H5VLcallback.c:5888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-5888)

  Источник: [H5VLconnector_passthru.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=ru#line-245) · [Адаптер LMX: document.lm2:58327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-58327) · [H5VLconnector_passthru.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=ru#line-246) · [Адаптер LMX: document.lm2:58327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-58327)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_3a433bfdf96f90b9).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLobject_optional`](../../docs/core_catalog/bindings/document.lm2#L58475)

  **Форма вызова [`H5VLobject_optional`](../../docs/core_catalog/bindings/document.lm2#L58475):**

  ```lm2
  document\hdf5\hdf5\H5VLobject_optional(input_obj input_loc_params input_connector_id input_args input_dxpl_id input_req)
  ```

  **Реализация C:** [H5VLcallback.c:6323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-6323)

  Источник: [H5VLconnector_passthru.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=ru#line-255) · [Адаптер LMX: document.lm2:58448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-58448)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_150506db8a612b6f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLobject_optional_op`](../../docs/core_catalog/bindings/document.lm2#L44297)

  ------------------------------------------------------------------------- function: H5VLobject_optional_op

  **Результат:** Успех: Неотрицательный
  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5VLobject_optional_op`](../../docs/core_catalog/bindings/document.lm2#L44297):**

  ```lm2
  document\hdf5\hdf5\H5VLobject_optional_op(input_app_file input_app_func input_app_line input_loc_id input_name input_lapl_id input_args input_dxpl_id input_es_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: выполняет дополнительную операцию, специфичную для соединителя, над object.

  </details>

  **Реализация C:** [H5VLcallback.c:6356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-6356)

  Источник: [H5VLcallback.c:6345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-6345) · [H5VLconnector.h:1126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector.h&lang=ru#line-1126) · [Адаптер LMX: document.lm2:44255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-44255)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_9e85cccf1939f8b0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLobject_specific`](../../docs/core_catalog/bindings/document.lm2#L58443)

  **Форма вызова [`H5VLobject_specific`](../../docs/core_catalog/bindings/document.lm2#L58443):**

  ```lm2
  document\hdf5\hdf5\H5VLobject_specific(input_obj input_loc_params input_connector_id input_args input_dxpl_id input_req)
  ```

  **Реализация C:** [H5VLcallback.c:6217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-6217)

  Источник: [H5VLconnector_passthru.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=ru#line-253) · [Адаптер LMX: document.lm2:58428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-58428)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_e492225cb80248a0).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

### Регистрация коннекторов, состояние и запросы

| Аргументы | Назначение и использование |
| --- | --- |
| `loc_id`, `obj_id` | Идентификатор открытого объекта HDF5. Loc_id задаёт объект, относительно которого разрешается имя; остальные идентификаторы выбирают файл, dataset, атрибут или группу напрямую. |
| `name` | Имя объекта/атрибута или путь; src/dst и old/new различают исходное и новое имя. Имя задаётся относительно соответствующего loc_id. |
| `dtype_id` | Идентификатор типа значения. Mem_type_id описывает представление в памяти, отдельно от типа хранения dataset. |
| `dxpl_id` | Property lists для создания, доступа и передачи данных. Передают список класса, который указан данным аргументом: например fapl — доступ к файлу, dxpl — передача dataset. |
| `ctx` | Callback обхода/преобразования и передаваемое ему пользовательское состояние. Callback получает сведения о текущем объекте по своему контракту. |
| `req`, `status`, `timeout` | Event set или запрос асинхронной операции; wait/cancel возвращают состояние и число ещё выполняемых/неотменённых операций. Timeout задаёт предел ожидания по API HDF5. |
| `connector_id`, `obj`, `req`, `args` | VOL-коннектор, его объект и параметры операции. Loc_params выбирает объект по принятому коннектором способу адресации; req получает асинхронный запрос там, где он создаётся. |
| `subcls`, `token`, `info`, `state`, `wrap_ctx`, `op_name`, `context`, `token_str` | Сведения/состояние коннектора, контекст обёртки и токен объекта. Cap_flags описывает возможности; op_name/op_val регистрируют или находят дополнительную операцию. |

- [`document\hdf5\H5VLclose`](../../docs/core_catalog/bindings/document.lm2#L41707)

  H5VLclose() закрывает идентификатор соединителя VOL. Это не влияет на списки свойств доступа к файлам, которые были определены для использования этого соединителя VOL, или файлы, которые уже открыты под этим соединителем.

  **Результат:** \herr_t

  Успех: Неотрицательный
  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5VLclose`](../../docs/core_catalog/bindings/document.lm2#L41707):**

  ```lm2
  document\hdf5\hdf5\H5VLclose(input_connector_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5VLclose

  Назначение: Закрывает разъем VOL ID.  Это никоим образом не влияет на списки свойств доступа к файлам, которые были определены для использования этого соединителя VOL, или файлы, которые уже открыты с помощью этого соединителя.

  с: 1.12.0

  </details>

  **Реализация C:** [H5VL.c:439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=ru#line-439)

  Источник: [H5VL.c:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=ru#line-425) · [H5VLpublic.h:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLpublic.h&lang=ru#line-390) · [Адаптер LMX: document.lm2:41698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-41698)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_340b47b3322d3a91).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLclose_lib_context`](../../docs/core_catalog/bindings/document.lm2#L58974)

  Закрывает внутреннее состояние библиотеки HDF5, отменяя эффекты H5VLopen_lib_context(). Эту function необходимо вызывать как пару \em с H5VLopen_lib_context(). Его можно вызвать до, после или независимо от H5VLfree_lib_state().

  **Результат:** \herr_t

  **Форма вызова [`H5VLclose_lib_context`](../../docs/core_catalog/bindings/document.lm2#L58974):**

  ```lm2
  document\hdf5\hdf5\H5VLclose_lib_context(input_context)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: \vol_only_api

  с: 2.0.0

  </details>

  **Реализация C:** [H5VL.c:825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=ru#line-825)

  Источник: [H5VLconnector_passthru.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=ru#line-109) · [Адаптер LMX: document.lm2:58965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-58965) · [H5VLconnector_passthru.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=ru#line-128) · [Адаптер LMX: document.lm2:58965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-58965)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_170a8f1cca9eec08).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLcmp_connector_cls`](../../docs/core_catalog/bindings/document.lm2#L58662)

  Вспомогательные процедуры для авторов соединителей VOL

  **Результат:** Успех: Неотрицательное значение, *cmp установлено значение, например strcmp.

  Ошибка: отрицательная, *cmp не установлен.

  ---------------------------------------------------------------------------

  **Форма вызова [`H5VLcmp_connector_cls`](../../docs/core_catalog/bindings/document.lm2#L58662):**

  ```lm2
  document\hdf5\hdf5\H5VLcmp_connector_cls(input_cmp input_connector_id1 input_connector_id2)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ---------------------------------------------------------------------------
  function: H5VLcmp_connector_cls

  Цель: сравнение двух class соединителей (на основе их field значения).

  Примечание. Эта процедура — _only_ для авторов соединителей HDF5 VOL !  Это _not_ часть общедоступного API для разработчиков приложений HDF5.

  </details>

  **Реализация C:** [H5VL.c:516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=ru#line-516)

  Источник: [H5VL.c:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=ru#line-501) · [H5VLconnector_passthru.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=ru#line-57) · [Адаптер LMX: document.lm2:58650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-58650)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_a89a5e23fff8f692).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLcmp_connector_info`](../../docs/core_catalog/bindings/document.lm2#L58645)

  -------------------------------------------------------------------------- function: H5VLcmp_connector_info

  **Результат:** Успех: неотрицательный, при этом *cmp имеет положительное значение, если info1 больше, чем info2, отрицательное, если info2 больше, чем info1, и ноль, если info1 и info2 равны.
  Неудача: отрицательная

  ---------------------------------------------------------------------------

  **Форма вызова [`H5VLcmp_connector_info`](../../docs/core_catalog/bindings/document.lm2#L58645):**

  ```lm2
  document\hdf5\hdf5\H5VLcmp_connector_info(input_cmp input_connector_id input_info1 input_info2)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: сравнивает два информационных object соединителя.

  Примечание. Оба информационных object должны относиться к одному и тому же class соединителя VOL.

  </details>

  **Реализация C:** [H5VLcallback.c:551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-551)

  Источник: [H5VLcallback.c:535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-535) · [H5VLconnector_passthru.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=ru#line-146) · [Адаптер LMX: document.lm2:58630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-58630)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_fc3c08e8e3b7af88).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLconnector_info_to_str`](../../docs/core_catalog/bindings/document.lm2#L45802)

  -------------------------------------------------------------------------- function: H5VLconnector_info_to_str

  **Результат:** Успех: Неотрицательный
  Неудача: отрицательная

  ---------------------------------------------------------------------------

  **Форма вызова [`H5VLconnector_info_to_str`](../../docs/core_catalog/bindings/document.lm2#L45802):**

  ```lm2
  document\hdf5\hdf5\H5VLconnector_info_to_str(input_info input_connector_id input_str)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: Сериализация информации о соединителе в string.

  </details>

  **Реализация C:** [H5VLcallback.c:653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-653)

  Источник: [H5VLcallback.c:642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-642) · [H5VLconnector_passthru.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=ru#line-148) · [Адаптер LMX: document.lm2:45790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-45790)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_971a3283d2fb0df8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLconnector_str_to_info`](../../docs/core_catalog/bindings/document.lm2#L45616)

  **Форма вызова [`H5VLconnector_str_to_info`](../../docs/core_catalog/bindings/document.lm2#L45616):**

  ```lm2
  document\hdf5\hdf5\H5VLconnector_str_to_info(input_str input_connector_id input_info)
  ```

  **Реализация C:** [H5VLcallback.c:739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-739)

  Источник: [H5VLconnector_passthru.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=ru#line-149) · [Адаптер LMX: document.lm2:45607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-45607)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_1b9094ce595d98a5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLcopy_connector_info`](../../docs/core_catalog/bindings/document.lm2#L54529)

  Публичные оболочки для информационных field и callback

  **Результат:** Успех: Неотрицательный
  Неудача: отрицательная

  ---------------------------------------------------------------------------

  **Форма вызова [`H5VLcopy_connector_info`](../../docs/core_catalog/bindings/document.lm2#L54529):**

  ```lm2
  document\hdf5\hdf5\H5VLcopy_connector_info(input_connector_id input_dst_vol_info input_src_vol_info)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ---------------------------------------------------------------------------
  function: H5VLcopy_connector_info

  Назначение: копирует информационный object соединителя VOL.

  </details>

  **Реализация C:** [H5VLcallback.c:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-454)

  Источник: [H5VLcallback.c:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-443) · [H5VLconnector_passthru.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=ru#line-144) · [Адаптер LMX: document.lm2:54517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-54517)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_dd7e744ab216a22a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLfind_opt_operation`](../../docs/core_catalog/bindings/document.lm2#L43616)

  **Форма вызова [`H5VLfind_opt_operation`](../../docs/core_catalog/bindings/document.lm2#L43616):**

  ```lm2
  document\hdf5\hdf5\H5VLfind_opt_operation(input_subcls input_op_name input_op_val)
  ```

  **Реализация C:** [H5VL.c:981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=ru#line-981)

  Источник: [H5VLconnector.h:1111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector.h&lang=ru#line-1111) · [Адаптер LMX: document.lm2:43607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-43607)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_05458e8fe6b81755).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLfree_connector_info`](../../docs/core_catalog/bindings/document.lm2#L52401)

  --------------------------------------------------------------------------- function: H5VLfree_connector_info

  **Результат:** Успех: Неотрицательный
  Неудача: отрицательная

  ---------------------------------------------------------------------------

  **Форма вызова [`H5VLfree_connector_info`](../../docs/core_catalog/bindings/document.lm2#L52401):**

  ```lm2
  document\hdf5\hdf5\H5VLfree_connector_info(input_connector_id input_vol_info)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Назначение: бесплатный информационный object соединителя VOL.

  </details>

  **Реализация C:** [H5VLcallback.c:623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-623)

  Источник: [H5VLcallback.c:612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-612) · [H5VLconnector_passthru.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=ru#line-147) · [Адаптер LMX: document.lm2:52391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-52391)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_7ffb249cc68fd3b3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLfree_lib_state`](../../docs/core_catalog/bindings/document.lm2#L58998)

  --------------------------------------------------------------------------- function: H5VLfree_lib_state

  **Результат:** Успех: Неотрицательный
  Неудача: отрицательная

  ---------------------------------------------------------------------------

  **Форма вызова [`H5VLfree_lib_state`](../../docs/core_catalog/bindings/document.lm2#L58998):**

  ```lm2
  document\hdf5\hdf5\H5VLfree_lib_state(input_state)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: Освободить полученное состояние библиотеки.

  Примечание. Эта процедура — _only_ для авторов соединителей HDF5 VOL !  Это _not_ часть общедоступного API для разработчиков приложений HDF5.

  Примечание. Эту подпрограмму следует вызывать как "pair" с H5VLretrieve_lib_state.

  </details>

  **Реализация C:** [H5VL.c:861](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=ru#line-861)

  Источник: [H5VL.c:844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=ru#line-844) · [H5VLconnector_passthru.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=ru#line-129) · [Адаптер LMX: document.lm2:58990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-58990)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_6b19e082e7a2df48).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLfree_wrap_ctx`](../../docs/core_catalog/bindings/document.lm2#L57428)

  --------------------------------------------------------------------------- function: H5VLfree_wrap_ctx

  **Результат:** Успех: Неотрицательный
  Неудача: отрицательная

  ---------------------------------------------------------------------------

  **Форма вызова [`H5VLfree_wrap_ctx`](../../docs/core_catalog/bindings/document.lm2#L57428):**

  ```lm2
  document\hdf5\hdf5\H5VLfree_wrap_ctx(input_wrap_ctx input_connector_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: Освободить context переноса object соединителя VOL.

  </details>

  **Реализация C:** [H5VLcallback.c:1000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-1000)

  Источник: [H5VLcallback.c:989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-989) · [H5VLconnector_passthru.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=ru#line-136) · [Адаптер LMX: document.lm2:57418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-57418)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_ee2331546198ffc7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLget_cap_flags`](../../docs/core_catalog/bindings/document.lm2#L55152)

  **Форма вызова [`H5VLget_cap_flags`](../../docs/core_catalog/bindings/document.lm2#L55152):**

  ```lm2
  document\hdf5\hdf5\H5VLget_cap_flags(input_connector_id input_cap_flags)
  ```

  **Реализация C:** [H5VLcallback.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-300)

  Источник: [H5VLconnector_passthru.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=ru#line-141) · [Адаптер LMX: document.lm2:55145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-55145)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_c53b4b517fe62a1d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLget_connector_id`](../../docs/core_catalog/bindings/document.lm2#L42401)

  ------------------------------------------------------------------------- function: H5VLget_connector_id

  **Результат:** Действительный разъем VOL ID. Этот ID необходимо будет закрыть с помощью H5VLclose().

  H5I_INVALID_HID при ошибке.

  -------------------------------------------------------------------------

  **Форма вызова [`H5VLget_connector_id`](../../docs/core_catalog/bindings/document.lm2#L42401):**

  ```lm2
  document\hdf5\hdf5\H5VLget_connector_id(input_obj_id)
  ```

  <a id="worked-capi_b8519af9c2a2e174"></a>
  **Пример на LMX · `H5VLget_connector_id`**

  Соберём входные данные для `H5VLget_connector_id` в одном описании метода.

  ```lm2
  ReadH5VLgetConnectorId:
      document\hdf5\hdf5\hid_t: obj_id
      return: document\hdf5\hdf5\hid_t
      run:
          return: document\hdf5\hdf5\H5VLget_connector_id(obj_id)
  ```

  При вызове `run` получим значение типа `hid_t`. Его можно передать следующему методу с таким же типом входа.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: извлекает соединитель VOL ID для данного object ID.

  </details>

  **Реализация C:** [H5VL.c:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=ru#line-290)

  Источник: [H5VL.c:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=ru#line-277) · [H5VLpublic.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLpublic.h&lang=ru#line-318) · [Адаптер LMX: document.lm2:42393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-42393)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_b8519af9c2a2e174).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLget_connector_id_by_name`](../../docs/core_catalog/bindings/document.lm2#L41461)

  H5VLget_connector_id_by_name() извлекает идентификатор зарегистрированного соединителя VOL с именем `name.`. Идентификатор должен быть закрыт с помощью H5VLclose(), когда он больше не используется.

  **Результат:** \hid_t{Разъем VOL}

  Действительный соединитель VOL ID, если соединитель с таким именем зарегистрирован. Этот ID необходимо будет закрыть с помощью H5VLclose().

  H5I_INVALID_HID в случае ошибки или если разъем VOL с таким именем не зарегистрирован.

  -------------------------------------------------------------------------

  **Форма вызова [`H5VLget_connector_id_by_name`](../../docs/core_catalog/bindings/document.lm2#L41461):**

  ```lm2
  document\hdf5\hdf5\H5VLget_connector_id_by_name(input_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5VLget_connector_id_by_name

  Цель: Получает ID для зарегистрированного соединителя VOL.

  с: 1.12.0

  </details>

  **Реализация C:** [H5VL.c:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=ru#line-324)

  Источник: [H5VL.c:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=ru#line-309) · [H5VLpublic.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLpublic.h&lang=ru#line-333) · [Адаптер LMX: document.lm2:41451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-41451)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_623068519831a2b7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLget_connector_id_by_value`](../../docs/core_catalog/bindings/document.lm2#L41064)

  H5VLget_connector_id_by_value() извлекает идентификатор зарегистрированного соединителя VOL со значением `connector_value.`. Идентификатор необходимо будет закрыть с помощью H5VLclose().

  **Результат:** \hid_t{Разъем VOL}

  Действительный соединитель VOL ID, если соединитель с таким значением зарегистрирован. Этот ID необходимо будет закрыть с помощью H5VLclose().

  H5I_INVALID_HID при ошибке или если разъем VOL с таким значением не зарегистрирован.

  -------------------------------------------------------------------------

  **Форма вызова [`H5VLget_connector_id_by_value`](../../docs/core_catalog/bindings/document.lm2#L41064):**

  ```lm2
  document\hdf5\hdf5\H5VLget_connector_id_by_value(input_connector_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  connector_value имеет type H5VL_class_value_t, который определен в H5VLpublic.h следующим образом:
  это H5VL_class_value_t_snip

  Допустимые идентификаторы соединителей VOL могут иметь значения от 0 до 255 для соединителей, определенных библиотекой HDF5. Значения от 256 до 511 доступны для тестирования новых разъемов. Последующие значения необходимо получить, обратившись в службу поддержки HDF.

  -------------------------------------------------------------------------
  function: H5VLget_connector_id_by_value

  Цель: Получает ID для зарегистрированного соединителя VOL.

  с: 1.12.0

  </details>

  **Реализация C:** [H5VL.c:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=ru#line-364)

  Источник: [H5VL.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=ru#line-349) · [H5VLpublic.h:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLpublic.h&lang=ru#line-347) · [Адаптер LMX: document.lm2:41054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-41054)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_904bcaf1d3e946f7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLget_connector_name`](../../docs/core_catalog/bindings/document.lm2#L53540)

  H5VLget_connector_name() извлекает до `size` элементов имени VOL `name`, связанных с идентификатором object или файла \p id.

  **Результат:** Возвращает длину имени соединителя в случае успеха и отрицательное значение в случае неудачи.

  **Форма вызова [`H5VLget_connector_name`](../../docs/core_catalog/bindings/document.lm2#L53540):**

  ```lm2
  document\hdf5\hdf5\H5VLget_connector_name(input_id input_name input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Передача pointer размера NULL вернет размер имени соединителя. Это можно использовать для определения размера buffer, выделяемого для имени.

  с: 1.12.0

  </details>

  **Реализация C:** [H5VL.c:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=ru#line-407)

  Источник: [H5VLpublic.h:370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLpublic.h&lang=ru#line-370) · [Адаптер LMX: document.lm2:53518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53518) · [H5VLpublic.h:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLpublic.h&lang=ru#line-389) · [Адаптер LMX: document.lm2:53518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53518)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_21116e635348ebd3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLget_file_type`](../../docs/core_catalog/bindings/document.lm2#L57567)

  ------------------------------------------------------------------------- function: H5VLget_file_type

  **Результат:** Неотрицательный в случае успеха/Отрицательный в случае неудачи

  -------------------------------------------------------------------------

  **Форма вызова [`H5VLget_file_type`](../../docs/core_catalog/bindings/document.lm2#L57567):**

  ```lm2
  document\hdf5\hdf5\H5VLget_file_type(input_file_obj input_connector_id input_dtype_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: возвращает копию dtype_id с указанием ее местоположения в файле, с обновленным размером и т. д.

  </details>

  **Реализация C:** [H5VL.c:676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=ru#line-676)

  Источник: [H5VL.c:665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=ru#line-665) · [H5VLconnector.h:1104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector.h&lang=ru#line-1104) · [Адаптер LMX: document.lm2:57555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-57555)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_26c57f408071e417).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLget_object`](../../docs/core_catalog/bindings/document.lm2#L57391)

  Сквозные callback

  **Результат:** Успех: не NULL
  Ошибка: NULL.

  ---------------------------------------------------------------------------

  **Форма вызова [`H5VLget_object`](../../docs/core_catalog/bindings/document.lm2#L57391):**

  ```lm2
  document\hdf5\hdf5\H5VLget_object(input_obj input_connector_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ---------------------------------------------------------------------------
  function: H5VLget_object

  Цель: извлекает базовый object.

  </details>

  **Реализация C:** [H5VLcallback.c:769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-769)

  Источник: [H5VLcallback.c:758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-758) · [H5VLconnector_passthru.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=ru#line-131) · [Адаптер LMX: document.lm2:57381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-57381)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_1429d40b95d78bed).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLget_value`](../../docs/core_catalog/bindings/document.lm2#L53255)

  **Форма вызова [`H5VLget_value`](../../docs/core_catalog/bindings/document.lm2#L53255):**

  ```lm2
  document\hdf5\hdf5\H5VLget_value(input_connector_id input_conn_value)
  ```

  **Реализация C:** [H5VLcallback.c:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-330)

  Источник: [H5VLconnector_passthru.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=ru#line-142) · [Адаптер LMX: document.lm2:53248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-53248)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_038e0a8074554e1a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLget_wrap_ctx`](../../docs/core_catalog/bindings/document.lm2#L58075)

  **Форма вызова [`H5VLget_wrap_ctx`](../../docs/core_catalog/bindings/document.lm2#L58075):**

  ```lm2
  document\hdf5\hdf5\H5VLget_wrap_ctx(input_obj input_connector_id input_wrap_ctx)
  ```

  **Реализация C:** [H5VLcallback.c:812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-812)

  Источник: [H5VLconnector_passthru.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=ru#line-133) · [Адаптер LMX: document.lm2:58066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-58066)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_5c53aaa4b64fc292).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLinitialize`](../../docs/core_catalog/bindings/document.lm2#L41739)

  Публичные оболочки для общих callback

  **Результат:** Успех: Неотрицательный
  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5VLinitialize`](../../docs/core_catalog/bindings/document.lm2#L41739):**

  ```lm2
  document\hdf5\hdf5\H5VLinitialize(input_connector_id input_vipl_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5VLinitialize

  Цель: вызывает callback для конкретного соединителя для инициализации соединителя.

  </details>

  **Реализация C:** [H5VLcallback.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-224)

  Источник: [H5VLcallback.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-213) · [H5VLconnector_passthru.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=ru#line-138) · [Адаптер LMX: document.lm2:41729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-41729)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_a4b9713f5b5f5a2d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLintrospect_get_cap_flags`](../../docs/core_catalog/bindings/document.lm2#L45816)

  **Форма вызова [`H5VLintrospect_get_cap_flags`](../../docs/core_catalog/bindings/document.lm2#L45816):**

  ```lm2
  document\hdf5\hdf5\H5VLintrospect_get_cap_flags(input_info input_connector_id input_cap_flags)
  ```

  **Реализация C:** [H5VLcallback.c:6575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-6575)

  Источник: [H5VLconnector_passthru.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=ru#line-261) · [Адаптер LMX: document.lm2:45807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-45807)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_f8b20924e4a56ba8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLintrospect_get_conn_cls`](../../docs/core_catalog/bindings/document.lm2#L57446)

  Публичные оболочки для callback самоанализа соединителя/контейнера

  **Форма вызова [`H5VLintrospect_get_conn_cls`](../../docs/core_catalog/bindings/document.lm2#L57446):**

  ```lm2
  document\hdf5\hdf5\H5VLintrospect_get_conn_cls(input_obj input_connector_id input_lvl input_conn_cls)
  ```

  **Реализация C:** [H5VLcallback.c:6497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-6497)

  Источник: [H5VLconnector_passthru.h:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=ru#line-258) · [Адаптер LMX: document.lm2:57433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-57433) · [H5VLconnector_passthru.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=ru#line-259) · [Адаптер LMX: document.lm2:57433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-57433)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_1aaf9802687b600a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLintrospect_opt_query`](../../docs/core_catalog/bindings/document.lm2#L57483)

  **Форма вызова [`H5VLintrospect_opt_query`](../../docs/core_catalog/bindings/document.lm2#L57483):**

  ```lm2
  document\hdf5\hdf5\H5VLintrospect_opt_query(input_obj input_connector_id input_subcls input_opt_type input_flags)
  ```

  **Реализация C:** [H5VLcallback.c:6683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-6683)

  Источник: [H5VLconnector_passthru.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=ru#line-262) · [Адаптер LMX: document.lm2:57470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-57470)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_039ba775c3e05f39).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLis_connector_registered_by_name`](../../docs/core_catalog/bindings/document.lm2#L41474)

  H5VLis_connector_registered_by_name() проверяет, зарегистрирован ли class VOL или нет, в соответствии с указанным именем соединителя.

  **Результат:** \htri_t

  >0 , если соединитель VOL с таким именем зарегистрирован 0, если соединитель VOL с таким именем не зарегистрирован <0 при ошибках

  -------------------------------------------------------------------------

  **Форма вызова [`H5VLis_connector_registered_by_name`](../../docs/core_catalog/bindings/document.lm2#L41474):**

  ```lm2
  document\hdf5\hdf5\H5VLis_connector_registered_by_name(input_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5VLis_connector_registered_by_name

  Цель: Проверяет, зарегистрирован ли class VOL в соответствии с предоставленным именем соединителя.

  с: 1.12.0

  </details>

  **Реализация C:** [H5VL.c:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=ru#line-236)

  Источник: [H5VL.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=ru#line-223) · [H5VLpublic.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLpublic.h&lang=ru#line-281) · [Адаптер LMX: document.lm2:41465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-41465)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_5de20a957a495a65).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLis_connector_registered_by_value`](../../docs/core_catalog/bindings/document.lm2#L41077)

  H5VLis_connector_registered_by_value() проверяет, зарегистрирован ли class VOL, в соответствии с указанным значением соединителя \p connector_value.

  **Результат:** \htri_t

  >0 , если соединитель VOL с этим значением был зарегистрирован 0, если соединитель VOL с этим значением не был зарегистрирован <0 при ошибках

  -------------------------------------------------------------------------

  **Форма вызова [`H5VLis_connector_registered_by_value`](../../docs/core_catalog/bindings/document.lm2#L41077):**

  ```lm2
  document\hdf5\hdf5\H5VLis_connector_registered_by_value(input_connector_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  connector_value имеет type H5VL_class_value_t, который определен в H5VLpublic.h следующим образом:
  это H5VL_class_value_t_snip

  Допустимые идентификаторы соединителей VOL могут иметь значения от 0 до 255 для соединителей, определенных библиотекой HDF5. Значения от 256 до 511 доступны для тестирования новых разъемов. Последующие значения необходимо получить, обратившись в службу поддержки HDF.

  -------------------------------------------------------------------------
  function: H5VLis_connector_registered_by_value

  Цель: Проверяет, зарегистрирован ли class VOL в соответствии с указанным значением соединителя (ID).

  с: 1.12.0

  </details>

  **Реализация C:** [H5VL.c:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=ru#line-263)

  Источник: [H5VL.c:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=ru#line-250) · [H5VLpublic.h:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLpublic.h&lang=ru#line-295) · [Адаптер LMX: document.lm2:41068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-41068)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_458f19376f78f04a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLnative_addr_to_token`](../../docs/core_catalog/bindings/document.lm2#L50939)

  Этот вызов API сопоставляет address файлового format до VOL haddr_t  с более общими token H5O_token_t, используемыми VOL.

  **Результат:** \herr_t

  SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Форма вызова [`H5VLnative_addr_to_token`](../../docs/core_catalog/bindings/document.lm2#L50939):**

  ```lm2
  document\hdf5\hdf5\H5VLnative_addr_to_token(input_loc_id input_addr input_token)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5VLnative_addr_to_token

  Цель: Преобразует собственный VOL haddr_t address в абстрактный token VOL.

  с: 1.12.0

  </details>

  **Реализация C:** [H5VLnative.c:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLnative.c&lang=ru#line-374)

  Источник: [H5VLnative.c:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLnative.c&lang=ru#line-364) · [H5VLnative.h:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLnative.h&lang=ru#line-526) · [Адаптер LMX: document.lm2:50927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-50927)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_b55270eda753ab14).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLnative_token_to_addr`](../../docs/core_catalog/bindings/document.lm2#L46405)

  Этот вызов API сопоставляет общие token H5O_token_t, используемые VOL, с address собственного format файлов до VOL haddr_t .

  **Результат:** \herr_t

  SUCCEED/FAIL

  -------------------------------------------------------------------------

  **Форма вызова [`H5VLnative_token_to_addr`](../../docs/core_catalog/bindings/document.lm2#L46405):**

  ```lm2
  document\hdf5\hdf5\H5VLnative_token_to_addr(input_loc_id input_token input_addr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5VLnative_token_to_addr

  Цель: Преобразует абстрактный token VOL в собственный VOL haddr_t address.

  с: 1.12.0

  </details>

  **Реализация C:** [H5VLnative.c:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLnative.c&lang=ru#line-467)

  Источник: [H5VLnative.c:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLnative.c&lang=ru#line-457) · [H5VLnative.h:543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLnative.h&lang=ru#line-543) · [Адаптер LMX: document.lm2:46394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-46394)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_dbab92bf890a4b57).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLopen_lib_context`](../../docs/core_catalog/bindings/document.lm2#L59167)

  Открывает новый внутренний context для библиотеки HDF5. Возвращенный context (через parameter OUT) должен быть передан в H5VLclose_lib_context(), чтобы завершить context библиотеки и освободить ресурсы.

  **Результат:** Возвращает неотрицательное значение, если установлен `*context`; в противном случае возвращает отрицательное значение, если `*context` не установлен.

  **Форма вызова [`H5VLopen_lib_context`](../../docs/core_catalog/bindings/document.lm2#L59167):**

  ```lm2
  document\hdf5\hdf5\H5VLopen_lib_context(input_context)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: \vol_only_api

  с: 2.0.0

  </details>

  **Реализация C:** [H5VL.c:772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=ru#line-772)

  Источник: [H5VLconnector_passthru.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=ru#line-87) · [Адаптер LMX: document.lm2:59158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-59158) · [H5VLconnector_passthru.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=ru#line-107) · [Адаптер LMX: document.lm2:59158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-59158)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_3a16f740cf733839).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLoptional`](../../docs/core_catalog/bindings/document.lm2#L57971)

  Публичные оболочки для общего callback 'optional'

  **Форма вызова [`H5VLoptional`](../../docs/core_catalog/bindings/document.lm2#L57971):**

  ```lm2
  document\hdf5\hdf5\H5VLoptional(input_obj input_connector_id input_args input_dxpl_id input_req)
  ```

  **Реализация C:** [H5VLcallback.c:8223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-8223)

  Источник: [H5VLconnector_passthru.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=ru#line-291) · [Адаптер LMX: document.lm2:57906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-57906) · [H5VLconnector_passthru.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=ru#line-292) · [Адаптер LMX: document.lm2:57906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-57906)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_adff6db7a7872294).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLquery_optional`](../../docs/core_catalog/bindings/document.lm2#L46800)

  **Результат:** \herr_t

  **Форма вызова [`H5VLquery_optional`](../../docs/core_catalog/bindings/document.lm2#L46800):**

  ```lm2
  document\hdf5\hdf5\H5VLquery_optional(input_obj_id input_subcls input_opt_type input_flags)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  с: 1.12.1

  </details>

  **Реализация C:** [H5VL.c:892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=ru#line-892)

  Источник: [H5VLpublic.h:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLpublic.h&lang=ru#line-423) · [Адаптер LMX: document.lm2:46788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-46788) · [H5VLpublic.h:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLpublic.h&lang=ru#line-436) · [Адаптер LMX: document.lm2:46788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-46788)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_fd3d3a959690a51a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLregister_connector`](../../docs/core_catalog/bindings/document.lm2#L58625)

  H5VLregister_connector() регистрирует новый соединитель VOL как member class уровня виртуальных object. Этот идентификатор соединителя VOL действителен до тех пор, пока библиотека не будет закрыта или регистрация соединителя не будет отменена.

  **Результат:** \hid_t{Разъем VOL}

  Успех: соединитель VOL ID, который действует до тех пор, пока библиотека не будет закрыта или регистрация соединителя не будет отменена.

  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5VLregister_connector`](../../docs/core_catalog/bindings/document.lm2#L58625):**

  ```lm2
  document\hdf5\hdf5\H5VLregister_connector(input_cls input_vipl_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  vipl_id — это либо #H5P_DEFAULT, либо идентификатор списка свойств инициализации VOL class #H5P_VOL_INITIALIZE, созданного с помощью H5Pcreate(). При создании этот список свойств не содержит свойств библиотеки. Если автор соединителя VOL решит, что необходимы данные, специфичные для инициализации, их можно добавить в пустой список и получить с помощью соединителя в callback инициализации соединителя VOL.

  Список свойств инициализации VOL используется редко, поскольку большинство свойств, специфичных для VOL, добавляются в список свойств доступа к файлу посредством вызовов API соединителя, которые устанавливают соединитель VOL для открытия/создания файла. Для получения дополнительной информации см. \ref_vol_doc.

  H5VL_class_t , определенный в H5VLconnector.h исходного кода. Он содержит информацию о class для каждого разъема VOL:
  это H5VL_class_t_snip

  -------------------------------------------------------------------------
  function: H5VLregister_connector

  Цель: регистрирует новый соединитель VOL как member class уровня виртуальных object.

  VIPL_ID — это список свойств инициализации VOL, который необходимо создать с помощью H5Pcreate(H5P_VOL_INITIALIZE) (или H5P_DEFAULT).

  с: 1.12.0

  </details>

  **Реализация C:** [H5VL.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=ru#line-82)

  Источник: [H5VL.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=ru#line-64) · [H5VLconnector.h:1068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector.h&lang=ru#line-1068) · [Адаптер LMX: document.lm2:58613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-58613)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_4d0f7d179939ac33).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLregister_connector_by_name`](../../docs/core_catalog/bindings/document.lm2#L45537)

  H5VLregister_connector_by_name() регистрирует новый соединитель VOL с именем `connector_name` как member class слоя виртуальных object. Этот идентификатор соединителя VOL действителен до тех пор, пока библиотека не будет закрыта или регистрация соединителя не будет отменена.

  **Результат:** \hid_t{Разъем VOL}

  Успех: соединитель VOL ID, который действует до тех пор, пока библиотека не будет закрыта или регистрация соединителя не будет отменена.

  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5VLregister_connector_by_name`](../../docs/core_catalog/bindings/document.lm2#L45537):**

  ```lm2
  document\hdf5\hdf5\H5VLregister_connector_by_name(input_connector_name input_vipl_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  vipl_id — это либо #H5P_DEFAULT, либо идентификатор списка свойств инициализации VOL class #H5P_VOL_INITIALIZE, созданного с помощью H5Pcreate(). При создании этот список свойств не содержит свойств библиотеки. Если автор соединителя VOL решит, что необходимы данные, специфичные для инициализации, их можно добавить в пустой список и получить с помощью соединителя в callback инициализации соединителя VOL.

  Список свойств инициализации VOL используется редко, поскольку большинство свойств, специфичных для VOL, добавляются в список свойств доступа к файлу посредством вызовов API соединителя, которые устанавливают соединитель VOL для открытия/создания файла. Для получения дополнительной информации см. \ref_vol_doc.

  -------------------------------------------------------------------------
  function: H5VLregister_connector_by_name

  Цель: регистрирует новый соединитель VOL как member class уровня виртуальных object.

  VIPL_ID — это список свойств инициализации VOL, который необходимо создать с помощью H5Pcreate(H5P_VOL_INITIALIZE) (или H5P_DEFAULT).

  с: 1.12.0

  </details>

  **Реализация C:** [H5VL.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=ru#line-131)

  Источник: [H5VL.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=ru#line-113) · [H5VLpublic.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLpublic.h&lang=ru#line-214) · [Адаптер LMX: document.lm2:45524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-45524)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_29659db6af07c781).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLregister_connector_by_value`](../../docs/core_catalog/bindings/document.lm2#L43586)

  H5VLregister_connector_by_value() регистрирует новый соединитель VOL со значением connector_value как member class слоя виртуальных object. Этот идентификатор соединителя VOL действителен до тех пор, пока библиотека не будет закрыта или регистрация соединителя не будет отменена.

  **Результат:** \hid_t{Разъем VOL}

  Успех: соединитель VOL ID, который действует до тех пор, пока библиотека не будет закрыта или регистрация соединителя не будет отменена.

  Ошибка: H5I_INVALID_HID.

  -------------------------------------------------------------------------

  **Форма вызова [`H5VLregister_connector_by_value`](../../docs/core_catalog/bindings/document.lm2#L43586):**

  ```lm2
  document\hdf5\hdf5\H5VLregister_connector_by_value(input_connector_value input_vipl_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  connector_value имеет type H5VL_class_value_t, который определен в H5VLpublic.h следующим образом:
  это H5VL_class_value_t_snip

  Допустимые идентификаторы соединителей VOL могут иметь значения от 0 до 255 для соединителей, определенных библиотекой HDF5. Значения от 256 до 511 доступны для тестирования новых разъемов. Последующие значения необходимо получить, обратившись в службу поддержки HDF.

  vipl_id — это либо #H5P_DEFAULT, либо идентификатор списка свойств инициализации VOL class #H5P_VOL_INITIALIZE, созданного с помощью H5Pcreate(). При создании этот список свойств не содержит свойств библиотеки. Если автор соединителя VOL решит, что необходимы данные, специфичные для инициализации, их можно добавить в пустой список и получить с помощью соединителя в callback инициализации соединителя VOL.

  Список свойств инициализации VOL используется редко, поскольку большинство свойств, специфичных для VOL, добавляются в список свойств доступа к файлу посредством вызовов API соединителя, которые устанавливают соединитель VOL для открытия/создания файла. Для получения дополнительной информации см. \ref_vol_doc.

  -------------------------------------------------------------------------
  function: H5VLregister_connector_by_value

  Цель: регистрирует новый соединитель VOL как member class уровня виртуальных object.

  VIPL_ID — это список свойств инициализации VOL, который необходимо создать с помощью H5Pcreate(H5P_VOL_INITIALIZE) (или H5P_DEFAULT).

  с: 1.12.0

  </details>

  **Реализация C:** [H5VL.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=ru#line-187)

  Источник: [H5VL.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=ru#line-169) · [H5VLpublic.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLpublic.h&lang=ru#line-243) · [Адаптер LMX: document.lm2:43573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-43573)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_d7c2a4585359b4d6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLregister_opt_operation`](../../docs/core_catalog/bindings/document.lm2#L43624)

  Дополнительные операции, определяемые пользователем

  **Форма вызова [`H5VLregister_opt_operation`](../../docs/core_catalog/bindings/document.lm2#L43624):**

  ```lm2
  document\hdf5\hdf5\H5VLregister_opt_operation(input_subcls input_op_name input_op_val)
  ```

  **Реализация C:** [H5VL.c:943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=ru#line-943)

  Источник: [H5VLconnector.h:1109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector.h&lang=ru#line-1109) · [Адаптер LMX: document.lm2:43607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-43607) · [H5VLconnector.h:1110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector.h&lang=ru#line-1110) · [Адаптер LMX: document.lm2:43607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-43607)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_b727a36656908094).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLrequest_cancel`](../../docs/core_catalog/bindings/document.lm2#L58002)

  **Форма вызова [`H5VLrequest_cancel`](../../docs/core_catalog/bindings/document.lm2#L58002):**

  ```lm2
  document\hdf5\hdf5\H5VLrequest_cancel(input_req input_connector_id input_status)
  ```

  **Реализация C:** [H5VLcallback.c:7009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-7009)

  Источник: [H5VLconnector_passthru.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=ru#line-269) · [Адаптер LMX: document.lm2:57993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-57993)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_970628f2909d23b6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLrequest_free`](../../docs/core_catalog/bindings/document.lm2#L57414)

  ------------------------------------------------------------------------- function: H5VLrequest_free

  **Результат:** Успех: Неотрицательный
  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5VLrequest_free`](../../docs/core_catalog/bindings/document.lm2#L57414):**

  ```lm2
  document\hdf5\hdf5\H5VLrequest_free(input_req input_connector_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: Освобождает запрос

  </details>

  **Реализация C:** [H5VLcallback.c:7372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-7372)

  Источник: [H5VLcallback.c:7361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-7361) · [H5VLconnector_passthru.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=ru#line-272) · [Адаптер LMX: document.lm2:57404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-57404)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_1b322478f7c98fd4).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLrequest_notify`](../../docs/core_catalog/bindings/document.lm2#L57465)

  ------------------------------------------------------------------------- function: H5VLrequest_notify

  **Результат:** Успех: Неотрицательный
  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5VLrequest_notify`](../../docs/core_catalog/bindings/document.lm2#L57465):**

  ```lm2
  document\hdf5\hdf5\H5VLrequest_notify(input_req input_connector_id input_cb input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Назначение: регистрирует callback пользователя, который будет вызываться после завершения асинхронной операции.

  </details>

  **Реализация C:** [H5VLcallback.c:6902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-6902)

  Источник: [H5VLcallback.c:6890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-6890) · [H5VLconnector_passthru.h:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=ru#line-268) · [Адаптер LMX: document.lm2:57451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-57451)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_3679b139f6876464).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLrequest_optional`](../../docs/core_catalog/bindings/document.lm2#L57890)

  ------------------------------------------------------------------------- function: H5VLrequest_optional

  **Результат:** Успех: Неотрицательный
  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5VLrequest_optional`](../../docs/core_catalog/bindings/document.lm2#L57890):**

  ```lm2
  document\hdf5\hdf5\H5VLrequest_optional(input_req input_connector_id input_args)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Назначение: выполняет дополнительную операцию, специфичную для соединителя, для асинхронного запроса.

  </details>

  **Реализация C:** [H5VLcallback.c:7228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-7228)

  Источник: [H5VLcallback.c:7217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-7217) · [H5VLconnector_passthru.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=ru#line-271) · [Адаптер LMX: document.lm2:57877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-57877)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_ec990e05324bf7b1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLrequest_optional_op`](../../docs/core_catalog/bindings/document.lm2#L57901)

  ------------------------------------------------------------------------- function: H5VLrequest_optional_op

  **Результат:** Успех: Неотрицательный
  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5VLrequest_optional_op`](../../docs/core_catalog/bindings/document.lm2#L57901):**

  ```lm2
  document\hdf5\hdf5\H5VLrequest_optional_op(input_req input_connector_id input_args)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Назначение: выполняет дополнительную операцию, специфичную для соединителя, по запросу.

  </details>

  **Реализация C:** [H5VLcallback.c:7259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-7259)

  Источник: [H5VLcallback.c:7248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-7248) · [H5VLconnector.h:1129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector.h&lang=ru#line-1129) · [Адаптер LMX: document.lm2:57877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-57877)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_e4d2b70f5f53ae22).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLrequest_specific`](../../docs/core_catalog/bindings/document.lm2#L57988)

  ------------------------------------------------------------------------- function: H5VLrequest_specific

  **Результат:** Успех: Неотрицательный
  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5VLrequest_specific`](../../docs/core_catalog/bindings/document.lm2#L57988):**

  ```lm2
  document\hdf5\hdf5\H5VLrequest_specific(input_req input_connector_id input_args)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Назначение: выполняет операцию, специфичную для соединителя, по асинхронному запросу.

  </details>

  **Реализация C:** [H5VLcallback.c:7118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-7118)

  Источник: [H5VLcallback.c:7107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-7107) · [H5VLconnector_passthru.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=ru#line-270) · [Адаптер LMX: document.lm2:57976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-57976)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_08e962ef855897f1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLrequest_wait`](../../docs/core_catalog/bindings/document.lm2#L58092)

  Открытые оболочки для callback асинхронных запросов

  **Форма вызова [`H5VLrequest_wait`](../../docs/core_catalog/bindings/document.lm2#L58092):**

  ```lm2
  document\hdf5\hdf5\H5VLrequest_wait(input_req input_connector_id input_timeout input_status)
  ```

  **Реализация C:** [H5VLcallback.c:6792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-6792)

  Источник: [H5VLconnector_passthru.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=ru#line-265) · [Адаптер LMX: document.lm2:58080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-58080) · [H5VLconnector_passthru.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=ru#line-266) · [Адаптер LMX: document.lm2:58080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-58080)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_c54658e396da73e8).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLrestore_lib_state`](../../docs/core_catalog/bindings/document.lm2#L41553)

  -------------------------------------------------------------------------- function: H5VLrestore_lib_state

  **Результат:** Успех: Неотрицательный
  Неудача: отрицательная

  ---------------------------------------------------------------------------

  **Форма вызова [`H5VLrestore_lib_state`](../../docs/core_catalog/bindings/document.lm2#L41553):**

  ```lm2
  document\hdf5\hdf5\H5VLrestore_lib_state(input_state)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: Восстанавливает внутреннее состояние библиотеки HDF5.

  Примечание. Эта процедура — _only_ для авторов соединителей HDF5 VOL !  Это _not_ часть общедоступного API для разработчиков приложений HDF5.

  </details>

  **Реализация C:** [H5VL.c:805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=ru#line-805)

  Источник: [H5VL.c:791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=ru#line-791) · [H5VLconnector_passthru.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=ru#line-108) · [Адаптер LMX: document.lm2:41545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-41545)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_d9bdbe075cb01e88).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLretrieve_lib_state`](../../docs/core_catalog/bindings/document.lm2#L59177)

  context библиотеки и процедуры состояния

  **Форма вызова [`H5VLretrieve_lib_state`](../../docs/core_catalog/bindings/document.lm2#L59177):**

  ```lm2
  document\hdf5\hdf5\H5VLretrieve_lib_state(input_state)
  ```

  **Реализация C:** [H5VL.c:752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=ru#line-752)

  Источник: [H5VLconnector_passthru.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=ru#line-85) · [Адаптер LMX: document.lm2:59171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-59171) · [H5VLconnector_passthru.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=ru#line-86) · [Адаптер LMX: document.lm2:59171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-59171)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_4044df973c9eacfb).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLterminate`](../../docs/core_catalog/bindings/document.lm2#L41715)

  ------------------------------------------------------------------------- function: H5VLterminate

  **Результат:** Успех: Неотрицательный
  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5VLterminate`](../../docs/core_catalog/bindings/document.lm2#L41715):**

  ```lm2
  document\hdf5\hdf5\H5VLterminate(input_connector_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: вызывает callback для конкретного соединителя, чтобы завершить работу соединителя.

  </details>

  **Реализация C:** [H5VLcallback.c:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-262)

  Источник: [H5VLcallback.c:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-251) · [H5VLconnector_passthru.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=ru#line-140) · [Адаптер LMX: document.lm2:41698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-41698)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_5f6ee55e9c7bb960).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLtoken_cmp`](../../docs/core_catalog/bindings/document.lm2#L58061)

  Публичные оболочки для callback token

  **Результат:** Успех: неотрицательный, с *cmp_value, установленным в положительное значение, если token1 больше, чем token2, отрицательное, если token2 больше, чем token1, и ноль, если token1 и token2 равны.
  Неудача: отрицательная

  ---------------------------------------------------------------------------

  **Форма вызова [`H5VLtoken_cmp`](../../docs/core_catalog/bindings/document.lm2#L58061):**

  ```lm2
  document\hdf5\hdf5\H5VLtoken_cmp(input_obj input_connector_id input_token1 input_token2 input_cmp_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ---------------------------------------------------------------------------
  function: H5VLtoken_cmp

  Цель: сравнивает два token object соединителя VOL.

  Примечание. Оба token object должны относиться к одному и тому же class соединителя VOL.

  </details>

  **Реализация C:** [H5VLcallback.c:7894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-7894)

  Источник: [H5VLcallback.c:7878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-7878) · [H5VLconnector_passthru.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=ru#line-283) · [Адаптер LMX: document.lm2:58044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-58044)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_31ec4095d362f7c3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLtoken_from_str`](../../docs/core_catalog/bindings/document.lm2#L57336)

  --------------------------------------------------------------------------- function: H5VLtoken_from_str

  **Результат:** Успех: Неотрицательный
  Неудача: отрицательная

  ---------------------------------------------------------------------------

  **Форма вызова [`H5VLtoken_from_str`](../../docs/core_catalog/bindings/document.lm2#L57336):**

  ```lm2
  document\hdf5\hdf5\H5VLtoken_from_str(input_obj input_obj_type input_connector_id input_token_str input_token)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: десериализовать string в token object соединителя.

  </details>

  **Реализация C:** [H5VLcallback.c:8116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-8116)

  Источник: [H5VLcallback.c:8105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-8105) · [H5VLconnector_passthru.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=ru#line-288) · [Адаптер LMX: document.lm2:57320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-57320)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_a8364e4429c2c005).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLtoken_to_str`](../../docs/core_catalog/bindings/document.lm2#L57376)

  -------------------------------------------------------------------------- function: H5VLtoken_to_str

  **Результат:** Успех: Неотрицательный
  Неудача: отрицательная

  ---------------------------------------------------------------------------

  **Форма вызова [`H5VLtoken_to_str`](../../docs/core_catalog/bindings/document.lm2#L57376):**

  ```lm2
  document\hdf5\hdf5\H5VLtoken_to_str(input_obj input_obj_type input_connector_id input_token input_token_str)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: Сериализация token object соединителя в string.

  </details>

  **Реализация C:** [H5VLcallback.c:8004](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-8004)

  Источник: [H5VLcallback.c:7993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-7993) · [H5VLconnector_passthru.h:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=ru#line-286) · [Адаптер LMX: document.lm2:57360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-57360)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_9c63fa14770b6340).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLunregister_connector`](../../docs/core_catalog/bindings/document.lm2#L41725)

  H5VLunregister_connector() удаляет идентификатор соединителя VOL из библиотеки. Это не влияет на списки свойств доступа к файлам, которые были определены для использования соединителя VOL, или на любые файлы, которые уже открыты с помощью этого соединителя.

  **Результат:** \herr_t

  Успех: Неотрицательный
  Неудача: отрицательная

  -------------------------------------------------------------------------

  **Форма вызова [`H5VLunregister_connector`](../../docs/core_catalog/bindings/document.lm2#L41725):**

  ```lm2
  document\hdf5\hdf5\H5VLunregister_connector(input_connector_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  -------------------------------------------------------------------------
  function: H5VLunregister_connector

  Цель: Удаляет соединитель VOL ID из библиотеки. Это никоим образом не влияет на списки свойств доступа к файлам, которые были определены для использования этого соединителя VOL, или файлы, которые уже открыты с помощью этого соединителя.

  Собственный разъем VOL нельзя отменить, и попытки сделать это считаются ошибкой.

  внимание: H5VLunregister_connector() завершится ошибкой при попытке отменить регистрацию собственного соединителя VOL.

  с: 1.12.0

  </details>

  **Реализация C:** [H5VL.c:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=ru#line-474)

  Источник: [H5VL.c:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=ru#line-457) · [H5VLpublic.h:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLpublic.h&lang=ru#line-405) · [Адаптер LMX: document.lm2:41698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-41698)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_3f096d714f712483).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLunregister_opt_operation`](../../docs/core_catalog/bindings/document.lm2#L43602)

  --------------------------------------------------------------------------- function: H5VLunregister_opt_operation

  **Результат:** Успех: Неотрицательный
  Неудача: отрицательная

  ---------------------------------------------------------------------------

  **Форма вызова [`H5VLunregister_opt_operation`](../../docs/core_catalog/bindings/document.lm2#L43602):**

  ```lm2
  document\hdf5\hdf5\H5VLunregister_opt_operation(input_subcls input_op_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: отменить регистрацию необязательной операции для подкласса object VOL по имени.

  </details>

  **Реализация C:** [H5VL.c:1018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=ru#line-1018)

  Источник: [H5VL.c:1007](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=ru#line-1007) · [H5VLconnector.h:1112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector.h&lang=ru#line-1112) · [Адаптер LMX: document.lm2:43591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-43591)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_1638030b9a4816a6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLunwrap_object`](../../docs/core_catalog/bindings/document.lm2#L57400)

  --------------------------------------------------------------------------- function: H5VLunwrap_object

  **Результат:** Успех: не NULL
  Ошибка: NULL.

  ---------------------------------------------------------------------------

  **Форма вызова [`H5VLunwrap_object`](../../docs/core_catalog/bindings/document.lm2#L57400):**

  ```lm2
  document\hdf5\hdf5\H5VLunwrap_object(input_obj input_connector_id)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: Развернуть object из соединителя.

  </details>

  **Реализация C:** [H5VLcallback.c:968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-968)

  Источник: [H5VLcallback.c:957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-957) · [H5VLconnector_passthru.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=ru#line-135) · [Адаптер LMX: document.lm2:57381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-57381)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_e1919e81e65ac535).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLwrap_object`](../../docs/core_catalog/bindings/document.lm2#L57355)

  -------------------------------------------------------------------------- function: H5VLwrap_object

  **Результат:** Успех: не NULL
  Ошибка: NULL.

  ---------------------------------------------------------------------------

  **Форма вызова [`H5VLwrap_object`](../../docs/core_catalog/bindings/document.lm2#L57355):**

  ```lm2
  document\hdf5\hdf5\H5VLwrap_object(input_obj input_obj_type input_connector_id input_wrap_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: просит соединитель обернуть базовый object.

  </details>

  **Реализация C:** [H5VLcallback.c:896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-896)

  Источник: [H5VLcallback.c:885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLcallback.c&lang=ru#line-885) · [H5VLconnector_passthru.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=ru#line-134) · [Адаптер LMX: document.lm2:57341](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-57341)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_b82158e12984eabd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

- [`document\hdf5\H5VLwrap_register`](../../docs/core_catalog/bindings/document.lm2#L57315)

  --------------------------------------------------------------------------- function: H5VLwrap_register

  **Результат:** \hid_t{Разъем VOL}

  Успех: неотрицательный hid_t для object.
  Сбой: отрицательный (H5I_INVALID_HID)

  ---------------------------------------------------------------------------

  **Форма вызова [`H5VLwrap_register`](../../docs/core_catalog/bindings/document.lm2#L57315):**

  ```lm2
  document\hdf5\hdf5\H5VLwrap_register(input_obj input_type)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Цель: обернуть внутренний object "wrap context" и зарегистрировать hid_t для полученного object.

  Примечание. Эта процедура в основном предназначена для переноса object для callback подпрограммы итерации (т. е. callback из H5Aiterate*, H5Literate*/H5Lvisit* и H5Ovisit*).

  type должен быть class object, управляемым VOL (H5I_FILE,
  H5I_GROUP, H5I_DATATYPE, H5I_DATASET, H5I_MAP,  или H5I_ATTR).

  Примечание. Эта процедура в основном предназначена для упаковки object для callback подпрограммы итерации (т. е. callback из H5Aiterate*, H5Literate* / H5Lvisit* и H5Ovisit* ). Использование его в приложении вернет ошибку, указывающую, что context API недоступен или не может быть получен.

  </details>

  **Реализация C:** [H5VL.c:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=ru#line-556)

  Источник: [H5VL.c:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VL.c&lang=ru#line-537) · [H5VLconnector_passthru.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fhdf5%2Fsrc%2FH5VLconnector_passthru.h&lang=ru#line-59) · [Адаптер LMX: document.lm2:57304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-57304)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_hdf5.ru.md#method-capi_1a6492812041f346).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Hierarchical Data Format](https://ru.wikipedia.org/wiki/Hierarchical_Data_Format) · [Репозиторий: HDF5 core and complete HL C](https://github.com/HDFGroup/hdf5)

[Все группы операторов](../operators.ru.md) · [Иерархические научные данные](document-hdf5.ru.md)
