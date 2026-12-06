# Параллельные операции и запросы

Параллельные операции и запросы — библиотеки netCDF и PnetCDF.

[Все группы операторов](../operators.ru.md) · [Многомерные научные данные](document-netcdf.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\netcdf`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| netCDF | [Справка](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L63547) | Чтение и запись научных массивов, размерностей, переменных и метаданных. |
| PnetCDF | [Справка](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L72604) | Параллельный NetCDF предоставляет метаданные научных массивов и ввод-вывод через файловые дескрипторы с поддержкой MPI. |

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

- [`document\netcdf\nc_create_par`](../../docs/core_catalog/bindings/document.lm2#L64132)

  Create a file and enable parallel I/O.

  **Результат:** ::NC_NOERR No error.
  ::NC_ENOPAR Library was not built with parallel I/O features.
  ::NC_EPERM: Attempting to create a netCDF file in a directory where you do not have permission to create files.
  ::NC_ENOTBUILT Library was not built with NETCDF4 or PnetCDF.
  ::NC_EEXIST Specifying a file name of a file that exists and also specifying NC_NOCLOBBER.
  ::NC_EINVAL Invalid input parameters.
  ::NC_ENOMEM System out of memory.
  ::NC_EHDFERR HDF5 error (netCDF-4 files only).
  ::NC_EFILEMETA Error writing netCDF-4 file-level metadata in
  HDF5 file. (netCDF-4 files only).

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

  Example included in the pinned source documentation; not executed here.

  Источник: [dparallel.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dparallel.c#L14) · [netcdf_par.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_par.h#L34)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_1308e124b309749a).

- [`document\netcdf\nc_create_par_fortran`](../../docs/core_catalog/bindings/document.lm2#L64205)

  Create a netCDF file for parallel access from the Fortran API.

  **Результат:** ::NC_NOERR No error.
  ::NC_ENOPAR Library was not built with parallel I/O features.
  ::NC_EPERM: Attempting to create a netCDF file in a directory where you do not have permission to create files.
  ::NC_EINVAL Invalid input parameters.
  ::NC_ENOMEM System out of memory.
  ::NC_ENOTNC Binary format could not be determined.
  ::NC_EHDFERR HDF5 error (netCDF-4 files only).
  ::NC_EFILEMETA Error writing netCDF-4 file-level metadata in
  HDF5 file. (netCDF-4 files only).

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_create_par_fortran(path := input_path; cmode := input_cmode; comm := input_comm; info := input_info; ncidp := input_ncidp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dparallel.c:399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dparallel.c#L399) · [netcdf_par.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_par.h#L50)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_3b49cefdf0a58c00).

- [`document\netcdf\nc_open_par`](../../docs/core_catalog/bindings/document.lm2#L64158)

  Open a file and enable parallel I/O.

  **Результат:** ::NC_NOERR No error.
  ::NC_ENOPAR Library was not built with parallel I/O features.
  ::NC_EPERM: Attempting to open a netCDF file where you do not have permission to write the file.
  ::NC_ENOTBUILT Library was not built with NETCDF4 or PnetCDF.
  ::NC_EINVAL Invalid parameters.
  ::NC_ENOTNC Not a netCDF file.
  ::NC_ENOMEM Out of memory.
  ::NC_EHDFERR HDF5 error. (NetCDF-4 files only.)
  ::NC_EDIMMETA Error in netCDF-4 dimension metadata (NetCDF-4 files only.)

  <h1>Examples</h1>

  Here is an example using nc_open_par() from examples/C/parallel_vara.c.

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

  Example included in the pinned source documentation; not executed here.

  Источник: [dparallel.c:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dparallel.c#L135) · [netcdf_par.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_par.h#L39)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_6a678172f828ae2e).

- [`document\netcdf\nc_open_par_fortran`](../../docs/core_catalog/bindings/document.lm2#L64228)

  This is the same as nc_open_par(), but accepts the MPI comm/info as integers.

  **Результат:** ::NC_NOERR No error.
  ::NC_EINVAL Invalid parameters.
  ::NC_ENOTNC Not a netCDF file.
  ::NC_ENOMEM Out of memory.
  ::NC_EHDFERR HDF5 error. (NetCDF-4 files only.)
  ::NC_EDIMMETA Error in netCDF-4 dimension metadata. (NetCDF-4
  files only.)

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_open_par_fortran(path := input_path; mode := input_mode; comm := input_comm; info := input_info; ncidp := input_ncidp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dparallel.c:228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dparallel.c#L228) · [netcdf_par.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_par.h#L53)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_173bc46b24a3d575).

- [`document\netcdf\ncmpi__enddef`](../../docs/core_catalog/bindings/document.lm2#L72799)

  This is a collective subroutine.

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi__enddef(ncid := input_ncid; h_minfree := input_h_minfree; v_align := input_v_align; v_minfree := input_v_minfree; r_align := input_r_align)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [file.c:1770](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/file.c#L1770) · [pnetcdf.h.in:764](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L764)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_2bbe3f0a08878398).

- [`document\netcdf\ncmpi_abort`](../../docs/core_catalog/bindings/document.lm2#L72638)

  This is a collective subroutine.

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_abort(ncid := input_ncid)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [file.c:1905](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/file.c#L1905) · [pnetcdf.h.in:786](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L786)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_7ce6807013e94c4a).

- [`document\netcdf\ncmpi_begin_indep_data`](../../docs/core_catalog/bindings/document.lm2#L72644)

  This is a collective subroutine.

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_begin_indep_data(ncid := input_ncid)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [file.c:2528](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/file.c#L2528) · [pnetcdf.h.in:789](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L789)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_e79940a95be29d84).

- [`document\netcdf\ncmpi_close`](../../docs/core_catalog/bindings/document.lm2#L72656)

  This is a collective subroutine.

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_close(ncid := input_ncid)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [file.c:1702](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/file.c#L1702) · [pnetcdf.h.in:795](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L795)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_4b5de9baee1e4d83).

- [`document\netcdf\ncmpi_create`](../../docs/core_catalog/bindings/document.lm2#L72714)

  Begin File Functions

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_create(comm := input_comm; path := input_path; cmode := input_cmode; info := input_info; ncidp := input_ncidp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [file.c:879](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/file.c#L879) · [pnetcdf.h.in:741](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L741)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_8b64ec608983a1a9).

- [`document\netcdf\ncmpi_delete`](../../docs/core_catalog/bindings/document.lm2#L72744)

  doesn't do anything to release resources. Users are advised to call ncmpi_close() before calling this function.

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_delete(filename := input_filename; info := input_info)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ncmpio_file_misc.c:452](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/drivers/ncmpio/ncmpio_file_misc.c#L452) · [pnetcdf.h.in:758](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L758)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_160e8c675ce5e75d).

- [`document\netcdf\ncmpi_end_indep_data`](../../docs/core_catalog/bindings/document.lm2#L72662)

  This is a collective subroutine.

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_end_indep_data(ncid := input_ncid)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [file.c:2548](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/file.c#L2548) · [pnetcdf.h.in:792](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L792)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_fb21aec95c6a6c54).

- [`document\netcdf\ncmpi_enddef`](../../docs/core_catalog/bindings/document.lm2#L72668)

  This is a collective subroutine.

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_enddef(ncid := input_ncid)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [file.c:1738](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/file.c#L1738) · [pnetcdf.h.in:761](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L761)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_1961a1c7ee7c9d84).

- [`document\netcdf\ncmpi_flush`](../../docs/core_catalog/bindings/document.lm2#L72675)

  This API is a collective subroutine, and must be called in data mode, no matter if it is in collective or independent data mode.

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_flush(ncid := input_ncid)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [file.c:1887](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/file.c#L1887) · [pnetcdf.h.in:780](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L780)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_e05c2e98621bbde1).

- [`document\netcdf\ncmpi_inq_files_opened`](../../docs/core_catalog/bindings/document.lm2#L86618)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_files_opened(num := input_num; ncids := input_ncids)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [pnetcdf.h.in:921](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L921)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c58778f897da3b90).

- [`document\netcdf\ncmpi_open`](../../docs/core_catalog/bindings/document.lm2#L72731)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_open(comm := input_comm; path := input_path; omode := input_omode; info := input_info; ncidp := input_ncidp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [pnetcdf.h.in:748](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L748)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_fd336819c4715567).

- [`document\netcdf\ncmpi_redef`](../../docs/core_catalog/bindings/document.lm2#L72681)

  This is a collective subroutine.

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_redef(ncid := input_ncid)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [file.c:1841](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/file.c#L1841) · [pnetcdf.h.in:768](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L768)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_18c3c92491a3ecb7).

- [`document\netcdf\ncmpi_set_fill`](../../docs/core_catalog/bindings/document.lm2#L82160)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_set_fill(ncid := input_ncid; fillmode := input_fillmode; old_modep := input_old_modep)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [pnetcdf.h.in:798](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L798)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_ddd257379617587d).

- [`document\netcdf\ncmpi_sync`](../../docs/core_catalog/bindings/document.lm2#L72688)

  This API is a collective subroutine, and must be called in data mode, no matter if it is in collective or independent data mode.

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_sync(ncid := input_ncid)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [file.c:1869](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/file.c#L1869) · [pnetcdf.h.in:777](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L777)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_0d01c8f676031a45).

- [`document\netcdf\ncmpi_sync_numrecs`](../../docs/core_catalog/bindings/document.lm2#L72695)

  this API is collective, but can be called in independent data mode. Note numrecs (number of records) is always sync-ed in memory and file in collective data mode.

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_sync_numrecs(ncid := input_ncid)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [file.c:2568](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/file.c#L2568) · [pnetcdf.h.in:783](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L783)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_80af339b8f766ce5).

### Запросы и буфер неблокирующей передачи

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `array_of_requests`, `array_of_statuses`, `count`, `reqs`, `statuses`, `num`, `buf_size`, `usage` | Массивы запросов и результатов с их числом. Wait/cancel обрабатывает каждый запрос; буферные запросы возвращают размер, занятый объём или число ожидающих операций. |

- [`document\netcdf\ncmpi_buffer_detach`](../../docs/core_catalog/bindings/document.lm2#L72650)

  This is an independent subroutine.

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_buffer_detach(ncid := input_ncid)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [file.c:2773](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/file.c#L2773) · [pnetcdf.h.in:2361](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2361)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_fec46b6b9ebb4bb2).

- [`document\netcdf\ncmpi_cancel`](../../docs/core_catalog/bindings/document.lm2#L86212)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_cancel(ncid := input_ncid; num := input_num; reqs := input_reqs; statuses := input_statuses)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [pnetcdf.h.in:2356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2356)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_f638c16274b8b2ca).

- [`document\netcdf\ncmpi_inq_buffer_size`](../../docs/core_catalog/bindings/document.lm2#L86300)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_buffer_size(ncid := input_ncid; buf_size := input_buf_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [pnetcdf.h.in:2365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2365)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_3567e85cd8e1f8b2).

- [`document\netcdf\ncmpi_inq_buffer_usage`](../../docs/core_catalog/bindings/document.lm2#L86361)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_buffer_usage(ncid := input_ncid; usage := input_usage)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [pnetcdf.h.in:2363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2363)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_8b6b8f922470bd7d).

- [`document\netcdf\ncmpi_inq_nreqs`](../../docs/core_catalog/bindings/document.lm2#L86473)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_nreqs(ncid := input_ncid; nreqs := input_nreqs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [pnetcdf.h.in:2367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2367)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_a5cbac679eab14db).

- [`document\netcdf\ncmpi_wait`](../../docs/core_catalog/bindings/document.lm2#L72956)

  Begin non-blocking data access functions

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_wait(ncid := input_ncid; count := input_count; array_of_requests := input_array_of_requests; array_of_statuses := input_array_of_statuses)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [pnetcdf.h.in:2345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2345) · [pnetcdf.h.in:2348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2348)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_91542b5e0e96406b).

- [`document\netcdf\ncmpi_wait_all`](../../docs/core_catalog/bindings/document.lm2#L72964)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_wait_all(ncid := input_ncid; count := input_count; array_of_requests := input_array_of_requests; array_of_statuses := input_array_of_statuses)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [pnetcdf.h.in:2352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2352)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_2322ba7e06ba27df).

### Описания фильтров и происхождения данных

| Аргументы | Назначение и использование |
| --- | --- |
| `txt`, `txt0`, `idp`, `nparamsp`, `paramsp`, `nuiparamsp`, `uiparams`, `formatp` | Текст описания фильтра или provenance и места для разобранных ID, параметров либо пар key/value. Счётчики возвращаются отдельно от массивов. |

- [`document\netcdf\ncaux_h5filterspec_parse`](../../docs/core_catalog/bindings/document.lm2#L64049)

  Parse a filter spec string into a NC_FILTER_SPEC* Note that this differs from the usual case in that the function is called once to get both the number of parameters and the parameters themselves (hence the unsigned int** paramsp).

  **Результат:** NC_NOERR if parse succeeded
  NC_EINVAL otherwise

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\ncaux_h5filterspec_parse(txt := input_txt; idp := input_idp; nparamsp := input_nparamsp; paramsp := input_paramsp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [daux.c:418](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/daux.c#L418) · [netcdf_aux.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L69)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_e6fd62d8451795de).

- [`document\netcdf\ncaux_h5filterspec_parse_parameter`](../../docs/core_catalog/bindings/document.lm2#L64554)

  Parse a filter parameter string into a sequence of unsigned ints.

  **Результат:** NC_NOERR if parse succeeded
  NC_EINVAL otherwise

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\ncaux_h5filterspec_parse_parameter(txt := input_txt; nuiparamsp := input_nuiparamsp; uiparams := input_uiparams)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [daux.c:507](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/daux.c#L507) · [netcdf_aux.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L71)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_215c11ea1bcdc4d6).

- [`document\netcdf\ncaux_h5filterspec_parselist`](../../docs/core_catalog/bindings/document.lm2#L64524)

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\ncaux_h5filterspec_parselist(txt0 := input_txt0; formatp := input_formatp; nspecsp := input_nspecsp; vectorp := input_vectorp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [netcdf_aux.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L70)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_b30e0d5384cd0b1e).

- [`document\netcdf\ncaux_parse_provenance`](../../docs/core_catalog/bindings/document.lm2#L64538)

  Provide a parser for _NCProperties attribute.

  **Результат:** NC_NOERR | NC_EXXX

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\ncaux_parse_provenance(ncprop := input_ncprop; pairsp := input_pairsp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [daux.c:1307](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/daux.c#L1307) · [netcdf_aux.h:248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L248)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_efdddc69cc41b8fd).

### Сведения, размеры и диагностика

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `filename` | Имя объекта/атрибута или путь к файлу. При inq имя используется для поиска либо заполняется результатом, как указано в сигнатуре метода. |
| `formatp`, `ndimsp`, `nvarsp`, `ngattsp`, `unlimdimidp` | Места для сведений о файле/переменной: количества измерений, переменных и атрибутов, формат, тип и список измерений. |

- [`document\netcdf\ncmpi_get_file_info`](../../docs/core_catalog/bindings/document.lm2#L86281)

  deprecated

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_file_info(ncid := input_ncid; info_used := input_info_used)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [file.c:2520](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/file.c#L2520) · [pnetcdf.h.in:755](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L755)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_2f09e300b24c7e0c).

- [`document\netcdf\ncmpi_inq`](../../docs/core_catalog/bindings/document.lm2#L86559)

  ----< ncmpi_inq() >--------------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq(ncid := input_ncid; ndimsp := input_ndimsp; nvarsp := input_nvarsp; ngattsp := input_ngattsp; unlimdimidp := input_unlimdimidp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [file.c:2227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/file.c#L2227) · [pnetcdf.h.in:830](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L830)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_ed315f25c5730b99).

- [`document\netcdf\ncmpi_inq_default_format`](../../docs/core_catalog/bindings/document.lm2#L86607)

  returns a value suitable for a create flag. Will return one or more of the following values OR-ed together: NC_64BIT_OFFSET, NC_CLOBBER

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_default_format(formatp := input_formatp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [file.c:2630](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/file.c#L2630) · [pnetcdf.h.in:774](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L774)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_1ba922bde1df651d).

- [`document\netcdf\ncmpi_inq_file_format`](../../docs/core_catalog/bindings/document.lm2#L72756)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_file_format(filename := input_filename; formatp := input_formatp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [pnetcdf.h.in:836](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L836)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_ac249dc4e75204f5).

- [`document\netcdf\ncmpi_inq_file_info`](../../docs/core_catalog/bindings/document.lm2#L86288)

  This is an independent subroutine.

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_file_info(ncid := input_ncid; info_used := input_info_used)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [file.c:2501](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/file.c#L2501) · [pnetcdf.h.in:752](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L752)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_abb46c4380e52d0e).

- [`document\netcdf\ncmpi_inq_format`](../../docs/core_catalog/bindings/document.lm2#L86438)

  This is an independent subroutine.

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_format(ncid := input_ncid; formatp := input_formatp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [file.c:1972](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/file.c#L1972) · [pnetcdf.h.in:833](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L833)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_cefc2c7c1275c77c).

- [`document\netcdf\ncmpi_inq_get_size`](../../docs/core_catalog/bindings/document.lm2#L86336)

  This is an independent subroutine.

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_get_size(ncid := input_ncid; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [file.c:2481](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/file.c#L2481) · [pnetcdf.h.in:903](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L903)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_cac504f901090e1a).

- [`document\netcdf\ncmpi_inq_header_extent`](../../docs/core_catalog/bindings/document.lm2#L86312)

  This is an independent subroutine.

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_header_extent(ncid := input_ncid; extent := input_extent)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [file.c:2421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/file.c#L2421) · [pnetcdf.h.in:909](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L909)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_02c2e6a473c0fa43).

- [`document\netcdf\ncmpi_inq_header_size`](../../docs/core_catalog/bindings/document.lm2#L86343)

  This is an independent subroutine.

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_header_size(ncid := input_ncid; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [file.c:2401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/file.c#L2401) · [pnetcdf.h.in:906](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L906)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_24b8824ca066c3d2).

- [`document\netcdf\ncmpi_inq_libvers`](../../docs/core_catalog/bindings/document.lm2#L86569)

  Begin Inquiry Functions

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_libvers()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [lib_version.c:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/lib_version.c#L47) · [pnetcdf.h.in:825](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L825)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_3622ae3a523dae3a).

- [`document\netcdf\ncmpi_inq_malloc_list`](../../docs/core_catalog/bindings/document.lm2#L86578)

  This is an independent subroutine. walk the malloc tree and print yet-to-be-freed malloc residues

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_malloc_list()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [mem_alloc.c:426](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/drivers/common/mem_alloc.c#L426) · [pnetcdf.h.in:918](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L918)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_849df90a59001b5b).

- [`document\netcdf\ncmpi_inq_malloc_max_size`](../../docs/core_catalog/bindings/document.lm2#L86589)

  This is an independent subroutine. get the max watermark ever researched by malloc (aggregated amount)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_malloc_max_size(size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mem_alloc.c:407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/drivers/common/mem_alloc.c#L407) · [pnetcdf.h.in:915](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L915)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_8d45cd966822ed2f).

- [`document\netcdf\ncmpi_inq_malloc_size`](../../docs/core_catalog/bindings/document.lm2#L86595)

  This is an independent subroutine. report the current aggregate size allocated by malloc, yet to be freed

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_malloc_size(size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [mem_alloc.c:388](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/drivers/common/mem_alloc.c#L388) · [pnetcdf.h.in:912](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L912)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_16d20a5122f15260).

- [`document\netcdf\ncmpi_inq_natts`](../../docs/core_catalog/bindings/document.lm2#L86462)

  ----< ncmpi_inq_natts() >--------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_natts(ncid := input_ncid; ngattsp := input_ngattsp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [file.c:2262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/file.c#L2262) · [pnetcdf.h.in:857](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L857)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_3d497ff322970a94).

- [`document\netcdf\ncmpi_inq_ndims`](../../docs/core_catalog/bindings/document.lm2#L86450)

  ----< ncmpi_inq_ndims() >--------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_ndims(ncid := input_ncid; ndimsp := input_ndimsp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [file.c:2246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/file.c#L2246) · [pnetcdf.h.in:845](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L845)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_af32951d168f7039).

- [`document\netcdf\ncmpi_inq_nvars`](../../docs/core_catalog/bindings/document.lm2#L86499)

  ----< ncmpi_inq_nvars() >--------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_nvars(ncid := input_ncid; nvarsp := input_nvarsp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [file.c:2254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/file.c#L2254) · [pnetcdf.h.in:848](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L848)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_fb32205cee139e5f).

- [`document\netcdf\ncmpi_inq_put_size`](../../docs/core_catalog/bindings/document.lm2#L86350)

  This is an independent subroutine.

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_put_size(ncid := input_ncid; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [file.c:2461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/file.c#L2461) · [pnetcdf.h.in:900](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L900)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_db6d702b77f77ce3).

- [`document\netcdf\ncmpi_inq_recsize`](../../docs/core_catalog/bindings/document.lm2#L86324)

  This is an independent subroutine.

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_recsize(ncid := input_ncid; recsize := input_recsize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [file.c:2441](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/file.c#L2441) · [pnetcdf.h.in:924](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L924)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c8cb33beb2bd2421).

- [`document\netcdf\ncmpi_inq_striping`](../../docs/core_catalog/bindings/document.lm2#L86540)

  This is an independent subroutine.

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_striping(ncid := input_ncid; striping_size := input_striping_size; striping_count := input_striping_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [file.c:2383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/file.c#L2383) · [pnetcdf.h.in:842](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L842)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_eab2c7f8efd5fa58).

- [`document\netcdf\ncmpi_inq_version`](../../docs/core_catalog/bindings/document.lm2#L86426)

  ----< ncmpi_inq_version() >------------------------------------------------

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_version(ncid := input_ncid; NC_mode := input_NC_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [file.c:2192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/file.c#L2192) · [pnetcdf.h.in:839](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L839)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_4e7476c06f6afe85).

- [`document\netcdf\ncmpi_set_default_format`](../../docs/core_catalog/bindings/document.lm2#L86377)

  This function sets a default create file format. Valid formats are NC_FORMAT_CLASSIC, NC_FORMAT_CDF2, and NC_FORMAT_CDF5 This API is NOT collective, as there is no way to check against an MPI communicator. It should be called by all MPI processes that intend to create a file later. Consistency check will have to be done in other APIs.

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_set_default_format(format := input_format; old_formatp := input_old_formatp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [file.c:2587](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/file.c#L2587) · [pnetcdf.h.in:771](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L771)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_5f0b5510bb5ce3f3).

- [`document\netcdf\ncmpi_strerrno`](../../docs/core_catalog/bindings/document.lm2#L72613)

  print the NC error code name

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_strerrno(err := input_err)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [error_codes.c:583](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/error_codes.c#L583) · [pnetcdf.h.in:739](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L739)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_79f4b72fd7dcf6a1).

- [`document\netcdf\ncmpi_strerror`](../../docs/core_catalog/bindings/document.lm2#L72619)

  Begin Prototypes

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_strerror(err := input_err)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [pnetcdf.h.in:733](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L733) · [pnetcdf.h.in:736](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L736)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_368d403ccaa913f7).

[Все группы операторов](../operators.ru.md) · [Многомерные научные данные](document-netcdf.ru.md)
