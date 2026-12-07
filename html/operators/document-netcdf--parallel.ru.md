# Параллельные операции и запросы

Параллельные операции и запросы — библиотеки netCDF и PnetCDF.

[Все группы операторов](../operators.ru.md) · [Многомерные научные данные](document-netcdf.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\netcdf`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| netCDF | [Справка](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L63551) | Чтение и запись научных массивов, размерностей, переменных и метаданных. |
| PnetCDF | [Справка](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L72608) | Параллельный NetCDF предоставляет метаданные научных массивов и ввод-вывод через файловые дескрипторы с поддержкой MPI. |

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

- [`document\netcdf\nc_create_par`](../../docs/core_catalog/bindings/document.lm2#L64136)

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

  Пример из документации закреплённой версии исходников; здесь не запускался.

  **Форма вызова [`nc_create_par`](../../docs/core_catalog/bindings/document.lm2#L64136):**

  ```lm2
  document\netcdf\netcdf\nc_create_par(input_path input_cmode input_comm input_info input_ncidp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [dparallel.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dparallel.c#L14) · [netcdf_par.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_par.h#L34)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_1308e124b309749a).

- [`document\netcdf\nc_create_par_fortran`](../../docs/core_catalog/bindings/document.lm2#L64209)

  Создайте файл netCDF для параллельного доступа из Fortran API.

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_ENOPAR Библиотека не была построена с функциями параллельного ввода-вывода.
  ::NC_EPERM: попытка создать файл netCDF в каталоге, где у вас нет разрешения на создание файлов.
  ::NC_EINVAL Неверные входные parameter.
  ::NC_ENOMEM Недостаточно memory в системе.
  ::NC_ENOTNC Не удалось определить двоичный format.
  ::NC_EHDFERR HDF5 error (только для файлов netCDF-4 ).
  ::NC_EFILEMETA Ошибка записи метаданных уровня файла netCDF-4  в файле HDF5. (Только для файлов netCDF-4 ).

  **Форма вызова [`nc_create_par_fortran`](../../docs/core_catalog/bindings/document.lm2#L64209):**

  ```lm2
  document\netcdf\netcdf\nc_create_par_fortran(input_path input_cmode input_comm input_info input_ncidp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [dparallel.c:399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dparallel.c#L399) · [netcdf_par.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_par.h#L50)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_3b49cefdf0a58c00).

- [`document\netcdf\nc_open_par`](../../docs/core_catalog/bindings/document.lm2#L64162)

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

  Пример из документации закреплённой версии исходников; здесь не запускался.

  **Форма вызова [`nc_open_par`](../../docs/core_catalog/bindings/document.lm2#L64162):**

  ```lm2
  document\netcdf\netcdf\nc_open_par(input_path input_mode input_comm input_info input_ncidp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [dparallel.c:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dparallel.c#L135) · [netcdf_par.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_par.h#L39)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_6a678172f828ae2e).

- [`document\netcdf\nc_open_par_fortran`](../../docs/core_catalog/bindings/document.lm2#L64232)

  Это то же самое, что и nc_open_par(), но принимает данные связи/информации MPI как integer.

  **Результат:** ::NC_NOERR Нет ошибок.
  ::NC_EINVAL Неверные parameter.
  ::NC_ENOTNC Это не файл netCDF.
  ::NC_ENOMEM Недостаточно memory.
  ::NC_EHDFERR HDF5 ошибка. (Только файлы NetCDF-4.) ::NC_EDIMMETA Ошибка в метаданных измерения netCDF-4 . (Только файлы NetCDF-4.)

  **Форма вызова [`nc_open_par_fortran`](../../docs/core_catalog/bindings/document.lm2#L64232):**

  ```lm2
  document\netcdf\netcdf\nc_open_par_fortran(input_path input_mode input_comm input_info input_ncidp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [dparallel.c:228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dparallel.c#L228) · [netcdf_par.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_par.h#L53)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_173bc46b24a3d575).

- [`document\netcdf\ncmpi__enddef`](../../docs/core_catalog/bindings/document.lm2#L72803)

  Это коллективная подпрограмма.

  **Форма вызова [`ncmpi__enddef`](../../docs/core_catalog/bindings/document.lm2#L72803):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi__enddef(input_ncid input_h_minfree input_v_align input_v_minfree input_r_align)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [file.c:1770](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/file.c#L1770) · [pnetcdf.h.in:764](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L764)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_2bbe3f0a08878398).

- [`document\netcdf\ncmpi_abort`](../../docs/core_catalog/bindings/document.lm2#L72642)

  Это коллективная подпрограмма.

  **Форма вызова [`ncmpi_abort`](../../docs/core_catalog/bindings/document.lm2#L72642):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_abort(input_ncid)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [file.c:1905](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/file.c#L1905) · [pnetcdf.h.in:786](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L786)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_7ce6807013e94c4a).

- [`document\netcdf\ncmpi_begin_indep_data`](../../docs/core_catalog/bindings/document.lm2#L72648)

  Это коллективная подпрограмма.

  **Форма вызова [`ncmpi_begin_indep_data`](../../docs/core_catalog/bindings/document.lm2#L72648):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_begin_indep_data(input_ncid)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [file.c:2528](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/file.c#L2528) · [pnetcdf.h.in:789](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L789)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_e79940a95be29d84).

- [`document\netcdf\ncmpi_close`](../../docs/core_catalog/bindings/document.lm2#L72660)

  Это коллективная подпрограмма.

  **Форма вызова [`ncmpi_close`](../../docs/core_catalog/bindings/document.lm2#L72660):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_close(input_ncid)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [file.c:1702](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/file.c#L1702) · [pnetcdf.h.in:795](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L795)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_4b5de9baee1e4d83).

- [`document\netcdf\ncmpi_create`](../../docs/core_catalog/bindings/document.lm2#L72718)

  Начать работу с файлами

  **Форма вызова [`ncmpi_create`](../../docs/core_catalog/bindings/document.lm2#L72718):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_create(input_comm input_path input_cmode input_info input_ncidp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [file.c:879](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/file.c#L879) · [pnetcdf.h.in:741](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L741)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_8b64ec608983a1a9).

- [`document\netcdf\ncmpi_delete`](../../docs/core_catalog/bindings/document.lm2#L72748)

  ничего не делает для освобождения ресурсов. Пользователям рекомендуется вызвать ncmpi_close() перед вызовом этой function.

  **Форма вызова [`ncmpi_delete`](../../docs/core_catalog/bindings/document.lm2#L72748):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_delete(input_filename input_info)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [ncmpio_file_misc.c:452](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/drivers/ncmpio/ncmpio_file_misc.c#L452) · [pnetcdf.h.in:758](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L758)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_160e8c675ce5e75d).

- [`document\netcdf\ncmpi_end_indep_data`](../../docs/core_catalog/bindings/document.lm2#L72666)

  Это коллективная подпрограмма.

  **Форма вызова [`ncmpi_end_indep_data`](../../docs/core_catalog/bindings/document.lm2#L72666):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_end_indep_data(input_ncid)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [file.c:2548](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/file.c#L2548) · [pnetcdf.h.in:792](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L792)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_fb21aec95c6a6c54).

- [`document\netcdf\ncmpi_enddef`](../../docs/core_catalog/bindings/document.lm2#L72672)

  Это коллективная подпрограмма.

  **Форма вызова [`ncmpi_enddef`](../../docs/core_catalog/bindings/document.lm2#L72672):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_enddef(input_ncid)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [file.c:1738](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/file.c#L1738) · [pnetcdf.h.in:761](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L761)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_1961a1c7ee7c9d84).

- [`document\netcdf\ncmpi_flush`](../../docs/core_catalog/bindings/document.lm2#L72679)

  Эта API является коллективной подпрограммой и должна вызываться в режиме данных, независимо от того, находится ли она в коллективном или независимом режиме данных.

  **Форма вызова [`ncmpi_flush`](../../docs/core_catalog/bindings/document.lm2#L72679):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_flush(input_ncid)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [file.c:1887](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/file.c#L1887) · [pnetcdf.h.in:780](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L780)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_e05c2e98621bbde1).

- [`document\netcdf\ncmpi_inq_files_opened`](../../docs/core_catalog/bindings/document.lm2#L86622)

  **Форма вызова [`ncmpi_inq_files_opened`](../../docs/core_catalog/bindings/document.lm2#L86622):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_files_opened(input_num input_ncids)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:921](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L921) · [file.c:2655](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/file.c#L2655)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_c58778f897da3b90).

- [`document\netcdf\ncmpi_open`](../../docs/core_catalog/bindings/document.lm2#L72735)

  **Форма вызова [`ncmpi_open`](../../docs/core_catalog/bindings/document.lm2#L72735):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_open(input_comm input_path input_omode input_info input_ncidp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:748](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L748) · [pnetcdf.m4:523](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L523)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_fd336819c4715567).

- [`document\netcdf\ncmpi_redef`](../../docs/core_catalog/bindings/document.lm2#L72685)

  Это коллективная подпрограмма.

  **Форма вызова [`ncmpi_redef`](../../docs/core_catalog/bindings/document.lm2#L72685):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_redef(input_ncid)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [file.c:1841](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/file.c#L1841) · [pnetcdf.h.in:768](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L768)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_18c3c92491a3ecb7).

- [`document\netcdf\ncmpi_set_fill`](../../docs/core_catalog/bindings/document.lm2#L82164)

  **Форма вызова [`ncmpi_set_fill`](../../docs/core_catalog/bindings/document.lm2#L82164):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_set_fill(input_ncid input_fillmode input_old_modep)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:798](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L798) · [file.c:1936](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/file.c#L1936)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_ddd257379617587d).

- [`document\netcdf\ncmpi_sync`](../../docs/core_catalog/bindings/document.lm2#L72692)

  Эта API является коллективной подпрограммой и должна вызываться в режиме данных, независимо от того, находится ли она в коллективном или независимом режиме данных.

  **Форма вызова [`ncmpi_sync`](../../docs/core_catalog/bindings/document.lm2#L72692):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_sync(input_ncid)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [file.c:1869](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/file.c#L1869) · [pnetcdf.h.in:777](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L777)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_0d01c8f676031a45).

- [`document\netcdf\ncmpi_sync_numrecs`](../../docs/core_catalog/bindings/document.lm2#L72699)

  этот API является коллективным, но может вызываться в режиме независимых данных. Примечание. numrecs (количество record) всегда синхронизируется в memory и файле в режиме коллективных данных.

  **Форма вызова [`ncmpi_sync_numrecs`](../../docs/core_catalog/bindings/document.lm2#L72699):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_sync_numrecs(input_ncid)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [file.c:2568](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/file.c#L2568) · [pnetcdf.h.in:783](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L783)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_80af339b8f766ce5).

### Запросы и буфер неблокирующей передачи

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `array_of_requests`, `array_of_statuses`, `count`, `reqs`, `statuses`, `num`, `buf_size`, `usage` | Массивы запросов и результатов с их числом. Wait/cancel обрабатывает каждый запрос; буферные запросы возвращают размер, занятый объём или число ожидающих операций. |

- [`document\netcdf\ncmpi_buffer_detach`](../../docs/core_catalog/bindings/document.lm2#L72654)

  Это независимая подпрограмма.

  **Форма вызова [`ncmpi_buffer_detach`](../../docs/core_catalog/bindings/document.lm2#L72654):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_buffer_detach(input_ncid)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [file.c:2773](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/file.c#L2773) · [pnetcdf.h.in:2361](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2361)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_fec46b6b9ebb4bb2).

- [`document\netcdf\ncmpi_cancel`](../../docs/core_catalog/bindings/document.lm2#L86216)

  **Форма вызова [`ncmpi_cancel`](../../docs/core_catalog/bindings/document.lm2#L86216):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_cancel(input_ncid input_num input_reqs input_statuses)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2356) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_f638c16274b8b2ca).

- [`document\netcdf\ncmpi_inq_buffer_size`](../../docs/core_catalog/bindings/document.lm2#L86304)

  **Форма вызова [`ncmpi_inq_buffer_size`](../../docs/core_catalog/bindings/document.lm2#L86304):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_buffer_size(input_ncid input_buf_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2365) · [ncmpio_file_misc.c:441](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/drivers/ncmpio/ncmpio_file_misc.c#L441)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_3567e85cd8e1f8b2).

- [`document\netcdf\ncmpi_inq_buffer_usage`](../../docs/core_catalog/bindings/document.lm2#L86365)

  **Форма вызова [`ncmpi_inq_buffer_usage`](../../docs/core_catalog/bindings/document.lm2#L86365):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_buffer_usage(input_ncid input_usage)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2363) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_8b6b8f922470bd7d).

- [`document\netcdf\ncmpi_inq_nreqs`](../../docs/core_catalog/bindings/document.lm2#L86477)

  **Форма вызова [`ncmpi_inq_nreqs`](../../docs/core_catalog/bindings/document.lm2#L86477):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_nreqs(input_ncid input_nreqs)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2367) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_a5cbac679eab14db).

- [`document\netcdf\ncmpi_wait`](../../docs/core_catalog/bindings/document.lm2#L72960)

  Запуск function неблокирующего доступа к данным

  **Форма вызова [`ncmpi_wait`](../../docs/core_catalog/bindings/document.lm2#L72960):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_wait(input_ncid input_count input_array_of_requests input_array_of_statuses)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2345) · [pnetcdf.h.in:2348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2348)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_91542b5e0e96406b).

- [`document\netcdf\ncmpi_wait_all`](../../docs/core_catalog/bindings/document.lm2#L72968)

  **Форма вызова [`ncmpi_wait_all`](../../docs/core_catalog/bindings/document.lm2#L72968):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_wait_all(input_ncid input_count input_array_of_requests input_array_of_statuses)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:2352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2352) · [file.c:2821](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/file.c#L2821)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_2322ba7e06ba27df).

### Описания фильтров и происхождения данных

| Аргументы | Назначение и использование |
| --- | --- |
| `txt`, `txt0`, `idp`, `nparamsp`, `paramsp`, `nuiparamsp`, `uiparams`, `formatp` | Текст описания фильтра или provenance и места для разобранных ID, параметров либо пар key/value. Счётчики возвращаются отдельно от массивов. |

- [`document\netcdf\ncaux_h5filterspec_parse`](../../docs/core_catalog/bindings/document.lm2#L64053)

  Разобрать string спецификации фильтра в NC_FILTER_SPEC*. Обратите внимание, что это отличается от обычного случая тем, что function вызывается один раз, чтобы получить как количество parameter, так и сами parameter (отсюда и unsigned parameter int**).

  **Результат:** NC_NOERR, если анализ завершился успешно, NC_EINVAL в противном случае.

  **Форма вызова [`ncaux_h5filterspec_parse`](../../docs/core_catalog/bindings/document.lm2#L64053):**

  ```lm2
  document\netcdf\netcdf\ncaux_h5filterspec_parse(input_txt input_idp input_nparamsp input_paramsp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [daux.c:418](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/daux.c#L418) · [netcdf_aux.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L69)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_e6fd62d8451795de).

- [`document\netcdf\ncaux_h5filterspec_parse_parameter`](../../docs/core_catalog/bindings/document.lm2#L64558)

  Разберите string parameter фильтра на последовательность целых чисел без знака.

  **Результат:** NC_NOERR, если анализ завершился успешно, NC_EINVAL в противном случае.

  **Форма вызова [`ncaux_h5filterspec_parse_parameter`](../../docs/core_catalog/bindings/document.lm2#L64558):**

  ```lm2
  document\netcdf\netcdf\ncaux_h5filterspec_parse_parameter(input_txt input_nuiparamsp input_uiparams)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [daux.c:507](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/daux.c#L507) · [netcdf_aux.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L71)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_215c11ea1bcdc4d6).

- [`document\netcdf\ncaux_h5filterspec_parselist`](../../docs/core_catalog/bindings/document.lm2#L64528)

  **Форма вызова [`ncaux_h5filterspec_parselist`](../../docs/core_catalog/bindings/document.lm2#L64528):**

  ```lm2
  document\netcdf\netcdf\ncaux_h5filterspec_parselist(input_txt0 input_formatp input_nspecsp input_vectorp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [netcdf_aux.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L70)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_b30e0d5384cd0b1e).

- [`document\netcdf\ncaux_parse_provenance`](../../docs/core_catalog/bindings/document.lm2#L64542)

  Предоставьте анализатор атрибута _NCProperties.

  **Результат:** NC_NOERR | NC_EXXX

  **Форма вызова [`ncaux_parse_provenance`](../../docs/core_catalog/bindings/document.lm2#L64542):**

  ```lm2
  document\netcdf\netcdf\ncaux_parse_provenance(input_ncprop input_pairsp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [daux.c:1307](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/daux.c#L1307) · [netcdf_aux.h:248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L248)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.ru.md#method-capi_efdddc69cc41b8fd).

### Сведения, размеры и диагностика

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `filename` | Имя объекта/атрибута или путь к файлу. При inq имя используется для поиска либо заполняется результатом, как указано в сигнатуре метода. |
| `formatp`, `ndimsp`, `nvarsp`, `ngattsp`, `unlimdimidp` | Места для сведений о файле/переменной: количества измерений, переменных и атрибутов, формат, тип и список измерений. |

- [`document\netcdf\ncmpi_get_file_info`](../../docs/core_catalog/bindings/document.lm2#L86285)

  устарел

  **Форма вызова [`ncmpi_get_file_info`](../../docs/core_catalog/bindings/document.lm2#L86285):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_file_info(input_ncid input_info_used)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [file.c:2520](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/file.c#L2520) · [pnetcdf.h.in:755](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L755)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_2f09e300b24c7e0c).

- [`document\netcdf\ncmpi_inq`](../../docs/core_catalog/bindings/document.lm2#L86563)

  ----< ncmpi_inq() >--------------------------------------------------------

  **Форма вызова [`ncmpi_inq`](../../docs/core_catalog/bindings/document.lm2#L86563):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq(input_ncid input_ndimsp input_nvarsp input_ngattsp input_unlimdimidp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [file.c:2227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/file.c#L2227) · [pnetcdf.h.in:830](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L830)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_ed315f25c5730b99).

- [`document\netcdf\ncmpi_inq_default_format`](../../docs/core_catalog/bindings/document.lm2#L86611)

  возвращает значение, подходящее для flag создания. Вернет одно или несколько из следующих значений, объединенных OR: NC_64BIT_OFFSET, NC_CLOBBER.

  **Форма вызова [`ncmpi_inq_default_format`](../../docs/core_catalog/bindings/document.lm2#L86611):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_default_format(input_formatp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [file.c:2630](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/file.c#L2630) · [pnetcdf.h.in:774](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L774)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_1ba922bde1df651d).

- [`document\netcdf\ncmpi_inq_file_format`](../../docs/core_catalog/bindings/document.lm2#L72760)

  **Форма вызова [`ncmpi_inq_file_format`](../../docs/core_catalog/bindings/document.lm2#L72760):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_file_format(input_filename input_formatp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:836](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L836) · [file.c:1287](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/file.c#L1287)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_ac249dc4e75204f5).

- [`document\netcdf\ncmpi_inq_file_info`](../../docs/core_catalog/bindings/document.lm2#L86292)

  Это независимая подпрограмма.

  **Форма вызова [`ncmpi_inq_file_info`](../../docs/core_catalog/bindings/document.lm2#L86292):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_file_info(input_ncid input_info_used)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [file.c:2501](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/file.c#L2501) · [pnetcdf.h.in:752](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L752)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_abb46c4380e52d0e).

- [`document\netcdf\ncmpi_inq_format`](../../docs/core_catalog/bindings/document.lm2#L86442)

  Это независимая подпрограмма.

  **Форма вызова [`ncmpi_inq_format`](../../docs/core_catalog/bindings/document.lm2#L86442):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_format(input_ncid input_formatp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [file.c:1972](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/file.c#L1972) · [pnetcdf.h.in:833](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L833)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_cefc2c7c1275c77c).

- [`document\netcdf\ncmpi_inq_get_size`](../../docs/core_catalog/bindings/document.lm2#L86340)

  Это независимая подпрограмма.

  **Форма вызова [`ncmpi_inq_get_size`](../../docs/core_catalog/bindings/document.lm2#L86340):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_get_size(input_ncid input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [file.c:2481](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/file.c#L2481) · [pnetcdf.h.in:903](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L903)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_cac504f901090e1a).

- [`document\netcdf\ncmpi_inq_header_extent`](../../docs/core_catalog/bindings/document.lm2#L86316)

  Это независимая подпрограмма.

  **Форма вызова [`ncmpi_inq_header_extent`](../../docs/core_catalog/bindings/document.lm2#L86316):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_header_extent(input_ncid input_extent)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [file.c:2421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/file.c#L2421) · [pnetcdf.h.in:909](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L909)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_02c2e6a473c0fa43).

- [`document\netcdf\ncmpi_inq_header_size`](../../docs/core_catalog/bindings/document.lm2#L86347)

  Это независимая подпрограмма.

  **Форма вызова [`ncmpi_inq_header_size`](../../docs/core_catalog/bindings/document.lm2#L86347):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_header_size(input_ncid input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [file.c:2401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/file.c#L2401) · [pnetcdf.h.in:906](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L906)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_24b8824ca066c3d2).

- [`document\netcdf\ncmpi_inq_libvers`](../../docs/core_catalog/bindings/document.lm2#L86573)

  Начать function запроса

  **Форма вызова [`ncmpi_inq_libvers`](../../docs/core_catalog/bindings/document.lm2#L86573):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_libvers()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [lib_version.c:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/lib_version.c#L47) · [pnetcdf.h.in:825](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L825)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_3622ae3a523dae3a).

- [`document\netcdf\ncmpi_inq_malloc_list`](../../docs/core_catalog/bindings/document.lm2#L86582)

  Это независимая подпрограмма. пройтись по дереву malloc и распечатать еще не освобожденные остатки malloc

  **Форма вызова [`ncmpi_inq_malloc_list`](../../docs/core_catalog/bindings/document.lm2#L86582):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_malloc_list()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [mem_alloc.c:426](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/drivers/common/mem_alloc.c#L426) · [pnetcdf.h.in:918](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L918)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_849df90a59001b5b).

- [`document\netcdf\ncmpi_inq_malloc_max_size`](../../docs/core_catalog/bindings/document.lm2#L86593)

  Это независимая подпрограмма. получите максимальный водяной знак, когда-либо исследованный malloc (aggregated amount)

  **Форма вызова [`ncmpi_inq_malloc_max_size`](../../docs/core_catalog/bindings/document.lm2#L86593):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_malloc_max_size(input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mem_alloc.c:407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/drivers/common/mem_alloc.c#L407) · [pnetcdf.h.in:915](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L915)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_8d45cd966822ed2f).

- [`document\netcdf\ncmpi_inq_malloc_size`](../../docs/core_catalog/bindings/document.lm2#L86599)

  Это независимая подпрограмма. сообщить текущий совокупный размер, выделенный malloc, который еще не освобожден

  **Форма вызова [`ncmpi_inq_malloc_size`](../../docs/core_catalog/bindings/document.lm2#L86599):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_malloc_size(input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [mem_alloc.c:388](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/drivers/common/mem_alloc.c#L388) · [pnetcdf.h.in:912](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L912)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_16d20a5122f15260).

- [`document\netcdf\ncmpi_inq_natts`](../../docs/core_catalog/bindings/document.lm2#L86466)

  ----< ncmpi_inq_natts() >--------------------------------------------------

  **Форма вызова [`ncmpi_inq_natts`](../../docs/core_catalog/bindings/document.lm2#L86466):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_natts(input_ncid input_ngattsp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [file.c:2262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/file.c#L2262) · [pnetcdf.h.in:857](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L857)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_3d497ff322970a94).

- [`document\netcdf\ncmpi_inq_ndims`](../../docs/core_catalog/bindings/document.lm2#L86454)

  ----< ncmpi_inq_ndims() >--------------------------------------------------

  **Форма вызова [`ncmpi_inq_ndims`](../../docs/core_catalog/bindings/document.lm2#L86454):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_ndims(input_ncid input_ndimsp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [file.c:2246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/file.c#L2246) · [pnetcdf.h.in:845](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L845)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_af32951d168f7039).

- [`document\netcdf\ncmpi_inq_nvars`](../../docs/core_catalog/bindings/document.lm2#L86503)

  ----< ncmpi_inq_nvars() >--------------------------------------------------

  **Форма вызова [`ncmpi_inq_nvars`](../../docs/core_catalog/bindings/document.lm2#L86503):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_nvars(input_ncid input_nvarsp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [file.c:2254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/file.c#L2254) · [pnetcdf.h.in:848](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L848)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_fb32205cee139e5f).

- [`document\netcdf\ncmpi_inq_put_size`](../../docs/core_catalog/bindings/document.lm2#L86354)

  Это независимая подпрограмма.

  **Форма вызова [`ncmpi_inq_put_size`](../../docs/core_catalog/bindings/document.lm2#L86354):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_put_size(input_ncid input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [file.c:2461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/file.c#L2461) · [pnetcdf.h.in:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_db6d702b77f77ce3).

- [`document\netcdf\ncmpi_inq_recsize`](../../docs/core_catalog/bindings/document.lm2#L86328)

  Это независимая подпрограмма.

  **Форма вызова [`ncmpi_inq_recsize`](../../docs/core_catalog/bindings/document.lm2#L86328):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_recsize(input_ncid input_recsize)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [file.c:2441](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/file.c#L2441) · [pnetcdf.h.in:924](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L924)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_c8cb33beb2bd2421).

- [`document\netcdf\ncmpi_inq_striping`](../../docs/core_catalog/bindings/document.lm2#L86544)

  Это независимая подпрограмма.

  **Форма вызова [`ncmpi_inq_striping`](../../docs/core_catalog/bindings/document.lm2#L86544):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_striping(input_ncid input_striping_size input_striping_count)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [file.c:2383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/file.c#L2383) · [pnetcdf.h.in:842](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L842)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_eab2c7f8efd5fa58).

- [`document\netcdf\ncmpi_inq_version`](../../docs/core_catalog/bindings/document.lm2#L86430)

  ----< ncmpi_inq_version() >------------------------------------------------

  **Форма вызова [`ncmpi_inq_version`](../../docs/core_catalog/bindings/document.lm2#L86430):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_version(input_ncid input_NC_mode)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [file.c:2192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/file.c#L2192) · [pnetcdf.h.in:839](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L839)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_4e7476c06f6afe85).

- [`document\netcdf\ncmpi_set_default_format`](../../docs/core_catalog/bindings/document.lm2#L86381)

  Эта function устанавливает format создаваемого файла по умолчанию. Допустимые format: NC_FORMAT_CLASSIC, NC_FORMAT_CDF2,  и NC_FORMAT_CDF5. Этот API не является коллективным, поскольку нет возможности проверить его на коммуникаторе MPI. Его следует вызывать всеми процессами MPI, которые намереваются создать файл позже. Проверку согласованности необходимо будет выполнить в других API.

  **Форма вызова [`ncmpi_set_default_format`](../../docs/core_catalog/bindings/document.lm2#L86381):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_set_default_format(input_format input_old_formatp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [file.c:2587](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/file.c#L2587) · [pnetcdf.h.in:771](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L771)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_5f0b5510bb5ce3f3).

- [`document\netcdf\ncmpi_strerrno`](../../docs/core_catalog/bindings/document.lm2#L72617)

  распечатайте имя error code NC

  **Форма вызова [`ncmpi_strerrno`](../../docs/core_catalog/bindings/document.lm2#L72617):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_strerrno(input_err)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [error_codes.c:583](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/error_codes.c#L583) · [pnetcdf.h.in:739](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L739)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_79f4b72fd7dcf6a1).

- [`document\netcdf\ncmpi_strerror`](../../docs/core_catalog/bindings/document.lm2#L72623)

  Начать прототипы

  **Форма вызова [`ncmpi_strerror`](../../docs/core_catalog/bindings/document.lm2#L72623):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_strerror(input_err)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [pnetcdf.h.in:733](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L733) · [pnetcdf.h.in:736](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L736)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.ru.md#method-capi_368d403ccaa913f7).

[Все группы операторов](../operators.ru.md) · [Многомерные научные данные](document-netcdf.ru.md)
