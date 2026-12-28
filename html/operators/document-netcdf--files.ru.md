# Открытие, создание и завершение

Открытие, создание и завершение — библиотеки netCDF и PnetCDF.

[Все группы операторов](../operators.ru.md) · [Многомерные научные данные](document-netcdf.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `document.netcdf`.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| netCDF | [Справка](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L69551) | Чтение и запись научных массивов, размерностей, переменных и метаданных. |
| PnetCDF | [Справка](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L78686) | Параллельный NetCDF предоставляет метаданные научных массивов и ввод-вывод через файловые дескрипторы с поддержкой MPI. |

<a id="purpose-files"></a>
## Открытие, создание и завершение

Создание задаёт формат и режим файла. В режиме описания объявляют измерения, типы и переменные, после чего передают данные; sync сохраняет изменения, close завершает работу с дескриптором.

### Открытие, создание и закрытие

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid`, `hid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `path`, `filename` | Имя объекта/атрибута или путь к файлу. При inq имя используется для поиска либо заполняется результатом, как указано в сигнатуре метода. |
| `ncidp`, `mode`, `cmode`, `chunksizehintp`, `initialsz`, `initialsize`, `memory`, `size` | Режим создания/открытия и место для идентификатора файла; память с размером задаёт источник in-memory. Параллельное открытие получает MPI comm и info. |

- [`document.netcdf\NC_RO_create`](../../docs/core_catalog/bindings/document.lm2#L70378)

  Уровни диспетчеризации, доступные read-only, могут использовать эти function для возврата NC_EPERM при всех попытках изменить файл.

  **Результат:** ::NC_EPERM Невозможно создавать файлы.

  **Форма вызова [`NC_RO_create`](../../docs/core_catalog/bindings/document.lm2#L70378):**

  ```lm2
  document.netcdf\netcdf\NC_RO_create(input_path input_cmode input_initialsz input_basepe input_chunksizehintp input_parameters input_arg7 input_arg8)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Запрещен доступ read-only.

  </details>

  **Реализация C:** [dreadonly.c:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdreadonly.c&lang=ru#line-254)

  Источник: [dreadonly.c:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdreadonly.c&lang=ru#line-237) · [netcdf_dispatch.h.in:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=ru#line-161) · [LMX adapter: document.lm2:70357](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-70357)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_76348b0f03daed75).

  <a id="reading-method-capi_76348b0f03daed75"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\cdl_hdr_close`](../../docs/core_catalog/bindings/document.lm2#L78761)

  **Форма вызова [`cdl_hdr_close`](../../docs/core_catalog/bindings/document.lm2#L78761):**

  ```lm2
  document.netcdf\pnetcdf\cdl_hdr_close(input_hid)
  ```

  **Реализация C:** [cdl_header_parser.c:659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fcdl_header_parser.c&lang=ru#line-659)

  Источник: [pnetcdf.h.in:4581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4581) · [LMX adapter: document.lm2:78756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-78756) · [cdl_header_parser.c:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fcdl_header_parser.c&lang=ru#line-680)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_1a5f665a92754bc1).

  <a id="reading-method-capi_1a5f665a92754bc1"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\cdl_hdr_open`](../../docs/core_catalog/bindings/document.lm2#L78901)

  Прототипы API-интерфейсов анализатора заголовков файлов CDF

  **Форма вызова [`cdl_hdr_open`](../../docs/core_catalog/bindings/document.lm2#L78901):**

  ```lm2
  document.netcdf\pnetcdf\cdl_hdr_open(input_filename input_hid)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Считывает файл заголовка CDL, анализирует его и сохраняет метаданные во внутреннем buffer. Возвращает ID для будущих запросов API для получения метаданных.

  </details>

  **Реализация C:** [cdl_header_parser.c:683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fcdl_header_parser.c&lang=ru#line-683)

  Источник: [cdl_header_parser.c:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fcdl_header_parser.c&lang=ru#line-680) · [pnetcdf.h.in:4576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4576) · [LMX adapter: document.lm2:78893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-78893)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_56867f82b2eaafe5).

  <a id="reading-method-capi_56867f82b2eaafe5"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc__create`](../../docs/core_catalog/bindings/document.lm2#L70481)

  Создайте файл netCDF с некоторыми дополнительными parameter, управляющими классическим кэшированием файлов.

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_ENOMEM Недостаточно memory в системе.
  ::NC_EHDFERR HDF5 error (только для файлов netCDF-4 ).
  ::NC_EFILEMETA Ошибка записи метаданных уровня файла netCDF-4  в файле HDF5. (Только для файлов netCDF-4 ).
  ::NC_EDISKLESS, если при создании файла в memory произошла ошибка.

  <h1>Примеры</h1>

  В этом примере мы создаем dataset netCDF с именем foo_large.nc; мы хотим, чтобы dataset создавался в текущем каталоге только в том случае, если dataset с таким именем еще не существует. Мы также указываем размер буфера и начальный размер файла.

  **Пример из документации:**

  ```c
   #include <netcdf.h>
   ...
   int status = NC_NOERR;
   int ncid;
   int intialsz = 2048;
   int *bufrsize;
   ...
  bufrsize = 1024;
   status = nc__create("foo.nc", NC_NOCLOBBER, initialsz, bufrsize, &ncid);
   if (status != NC_NOERR) handle_error(status);
  ```

  **Форма вызова [`nc__create`](../../docs/core_catalog/bindings/document.lm2#L70481):**

  ```lm2
  document.netcdf\netcdf\nc__create(input_path input_cmode input_initialsz input_chunksizehintp input_ncidp)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Как и nc_create(), эта function создает файл netCDF.

  Примечание. Эта function использует те же коды возврата, что и function nc_create().

  </details>

  **Реализация C:** [dfile.c:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=ru#line-500)

  Источник: [dfile.c:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=ru#line-433) · [netcdf.h:649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-649) · [LMX adapter: document.lm2:70451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-70451)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_3f15c36ca4a938b3).

  <a id="reading-method-capi_3f15c36ca4a938b3"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc__create_mp`](../../docs/core_catalog/bindings/document.lm2#L70402)

  Следующие function были написаны для поддержки старых систем Cray. Современные системы HPC больше не используют эти function, а вместо этого используют function nc_open_par()/nc_create_par() . Эти function сохранены для обеспечения обратной совместимости. Эти function работают так, как заявлено, но вы можете использовать только "processor element" 0..

  **Результат:** ::NC_NOERR Нет ошибок.

  **Форма вызова [`nc__create_mp`](../../docs/core_catalog/bindings/document.lm2#L70402):**

  ```lm2
  document.netcdf\netcdf\nc__create_mp(input_path input_cmode input_initialsz input_basepe input_chunksizehintp input_ncidp)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Создайте файл со специальными (устаревшими) настройками Cray.

  устарела: эта function использовалась в старые времена с Cray по адресу NCAR. Cray уже давно нет, и этот вызов поддерживается только для обратной совместимости. Вместо этого используйте nc_create().

  </details>

  **Реализация C:** [dfile.c:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=ru#line-573)

  Источник: [dfile.c:553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=ru#line-553) · [netcdf.h:1963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1963) · [LMX adapter: document.lm2:70383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-70383)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_eaf33541d77a35cb).

  <a id="reading-method-capi_eaf33541d77a35cb"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc__open`](../../docs/core_catalog/bindings/document.lm2#L70352)

  **Результат:** ::NC_NOERR Нет ошибок.

  ::NC_ENOMEM Недостаточно memory.

  ::NC_EHDFERR HDF5 ошибка. (Только файлы NetCDF-4.)

  ::NC_EDIMMETA Ошибка в метаданных измерения netCDF-4 . (Только файлы NetCDF-4.)

  **Форма вызова [`nc__open`](../../docs/core_catalog/bindings/document.lm2#L70352):**

  ```lm2
  document.netcdf\netcdf\nc__open(input_path input_mode input_chunksizehintp input_ncidp)
  ```

  **Реализация C:** [dfile.c:751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=ru#line-751)

  Источник: [dfile.c:699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=ru#line-699) · [netcdf.h:656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-656) · [LMX adapter: document.lm2:70328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-70328)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_99ad0d15b4ed6f15).

  <a id="reading-method-capi_99ad0d15b4ed6f15"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc__open_mp`](../../docs/core_catalog/bindings/document.lm2#L70201)

  Откройте файл netCDF с дополнительными parameter для Cray.

  **Результат:** ::NC_NOERR

  **Форма вызова [`nc__open_mp`](../../docs/core_catalog/bindings/document.lm2#L70201):**

  ```lm2
  document.netcdf\netcdf\nc__open_mp(input_path input_mode input_basepe input_chunksizehintp input_ncidp)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарела: эта function использовалась в старые времена с Cray по адресу NCAR. Cray уже давно нет, и этот вызов поддерживается только для обратной совместимости. Вместо этого используйте nc_open().

  </details>

  **Реализация C:** [dfile.c:904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=ru#line-904)

  Источник: [dfile.c:885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=ru#line-885) · [netcdf.h:1977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1977) · [LMX adapter: document.lm2:70187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-70187)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_362da34bf8e407c2).

  <a id="reading-method-capi_362da34bf8e407c2"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_abort`](../../docs/core_catalog/bindings/document.lm2#L69753)

  **Результат:** ::NC_NOERR Нет ошибок.

  <h1>Пример</h1>

  Вот пример использования nc_abort для отказа от переопределения dataset с именем foo.nc:

  **Пример из документации:**

  ```c
      #include <netcdf.h>
      ...
      int ncid, status, latid;
      ...
      status = nc_open("foo.nc", NC_WRITE, &ncid);
      if (status != NC_NOERR) handle_error(status);
      ...
      status = nc_redef(ncid);
      if (status != NC_NOERR) handle_error(status);
      ...
      status = nc_def_dim(ncid, "lat", 18L, &latid);
      if (status != NC_NOERR) {
      handle_error(status);
      status = nc_abort(ncid);
      if (status != NC_NOERR) handle_error(status);
      }
  ```

  **Форма вызова [`nc_abort`](../../docs/core_catalog/bindings/document.lm2#L69753):**

  ```lm2
  document.netcdf\netcdf\nc_abort(input_ncid)
  ```

  **Реализация C:** [dfile.c:1277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=ru#line-1277)

  Источник: [dfile.c:1233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=ru#line-1233) · [netcdf.h:1063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1063) · [LMX adapter: document.lm2:69732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-69732)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_ec7e4b862b136104).

  <a id="reading-method-capi_ec7e4b862b136104"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_close`](../../docs/core_catalog/bindings/document.lm2#L69761)

  **Результат:** ::NC_NOERR Нет ошибок.

  ::NC_EBADID Передан неверный идентификатор.

  ::NC_EBADGRPID ncid не содержал идентификатор корневой группы этого файла. (только NetCDF-4).

  <h1>Пример</h1>

  Вот пример использования nc_close для завершения определения нового dataset netCDF с именем foo.nc и выпуска его netCDF ID:.

  **Пример из документации:**

  ```c
      #include <netcdf.h>
      ...
      int status = NC_NOERR;
      int ncid;
      ...
      status = nc_create("foo.nc", NC_NOCLOBBER, &ncid);
      if (status != NC_NOERR) handle_error(status);

      ...   create dimensions, variables, attributes

      status = nc_close(ncid);
      if (status != NC_NOERR) handle_error(status);
  ```

  **Форма вызова [`nc_close`](../../docs/core_catalog/bindings/document.lm2#L69761):**

  ```lm2
  document.netcdf\netcdf\nc_close(input_ncid)
  ```

  **Реализация C:** [dfile.c:1330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=ru#line-1330)

  Источник: [dfile.c:1289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=ru#line-1289) · [netcdf.h:1066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1066) · [LMX adapter: document.lm2:69732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-69732)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_f1bbc81e42c605ea).

  <a id="reading-method-capi_f1bbc81e42c605ea"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_create`](../../docs/core_catalog/bindings/document.lm2#L70275)

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EEXIST Указание имени существующего файла, а также указание NC_NOCLOBBER.
  ::NC_EPERM Попытка создать файл netCDF в каталоге, в котором у вас нет разрешения на создание файлов.
  ::NC_ENOMEM Недостаточно memory в системе.
  ::NC_ENFILE Открыто слишком много файлов.
  ::NC_EHDFERR HDF5 error (только для файлов netCDF-4 ).
  ::NC_EFILEMETA Ошибка записи метаданных уровня файла netCDF-4  в файле HDF5. (Только для файлов netCDF-4 ).
  ::NC_EDISKLESS, если при создании файла в memory произошла ошибка.

  **Пример из документации:**

  ```c
       #include <netcdf.h>
       ...
       int status = NC_NOERR;
       int ncid;
       ...
       status = nc_create("foo.nc", NC_NOCLOBBER, &ncid);
       if (status != NC_NOERR) handle_error(status);
  ```

  **Форма вызова [`nc_create`](../../docs/core_catalog/bindings/document.lm2#L70275):**

  ```lm2
  document.netcdf\netcdf\nc_create(input_path input_cmode input_ncidp)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. При создании файла netCDF-4 file HDF5 отчет об ошибках отключается, если он включен. Это не мешает stack ошибок HDF5 записывать ошибки, а просто останавливает их отображение пользователю через stderr.

  <h1>Примеры</h1>

  В этом примере мы создаем dataset netCDF с именем foo.nc; мы хотим, чтобы dataset создавался в текущем каталоге только в том случае, если dataset с таким именем еще не существует:

  В этом примере мы создаем dataset netCDF с именем foo_large.nc. Он будет иметь format битового offset 64.

  В этом примере мы создаем dataset netCDF с именем foo_HDF5.nc. Он будет в format HDF5.

  В этом примере мы создаем dataset netCDF с именем foo_HDF5_classic.nc. Он будет в format HDF5, но не позволит использовать какие-либо расширенные функции netCDF-4 . То есть он будет соответствовать классической модели данных netCDF-3 .

  В этом примере мы создаем в memory классический dataset netCDF с именем diskless.nc, содержимое которого будет потеряно при вызове nc_close().

  В этом примере мы создаем в memory классический dataset netCDF с именем diskless.nc и указываем, что он должен быть постоянным в файле с именем diskless.nc при вызове nc_close().

  Вариант nc_create(), nc__create() ( (обратите внимание на подчеркивание double) позволяет пользователям указывать два parameter настройки для создаваемого файла.

  </details>

  **Реализация C:** [dfile.c:428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=ru#line-428)

  Источник: [dfile.c:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=ru#line-234) · [netcdf.h:653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-653) · [LMX adapter: document.lm2:70228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-70228)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_1e904b975530482c).

  <a id="reading-method-capi_1e904b975530482c"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_create_mem`](../../docs/core_catalog/bindings/document.lm2#L70446)

  **Результат:** ::NC_NOERR Нет ошибок.

  ::NC_ENOMEM Недостаточно memory.

  ::NC_EDISKLESS бездисковый ввод-вывод не включен при сбоях.

  ::NC_EINVAL и т. д. Другие ошибки, также возвращаемые nc_open.

  <h1>Examples</h1>

  В этом примере мы используем nc_create_mem() для создания классического dataset netCDF с именем foo.nc. Начальный размер установлен 4096.

  **Пример из документации:**

  ```c
      #include <netcdf.h>
      ...
      int status = NC_NOERR;
      int ncid;
      int mode = 0;
      size_t initialsize = 4096;
      ...
      status = nc_create_mem("foo.nc", mode, initialsize, &ncid);
      if (status != NC_NOERR) handle_error(status);
  ```

  **Форма вызова [`nc_create_mem`](../../docs/core_catalog/bindings/document.lm2#L70446):**

  ```lm2
  document.netcdf\netcdf\nc_create_mem(input_path input_mode input_initialsize input_ncidp)
  ```

  **Реализация C:** [dfile.c:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=ru#line-546)

  Источник: [dfile.c:507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=ru#line-507) · [netcdf_mem.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_mem.h&lang=ru#line-36) · [LMX adapter: document.lm2:70431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-70431)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_8a6d7bbdb15dd32f).

  <a id="reading-method-capi_8a6d7bbdb15dd32f"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_delete`](../../docs/core_catalog/bindings/document.lm2#L69654)

  Удалить файл.

  **Форма вызова [`nc_delete`](../../docs/core_catalog/bindings/document.lm2#L69654):**

  ```lm2
  document.netcdf\netcdf\nc_delete(input_path)
  ```

  **Реализация C:** [nc3internal.c:1687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibsrc%2Fnc3internal.c&lang=ru#line-1687)

  Источник: [netcdf.h:1959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1959) · [LMX adapter: document.lm2:69648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-69648) · [netcdf.h:1961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1961) · [LMX adapter: document.lm2:69648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-69648)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_86c302af97ea08fa).

  <a id="reading-method-capi_86c302af97ea08fa"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_delete_mp`](../../docs/core_catalog/bindings/document.lm2#L70058)

  Это устаревшая форма nc_delete(), поддерживаемая для обратной совместимости.

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EIO Не удалось удалить файл.
  ::NC_EINVAL Недействительная база. Должно быть 0.

  **Форма вызова [`nc_delete_mp`](../../docs/core_catalog/bindings/document.lm2#L70058):**

  ```lm2
  document.netcdf\netcdf\nc_delete_mp(input_path input_basepe)
  ```

  **Реализация C:** [nc3internal.c:1661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibsrc%2Fnc3internal.c&lang=ru#line-1661)

  Источник: [nc3internal.c:1648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibsrc%2Fnc3internal.c&lang=ru#line-1648) · [netcdf.h:1981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1981) · [LMX adapter: document.lm2:70049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-70049)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_5ca74d61fabe8e7b).

  <a id="reading-method-capi_5ca74d61fabe8e7b"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_open`](../../docs/core_catalog/bindings/document.lm2#L70323)

  Откройте существующий файл netCDF.

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EPERM Попытка создать файл netCDF в каталоге, где у вас нет разрешения на открытие файлов.
  ::NC_ENFILE Открыто слишком много файлов ::NC_ENOMEM Недостаточно memory.
  ::NC_EHDFERR HDF5 ошибка. (Только файлы NetCDF-4.) ::NC_EDIMMETA Ошибка в метаданных измерения netCDF-4 . (Только файлы NetCDF-4.)

  <h1>Примеры</h1>

  Вот пример использования nc_open() для открытия существующего dataset netCDF.
  назван foo.nc для закрытого доступа read-only:

  **Пример из документации:**

  ```c
  #include <netcdf.h>
    ...
  int status = NC_NOERR;
  int ncid;
    ...
  status = nc_open("foo.nc", 0, &ncid);
  if (status != NC_NOERR) handle_error(status);
  ```

  **Форма вызова [`nc_open`](../../docs/core_catalog/bindings/document.lm2#L70323):**

  ```lm2
  document.netcdf\netcdf\nc_open(input_path input_mode input_ncidp)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function открывает для доступа существующий dataset netCDF. Он автоматически определяет основной format файла. Используйте тот же вызов, чтобы открыть классический файл netCDF или файл netCDF-4 .

  Примечание. При открытии файла netCDF-4 файла HDF5 отчет об ошибках отключается, если он включен. Это не мешает stack ошибок HDF5 записывать ошибки, а просто останавливает их отображение пользователю через stderr.

  nc_open() возвращает значение NC_NOERR, если ошибок не произошло. В противном случае возвращаемый статус указывает на ошибку. Возможные причины ошибок:

  Обратите внимание, что nc_open(path,omode,ncidp) эквивалентен вызову nc__open(path,omode,NC_SIZEHINT_DEFAULT,NULL,ncidp).

  </details>

  **Реализация C:** [dfile.c:694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=ru#line-694)

  Источник: [dfile.c:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=ru#line-580) · [netcdf.h:660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-660) · [LMX adapter: document.lm2:70279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-70279)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_64d4f869fd1f1cf2).

  <a id="reading-method-capi_64d4f869fd1f1cf2"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_open_mem`](../../docs/core_catalog/bindings/document.lm2#L70426)

  Рассматривайте блок memory как файл; read-only

  **Результат:** ::NC_NOERR Нет ошибок.

  ::NC_ENOMEM Недостаточно memory.

  ::NC_EDISKLESS бездисковый ввод-вывод не включен при сбоях.

  ::NC_EINVAL и т. д. Другие ошибки, также возвращаемые nc_open.

  <h1>Examples</h1>

  Вот пример использования nc_open_mem() для открытия существующего dataset netCDF с именем foo.nc для закрытого доступа read-only. Он отличается от примера nc_open() тем, что предполагает, что содержимое foo.nc было прочитано в memory.

  **Пример из документации:**

  ```c
      #include <netcdf.h>
      #include <netcdf_mem.h>
      ...
      int status = NC_NOERR;
      int ncid;
      size_t size;
      void* memory;
      ...
      size = <compute file size of foo.nc in bytes>;
      memory = malloc(size);
      ...
      status = nc_open_mem("foo.nc", 0, size, memory, &ncid);
      if (status != NC_NOERR) handle_error(status);
  ```

  **Форма вызова [`nc_open_mem`](../../docs/core_catalog/bindings/document.lm2#L70426):**

  ```lm2
  document.netcdf\netcdf\nc_open_mem(input_path input_mode input_size input_memory input_ncidp)
  ```

  **Реализация C:** [dfile.c:806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=ru#line-806)

  Источник: [dfile.c:760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=ru#line-760) · [netcdf_mem.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_mem.h&lang=ru#line-33) · [LMX adapter: document.lm2:70407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-70407)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_20de77c96a571ac0).

  <a id="reading-method-capi_20de77c96a571ac0"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncabort`](../../docs/core_catalog/bindings/document.lm2#L69798)

  **Результат:** 0 для успеха, -1 для неудачи.

  **Форма вызова [`ncabort`](../../docs/core_catalog/bindings/document.lm2#L69798):**

  ```lm2
  document.netcdf\netcdf\ncabort(input_ncid)
  ```

  <a id="worked-capi_b335966267a3c2e3"></a>
  **Пример на LMX · `ncabort`**

  Проверим, успешно ли завершился вызов `ncabort`.

  ```lm2
  int:
      status := document.netcdf\netcdf\ncabort(ncid), succeeded := status = 0
  ```

  При успехе получим 1. При ошибке исходный код остаётся в `status`, по нему можно уточнить причину.

  **Реализация C:** [dv2i.c:700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=ru#line-700)

  Источник: [dv2i.c:689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=ru#line-689) · [netcdf.h:2060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-2060) · [LMX adapter: document.lm2:69732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-69732)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_b335966267a3c2e3).

  <a id="reading-method-capi_b335966267a3c2e3"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncclose`](../../docs/core_catalog/bindings/document.lm2#L69804)

  **Результат:** 0 для успеха, -1 для неудачи.

  **Форма вызова [`ncclose`](../../docs/core_catalog/bindings/document.lm2#L69804):**

  ```lm2
  document.netcdf\netcdf\ncclose(input_ncid)
  ```

  **Реализация C:** [dv2i.c:606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=ru#line-606)

  Источник: [dv2i.c:594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=ru#line-594) · [netcdf.h:2063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-2063) · [LMX adapter: document.lm2:69732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-69732)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_a8ca283c58604453).

  <a id="reading-method-capi_a8ca283c58604453"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nccreate`](../../docs/core_catalog/bindings/document.lm2#L70070)

  **Результат:** ncid созданного файла.

  **Форма вызова [`nccreate`](../../docs/core_catalog/bindings/document.lm2#L70070):**

  ```lm2
  document.netcdf\netcdf\nccreate(input_path input_cmode)
  ```

  **Реализация C:** [dv2i.c:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=ru#line-511)

  Источник: [dv2i.c:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=ru#line-498) · [netcdf.h:2042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-2042) · [LMX adapter: document.lm2:70062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-70062)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_ab9dd7cc6b30b010).

  <a id="reading-method-capi_ab9dd7cc6b30b010"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncopen`](../../docs/core_catalog/bindings/document.lm2#L70082)

  **Результат:** ncid созданного файла.

  **Форма вызова [`ncopen`](../../docs/core_catalog/bindings/document.lm2#L70082):**

  ```lm2
  document.netcdf\netcdf\ncopen(input_path input_mode)
  ```

  **Реализация C:** [dv2i.c:536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=ru#line-536)

  Источник: [dv2i.c:523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=ru#line-523) · [netcdf.h:2045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-2045) · [LMX adapter: document.lm2:70074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-70074)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_20b4cd0583b3b357).

  <a id="reading-method-capi_20b4cd0583b3b357"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

### Режим описания, заполнение и сохранение

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `fillmode`, `old_modep`, `h_minfree`, `v_align`, `v_minfree`, `r_align` | Режим заполнения и его прежнее значение; параметры enddef резервируют место заголовка/данных и выравнивают размещение переменных и записей. |

- [`document.netcdf\NC_RO__enddef`](../../docs/core_catalog/bindings/document.lm2#L77133)

  Запрещен доступ read-only.

  **Результат:** ::NC_EPERM Не разрешено.

  **Форма вызова [`NC_RO__enddef`](../../docs/core_catalog/bindings/document.lm2#L77133):**

  ```lm2
  document.netcdf\netcdf\NC_RO__enddef(input_ncid input_h_minfree input_v_align input_v_minfree input_r_align)
  ```

  **Реализация C:** [dreadonly.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdreadonly.c&lang=ru#line-217)

  Источник: [dreadonly.c:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdreadonly.c&lang=ru#line-204) · [netcdf_dispatch.h.in:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=ru#line-167) · [LMX adapter: document.lm2:77121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-77121)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_9d3ee5b5091df00f).

  <a id="reading-method-capi_9d3ee5b5091df00f"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\NC_RO_redef`](../../docs/core_catalog/bindings/document.lm2#L69739)

  Запрещен доступ read-only.

  **Результат:** ::NC_EPERM Не разрешено.

  **Форма вызова [`NC_RO_redef`](../../docs/core_catalog/bindings/document.lm2#L69739):**

  ```lm2
  document.netcdf\netcdf\NC_RO_redef(input_ncid)
  ```

  **Реализация C:** [dreadonly.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdreadonly.c&lang=ru#line-199)

  Источник: [dreadonly.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdreadonly.c&lang=ru#line-190) · [netcdf_dispatch.h.in:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=ru#line-166) · [LMX adapter: document.lm2:69732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-69732)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_9a52372ebf3f8af0).

  <a id="reading-method-capi_9a52372ebf3f8af0"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\NC_RO_set_fill`](../../docs/core_catalog/bindings/document.lm2#L75057)

  Запрещен доступ read-only.

  **Результат:** ::NC_EPERM Не разрешено.

  **Форма вызова [`NC_RO_set_fill`](../../docs/core_catalog/bindings/document.lm2#L75057):**

  ```lm2
  document.netcdf\netcdf\NC_RO_set_fill(input_ncid input_fillmode input_old_modep)
  ```

  **Реализация C:** [dreadonly.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdreadonly.c&lang=ru#line-185)

  Источник: [dreadonly.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdreadonly.c&lang=ru#line-174) · [netcdf_dispatch.h.in:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=ru#line-184) · [LMX adapter: document.lm2:75047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-75047)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_358e8a32148ae5e7).

  <a id="reading-method-capi_358e8a32148ae5e7"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\NC_RO_sync`](../../docs/core_catalog/bindings/document.lm2#L69746)

  Запрещен доступ read-only.

  **Результат:** ::NC_EPERM Не разрешено.

  **Форма вызова [`NC_RO_sync`](../../docs/core_catalog/bindings/document.lm2#L69746):**

  ```lm2
  document.netcdf\netcdf\NC_RO_sync(input_ncid)
  ```

  <a id="worked-capi_887618405f44f786"></a>
  **Пример на LMX · `NC_RO_sync`**

  Сверим ответ `NC_RO_sync` с контрольным значением `expected` того же типа.

  ```lm2
  int:
      observed := document.netcdf\netcdf\NC_RO_sync(ncid), matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [dreadonly.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdreadonly.c&lang=ru#line-232)

  Источник: [dreadonly.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdreadonly.c&lang=ru#line-223) · [netcdf_dispatch.h.in:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=ru#line-169) · [LMX adapter: document.lm2:69732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-69732)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_887618405f44f786).

  <a id="reading-method-capi_887618405f44f786"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc__enddef`](../../docs/core_catalog/bindings/document.lm2#L77145)

  Это когда-нибудь используется? Преобразование в форму parameter

  **Результат:** ::NC_NOERR Нет ошибок.

  ::NC_EBADID Передан неверный ncid.

  **Пример из документации:**

  ```c
      nc_enddef(ncid);
  ```

  **Форма вызова [`nc__enddef`](../../docs/core_catalog/bindings/document.lm2#L77145):**

  ```lm2
  document.netcdf\netcdf\nc__enddef(input_ncid input_h_minfree input_v_align input_v_minfree input_r_align)
  ```

  **Реализация C:** [dfile.c:1148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=ru#line-1148)

  Источник: [dfile.c:1066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=ru#line-1066) · [netcdf.h:1051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1051) · [LMX adapter: document.lm2:77121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-77121)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_6c066dc0d275b99a).

  <a id="reading-method-capi_6c066dc0d275b99a"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_enddef`](../../docs/core_catalog/bindings/document.lm2#L69770)

  **Результат:** ::NC_NOERR нет ошибки

  ::NC_EBADID Передан неверный ncid.

  <h1>Пример</h1>

  Вот пример использования nc_enddef() для завершения определения нового dataset netCDF с именем foo.nc и перевода его в режим данных:

  **Пример из документации:**

  ```c
      #include <netcdf.h>
      ...
      int status = NC_NOERR;
      int ncid;
      ...
      status = nc_create("foo.nc", NC_NOCLOBBER, &ncid);
      if (status != NC_NOERR) handle_error(status);

      ...  create dimensions, variables, attributes

      status = nc_enddef(ncid);
      if (status != NC_NOERR) handle_error(status);
  ```

  **Форма вызова [`nc_enddef`](../../docs/core_catalog/bindings/document.lm2#L69770):**

  ```lm2
  document.netcdf\netcdf\nc_enddef(input_ncid)
  ```

  **Реализация C:** [dfile.c:1057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=ru#line-1057)

  Источник: [dfile.c:1001](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=ru#line-1001) · [netcdf.h:1057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1057) · [LMX adapter: document.lm2:69732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-69732)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_b14bd5db968bd059).

  <a id="reading-method-capi_b14bd5db968bd059"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_redef`](../../docs/core_catalog/bindings/document.lm2#L69779)

  **Результат:** ::NC_NOERR — ошибок нет.

  ::NC_EBADID — неверный ncid.

  ::NC_EBADGRPID — ncid должен обозначать корневую группу файла, то есть группу, возвращённую nc_open() или nc_create().

  ::NC_EINDEFINE — режим определения уже включён.

  ::NC_EPERM — файл доступен read-only.

  <h1>Пример</h1>

  Пример использования nc_redef: открыть существующий dataset netCDF с именем foo.nc и перевести его в режим определения:

  **Пример из документации:**

  ```c
      #include <netcdf.h>
      ...
      int status = NC_NOERR;
      int ncid;
      ...
      status = nc_open("foo.nc", NC_WRITE, &ncid);
      if (status != NC_NOERR) handle_error(status);
      ...
      status = nc_redef(ncid);
      if (status != NC_NOERR) handle_error(status);
  ```

  **Форма вызова [`nc_redef`](../../docs/core_catalog/bindings/document.lm2#L69779):**

  ```lm2
  document.netcdf\netcdf\nc_redef(input_ncid)
  ```

  **Реализация C:** [dfile.c:993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=ru#line-993)

  Источник: [dfile.c:944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=ru#line-944) · [netcdf.h:1049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1049) · [LMX adapter: document.lm2:69732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-69732)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_c6b88487eb0d176d).

  <a id="reading-method-capi_c6b88487eb0d176d"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_set_fill`](../../docs/core_catalog/bindings/document.lm2#L75070)

  Установите режим заполнения (только классический или файлы offset с bit 64).

  **Результат:** ::NC_NOERR Нет ошибок.

  ::NC_EBADID Указанный netCDF ID  не относится к открытому dataset netCDF.

  ::NC_EPERM Указанный netCDF ID  относится к dataset, открытому для доступа read-only.

  ::NC_EINVAL argument режима заполнения не является ни ::NC_NOFILL, ни ::NC_FILL.

  <h1>Example</h1>.

  Вот пример использования nc_set_fill() для установки режима nofill для последующих записей dataset netCDF с именем foo.nc:

  **Пример из документации:**

  ```c
      #include <netcdf.h>
      ...
      int ncid, status, old_fill_mode;
      ...
      status = nc_open("foo.nc", NC_WRITE, &ncid);
      if (status != NC_NOERR) handle_error(status);

      ...     write data with default prefilling behavior

      status = nc_set_fill(ncid, ::NC_NOFILL, &old_fill_mode);
      if (status != NC_NOERR) handle_error(status);

      ...    write data with no prefilling
  ```

  **Форма вызова [`nc_set_fill`](../../docs/core_catalog/bindings/document.lm2#L75070):**

  ```lm2
  document.netcdf\netcdf\nc_set_fill(input_ncid input_fillmode input_old_modep)
  ```

  **Реализация C:** [dfile.c:1504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=ru#line-1504)

  Источник: [dfile.c:1405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=ru#line-1405) · [netcdf.h:1021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1021) · [LMX adapter: document.lm2:75047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-75047)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_575abd1be018824e).

  <a id="reading-method-capi_575abd1be018824e"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_sync`](../../docs/core_catalog/bindings/document.lm2#L69792)

  **Результат:** ::NC_NOERR Нет ошибок.

  ::NC_EBADID Передан неверный ncid.

  **Форма вызова [`nc_sync`](../../docs/core_catalog/bindings/document.lm2#L69792):**

  ```lm2
  document.netcdf\netcdf\nc_sync(input_ncid)
  ```

  **Реализация C:** [dfile.c:1225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=ru#line-1225)

  Источник: [dfile.c:1157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=ru#line-1157) · [netcdf.h:1060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1060) · [LMX adapter: document.lm2:69732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-69732)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_af9b767d51e2f314).

  <a id="reading-method-capi_af9b767d51e2f314"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncendef`](../../docs/core_catalog/bindings/document.lm2#L69810)

  **Результат:** 0 для успеха, -1 для неудачи.

  **Форма вызова [`ncendef`](../../docs/core_catalog/bindings/document.lm2#L69810):**

  ```lm2
  document.netcdf\netcdf\ncendef(input_ncid)
  ```

  **Реализация C:** [dv2i.c:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=ru#line-583)

  Источник: [dv2i.c:571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=ru#line-571) · [netcdf.h:2054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-2054) · [LMX adapter: document.lm2:69732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-69732)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_6b48f5eeb584e14c).

  <a id="reading-method-capi_6b48f5eeb584e14c"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncredef`](../../docs/core_catalog/bindings/document.lm2#L69816)

  **Результат:** 0 для успеха, -1 для неудачи.

  **Форма вызова [`ncredef`](../../docs/core_catalog/bindings/document.lm2#L69816):**

  ```lm2
  document.netcdf\netcdf\ncredef(input_ncid)
  ```

  **Реализация C:** [dv2i.c:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=ru#line-560)

  Источник: [dv2i.c:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=ru#line-548) · [netcdf.h:2051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-2051) · [LMX adapter: document.lm2:69732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-69732)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_118e895dd40cf210).

  <a id="reading-method-capi_118e895dd40cf210"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncsetfill`](../../docs/core_catalog/bindings/document.lm2#L69833)

  **Результат:** oldmode для успеха или -1 для неудачи.

  **Форма вызова [`ncsetfill`](../../docs/core_catalog/bindings/document.lm2#L69833):**

  ```lm2
  document.netcdf\netcdf\ncsetfill(input_ncid input_fillmode)
  ```

  **Реализация C:** [dv2i.c:1636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=ru#line-1636)

  Источник: [dv2i.c:1623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=ru#line-1623) · [netcdf.h:2048](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-2048) · [LMX adapter: document.lm2:69826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-69826)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_b1bc7d42896f665e).

  <a id="reading-method-capi_b1bc7d42896f665e"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncsync`](../../docs/core_catalog/bindings/document.lm2#L69822)

  **Результат:** 0 для успеха, -1 для неудачи.

  **Форма вызова [`ncsync`](../../docs/core_catalog/bindings/document.lm2#L69822):**

  ```lm2
  document.netcdf\netcdf\ncsync(input_ncid)
  ```

  **Реализация C:** [dv2i.c:677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=ru#line-677)

  Источник: [dv2i.c:665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=ru#line-665) · [netcdf.h:2057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-2057) · [LMX adapter: document.lm2:69732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-69732)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_c0e9b3ce4e55df32).

  <a id="reading-method-capi_c0e9b3ce4e55df32"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

### Сведения о файле и переменных

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid`, `hid`, `varid`, `grp_ncid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `name` | Имя объекта/атрибута или путь к файлу. При inq имя используется для поиска либо заполняется результатом, как указано в сигнатуре метода. |
| `xtypep` | Тип хранимого или передаваемого значения. Аргументы с окончанием p возвращают идентификатор типа там, где метод его создаёт/запрашивает. |
| `ndimsp`, `nattsp`, `nvarsp`, `formatp`, `unlimdimidp`, `modep`, `xtypep`, `dimidsp` | Места для сведений о файле/переменной: количества измерений, переменных и атрибутов, формат, тип и список измерений. |

- [`document.netcdf\NC_NOTNC4_inq_ncid`](../../docs/core_catalog/bindings/document.lm2#L70806)

  Не реализовано для таблицы отправки.

  **Результат:** ::NC_ENOTNC4 Не реализовано для таблицы отправки.

  **Форма вызова [`NC_NOTNC4_inq_ncid`](../../docs/core_catalog/bindings/document.lm2#L70806):**

  ```lm2
  document.netcdf\netcdf\NC_NOTNC4_inq_ncid(input_arg1 input_arg2 input_arg3)
  ```

  **Реализация C:** [dnotnc4.c:576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=ru#line-576)

  Источник: [dnotnc4.c:565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=ru#line-565) · [netcdf_dispatch.h.in:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=ru#line-221) · [LMX adapter: document.lm2:70777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-70777)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_2cc33b6dc1943f53).

  <a id="reading-method-capi_2cc33b6dc1943f53"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\cdl_hdr_inq_format`](../../docs/core_catalog/bindings/document.lm2#L94067)

  Возвращает format ID открытого заголовочного файла CDL ID. 1: classic CDF-1 format 2: classic CDF-2 format 5: classic CDF-5 format

  **Форма вызова [`cdl_hdr_inq_format`](../../docs/core_catalog/bindings/document.lm2#L94067):**

  ```lm2
  document.netcdf\pnetcdf\cdl_hdr_inq_format(input_hid input_format)
  ```

  **Реализация C:** [cdl_header_parser.c:792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fcdl_header_parser.c&lang=ru#line-792)

  Источник: [cdl_header_parser.c:787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fcdl_header_parser.c&lang=ru#line-787) · [pnetcdf.h.in:4584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4584) · [LMX adapter: document.lm2:94058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-94058)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_bc3cdc8305814780).

  <a id="reading-method-capi_bc3cdc8305814780"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\cdl_hdr_inq_nattrs`](../../docs/core_catalog/bindings/document.lm2#L88619)

  Возвращает количество атрибутов данной переменной, указанное в ее ID, 'varid'..

  **Форма вызова [`cdl_hdr_inq_nattrs`](../../docs/core_catalog/bindings/document.lm2#L88619):**

  ```lm2
  document.netcdf\pnetcdf\cdl_hdr_inq_nattrs(input_hid input_varid input_nattrs)
  ```

  **Реализация C:** [cdl_header_parser.c:861](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fcdl_header_parser.c&lang=ru#line-861)

  Источник: [cdl_header_parser.c:858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fcdl_header_parser.c&lang=ru#line-858) · [pnetcdf.h.in:4600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4600) · [LMX adapter: document.lm2:88610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-88610)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_6b4cbbce4d953263).

  <a id="reading-method-capi_6b4cbbce4d953263"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\cdl_hdr_inq_ndims`](../../docs/core_catalog/bindings/document.lm2#L94079)

  Возвращает количество измерений, определенное в заголовочном файле CDL.

  **Форма вызова [`cdl_hdr_inq_ndims`](../../docs/core_catalog/bindings/document.lm2#L94079):**

  ```lm2
  document.netcdf\pnetcdf\cdl_hdr_inq_ndims(input_hid input_ndims)
  ```

  **Реализация C:** [cdl_header_parser.c:812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fcdl_header_parser.c&lang=ru#line-812)

  Источник: [cdl_header_parser.c:811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fcdl_header_parser.c&lang=ru#line-811) · [pnetcdf.h.in:4587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4587) · [LMX adapter: document.lm2:94071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-94071)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_7541e6cdf6b0aa6e).

  <a id="reading-method-capi_7541e6cdf6b0aa6e"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\cdl_hdr_inq_nvars`](../../docs/core_catalog/bindings/document.lm2#L94091)

  Возвращает количество переменных, определенных в файле CDL, указанное в его заголовке ID, 'hid'..

  **Форма вызова [`cdl_hdr_inq_nvars`](../../docs/core_catalog/bindings/document.lm2#L94091):**

  ```lm2
  document.netcdf\pnetcdf\cdl_hdr_inq_nvars(input_hid input_nvars)
  ```

  **Реализация C:** [cdl_header_parser.c:936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fcdl_header_parser.c&lang=ru#line-936)

  Источник: [cdl_header_parser.c:933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fcdl_header_parser.c&lang=ru#line-933) · [pnetcdf.h.in:4593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-4593) · [LMX adapter: document.lm2:94083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-94083)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_6b9601766babfaa3).

  <a id="reading-method-capi_6b9601766babfaa3"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_inq`](../../docs/core_catalog/bindings/document.lm2#L76924)

  **Результат:** ::NC_NOERR Нет ошибок.

  ::NC_EBADID Передан неверный ncid.

  <h1>Пример</h1>

  Вот пример использования nc_inq для получения информации о dataset netCDF с именем foo.nc:

  **Пример из документации:**

  ```c
     #include <netcdf.h>
     ...
     int status, ncid, ndims, nvars, ngatts, unlimdimid;
     ...
     status = nc_open("foo.nc", NC_NOWRITE, &ncid);
     if (status != NC_NOERR) handle_error(status);
     ...
     status = nc_inq(ncid, &ndims, &nvars, &ngatts, &unlimdimid);
     if (status != NC_NOERR) handle_error(status);
  ```

  **Форма вызова [`nc_inq`](../../docs/core_catalog/bindings/document.lm2#L76924):**

  ```lm2
  document.netcdf\netcdf\nc_inq(input_ncid input_ndimsp input_nvarsp input_nattsp input_unlimdimidp)
  ```

  **Реализация C:** [dfile.c:1665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=ru#line-1665)

  Источник: [dfile.c:1620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=ru#line-1620) · [netcdf.h:1069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1069) · [LMX adapter: document.lm2:76905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-76905)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_60a868c8ec5f6d35).

  <a id="reading-method-capi_60a868c8ec5f6d35"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_inq_format`](../../docs/core_catalog/bindings/document.lm2#L76674)

  Добавлен 3.6.1  для возврата format файла netCDF.

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EBADID Передан неверный ncid.

  **Форма вызова [`nc_inq_format`](../../docs/core_catalog/bindings/document.lm2#L76674):**

  ```lm2
  document.netcdf\netcdf\nc_inq_format(input_ncid input_formatp)
  ```

  **Реализация C:** [dfile.c:1577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=ru#line-1577)

  Источник: [dfile.c:1559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=ru#line-1559) · [netcdf.h:1087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1087) · [LMX adapter: document.lm2:76664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-76664)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_f41b490b149467c2).

  <a id="reading-method-capi_f41b490b149467c2"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_inq_format_extended`](../../docs/core_catalog/bindings/document.lm2#L76804)

  Добавлен в 4.3.1  для возврата дополнительной информации о format.

  **Результат:** ::NC_NOERR Нет ошибок.

  ::NC_EBADID Передан неверный ncid.

  **Форма вызова [`nc_inq_format_extended`](../../docs/core_catalog/bindings/document.lm2#L76804):**

  ```lm2
  document.netcdf\netcdf\nc_inq_format_extended(input_ncid input_formatp input_modep)
  ```

  **Реализация C:** [dfile.c:1612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=ru#line-1612)

  Источник: [dfile.c:1585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=ru#line-1585) · [netcdf.h:1091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1091) · [LMX adapter: document.lm2:76793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-76793)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_e8920bac6d220f01).

  <a id="reading-method-capi_e8920bac6d220f01"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_inq_libvers`](../../docs/core_catalog/bindings/document.lm2#L77519)

  Верните версию библиотеки.

  **Результат:** короткая string, содержащая информацию о версии библиотеки.

  **Форма вызова [`nc_inq_libvers`](../../docs/core_catalog/bindings/document.lm2#L77519):**

  ```lm2
  document.netcdf\netcdf\nc_inq_libvers()
  ```

  <a id="worked-capi_9a20060c44cb1494"></a>
  **Пример на LMX · `nc_inq_libvers`**

  Сохраним адрес, возвращённый `nc_inq_libvers`, и проверим его перед обращением к данным.

  ```lm2
  const: address :@char document.netcdf\netcdf\nc_inq_libvers()
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [derror.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fderror.c&lang=ru#line-27)

  Источник: [derror.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fderror.c&lang=ru#line-20) · [netcdf.h:620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-620) · [LMX adapter: document.lm2:77512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-77512)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_9a20060c44cb1494).

  <a id="reading-method-capi_9a20060c44cb1494"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_inq_natts`](../../docs/core_catalog/bindings/document.lm2#L76688)

  nc_inq_natts_example Пример

  **Результат:** ::NC_NOERR нет ошибок.
  ::NC_EBADID плохой NCID.
  ::NC_EBADGRPID плохая группа ID.

  **Пример из документации:**

  ```c
       #include <netcdf.h>
       ...
  int
  check_4D_example(char *file_name, int expected_format)
  {
     int ncid;
     int format, ndims_in, nvars_in, natts_in;
     ...

     if (nc_open(file_name, 0, &ncid)) ERR;
     ...
     if (nc_inq_natts(ncid, &natts_in)) ERR;
     if (natts_in != 0) ERR;
  ```

  **Форма вызова [`nc_inq_natts`](../../docs/core_catalog/bindings/document.lm2#L76688):**

  ```lm2
  document.netcdf\netcdf\nc_inq_natts(input_ncid input_nattsp)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вот пример из nc_test4/tst_vars.c:

  </details>

  **Реализация C:** [dattinq.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattinq.c&lang=ru#line-300)

  Источник: [dattinq.c:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattinq.c&lang=ru#line-263) · [netcdf.h:1078](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1078) · [LMX adapter: document.lm2:76678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-76678)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_1f5b04e95649ad17).

  <a id="reading-method-capi_1f5b04e95649ad17"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_inq_ncid`](../../docs/core_catalog/bindings/document.lm2#L70854)

  Учитывая ncid и имя группы (NULL получает корневую группу), верните locid.

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EBADID Неверный NCID.
  ::NC_ENOTNC4 Это не файл netCDF-4 .
  ::NC_ENOGRP Группа не найдена.

  **Форма вызова [`nc_inq_ncid`](../../docs/core_catalog/bindings/document.lm2#L70854):**

  ```lm2
  document.netcdf\netcdf\nc_inq_ncid(input_ncid input_name input_grp_ncid)
  ```

  **Реализация C:** [dgroup.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdgroup.c&lang=ru#line-58)

  Источник: [dgroup.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdgroup.c&lang=ru#line-46) · [netcdf.h:666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-666) · [LMX adapter: document.lm2:70842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-70842)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_abfc6c2d0476f6b6).

  <a id="reading-method-capi_abfc6c2d0476f6b6"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_inq_ndims`](../../docs/core_catalog/bindings/document.lm2#L76702)

  Найдите количество измерений.

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EBADID Недействительный ID.

  **Форма вызова [`nc_inq_ndims`](../../docs/core_catalog/bindings/document.lm2#L76702):**

  ```lm2
  document.netcdf\netcdf\nc_inq_ndims(input_ncid input_ndimsp)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  В файле классической модели netCDF эта function возвращает количество определенных измерений. В файле netCDF-4/HDF5  эта function возвращает количество измерений, доступных в группе, указанной ncid, которое может быть меньше общего количества измерений в файле. В файле netCDF-4/HDF5  размеры находятся во всех подгруппах, подподгруппах и т. д.

  </details>

  **Реализация C:** [ddim.c:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fddim.c&lang=ru#line-317)

  Источник: [ddim.c:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fddim.c&lang=ru#line-294) · [netcdf.h:1072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1072) · [LMX adapter: document.lm2:76692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-76692)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_ce1e2b60932617d0).

  <a id="reading-method-capi_ce1e2b60932617d0"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_inq_nvars`](../../docs/core_catalog/bindings/document.lm2#L76715)

  Узнайте количество переменных в файле или группе.

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EBADID Неверный NCID.

  **Форма вызова [`nc_inq_nvars`](../../docs/core_catalog/bindings/document.lm2#L76715):**

  ```lm2
  document.netcdf\netcdf\nc_inq_nvars(input_ncid input_nvarsp)
  ```

  **Реализация C:** [dfile.c:1684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=ru#line-1684)

  Источник: [dfile.c:1673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=ru#line-1673) · [netcdf.h:1075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1075) · [LMX adapter: document.lm2:76706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-76706)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_39d1e2b9b731cc3e).

  <a id="reading-method-capi_39d1e2b9b731cc3e"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_inq_user_format`](../../docs/core_catalog/bindings/document.lm2#L76974)

  Узнайте о пользовательском format.

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EINVAL Неверный ввод.

  **Форма вызова [`nc_inq_user_format`](../../docs/core_catalog/bindings/document.lm2#L76974):**

  ```lm2
  document.netcdf\netcdf\nc_inq_user_format(input_mode_flag input_dispatch_table input_magic_number)
  ```

  **Реализация C:** [dfile.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=ru#line-216)

  Источник: [dfile.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=ru#line-203) · [netcdf.h:630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-630) · [LMX adapter: document.lm2:76961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-76961)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_d24db48542007b5d).

  <a id="reading-method-capi_d24db48542007b5d"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncinquire`](../../docs/core_catalog/bindings/document.lm2#L76940)

  **Результат:** 0 для успеха, -1 для неудачи.

  **Форма вызова [`ncinquire`](../../docs/core_catalog/bindings/document.lm2#L76940):**

  ```lm2
  document.netcdf\netcdf\ncinquire(input_ncid input_ndimsp input_nvarsp input_nattsp input_unlimdimp)
  ```

  **Реализация C:** [dv2i.c:635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=ru#line-635)

  Источник: [dv2i.c:618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=ru#line-618) · [netcdf.h:2066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-2066) · [LMX adapter: document.lm2:76928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-76928)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_02c910be073afcca).

  <a id="reading-method-capi_02c910be073afcca"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncrecinq`](../../docs/core_catalog/bindings/document.lm2#L76956)

  **Результат:** oldmode для успеха или -1 для неудачи.

  **Форма вызова [`ncrecinq`](../../docs/core_catalog/bindings/document.lm2#L76956):**

  ```lm2
  document.netcdf\netcdf\ncrecinq(input_ncid input_nrecvarsp input_recvaridsp input_recsizesp)
  ```

  **Реализация C:** [dv2i.c:1666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=ru#line-1666)

  Источник: [dv2i.c:1651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=ru#line-1651) · [netcdf.h:2148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-2148) · [LMX adapter: document.lm2:76945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-76945)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_8d3813c95704c0f5).

  <a id="reading-method-capi_8d3813c95704c0f5"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\ncvarinq`](../../docs/core_catalog/bindings/document.lm2#L74992)

  **Результат:** varid или -1 в случае сбоя.

  **Форма вызова [`ncvarinq`](../../docs/core_catalog/bindings/document.lm2#L74992):**

  ```lm2
  document.netcdf\netcdf\ncvarinq(input_ncid input_varid input_name input_xtypep input_ndimsp input_dimidsp input_nattsp)
  ```

  **Реализация C:** [dv2i.c:920](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=ru#line-920)

  Источник: [dv2i.c:902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=ru#line-902) · [netcdf.h:2111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-2111) · [LMX adapter: document.lm2:74963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-74963)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_bd9405dc21467ce6).

  <a id="reading-method-capi_bd9405dc21467ce6"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

### Инициализация, параметры и диагностика

| Аргументы | Назначение и использование |
| --- | --- |
| `key` | Имя объекта/атрибута или путь к файлу. При inq имя используется для поиска либо заполняется результатом, как указано в сигнатуре метода. |
| `key`, `value`, `new_level`, `ncerr`, `format`, `old_formatp`, `mode_flag`, `dispatch_table` | Настройка runtime, уровень журнала или код ошибки; регистрация пользовательского формата задаёт режим, таблицу операций и начальные байты распознавания. |

- [`document.netcdf\nc_def_user_format`](../../docs/core_catalog/bindings/document.lm2#L76574)

  Добавьте обработку пользовательского format.

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EINVAL Неверный ввод.

  **Форма вызова [`nc_def_user_format`](../../docs/core_catalog/bindings/document.lm2#L76574):**

  ```lm2
  document.netcdf\netcdf\nc_def_user_format(input_mode_flag input_dispatch_table input_magic_number)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Пользовательские format позволяют пользователям писать библиотеки, которые могут читать их собственный format, как если бы это был netCDF. Это позволяет существующим кодам netCDF работать с format данных, отличными от netCDF.

  Пользовательские format работают путем указания таблицы отправки netCDF. Таблица диспетчеризации представляет собой структуру (в основном) function pointer C. Он содержит pointer на ключевые function netCDF
  API. . Как только эти function предоставлены и указана таблица диспетчеризации, библиотека netcdf-c может читать любой format.

  Примечание. В отличие от общедоступной версии netCDF API, , таблица диспетчеризации может не иметь обратной совместимости между выпусками netCDF. Вместо этого он содержит номер версии отправки. Если этот номер неверен (т.е. не соответствует текущей версии таблицы диспетчеризации), то будет возвращен ::NC_EINVAL.

  </details>

  **Реализация C:** [dfile.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=ru#line-166)

  Источник: [dfile.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=ru#line-136) · [netcdf.h:627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-627) · [LMX adapter: document.lm2:76563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-76563)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_4419b7bcba0a89ef).

  <a id="reading-method-capi_4419b7bcba0a89ef"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_finalize`](../../docs/core_catalog/bindings/document.lm2#L77530)

  Эту function можно вызвать, чтобы заставить библиотеку очистить глобальную memory, чтобы средства проверки memory не сообщали об ошибках. Однако это не обязательно.

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EXXX Во время финализации произошла ошибка.

  **Форма вызова [`nc_finalize`](../../docs/core_catalog/bindings/document.lm2#L77530):**

  ```lm2
  document.netcdf\netcdf\nc_finalize()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Завершите работу над библиотекой netCDF.

  Эта function освобождает все внутренние ресурсы и завершает все внешние библиотеки, инициализированные nc_initialize(). После вызова этой function библиотеку можно повторно инициализировать, снова вызвав nc_initialize().

  Если установлен ::NETCDF_ENABLE_ATEXIT_FINALIZE, эта function регистрируется с помощью atexit() и вызывается автоматически при выходе из программы.

  Эту function можно безопасно вызывать более одного раза; последующие вызовы являются пустыми.

  см.: nc_initialize

  </details>

  **Реализация C:** [nc_initialize.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Fliblib%2Fnc_initialize.c&lang=ru#line-170)

  Источник: [nc_initialize.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Fliblib%2Fnc_initialize.c&lang=ru#line-150) · [netcdf.h:2161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-2161) · [LMX adapter: document.lm2:77522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-77522)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_bcea38f8f8aa2765).

  <a id="reading-method-capi_bcea38f8f8aa2765"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_initialize`](../../docs/core_catalog/bindings/document.lm2#L77536)

  Эту function можно вызвать, чтобы заставить библиотеку инициализировать себя. Однако это не обязательно.

  **Форма вызова [`nc_initialize`](../../docs/core_catalog/bindings/document.lm2#L77536):**

  ```lm2
  document.netcdf\netcdf\nc_initialize()
  ```

  **Реализация C:** [nc_initialize.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Fliblib%2Fnc_initialize.c&lang=ru#line-102)

  Источник: [netcdf.h:2156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-2156) · [LMX adapter: document.lm2:77522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-77522) · [netcdf.h:2159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-2159) · [LMX adapter: document.lm2:77522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-77522)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_c0231d51edf9740a).

  <a id="reading-method-capi_c0231d51edf9740a"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_rc_get`](../../docs/core_catalog/bindings/document.lm2#L69632)

  Получите значение, соответствующее ключу | вернуть NULL; вызывающий абонент освобождает результат

  **Результат:** значение, соответствующее ключу - вызывающий объект освобождает NULL, если не существует записи в форме ключ=значение

  **Форма вызова [`nc_rc_get`](../../docs/core_catalog/bindings/document.lm2#L69632):**

  ```lm2
  document.netcdf\netcdf\nc_rc_get(input_key)
  ```

  <a id="worked-capi_d543c83e660c4612"></a>
  **Пример на LMX · `nc_rc_get`**

  Сохраним адрес, возвращённый `nc_rc_get`, и проверим его перед обращением к данным.

  ```lm2
  address :@char document.netcdf\netcdf\nc_rc_get(key)
  hasAddress :int (address != 0)
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Наиболее распространенным случаем является получение наиболее общего значения ключа, где наиболее общее означает, что URL-путь и порт хоста имеют значение null. Таким образом, эта function возвращает значение, связанное с ключом, где запись .rc имеет простую форму "key=value".
  Если эта запись не найдена, верните NULL.

  </details>

  **Реализация C:** [drc.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdrc.c&lang=ru#line-80)

  Источник: [drc.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdrc.c&lang=ru#line-67) · [netcdf.h:2169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-2169) · [LMX adapter: document.lm2:69625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-69625)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_d543c83e660c4612).

  <a id="reading-method-capi_d543c83e660c4612"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_rc_set`](../../docs/core_catalog/bindings/document.lm2#L69644)

  Установить/перезаписать значение, соответствующее ключу

  **Результат:** NC_NOERR в случае успеха NC_EINVAL в случае неудачи

  **Форма вызова [`nc_rc_set`](../../docs/core_catalog/bindings/document.lm2#L69644):**

  ```lm2
  document.netcdf\netcdf\nc_rc_set(input_key input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Установите простой ключ = значение в таблице .rc.
  Перезапишет любое существующее значение.

  </details>

  **Реализация C:** [drc.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdrc.c&lang=ru#line-106)

  Источник: [drc.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdrc.c&lang=ru#line-96) · [netcdf.h:2172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-2172) · [LMX adapter: document.lm2:69636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-69636)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_6f80f1824e2da9bf).

  <a id="reading-method-capi_6f80f1824e2da9bf"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_set_default_format`](../../docs/core_catalog/bindings/document.lm2#L76660)

  Установите format nc_create по умолчанию на NC_FORMAT_CLASSIC, NC_FORMAT_64BIT, NC_FORMAT_CDF5, NC_FORMAT_NETCDF4,  или NC_FORMAT_NETCDF4_CLASSIC.

  **Форма вызова [`nc_set_default_format`](../../docs/core_catalog/bindings/document.lm2#L76660):**

  ```lm2
  document.netcdf\netcdf\nc_set_default_format(input_format input_old_formatp)
  ```

  **Реализация C — варианты исходников:** [nc.c:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fnc.c&lang=ru#line-120) · [nc3internal.c:1124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibsrc%2Fnc3internal.c&lang=ru#line-1124)

  Источник: [netcdf.h:1025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1025) · [LMX adapter: document.lm2:76651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-76651) · [netcdf.h:1028](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1028) · [LMX adapter: document.lm2:76651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-76651)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_e6289c52e78f81f8).

  <a id="reading-method-capi_e6289c52e78f81f8"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_set_log_level`](../../docs/core_catalog/bindings/document.lm2#L70015)

  Установите уровень журнала. 0 показывает только ошибки, 1 — только основные сообщения и т. д., а 5 показывает слишком много информации.

  **Результат:** ::NC_NOERR Нет ошибок.

  **Форма вызова [`nc_set_log_level`](../../docs/core_catalog/bindings/document.lm2#L70015):**

  ```lm2
  document.netcdf\netcdf\nc_set_log_level(input_new_level)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Используйте это, чтобы установить глобальный уровень журнала.

  Установите для него значение NC_TURN_OFF_LOGGING (-1) , чтобы отключить ведение журнала. Установите значение 0, чтобы отображались только ошибки, и более высокие значения, чтобы отображать все больше и больше деталей журнала. Если ведение журнала не включено при сборке netCDF, эта function ничего не сделает.

  </details>

  **Реализация C:** [nc4internal.c:1816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibsrc4%2Fnc4internal.c&lang=ru#line-1816)

  Источник: [nc4internal.c:1802](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibsrc4%2Fnc4internal.c&lang=ru#line-1802) · [netcdf.h:1944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-1944) · [LMX adapter: document.lm2:70008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-70008)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_f1e5f414577b454d).

  <a id="reading-method-capi_f1e5f414577b454d"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\nc_strerror`](../../docs/core_catalog/bindings/document.lm2#L69728)

  Учитывая номер ошибки, вернуть сообщение об ошибке.

  **Результат:** короткая string, содержащая сообщение об ошибке.

  Вот пример простой function обработки ошибок, которая использует nc_strerror() для печати сообщения об ошибке, соответствующего статусу ошибки netCDF, возвращенного из любого вызова function netCDF, а затем завершает работу:

  **Пример из документации:**

  ```c
       #include <netcdf.h>
          ...
       void handle_error(int status) {
       if (status != NC_NOERR) {
          fprintf(stderr, "%s\n", nc_strerror(status));
          exit(-1);
          }
       }
  ```

  **Форма вызова [`nc_strerror`](../../docs/core_catalog/bindings/document.lm2#L69728):**

  ```lm2
  document.netcdf\netcdf\nc_strerror(input_ncerr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function возвращает статическую ссылку на string сообщения об ошибке, соответствующую integer статусу ошибки netCDF или номеру системной ошибки, предположительно возвращенному предыдущим вызовом какой-либо другой function netCDF. error code определены в netcdf.h.

  </details>

  **Реализация C — варианты исходников:** [tst_h_mem.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Fh5_test%2Ftst_h_mem.c&lang=ru#line-20) · [derror.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fderror.c&lang=ru#line-87)

  Источник: [derror.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fderror.c&lang=ru#line-61) · [netcdf.h:623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=ru#line-623) · [LMX adapter: document.lm2:69719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-69719)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_9c6330ec89bf90b7).

  <a id="reading-method-capi_9c6330ec89bf90b7"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

- [`document.netcdf\util_initialize`](../../docs/core_catalog/bindings/document.lm2#L77567)

  **Форма вызова [`util_initialize`](../../docs/core_catalog/bindings/document.lm2#L77567):**

  ```lm2
  document.netcdf\netcdf\util_initialize()
  ```

  **Реализация в заголовке:** [netcdf_vutils.h:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=ru#line-419) · [LMX adapter: document.lm2:77563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-77563)

  Источник: [netcdf_vutils.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=ru#line-34) · [LMX adapter: document.lm2:77563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-77563)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_ff5310808baab0d2).

  <a id="reading-method-capi_ff5310808baab0d2"></a>

  [По теме: Как HDF5 и NetCDF хранят datasets вместе с metadata](../read.html?doc=html/reading/scientific-arrays.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md) · [Многомерные научные данные](document-netcdf.ru.md)
