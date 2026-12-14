# Параллельные операции и запросы

Параллельные операции и запросы — библиотеки netCDF и PnetCDF.

[Все группы операторов](../operators.ru.md) · [Многомерные научные данные](document-netcdf.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\netcdf`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| netCDF | [Справка](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L69552) | Чтение и запись научных массивов, размерностей, переменных и метаданных. |
| PnetCDF | [Справка](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L78687) | Параллельный NetCDF предоставляет метаданные научных массивов и ввод-вывод через файловые дескрипторы с поддержкой MPI. |

<a id="purpose-parallel"></a>
## Параллельные операции и запросы

PnetCDF связывает файл с MPI-коммуникатором. Коллективные операции координируют участников; неблокирующие запросы завершаются через wait или wait_all, а буферы сохраняют до предусмотренной точки завершения.

### Файлы и режимы параллельного доступа

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `path`, `filename` | Имя объекта/атрибута или путь к файлу. При inq имя используется для поиска либо заполняется результатом, как указано в сигнатуре метода. |
| `info`, `ncidp`, `comm`, `cmode`, `mode`, `omode` | Режим создания/открытия и место для идентификатора файла; память с размером задаёт источник in-memory. Параллельное открытие получает MPI comm и info. |
| `fillmode`, `old_modep`, `h_minfree`, `v_align`, `v_minfree`, `r_align` | Режим заполнения и его прежнее значение; параметры enddef резервируют место заголовка/данных и выравнивают размещение переменных и записей. |

- [`document\netcdf\nc_create_par`](../../docs/core_catalog/bindings/document.lm2#L70111)

  Создайте файл и включите параллельный ввод-вывод.

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_ENOPAR Библиотека не была построена с функциями параллельного ввода-вывода.
  ::NC_EPERM: попытка создать файл netCDF в каталоге, где у вас нет разрешения на создание файлов.
  :: Библиотека NC_ENOTBUILT не была собрана с помощью NETCDF4 или PnetCDF.
  ::NC_EEXIST Указание имени существующего файла, а также указание NC_NOCLOBBER.
  ::NC_EINVAL Недопустимые входные parameter.
  ::NC_ENOMEM Недостаточно memory в системе.
  ::NC_EHDFERR HDF5 error (только файлы netCDF-4 ).
  ::NC_EFILEMETA Ошибка записи метаданных уровня файла netCDF-4  в файле HDF5. (Только для файлов netCDF-4 ).

  **Пример из документации:**

  ```c
      int mpi_size, mpi_rank;
      MPI_Comm comm = MPI_COMM_WORLD;
      MPI_Info info = MPI_INFO_NULL;
      int ncid, v1id, dimids[NDIMS];
      char file_name[NC_MAX_NAME + 1];

      MPI_Init(&argc,&argv);
      MPI_Comm_size(MPI_COMM_WORLD, &mpi_size);
      MPI_Comm_rank(MPI_COMM_WORLD, &mpi_rank);

      snprintf(file_name, sizeof(file_name), "%s/%s", TEMP_LARGE, FILE);
      if ((res = nc_create_par(file_name, NC_NETCDF4, comm, info, &ncid))) ERR;

      if (nc_def_dim(ncid, "d1", DIMSIZE, dimids)) ERR;
      if (nc_def_dim(ncid, "d2", DIMSIZE, &dimids[1])) ERR;
      if (nc_def_dim(ncid, "d3", NUM_SLABS, &dimids[2])) ERR;

      if ((res = nc_def_var(ncid, "v1", NC_INT, NDIMS, dimids, &v1id))) ERR;

          ... use collective I/O
      err = nc_var_par_access(ncid, v1id, NC_COLLECTIVE); ERR

      if ((res = nc_enddef(ncid))) ERR;

      ...

      if ((res = nc_close(ncid))) ERR;
  ```

  **Форма вызова [`nc_create_par`](../../docs/core_catalog/bindings/document.lm2#L70111):**

  ```lm2
  document\netcdf\netcdf\nc_create_par(input_path input_cmode input_comm input_info input_ncidp)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Создайте файл netCDF для параллельного ввода-вывода.

  Эта function создает новый файл netCDF для параллельного доступа к вводу-выводу.

  Доступ к параллельному вводу-выводу доступен только в сборках библиотек, поддерживающих параллельный ввод-вывод. Для поддержки параллельного ввода-вывода netCDF должен быть собран с netCDF-4 enabled (настройте параметры --enable-netcdf-4 и --enable-parallel4) и с библиотекой HDF5, поддерживающей параллельный ввод-вывод, или с поддержкой библиотеки PnetCDF через параметр --enable-pnetcdf.
  Эта function является коллективной, т.е. должна вызываться всеми процессами MPI, определенными в коммуникаторе MPI, argument comm. Кроме того, значения argument этой function должны быть одинаковыми для всех процессов MPI.

  См. nc_create() для более полного обсуждения создания файлов.

  nc_create_par_example Пример

  В этом примере из nc_test4/tst_parallel.c создается файл для параллельного ввода-вывода.

  Примечание. При открытии файла netCDF-4 файла HDF5 отчет об ошибках отключается, если он включен. Это не мешает stack ошибок HDF5 записывать ошибки, а просто останавливает их отображение пользователю через stderr.

  </details>

  **Реализация C:** [dparallel.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdparallel.c&lang=ru#line-100)

  Источник: [dparallel.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdparallel.c&lang=ru#line-14) · [netcdf_par.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_par.h&lang=ru#line-34) · [Адаптер LMX: document.lm2:70088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-70088)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_1308e124b309749a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_create_par_fortran`](../../docs/core_catalog/bindings/document.lm2#L70162)

  Создайте файл netCDF для параллельного доступа из Fortran API.

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_ENOPAR Библиотека не была построена с функциями параллельного ввода-вывода.
  ::NC_EPERM: попытка создать файл netCDF в каталоге, где у вас нет разрешения на создание файлов.
  ::NC_EINVAL Неверные входные parameter.
  ::NC_ENOMEM Недостаточно memory в системе.
  ::NC_ENOTNC Не удалось определить двоичный format.
  ::NC_EHDFERR HDF5 error (только для файлов netCDF-4 ).
  ::NC_EFILEMETA Ошибка записи метаданных уровня файла netCDF-4  в файле HDF5. (Только для файлов netCDF-4 ).

  **Форма вызова [`nc_create_par_fortran`](../../docs/core_catalog/bindings/document.lm2#L70162):**

  ```lm2
  document\netcdf\netcdf\nc_create_par_fortran(input_path input_cmode input_comm input_info input_ncidp)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function вызывает nc_create_par() после преобразования связи и информации MPI из Фортрана в C, если это необходимо.

  </details>

  **Реализация C:** [dparallel.c:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdparallel.c&lang=ru#line-438)

  Источник: [dparallel.c:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdparallel.c&lang=ru#line-399) · [netcdf_par.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_par.h&lang=ru#line-50) · [Адаптер LMX: document.lm2:70142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-70142)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_3b49cefdf0a58c00).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_open_par`](../../docs/core_catalog/bindings/document.lm2#L70137)

  Откройте файл и включите параллельный ввод-вывод.

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_ENOPAR Библиотека не была построена с функциями параллельного ввода-вывода.
  ::NC_EPERM: попытка открыть файл netCDF, если у вас нет разрешения на запись в него.
  :: Библиотека NC_ENOTBUILT не была собрана с помощью NETCDF4 или PnetCDF.
  ::NC_EINVAL Неверные parameter.
  ::NC_ENOTNC Не файл netCDF.
  ::NC_ENOMEM Недостаточно memory.
  ::NC_EHDFERR HDF5 ошибка. (Только файлы NetCDF-4.) ::NC_EDIMMETA Ошибка в метаданных измерения netCDF-4  (только файлы NetCDF-4.)

  <h1>Примеры</h1>

  Вот пример использования nc_open_par() из example/C/parallel_vara.c.

  **Пример из документации:**

  ```c
  #include <mpi.h>
  #include <netcdf.h>
  #include <netcdf_par.h>
     ...
      int ncid, omode;
      char filename[128];
     ...
      omode = NC_NOWRITE;
      err = nc_open_par(filename, omode, MPI_COMM_WORLD, MPI_INFO_NULL, &ncid); FATAL_ERR
  ```

  **Форма вызова [`nc_open_par`](../../docs/core_catalog/bindings/document.lm2#L70137):**

  ```lm2
  document\netcdf\netcdf\nc_open_par(input_path input_mode input_comm input_info input_ncidp)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Откройте существующий файл netCDF для параллельного ввода-вывода.

  Эта function открывает существующий dataset netCDF для параллельного доступа к вводу/выводу. Он автоматически определяет основной format файла. Используйте тот же вызов, чтобы открыть классический netCDF, битовое offset 64, файл CDF-5,  или netCDF-4 .

  Доступ к параллельному вводу-выводу доступен только в сборках библиотек, поддерживающих параллельный ввод-вывод. Для поддержки параллельного ввода-вывода netCDF должен быть собран с netCDF-4 enabled (настройте параметры --enable-netcdf-4 и --enable-parallel4) и с библиотекой HDF5, поддерживающей параллельный ввод-вывод, или с поддержкой библиотеки PnetCDF через параметр --enable-pnetcdf.
  Эта function является коллективной, т.е. должна вызываться всеми процессами MPI, определенными в коммуникаторе MPI, argument comm. Кроме того, значения argument этой function должны быть одинаковыми для всех процессов MPI.

  Нет необходимости передавать какую-либо информацию о format открываемого файла. type файла будет автоматически определен библиотекой netCDF.

  Начиная с версии 4.3.1.2, , несколько вызовов nc_open_par() с одним и тем же путем будут возвращать одно и то же значение ncid.

  Примечание. При открытии файла netCDF-4 файла HDF5 отчет об ошибках отключается, если он включен. Это не мешает stack ошибок HDF5 записывать ошибки, а просто останавливает их отображение пользователю через stderr.

  </details>

  **Реализация C:** [dparallel.c:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdparallel.c&lang=ru#line-208)

  Источник: [dparallel.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdparallel.c&lang=ru#line-135) · [netcdf_par.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_par.h&lang=ru#line-39) · [Адаптер LMX: document.lm2:70115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-70115)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_6a678172f828ae2e).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_open_par_fortran`](../../docs/core_catalog/bindings/document.lm2#L70183)

  Это то же самое, что и nc_open_par(), но принимает данные связи/информации MPI как integer.

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EINVAL Неверные parameter.
  ::NC_ENOTNC Это не файл netCDF.
  ::NC_ENOMEM Недостаточно memory.
  ::NC_EHDFERR HDF5 ошибка. (Только файлы NetCDF-4.) ::NC_EDIMMETA Ошибка в метаданных измерения netCDF-4 . (Только файлы NetCDF-4.)

  **Форма вызова [`nc_open_par_fortran`](../../docs/core_catalog/bindings/document.lm2#L70183):**

  ```lm2
  document\netcdf\netcdf\nc_open_par_fortran(input_path input_mode input_comm input_info input_ncidp)
  ```

  **Реализация C:** [dparallel.c:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdparallel.c&lang=ru#line-261)

  Источник: [dparallel.c:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdparallel.c&lang=ru#line-228) · [netcdf_par.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_par.h&lang=ru#line-53) · [Адаптер LMX: document.lm2:70166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-70166)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_173bc46b24a3d575).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncmpi__enddef`](../../docs/core_catalog/bindings/document.lm2#L78932)

  Это коллективная подпрограмма.

  **Форма вызова [`ncmpi__enddef`](../../docs/core_catalog/bindings/document.lm2#L78932):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi__enddef(input_ncid input_h_minfree input_v_align input_v_minfree input_r_align)
  ```

  **Реализация C:** [file.c:1772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=ru#line-1772)

  Источник: [file.c:1770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=ru#line-1770) · [pnetcdf.h.in:764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-764) · [Адаптер LMX: document.lm2:78919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-78919)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_2bbe3f0a08878398).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_abort`](../../docs/core_catalog/bindings/document.lm2#L78772)

  Это коллективная подпрограмма.

  **Форма вызова [`ncmpi_abort`](../../docs/core_catalog/bindings/document.lm2#L78772):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_abort(input_ncid)
  ```

  **Реализация C:** [file.c:1907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=ru#line-1907)

  Источник: [file.c:1905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=ru#line-1905) · [pnetcdf.h.in:786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-786) · [Адаптер LMX: document.lm2:78766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-78766)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_7ce6807013e94c4a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_begin_indep_data`](../../docs/core_catalog/bindings/document.lm2#L78778)

  Это коллективная подпрограмма.

  **Форма вызова [`ncmpi_begin_indep_data`](../../docs/core_catalog/bindings/document.lm2#L78778):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_begin_indep_data(input_ncid)
  ```

  **Реализация C:** [file.c:2530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=ru#line-2530)

  Источник: [file.c:2528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=ru#line-2528) · [pnetcdf.h.in:789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-789) · [Адаптер LMX: document.lm2:78766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-78766)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_e79940a95be29d84).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_close`](../../docs/core_catalog/bindings/document.lm2#L78790)

  Это коллективная подпрограмма.

  **Форма вызова [`ncmpi_close`](../../docs/core_catalog/bindings/document.lm2#L78790):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_close(input_ncid)
  ```

  **Реализация C:** [file.c:1704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=ru#line-1704)

  Источник: [file.c:1702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=ru#line-1702) · [pnetcdf.h.in:795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-795) · [Адаптер LMX: document.lm2:78766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-78766)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_4b5de9baee1e4d83).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_create`](../../docs/core_catalog/bindings/document.lm2#L78848)

  Начать работу с файлами

  **Форма вызова [`ncmpi_create`](../../docs/core_catalog/bindings/document.lm2#L78848):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_create(input_comm input_path input_cmode input_info input_ncidp)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это коллективная подпрограмма.

  </details>

  **Реализация C:** [file.c:881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=ru#line-881)

  Источник: [file.c:879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=ru#line-879) · [pnetcdf.h.in:741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-741) · [Адаптер LMX: document.lm2:78834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-78834)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_8b64ec608983a1a9).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_delete`](../../docs/core_catalog/bindings/document.lm2#L78878)

  ничего не делает для освобождения ресурсов. Пользователям рекомендуется вызвать ncmpi_close() перед вызовом этой function.

  **Форма вызова [`ncmpi_delete`](../../docs/core_catalog/bindings/document.lm2#L78878):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_delete(input_filename input_info)
  ```

  **Реализация C:** [ncmpio_file_misc.c:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdrivers%2Fncmpio%2Fncmpio_file_misc.c&lang=ru#line-459)

  Источник: [ncmpio_file_misc.c:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdrivers%2Fncmpio%2Fncmpio_file_misc.c&lang=ru#line-452) · [pnetcdf.h.in:758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-758) · [Адаптер LMX: document.lm2:78870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-78870)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_160e8c675ce5e75d).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_end_indep_data`](../../docs/core_catalog/bindings/document.lm2#L78796)

  Это коллективная подпрограмма.

  **Форма вызова [`ncmpi_end_indep_data`](../../docs/core_catalog/bindings/document.lm2#L78796):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_end_indep_data(input_ncid)
  ```

  **Реализация C:** [file.c:2550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=ru#line-2550)

  Источник: [file.c:2548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=ru#line-2548) · [pnetcdf.h.in:792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-792) · [Адаптер LMX: document.lm2:78766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-78766)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_fb21aec95c6a6c54).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_enddef`](../../docs/core_catalog/bindings/document.lm2#L78802)

  Это коллективная подпрограмма.

  **Форма вызова [`ncmpi_enddef`](../../docs/core_catalog/bindings/document.lm2#L78802):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_enddef(input_ncid)
  ```

  **Реализация C:** [file.c:1740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=ru#line-1740)

  Источник: [file.c:1738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=ru#line-1738) · [pnetcdf.h.in:761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-761) · [Адаптер LMX: document.lm2:78766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-78766)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_1961a1c7ee7c9d84).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_flush`](../../docs/core_catalog/bindings/document.lm2#L78809)

  Эта API является коллективной подпрограммой и должна вызываться в режиме данных, независимо от того, находится ли она в коллективном или независимом режиме данных.

  **Форма вызова [`ncmpi_flush`](../../docs/core_catalog/bindings/document.lm2#L78809):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_flush(input_ncid)
  ```

  **Реализация C:** [file.c:1891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=ru#line-1891)

  Источник: [file.c:1887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=ru#line-1887) · [pnetcdf.h.in:780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-780) · [Адаптер LMX: document.lm2:78766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-78766)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_e05c2e98621bbde1).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_files_opened`](../../docs/core_catalog/bindings/document.lm2#L94293)

  **Форма вызова [`ncmpi_inq_files_opened`](../../docs/core_catalog/bindings/document.lm2#L94293):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_files_opened(input_num input_ncids)
  ```

  **Реализация C:** [file.c:2658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=ru#line-2658)

  Источник: [pnetcdf.h.in:921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-921) · [Адаптер LMX: document.lm2:94287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-94287) · [file.c:2655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=ru#line-2655)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_c58778f897da3b90).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_open`](../../docs/core_catalog/bindings/document.lm2#L78865)

  **Форма вызова [`ncmpi_open`](../../docs/core_catalog/bindings/document.lm2#L78865):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_open(input_comm input_path input_omode input_info input_ncidp)
  ```

  **Реализация C:** [file.c:1203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=ru#line-1203)

  Источник: [pnetcdf.h.in:748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-748) · [Адаптер LMX: document.lm2:78852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-78852) · [pnetcdf.m4:523](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L523)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_fd336819c4715567).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_redef`](../../docs/core_catalog/bindings/document.lm2#L78815)

  Это коллективная подпрограмма.

  **Форма вызова [`ncmpi_redef`](../../docs/core_catalog/bindings/document.lm2#L78815):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_redef(input_ncid)
  ```

  **Реализация C:** [file.c:1843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=ru#line-1843)

  Источник: [file.c:1841](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=ru#line-1841) · [pnetcdf.h.in:768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-768) · [Адаптер LMX: document.lm2:78766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-78766)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_18c3c92491a3ecb7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_set_fill`](../../docs/core_catalog/bindings/document.lm2#L88632)

  **Форма вызова [`ncmpi_set_fill`](../../docs/core_catalog/bindings/document.lm2#L88632):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_set_fill(input_ncid input_fillmode input_old_modep)
  ```

  **Реализация C:** [file.c:1941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=ru#line-1941)

  Источник: [pnetcdf.h.in:798](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-798) · [Адаптер LMX: document.lm2:88624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-88624) · [file.c:1936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=ru#line-1936)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_ddd257379617587d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_sync`](../../docs/core_catalog/bindings/document.lm2#L78822)

  Эта API является коллективной подпрограммой и должна вызываться в режиме данных, независимо от того, находится ли она в коллективном или независимом режиме данных.

  **Форма вызова [`ncmpi_sync`](../../docs/core_catalog/bindings/document.lm2#L78822):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_sync(input_ncid)
  ```

  **Реализация C:** [file.c:1873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=ru#line-1873)

  Источник: [file.c:1869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=ru#line-1869) · [pnetcdf.h.in:777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-777) · [Адаптер LMX: document.lm2:78766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-78766)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_0d01c8f676031a45).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_sync_numrecs`](../../docs/core_catalog/bindings/document.lm2#L78829)

  этот API является коллективным, но может вызываться в режиме независимых данных. Примечание. numrecs (количество record) всегда синхронизируется в memory и файле в режиме коллективных данных.

  **Форма вызова [`ncmpi_sync_numrecs`](../../docs/core_catalog/bindings/document.lm2#L78829):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_sync_numrecs(input_ncid)
  ```

  <a id="worked-capi_80af339b8f766ce5"></a>
  **Пример на LMX · `ncmpi_sync_numrecs`**

  Проверим, успешно ли завершился вызов `ncmpi_sync_numrecs`.

  ```lm2
  int: status := document\netcdf\pnetcdf\ncmpi_sync_numrecs(ncid), succeeded := status = 0
  ```

  При успехе получим 1. При ошибке исходный код остаётся в `status`, по нему можно уточнить причину.

  **Реализация C:** [file.c:2573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=ru#line-2573)

  Источник: [file.c:2568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=ru#line-2568) · [pnetcdf.h.in:783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-783) · [Адаптер LMX: document.lm2:78766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-78766)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_80af339b8f766ce5).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

### Запросы и буфер неблокирующей передачи

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `array_of_requests`, `array_of_statuses`, `count`, `reqs`, `statuses`, `num`, `buf_size`, `usage` | Массивы запросов и результатов с их числом. Wait/cancel обрабатывает каждый запрос; буферные запросы возвращают размер, занятый объём или число ожидающих операций. |

- [`document\netcdf\ncmpi_buffer_detach`](../../docs/core_catalog/bindings/document.lm2#L78784)

  Это независимая подпрограмма.

  **Форма вызова [`ncmpi_buffer_detach`](../../docs/core_catalog/bindings/document.lm2#L78784):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_buffer_detach(input_ncid)
  ```

  **Реализация C:** [file.c:2775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=ru#line-2775)

  Источник: [file.c:2773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=ru#line-2773) · [pnetcdf.h.in:2361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2361) · [Адаптер LMX: document.lm2:78766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-78766)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_fec46b6b9ebb4bb2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_cancel`](../../docs/core_catalog/bindings/document.lm2#L93163)

  **Форма вызова [`ncmpi_cancel`](../../docs/core_catalog/bindings/document.lm2#L93163):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_cancel(input_ncid input_num input_reqs input_statuses)
  ```

  **Реализация C:** [file.c:2848](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=ru#line-2848)

  Источник: [pnetcdf.h.in:2356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2356) · [Адаптер LMX: document.lm2:93153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-93153) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_f638c16274b8b2ca).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Message Passing Interface](https://ru.wikipedia.org/wiki/Message_Passing_Interface) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_buffer_size`](../../docs/core_catalog/bindings/document.lm2#L93974)

  **Форма вызова [`ncmpi_inq_buffer_size`](../../docs/core_catalog/bindings/document.lm2#L93974):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_buffer_size(input_ncid input_buf_size)
  ```

  <a id="worked-capi_3567e85cd8e1f8b2"></a>
  **Пример на LMX · `ncmpi_inq_buffer_size`**

  Проверим, успешно ли завершился вызов `ncmpi_inq_buffer_size`.

  ```lm2
  int:
      status := document\netcdf\pnetcdf\ncmpi_inq_buffer_size(ncid buf_size)
      succeeded := status = 0
  ```

  При успехе получим 1. При ошибке исходный код остаётся в `status`, по нему можно уточнить причину.

  **Реализация C:** [file.c:2735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=ru#line-2735)

  Источник: [pnetcdf.h.in:2365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2365) · [Адаптер LMX: document.lm2:93966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-93966) · [ncmpio_file_misc.c:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdrivers%2Fncmpio%2Fncmpio_file_misc.c&lang=ru#line-441)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_3567e85cd8e1f8b2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_buffer_usage`](../../docs/core_catalog/bindings/document.lm2#L94039)

  **Форма вызова [`ncmpi_inq_buffer_usage`](../../docs/core_catalog/bindings/document.lm2#L94039):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_buffer_usage(input_ncid input_usage)
  ```

  **Реализация C:** [file.c:2714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=ru#line-2714)

  Источник: [pnetcdf.h.in:2363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2363) · [Адаптер LMX: document.lm2:94031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-94031) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_8b6b8f922470bd7d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_nreqs`](../../docs/core_catalog/bindings/document.lm2#L94151)

  **Форма вызова [`ncmpi_inq_nreqs`](../../docs/core_catalog/bindings/document.lm2#L94151):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_nreqs(input_ncid input_nreqs)
  ```

  **Реализация C:** [file.c:2693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=ru#line-2693)

  Источник: [pnetcdf.h.in:2367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2367) · [Адаптер LMX: document.lm2:94144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-94144) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_a5cbac679eab14db).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_wait`](../../docs/core_catalog/bindings/document.lm2#L80296)

  Запуск function неблокирующего доступа к данным

  **Форма вызова [`ncmpi_wait`](../../docs/core_catalog/bindings/document.lm2#L80296):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_wait(input_ncid input_count input_array_of_requests input_array_of_statuses)
  ```

  **Реализация C:** [file.c:2800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=ru#line-2800)

  Источник: [pnetcdf.h.in:2345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2345) · [Адаптер LMX: document.lm2:80284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-80284) · [pnetcdf.h.in:2348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2348) · [Адаптер LMX: document.lm2:80284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-80284)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_91542b5e0e96406b).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Message Passing Interface](https://ru.wikipedia.org/wiki/Message_Passing_Interface) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_wait_all`](../../docs/core_catalog/bindings/document.lm2#L80306)

  **Форма вызова [`ncmpi_wait_all`](../../docs/core_catalog/bindings/document.lm2#L80306):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_wait_all(input_ncid input_count input_array_of_requests input_array_of_statuses)
  ```

  **Реализация C:** [file.c:2824](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=ru#line-2824)

  Источник: [pnetcdf.h.in:2352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-2352) · [Адаптер LMX: document.lm2:80284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-80284) · [file.c:2821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=ru#line-2821)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_2322ba7e06ba27df).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Message Passing Interface](https://ru.wikipedia.org/wiki/Message_Passing_Interface) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

### Описания фильтров и происхождения данных

| Аргументы | Назначение и использование |
| --- | --- |
| `txt`, `txt0`, `idp`, `nparamsp`, `paramsp`, `nuiparamsp`, `uiparams`, `formatp` | Текст описания фильтра или provenance и места для разобранных ID, параметров либо пар key/value. Счётчики возвращаются отдельно от массивов. |

- [`document\netcdf\ncaux_h5filterspec_parse`](../../docs/core_catalog/bindings/document.lm2#L70564)

  Разобрать string спецификации фильтра в NC_FILTER_SPEC*. Обратите внимание, что это отличается от обычного случая тем, что function вызывается один раз, чтобы получить как количество parameter, так и сами parameter (отсюда и unsigned parameter int**).

  **Результат:** NC_NOERR, если анализ завершился успешно, NC_EINVAL в противном случае.

  **Форма вызова [`ncaux_h5filterspec_parse`](../../docs/core_catalog/bindings/document.lm2#L70564):**

  ```lm2
  document\netcdf\netcdf\ncaux_h5filterspec_parse(input_txt input_idp input_nparamsp input_paramsp)
  ```

  **Реализация C:** [daux.c:435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdaux.c&lang=ru#line-435)

  Источник: [daux.c:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdaux.c&lang=ru#line-418) · [netcdf_aux.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_aux.h&lang=ru#line-69) · [Адаптер LMX: document.lm2:70548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-70548)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_e6fd62d8451795de).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncaux_h5filterspec_parse_parameter`](../../docs/core_catalog/bindings/document.lm2#L70543)

  Разберите string parameter фильтра на последовательность целых чисел без знака.

  **Результат:** NC_NOERR, если анализ завершился успешно, NC_EINVAL в противном случае.

  **Форма вызова [`ncaux_h5filterspec_parse_parameter`](../../docs/core_catalog/bindings/document.lm2#L70543):**

  ```lm2
  document\netcdf\netcdf\ncaux_h5filterspec_parse_parameter(input_txt input_nuiparamsp input_uiparams)
  ```

  **Реализация C:** [daux.c:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdaux.c&lang=ru#line-518)

  Источник: [daux.c:507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdaux.c&lang=ru#line-507) · [netcdf_aux.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_aux.h&lang=ru#line-71) · [Адаптер LMX: document.lm2:70532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-70532)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_215c11ea1bcdc4d6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncaux_h5filterspec_parselist`](../../docs/core_catalog/bindings/document.lm2#L70498)

  **Форма вызова [`ncaux_h5filterspec_parselist`](../../docs/core_catalog/bindings/document.lm2#L70498):**

  ```lm2
  document\netcdf\netcdf\ncaux_h5filterspec_parselist(input_txt0 input_formatp input_nspecsp input_vectorp)
  ```

  **Реализация C:** [daux.c:564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdaux.c&lang=ru#line-564)

  Источник: [netcdf_aux.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_aux.h&lang=ru#line-70) · [Адаптер LMX: document.lm2:70487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-70487)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_b30e0d5384cd0b1e).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncaux_parse_provenance`](../../docs/core_catalog/bindings/document.lm2#L70512)

  Предоставьте анализатор атрибута _NCProperties.

  **Результат:** NC_NOERR | NC_EXXX

  **Форма вызова [`ncaux_parse_provenance`](../../docs/core_catalog/bindings/document.lm2#L70512):**

  ```lm2
  document\netcdf\netcdf\ncaux_parse_provenance(input_ncprop input_pairsp)
  ```

  <a id="worked-capi_efdddc69cc41b8fd"></a>
  **Пример на LMX · `ncaux_parse_provenance`**

  Сверим ответ `ncaux_parse_provenance` с контрольным значением `expected` того же типа.

  ```lm2
  int:
      observed := document\netcdf\netcdf\ncaux_parse_provenance(ncprop pairsp)
      matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Создайте проанализированную информацию о происхождении. Предоставьте анализатор для атрибута _NCProperties.

  </details>

  **Реализация C:** [daux.c:1317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdaux.c&lang=ru#line-1317)

  Источник: [daux.c:1307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdaux.c&lang=ru#line-1307) · [netcdf_aux.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_aux.h&lang=ru#line-248) · [Адаптер LMX: document.lm2:70503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-70503)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_efdddc69cc41b8fd).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: netcdf](https://github.com/Unidata/netcdf-c)

### Сведения, размеры и диагностика

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `filename` | Имя объекта/атрибута или путь к файлу. При inq имя используется для поиска либо заполняется результатом, как указано в сигнатуре метода. |
| `formatp`, `ndimsp`, `nvarsp`, `ngattsp`, `unlimdimidp` | Места для сведений о файле/переменной: количества измерений, переменных и атрибутов, формат, тип и список измерений. |

- [`document\netcdf\ncmpi_get_file_info`](../../docs/core_catalog/bindings/document.lm2#L93953)

  устарел

  **Форма вызова [`ncmpi_get_file_info`](../../docs/core_catalog/bindings/document.lm2#L93953):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_file_info(input_ncid input_info_used)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ncmpi_get_file_info() устарел, заменен на ncmpi_inq_file_info().

  </details>

  **Реализация C:** [file.c:2522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=ru#line-2522)

  Источник: [file.c:2520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=ru#line-2520) · [pnetcdf.h.in:755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-755) · [Адаптер LMX: document.lm2:93944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-93944)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_2f09e300b24c7e0c).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq`](../../docs/core_catalog/bindings/document.lm2#L94235)

  ----< ncmpi_inq() >--------------------------------------------------------

  **Форма вызова [`ncmpi_inq`](../../docs/core_catalog/bindings/document.lm2#L94235):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq(input_ncid input_ndimsp input_nvarsp input_ngattsp input_unlimdimidp)
  ```

  **Реализация C:** [file.c:2229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=ru#line-2229)

  Источник: [file.c:2227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=ru#line-2227) · [pnetcdf.h.in:830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-830) · [Адаптер LMX: document.lm2:94224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-94224)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_ed315f25c5730b99).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_default_format`](../../docs/core_catalog/bindings/document.lm2#L94283)

  возвращает значение, подходящее для flag создания. Вернет одно или несколько из следующих значений, объединенных OR: NC_64BIT_OFFSET, NC_CLOBBER.

  **Форма вызова [`ncmpi_inq_default_format`](../../docs/core_catalog/bindings/document.lm2#L94283):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_default_format(input_formatp)
  ```

  **Реализация C:** [file.c:2633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=ru#line-2633)

  Источник: [file.c:2630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=ru#line-2630) · [pnetcdf.h.in:774](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-774) · [Адаптер LMX: document.lm2:94276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-94276)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_1ba922bde1df651d).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_file_format`](../../docs/core_catalog/bindings/document.lm2#L78890)

  **Форма вызова [`ncmpi_inq_file_format`](../../docs/core_catalog/bindings/document.lm2#L78890):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_file_format(input_filename input_formatp)
  ```

  **Реализация C:** [file.c:2026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=ru#line-2026)

  Источник: [pnetcdf.h.in:836](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-836) · [Адаптер LMX: document.lm2:78883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-78883) · [file.c:1287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=ru#line-1287)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_ac249dc4e75204f5).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_file_info`](../../docs/core_catalog/bindings/document.lm2#L93961)

  Это независимая подпрограмма.

  **Форма вызова [`ncmpi_inq_file_info`](../../docs/core_catalog/bindings/document.lm2#L93961):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_file_info(input_ncid input_info_used)
  ```

  **Реализация C:** [file.c:2503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=ru#line-2503)

  Источник: [file.c:2501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=ru#line-2501) · [pnetcdf.h.in:752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-752) · [Адаптер LMX: document.lm2:93944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-93944)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_abb46c4380e52d0e).

  **По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_format`](../../docs/core_catalog/bindings/document.lm2#L94116)

  Это независимая подпрограмма.

  **Форма вызова [`ncmpi_inq_format`](../../docs/core_catalog/bindings/document.lm2#L94116):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_format(input_ncid input_formatp)
  ```

  **Реализация C:** [file.c:1974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=ru#line-1974)

  Источник: [file.c:1972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=ru#line-1972) · [pnetcdf.h.in:833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-833) · [Адаптер LMX: document.lm2:94108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-94108)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_cefc2c7c1275c77c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_get_size`](../../docs/core_catalog/bindings/document.lm2#L94012)

  Это независимая подпрограмма.

  **Форма вызова [`ncmpi_inq_get_size`](../../docs/core_catalog/bindings/document.lm2#L94012):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_get_size(input_ncid input_size)
  ```

  **Реализация C:** [file.c:2483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=ru#line-2483)

  Источник: [file.c:2481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=ru#line-2481) · [pnetcdf.h.in:903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-903) · [Адаптер LMX: document.lm2:94004](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-94004)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_cac504f901090e1a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_header_extent`](../../docs/core_catalog/bindings/document.lm2#L93987)

  Это независимая подпрограмма.

  **Форма вызова [`ncmpi_inq_header_extent`](../../docs/core_catalog/bindings/document.lm2#L93987):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_header_extent(input_ncid input_extent)
  ```

  **Реализация C:** [file.c:2423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=ru#line-2423)

  Источник: [file.c:2421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=ru#line-2421) · [pnetcdf.h.in:909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-909) · [Адаптер LMX: document.lm2:93978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-93978)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_02c2e6a473c0fa43).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_header_size`](../../docs/core_catalog/bindings/document.lm2#L94020)

  Это независимая подпрограмма.

  **Форма вызова [`ncmpi_inq_header_size`](../../docs/core_catalog/bindings/document.lm2#L94020):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_header_size(input_ncid input_size)
  ```

  **Реализация C:** [file.c:2403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=ru#line-2403)

  Источник: [file.c:2401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=ru#line-2401) · [pnetcdf.h.in:906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-906) · [Адаптер LMX: document.lm2:94004](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-94004)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_24b8824ca066c3d2).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_libvers`](../../docs/core_catalog/bindings/document.lm2#L94245)

  Начать function запроса

  **Форма вызова [`ncmpi_inq_libvers`](../../docs/core_catalog/bindings/document.lm2#L94245):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_libvers()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ----< ncmpi_inq_libvers() >------------------------------------------------

  </details>

  **Реализация C:** [lib_version.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Flib_version.c&lang=ru#line-49)

  Источник: [lib_version.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Flib_version.c&lang=ru#line-47) · [pnetcdf.h.in:825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-825) · [Адаптер LMX: document.lm2:94239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-94239)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_3622ae3a523dae3a).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_malloc_list`](../../docs/core_catalog/bindings/document.lm2#L94254)

  Это независимая подпрограмма. пройтись по дереву malloc и распечатать еще не освобожденные остатки malloc

  **Форма вызова [`ncmpi_inq_malloc_list`](../../docs/core_catalog/bindings/document.lm2#L94254):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_malloc_list()
  ```

  **Реализация C:** [mem_alloc.c:428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdrivers%2Fcommon%2Fmem_alloc.c&lang=ru#line-428)

  Источник: [mem_alloc.c:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdrivers%2Fcommon%2Fmem_alloc.c&lang=ru#line-426) · [pnetcdf.h.in:918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-918) · [Адаптер LMX: document.lm2:94248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-94248)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_849df90a59001b5b).

  **По теме:** [DevDocs: malloc (связанная операция C)](https://devdocs.io/c/memory/malloc) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_malloc_max_size`](../../docs/core_catalog/bindings/document.lm2#L94265)

  Это независимая подпрограмма. получите максимальный водяной знак, когда-либо исследованный malloc (aggregated amount)

  **Форма вызова [`ncmpi_inq_malloc_max_size`](../../docs/core_catalog/bindings/document.lm2#L94265):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_malloc_max_size(input_size)
  ```

  **Реализация C:** [mem_alloc.c:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdrivers%2Fcommon%2Fmem_alloc.c&lang=ru#line-409)

  Источник: [mem_alloc.c:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdrivers%2Fcommon%2Fmem_alloc.c&lang=ru#line-407) · [pnetcdf.h.in:915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-915) · [Адаптер LMX: document.lm2:94259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-94259)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_8d45cd966822ed2f).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_malloc_size`](../../docs/core_catalog/bindings/document.lm2#L94271)

  Это независимая подпрограмма. сообщить текущий совокупный размер, выделенный malloc, который еще не освобожден

  **Форма вызова [`ncmpi_inq_malloc_size`](../../docs/core_catalog/bindings/document.lm2#L94271):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_malloc_size(input_size)
  ```

  <a id="worked-capi_16d20a5122f15260"></a>
  **Пример на LMX · `ncmpi_inq_malloc_size`**

  Проверим, успешно ли завершился вызов `ncmpi_inq_malloc_size`.

  ```lm2
  int:
      status := document\netcdf\pnetcdf\ncmpi_inq_malloc_size(size)
      succeeded := status = 0
  ```

  При успехе получим 1. При ошибке исходный код остаётся в `status`, по нему можно уточнить причину.

  **Реализация C:** [mem_alloc.c:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdrivers%2Fcommon%2Fmem_alloc.c&lang=ru#line-390)

  Источник: [mem_alloc.c:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdrivers%2Fcommon%2Fmem_alloc.c&lang=ru#line-388) · [pnetcdf.h.in:912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-912) · [Адаптер LMX: document.lm2:94259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-94259)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_16d20a5122f15260).

  **По теме:** [DevDocs: malloc (связанная операция C)](https://devdocs.io/c/memory/malloc) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_natts`](../../docs/core_catalog/bindings/document.lm2#L94140)

  ----< ncmpi_inq_natts() >--------------------------------------------------

  **Форма вызова [`ncmpi_inq_natts`](../../docs/core_catalog/bindings/document.lm2#L94140):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_natts(input_ncid input_ngattsp)
  ```

  **Реализация C:** [file.c:2264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=ru#line-2264)

  Источник: [file.c:2262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=ru#line-2262) · [pnetcdf.h.in:857](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-857) · [Адаптер LMX: document.lm2:94132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-94132)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_3d497ff322970a94).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Метаданные](https://ru.wikipedia.org/wiki/%D0%9C%D0%B5%D1%82%D0%B0%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D0%B5) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_ndims`](../../docs/core_catalog/bindings/document.lm2#L94128)

  ----< ncmpi_inq_ndims() >--------------------------------------------------

  **Форма вызова [`ncmpi_inq_ndims`](../../docs/core_catalog/bindings/document.lm2#L94128):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_ndims(input_ncid input_ndimsp)
  ```

  **Реализация C:** [file.c:2248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=ru#line-2248)

  Источник: [file.c:2246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=ru#line-2246) · [pnetcdf.h.in:845](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-845) · [Адаптер LMX: document.lm2:94120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-94120)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_af32951d168f7039).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_nvars`](../../docs/core_catalog/bindings/document.lm2#L94177)

  ----< ncmpi_inq_nvars() >--------------------------------------------------

  **Форма вызова [`ncmpi_inq_nvars`](../../docs/core_catalog/bindings/document.lm2#L94177):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_nvars(input_ncid input_nvarsp)
  ```

  **Реализация C:** [file.c:2256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=ru#line-2256)

  Источник: [file.c:2254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=ru#line-2254) · [pnetcdf.h.in:848](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-848) · [Адаптер LMX: document.lm2:94155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-94155)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_fb32205cee139e5f).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Array (data type) (англ.)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Википедия: Массив (тип данных)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%81%D1%81%D0%B8%D0%B2_%28%D1%82%D0%B8%D0%BF_%D0%B4%D0%B0%D0%BD%D0%BD%D1%8B%D1%85%29) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_put_size`](../../docs/core_catalog/bindings/document.lm2#L94027)

  Это независимая подпрограмма.

  **Форма вызова [`ncmpi_inq_put_size`](../../docs/core_catalog/bindings/document.lm2#L94027):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_put_size(input_ncid input_size)
  ```

  **Реализация C:** [file.c:2463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=ru#line-2463)

  Источник: [file.c:2461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=ru#line-2461) · [pnetcdf.h.in:900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-900) · [Адаптер LMX: document.lm2:94004](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-94004)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_db6d702b77f77ce3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_recsize`](../../docs/core_catalog/bindings/document.lm2#L94000)

  Это независимая подпрограмма.

  **Форма вызова [`ncmpi_inq_recsize`](../../docs/core_catalog/bindings/document.lm2#L94000):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_recsize(input_ncid input_recsize)
  ```

  **Реализация C:** [file.c:2443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=ru#line-2443)

  Источник: [file.c:2441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=ru#line-2441) · [pnetcdf.h.in:924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-924) · [Адаптер LMX: document.lm2:93991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-93991)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_c8cb33beb2bd2421).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_striping`](../../docs/core_catalog/bindings/document.lm2#L94219)

  Это независимая подпрограмма.

  **Форма вызова [`ncmpi_inq_striping`](../../docs/core_catalog/bindings/document.lm2#L94219):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_striping(input_ncid input_striping_size input_striping_count)
  ```

  **Реализация C:** [file.c:2385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=ru#line-2385)

  Источник: [file.c:2383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=ru#line-2383) · [pnetcdf.h.in:842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-842) · [Адаптер LMX: document.lm2:94209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-94209)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_eab2c7f8efd5fa58).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_version`](../../docs/core_catalog/bindings/document.lm2#L94104)

  ----< ncmpi_inq_version() >------------------------------------------------

  **Форма вызова [`ncmpi_inq_version`](../../docs/core_catalog/bindings/document.lm2#L94104):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_version(input_ncid input_NC_mode)
  ```

  **Реализация C:** [file.c:2194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=ru#line-2194)

  Источник: [file.c:2192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=ru#line-2192) · [pnetcdf.h.in:839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-839) · [Адаптер LMX: document.lm2:94096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-94096)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_4e7476c06f6afe85).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_set_default_format`](../../docs/core_catalog/bindings/document.lm2#L94055)

  Эта function устанавливает format создаваемого файла по умолчанию. Допустимые format: NC_FORMAT_CLASSIC, NC_FORMAT_CDF2,  и NC_FORMAT_CDF5. Этот API не является коллективным, поскольку нет возможности проверить его на коммуникаторе MPI. Его следует вызывать всеми процессами MPI, которые намереваются создать файл позже. Проверку согласованности необходимо будет выполнить в других API.

  **Форма вызова [`ncmpi_set_default_format`](../../docs/core_catalog/bindings/document.lm2#L94055):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_set_default_format(input_format input_old_formatp)
  ```

  **Реализация C:** [file.c:2594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=ru#line-2594)

  Источник: [file.c:2587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=ru#line-2587) · [pnetcdf.h.in:771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-771) · [Адаптер LMX: document.lm2:94044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-94044)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_5f0b5510bb5ce3f3).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_strerrno`](../../docs/core_catalog/bindings/document.lm2#L78747)

  распечатайте имя error code NC

  **Форма вызова [`ncmpi_strerrno`](../../docs/core_catalog/bindings/document.lm2#L78747):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_strerrno(input_err)
  ```

  **Реализация C:** [error_codes.c:585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ferror_codes.c&lang=ru#line-585)

  Источник: [error_codes.c:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ferror_codes.c&lang=ru#line-583) · [pnetcdf.h.in:739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-739) · [Адаптер LMX: document.lm2:78741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-78741)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_79f4b72fd7dcf6a1).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_strerror`](../../docs/core_catalog/bindings/document.lm2#L78753)

  Начать прототипы

  **Форма вызова [`ncmpi_strerror`](../../docs/core_catalog/bindings/document.lm2#L78753):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_strerror(input_err)
  ```

  **Реализация C:** [error_codes.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ferror_codes.c&lang=ru#line-74)

  Источник: [pnetcdf.h.in:733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-733) · [Адаптер LMX: document.lm2:78741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-78741) · [pnetcdf.h.in:736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=ru#line-736) · [Адаптер LMX: document.lm2:78741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-78741)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_368d403ccaa913f7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: NetCDF](https://ru.wikipedia.org/wiki/NetCDF) · [Репозиторий: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

[Все группы операторов](../operators.ru.md) · [Многомерные научные данные](document-netcdf.ru.md)
