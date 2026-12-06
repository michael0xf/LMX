# Открытие, создание и завершение

Открытие, создание и завершение — библиотеки netCDF и PnetCDF.

[Все группы операторов](../operators.ru.md) · [Многомерные научные данные](document-netcdf.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `document\netcdf`.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| netCDF | [Справка](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L63547) | Чтение и запись научных массивов, размерностей, переменных и метаданных. |
| PnetCDF | [Справка](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/document.lm2#L72604) | Параллельный NetCDF предоставляет метаданные научных массивов и ввод-вывод через файловые дескрипторы с поддержкой MPI. |

<a id="purpose-files"></a>
## Открытие, создание и завершение

Создание задаёт формат и режим файла. В режиме описания объявляют измерения, типы и переменные, после чего передают данные; sync сохраняет изменения, close завершает работу с дескриптором.

### Открытие, создание и закрытие

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid`, `hid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `path`, `filename` | Имя объекта/атрибута или путь к файлу. При inq имя используется для поиска либо заполняется результатом, как указано в сигнатуре метода. |
| `ncidp`, `mode`, `cmode`, `chunksizehintp`, `initialsz`, `initialsize`, `memory`, `size` | Режим создания/открытия и место для идентификатора файла; память с размером задаёт источник in-memory. Параллельное открытие получает MPI comm и info. |

- [`document\netcdf\NC_RO_create`](../../docs/core_catalog/bindings/document.lm2#L64405)

  Read-only dispatch layers can use these functions to return NC_EPERM to all attempts to modify a file.

  **Результат:** ::NC_EPERM Cannot create files.

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\NC_RO_create(path := input_path; cmode := input_cmode; initialsz := input_initialsz; basepe := input_basepe; chunksizehintp := input_chunksizehintp; parameters := input_parameters; arg7 := input_arg7; arg8 := input_arg8)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dreadonly.c:237](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dreadonly.c#L237) · [netcdf_dispatch.h.in:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L161)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_76348b0f03daed75).

- [`document\netcdf\cdl_hdr_close`](../../docs/core_catalog/bindings/document.lm2#L72628)

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\cdl_hdr_close(hid := input_hid)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [pnetcdf.h.in:4581](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L4581)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_1a5f665a92754bc1).

- [`document\netcdf\cdl_hdr_open`](../../docs/core_catalog/bindings/document.lm2#L72768)

  Prototypes for CDF file header parser APIs

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\cdl_hdr_open(filename := input_filename; hid := input_hid)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cdl_header_parser.c:680](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/cdl_header_parser.c#L680) · [pnetcdf.h.in:4576](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L4576)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_56867f82b2eaafe5).

- [`document\netcdf\nc__create`](../../docs/core_catalog/bindings/document.lm2#L64464)

  Create a netCDF file with some extra parameters controlling classic file caching.

  **Результат:** ::NC_NOERR No error.
  ::NC_ENOMEM System out of memory.
  ::NC_EHDFERR HDF5 error (netCDF-4 files only).
  ::NC_EFILEMETA Error writing netCDF-4 file-level metadata in
  HDF5 file. (netCDF-4 files only).
  ::NC_EDISKLESS if there was an error in creating the
  in-memory file.

  <h1>Examples</h1>

  In this example we create a netCDF dataset named foo_large.nc; we
  want the dataset to be created in the current directory only if a
  dataset with that name does not already exist. We also specify that
  bufrsize and initial size for the file.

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

  Example included in the pinned source documentation; not executed here.

  Источник: [dfile.c:433](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L433) · [netcdf.h:649](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L649)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_3f15c36ca4a938b3).

- [`document\netcdf\nc__create_mp`](../../docs/core_catalog/bindings/document.lm2#L64429)

  The following functions were written to accommodate the old Cray systems. Modern HPC systems do not use these functions any more, but use the nc_open_par()/nc_create_par() functions instead. These functions are retained for backward compatibibility. These functions work as advertised, but you can only use "processor element" 0.

  **Результат:** ::NC_NOERR No error.

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc__create_mp(path := input_path; cmode := input_cmode; initialsz := input_initialsz; basepe := input_basepe; chunksizehintp := input_chunksizehintp; ncidp := input_ncidp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dfile.c:553](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L553) · [netcdf.h:1963](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1963)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_eaf33541d77a35cb).

- [`document\netcdf\nc__open`](../../docs/core_catalog/bindings/document.lm2#L64379)

  **Результат:** ::NC_NOERR No error.

  ::NC_ENOMEM Out of memory.

  ::NC_EHDFERR HDF5 error. (NetCDF-4 files only.)

  ::NC_EDIMMETA Error in netCDF-4 dimension metadata. (NetCDF-4
  files only.)

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc__open(path := input_path; mode := input_mode; chunksizehintp := input_chunksizehintp; ncidp := input_ncidp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dfile.c:699](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L699) · [netcdf.h:656](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L656)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_99ad0d15b4ed6f15).

- [`document\netcdf\nc__open_mp`](../../docs/core_catalog/bindings/document.lm2#L64178)

  Open a netCDF file with extra parameters for Cray.

  **Результат:** ::NC_NOERR

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc__open_mp(path := input_path; mode := input_mode; basepe := input_basepe; chunksizehintp := input_chunksizehintp; ncidp := input_ncidp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dfile.c:885](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L885) · [netcdf.h:1977](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1977)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_362da34bf8e407c2).

- [`document\netcdf\nc_abort`](../../docs/core_catalog/bindings/document.lm2#L63731)

  **Результат:** ::NC_NOERR No error.

  <h1>Example</h1>

  Here is an example using nc_abort to back out of redefinitions of a
  dataset named foo.nc:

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

  Example included in the pinned source documentation; not executed here.

  Источник: [dfile.c:1233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L1233) · [netcdf.h:1063](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1063)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_ec7e4b862b136104).

- [`document\netcdf\nc_close`](../../docs/core_catalog/bindings/document.lm2#L63739)

  **Результат:** ::NC_NOERR No error.

  ::NC_EBADID Invalid id passed.

  ::NC_EBADGRPID ncid did not contain the root group id of this
  file. (NetCDF-4 only).

  <h1>Example</h1>

  Here is an example using nc_close to finish the definitions of a new
  netCDF dataset named foo.nc and release its netCDF ID:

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

  Example included in the pinned source documentation; not executed here.

  Источник: [dfile.c:1289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L1289) · [netcdf.h:1066](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1066)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_f1bbc81e42c605ea).

- [`document\netcdf\nc_create`](../../docs/core_catalog/bindings/document.lm2#L64302)

  **Результат:** ::NC_NOERR No error.
  ::NC_EEXIST Specifying a file name of a file that exists and also specifying NC_NOCLOBBER.
  ::NC_EPERM Attempting to create a netCDF file in a directory where you do not have permission to create files.
  ::NC_ENOMEM System out of memory.
  ::NC_ENFILE Too many files open.
  ::NC_EHDFERR HDF5 error (netCDF-4 files only).
  ::NC_EFILEMETA Error writing netCDF-4 file-level metadata in
  HDF5 file. (netCDF-4 files only).
  ::NC_EDISKLESS if there was an error in creating the
  in-memory file.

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

  Example included in the pinned source documentation; not executed here.

  Источник: [dfile.c:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L234) · [netcdf.h:653](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L653)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_1e904b975530482c).

- [`document\netcdf\nc_create_mem`](../../docs/core_catalog/bindings/document.lm2#L64508)

  **Результат:** ::NC_NOERR No error.

  ::NC_ENOMEM Out of memory.

  ::NC_EDISKLESS diskless io is not enabled for fails.

  ::NC_EINVAL, etc. other errors also returned by nc_open.

  <h1>Examples</h1>

  In this example we use nc_create_mem() to create a classic netCDF dataset
  named foo.nc. The initial size is set to 4096.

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

  Example included in the pinned source documentation; not executed here.

  Источник: [dfile.c:507](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L507) · [netcdf_mem.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_mem.h#L36)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_8a6d7bbdb15dd32f).

- [`document\netcdf\nc_delete`](../../docs/core_catalog/bindings/document.lm2#L63580)

  Delete a file.

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_delete(path := input_path)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [netcdf.h:1959](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1959) · [netcdf.h:1961](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1961)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_86c302af97ea08fa).

- [`document\netcdf\nc_delete_mp`](../../docs/core_catalog/bindings/document.lm2#L64080)

  This is an obsolete form of nc_delete(), supported for backwards compatibility.

  **Результат:** ::NC_NOERR No error.
  ::NC_EIO Couldn't delete file.
  ::NC_EINVAL Invaliod basepe. Must be 0.

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_delete_mp(path := input_path; basepe := input_basepe)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [nc3internal.c:1648](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libsrc/nc3internal.c#L1648) · [netcdf.h:1981](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1981)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_5ca74d61fabe8e7b).

- [`document\netcdf\nc_open`](../../docs/core_catalog/bindings/document.lm2#L64350)

  Open an existing netCDF file.

  **Результат:** ::NC_NOERR No error.
  ::NC_EPERM Attempting to create a netCDF file in a directory where you do not have permission to open files.
  ::NC_ENFILE Too many files open
  ::NC_ENOMEM Out of memory.
  ::NC_EHDFERR HDF5 error. (NetCDF-4 files only.)
  ::NC_EDIMMETA Error in netCDF-4 dimension metadata. (NetCDF-4 files only.)

  <h1>Examples</h1>

  Here is an example using nc_open()to open an existing netCDF dataset
  named foo.nc for read-only, non-shared access:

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

  Example included in the pinned source documentation; not executed here.

  Источник: [dfile.c:580](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L580) · [netcdf.h:660](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L660)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_64d4f869fd1f1cf2).

- [`document\netcdf\nc_open_mem`](../../docs/core_catalog/bindings/document.lm2#L64488)

  Treat a memory block as a file; read-only

  **Результат:** ::NC_NOERR No error.

  ::NC_ENOMEM Out of memory.

  ::NC_EDISKLESS diskless io is not enabled for fails.

  ::NC_EINVAL, etc. other errors also returned by nc_open.

  <h1>Examples</h1>

  Here is an example using nc_open_mem() to open an existing netCDF dataset
  named foo.nc for read-only, non-shared access. It differs from the nc_open()
  example in that it assumes the contents of foo.nc have been read into memory.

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

  Example included in the pinned source documentation; not executed here.

  Источник: [dfile.c:760](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L760) · [netcdf_mem.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_mem.h#L33)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_20de77c96a571ac0).

- [`document\netcdf\ncabort`](../../docs/core_catalog/bindings/document.lm2#L63776)

  **Результат:** 0 for success, -1 for failure.

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\ncabort(ncid := input_ncid)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dv2i.c:689](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L689) · [netcdf.h:2060](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2060)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_b335966267a3c2e3).

- [`document\netcdf\ncclose`](../../docs/core_catalog/bindings/document.lm2#L63782)

  **Результат:** 0 for success, -1 for failure.

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\ncclose(ncid := input_ncid)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dv2i.c:594](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L594) · [netcdf.h:2063](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2063)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_a8ca283c58604453).

- [`document\netcdf\nccreate`](../../docs/core_catalog/bindings/document.lm2#L64092)

  **Результат:** the ncid of the created file.

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nccreate(path := input_path; cmode := input_cmode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dv2i.c:498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L498) · [netcdf.h:2042](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2042)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_ab9dd7cc6b30b010).

- [`document\netcdf\ncopen`](../../docs/core_catalog/bindings/document.lm2#L64104)

  **Результат:** the ncid of the created file.

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\ncopen(path := input_path; mode := input_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dv2i.c:523](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L523) · [netcdf.h:2045](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2045)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_20b4cd0583b3b357).

### Режим описания, заполнение и сохранение

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `fillmode`, `old_modep`, `h_minfree`, `v_align`, `v_minfree`, `r_align` | Режим заполнения и его прежнее значение; параметры enddef резервируют место заголовка/данных и выравнивают размещение переменных и записей. |

- [`document\netcdf\NC_RO__enddef`](../../docs/core_catalog/bindings/document.lm2#L71191)

  Not allowed for read-only access.

  **Результат:** ::NC_EPERM Not allowed.

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\NC_RO__enddef(ncid := input_ncid; h_minfree := input_h_minfree; v_align := input_v_align; v_minfree := input_v_minfree; r_align := input_r_align)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dreadonly.c:204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dreadonly.c#L204) · [netcdf_dispatch.h.in:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L167)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_9d3ee5b5091df00f).

- [`document\netcdf\NC_RO_redef`](../../docs/core_catalog/bindings/document.lm2#L63717)

  Not allowed for read-only access.

  **Результат:** ::NC_EPERM Not allowed.

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\NC_RO_redef(ncid := input_ncid)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dreadonly.c:190](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dreadonly.c#L190) · [netcdf_dispatch.h.in:166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L166)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_9a52372ebf3f8af0).

- [`document\netcdf\NC_RO_set_fill`](../../docs/core_catalog/bindings/document.lm2#L70025)

  Not allowed for read-only access.

  **Результат:** ::NC_EPERM Not allowed.

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\NC_RO_set_fill(ncid := input_ncid; fillmode := input_fillmode; old_modep := input_old_modep)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dreadonly.c:174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dreadonly.c#L174) · [netcdf_dispatch.h.in:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L184)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_358e8a32148ae5e7).

- [`document\netcdf\NC_RO_sync`](../../docs/core_catalog/bindings/document.lm2#L63724)

  Not allowed for read-only access.

  **Результат:** ::NC_EPERM Not allowed.

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\NC_RO_sync(ncid := input_ncid)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dreadonly.c:223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dreadonly.c#L223) · [netcdf_dispatch.h.in:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L169)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_887618405f44f786).

- [`document\netcdf\nc__enddef`](../../docs/core_catalog/bindings/document.lm2#L71203)

  Is this ever used? Convert to parameter form

  **Результат:** ::NC_NOERR No error.

  ::NC_EBADID Invalid ncid passed.

  **Пример из документации:**

  ```c
      nc_enddef(ncid);
  ```

  Example included in the pinned source documentation; not executed here.

  Источник: [dfile.c:1066](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L1066) · [netcdf.h:1051](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1051)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_6c066dc0d275b99a).

- [`document\netcdf\nc_enddef`](../../docs/core_catalog/bindings/document.lm2#L63748)

  **Результат:** ::NC_NOERR no error

  ::NC_EBADID Invalid ncid passed.

  <h1>Example</h1>

  Here is an example using nc_enddef() to finish the definitions of a new
  netCDF dataset named foo.nc and put it into data mode:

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

  Example included in the pinned source documentation; not executed here.

  Источник: [dfile.c:1001](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L1001) · [netcdf.h:1057](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1057)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_b14bd5db968bd059).

- [`document\netcdf\nc_redef`](../../docs/core_catalog/bindings/document.lm2#L63757)

  **Результат:** ::NC_NOERR No error.

  ::NC_EBADID Bad ncid.

  ::NC_EBADGRPID The ncid must refer to the root group of the
  file, that is, the group returned by nc_open() or nc_create().

  ::NC_EINDEFINE Already in define mode.

  ::NC_EPERM File is read-only.

  <h1>Example</h1>

  Here is an example using nc_redef to open an existing netCDF dataset
  named foo.nc and put it into define mode:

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

  Example included in the pinned source documentation; not executed here.

  Источник: [dfile.c:944](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L944) · [netcdf.h:1049](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1049)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_c6b88487eb0d176d).

- [`document\netcdf\nc_set_fill`](../../docs/core_catalog/bindings/document.lm2#L70038)

  Set the fill mode (classic or 64-bit offset files only).

  **Результат:** ::NC_NOERR No error.

  ::NC_EBADID The specified netCDF ID does not refer to an open
  netCDF dataset.

  ::NC_EPERM The specified netCDF ID refers to a dataset open for
  read-only access.

  ::NC_EINVAL The fill mode argument is neither ::NC_NOFILL nor
  ::NC_FILL.

  <h1>Example</h1>

  Here is an example using nc_set_fill() to set nofill mode for subsequent
  writes of a netCDF dataset named foo.nc:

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

  Example included in the pinned source documentation; not executed here.

  Источник: [dfile.c:1405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L1405) · [netcdf.h:1021](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1021)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_575abd1be018824e).

- [`document\netcdf\nc_sync`](../../docs/core_catalog/bindings/document.lm2#L63770)

  **Результат:** ::NC_NOERR No error.

  ::NC_EBADID Invalid ncid passed.

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_sync(ncid := input_ncid)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dfile.c:1157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L1157) · [netcdf.h:1060](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1060)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_af9b767d51e2f314).

- [`document\netcdf\ncendef`](../../docs/core_catalog/bindings/document.lm2#L63788)

  **Результат:** 0 for success, -1 for failure.

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\ncendef(ncid := input_ncid)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dv2i.c:571](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L571) · [netcdf.h:2054](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2054)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_6b48f5eeb584e14c).

- [`document\netcdf\ncredef`](../../docs/core_catalog/bindings/document.lm2#L63794)

  **Результат:** 0 for success, -1 for failure.

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\ncredef(ncid := input_ncid)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dv2i.c:548](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L548) · [netcdf.h:2051](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2051)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_118e895dd40cf210).

- [`document\netcdf\ncsetfill`](../../docs/core_catalog/bindings/document.lm2#L63812)

  **Результат:** oldmode for success or -1 for failure.

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\ncsetfill(ncid := input_ncid; fillmode := input_fillmode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dv2i.c:1623](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L1623) · [netcdf.h:2048](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2048)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_b1bc7d42896f665e).

- [`document\netcdf\ncsync`](../../docs/core_catalog/bindings/document.lm2#L63800)

  **Результат:** 0 for success, -1 for failure.

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\ncsync(ncid := input_ncid)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dv2i.c:665](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L665) · [netcdf.h:2057](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2057)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_c0e9b3ce4e55df32).

### Сведения о файле и переменных

| Аргументы | Назначение и использование |
| --- | --- |
| `ncid`, `hid`, `varid`, `grp_ncid` | Идентификатор файла/группы и, при работе с данными, переменной. Суффиксы in/out различают источник и назначение копирования. |
| `name` | Имя объекта/атрибута или путь к файлу. При inq имя используется для поиска либо заполняется результатом, как указано в сигнатуре метода. |
| `xtypep` | Тип хранимого или передаваемого значения. Аргументы с окончанием p возвращают идентификатор типа там, где метод его создаёт/запрашивает. |
| `ndimsp`, `nattsp`, `nvarsp`, `formatp`, `unlimdimidp`, `modep`, `xtypep`, `dimidsp` | Места для сведений о файле/переменной: количества измерений, переменных и атрибутов, формат, тип и список измерений. |

- [`document\netcdf\NC_NOTNC4_inq_ncid`](../../docs/core_catalog/bindings/document.lm2#L64903)

  Not implemented for a dispatch table.

  **Результат:** ::NC_ENOTNC4 Not implemented for a dispatch table.

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\NC_NOTNC4_inq_ncid(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dnotnc4.c:565](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L565) · [netcdf_dispatch.h.in:221](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L221)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_2cc33b6dc1943f53).

- [`document\netcdf\cdl_hdr_inq_format`](../../docs/core_catalog/bindings/document.lm2#L86390)

  Returns the format ID of an opened CDL header file ID. 1: classic CDF-1 format 2: classic CDF-2 format 5: classic CDF-5 format

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\cdl_hdr_inq_format(hid := input_hid; format := input_format)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cdl_header_parser.c:787](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/cdl_header_parser.c#L787) · [pnetcdf.h.in:4584](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L4584)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_bc3cdc8305814780).

- [`document\netcdf\cdl_hdr_inq_nattrs`](../../docs/core_catalog/bindings/document.lm2#L82147)

  Returns the number of attributes of a given variable, specified by its ID, 'varid'.

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\cdl_hdr_inq_nattrs(hid := input_hid; varid := input_varid; nattrs := input_nattrs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cdl_header_parser.c:858](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/cdl_header_parser.c#L858) · [pnetcdf.h.in:4600](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L4600)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_6b4cbbce4d953263).

- [`document\netcdf\cdl_hdr_inq_ndims`](../../docs/core_catalog/bindings/document.lm2#L86402)

  Returns the number of dimensions defined in the CDL header file.

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\cdl_hdr_inq_ndims(hid := input_hid; ndims := input_ndims)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cdl_header_parser.c:811](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/cdl_header_parser.c#L811) · [pnetcdf.h.in:4587](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L4587)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_7541e6cdf6b0aa6e).

- [`document\netcdf\cdl_hdr_inq_nvars`](../../docs/core_catalog/bindings/document.lm2#L86414)

  Returns the number of variables defined in the CDL file, specified by its header ID, 'hid'.

  **Форма вызова:**

  ```lm2
  document\netcdf\pnetcdf\cdl_hdr_inq_nvars(hid := input_hid; nvars := input_nvars)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cdl_header_parser.c:933](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/cdl_header_parser.c#L933) · [pnetcdf.h.in:4593](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L4593)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_6b9601766babfaa3).

- [`document\netcdf\nc_inq`](../../docs/core_catalog/bindings/document.lm2#L70993)

  **Результат:** ::NC_NOERR No error.

  ::NC_EBADID Invalid ncid passed.

  <h1>Example</h1>

  Here is an example using nc_inq to find out about a netCDF dataset
  named foo.nc:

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

  Example included in the pinned source documentation; not executed here.

  Источник: [dfile.c:1620](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L1620) · [netcdf.h:1069](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1069)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_60a868c8ec5f6d35).

- [`document\netcdf\nc_inq_format`](../../docs/core_catalog/bindings/document.lm2#L70715)

  Added in 3.6.1 to return format of netCDF file.

  **Результат:** ::NC_NOERR No error.
  ::NC_EBADID Invalid ncid passed.

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_inq_format(ncid := input_ncid; formatp := input_formatp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dfile.c:1559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L1559) · [netcdf.h:1087](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1087)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_f41b490b149467c2).

- [`document\netcdf\nc_inq_format_extended`](../../docs/core_catalog/bindings/document.lm2#L70847)

  Added in 4.3.1 to return additional format info

  **Результат:** ::NC_NOERR No error.

  ::NC_EBADID Invalid ncid passed.

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_inq_format_extended(ncid := input_ncid; formatp := input_formatp; modep := input_modep)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dfile.c:1585](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L1585) · [netcdf.h:1091](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1091)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_e8920bac6d220f01).

- [`document\netcdf\nc_inq_libvers`](../../docs/core_catalog/bindings/document.lm2#L71508)

  Return the library version.

  **Результат:** short string that contains the version information for the
  library.

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_inq_libvers()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [derror.c:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/derror.c#L20) · [netcdf.h:620](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L620)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_9a20060c44cb1494).

- [`document\netcdf\nc_inq_natts`](../../docs/core_catalog/bindings/document.lm2#L70729)

  nc_inq_natts_example Example

  **Результат:** ::NC_NOERR no error.
  ::NC_EBADID bad ncid.
  ::NC_EBADGRPID bad group ID.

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

  Example included in the pinned source documentation; not executed here.

  Источник: [dattinq.c:263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattinq.c#L263) · [netcdf.h:1078](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1078)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_1f5b04e95649ad17).

- [`document\netcdf\nc_inq_ncid`](../../docs/core_catalog/bindings/document.lm2#L64951)

  Given an ncid and group name (NULL gets root group), return locid.

  **Результат:** ::NC_NOERR No error.
  ::NC_EBADID Bad ncid.
  ::NC_ENOTNC4 Not a netCDF-4 file.
  ::NC_ENOGRP Group not found.

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_inq_ncid(ncid := input_ncid; name := input_name; grp_ncid := input_grp_ncid)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dgroup.c:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dgroup.c#L46) · [netcdf.h:666](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L666)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_abfc6c2d0476f6b6).

- [`document\netcdf\nc_inq_ndims`](../../docs/core_catalog/bindings/document.lm2#L70743)

  Find the number of dimensions.

  **Результат:** ::NC_NOERR  No error.
  ::NC_EBADID Not a valid ID.

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_inq_ndims(ncid := input_ncid; ndimsp := input_ndimsp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ddim.c:294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ddim.c#L294) · [netcdf.h:1072](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1072)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_ce1e2b60932617d0).

- [`document\netcdf\nc_inq_nvars`](../../docs/core_catalog/bindings/document.lm2#L70756)

  Learn the number of variables in a file or group.

  **Результат:** ::NC_NOERR No error.
  ::NC_EBADID Bad ncid.

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_inq_nvars(ncid := input_ncid; nvarsp := input_nvarsp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dfile.c:1673](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L1673) · [netcdf.h:1075](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1075)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_39d1e2b9b731cc3e).

- [`document\netcdf\nc_inq_user_format`](../../docs/core_catalog/bindings/document.lm2#L71030)

  Inquire about user-defined format.

  **Результат:** ::NC_NOERR No error.
  ::NC_EINVAL Invalid input.

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_inq_user_format(mode_flag := input_mode_flag; dispatch_table := input_dispatch_table; magic_number := input_magic_number)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dfile.c:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L203) · [netcdf.h:630](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L630)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_d24db48542007b5d).

- [`document\netcdf\ncinquire`](../../docs/core_catalog/bindings/document.lm2#L71012)

  **Результат:** 0 for success, -1 for failure.

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\ncinquire(ncid := input_ncid; ndimsp := input_ndimsp; nvarsp := input_nvarsp; nattsp := input_nattsp; unlimdimp := input_unlimdimp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dv2i.c:618](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L618) · [netcdf.h:2066](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2066)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_02c910be073afcca).

- [`document\netcdf\ncrecinq`](../../docs/core_catalog/bindings/document.lm2#L70966)

  **Результат:** oldmode for success or -1 for failure.

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\ncrecinq(ncid := input_ncid; nrecvarsp := input_nrecvarsp; recvaridsp := input_recvaridsp; recsizesp := input_recsizesp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dv2i.c:1651](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L1651) · [netcdf.h:2148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2148)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_8d3813c95704c0f5).

- [`document\netcdf\ncvarinq`](../../docs/core_catalog/bindings/document.lm2#L69958)

  **Результат:** varid or -1 for failure.

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\ncvarinq(ncid := input_ncid; varid := input_varid; name := input_name; xtypep := input_xtypep; ndimsp := input_ndimsp; dimidsp := input_dimidsp; nattsp := input_nattsp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dv2i.c:902](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L902) · [netcdf.h:2111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2111)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_bd9405dc21467ce6).

### Инициализация, параметры и диагностика

| Аргументы | Назначение и использование |
| --- | --- |
| `key` | Имя объекта/атрибута или путь к файлу. При inq имя используется для поиска либо заполняется результатом, как указано в сигнатуре метода. |
| `key`, `value`, `new_level`, `ncerr`, `format`, `old_formatp`, `mode_flag`, `dispatch_table` | Настройка runtime, уровень журнала или код ошибки; регистрация пользовательского формата задаёт режим, таблицу операций и начальные байты распознавания. |

- [`document\netcdf\nc_def_user_format`](../../docs/core_catalog/bindings/document.lm2#L70615)

  Add handling of user-defined format.

  **Результат:** ::NC_NOERR No error.
  ::NC_EINVAL Invalid input.

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_def_user_format(mode_flag := input_mode_flag; dispatch_table := input_dispatch_table; magic_number := input_magic_number)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [dfile.c:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L136) · [netcdf.h:627](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L627)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_4419b7bcba0a89ef).

- [`document\netcdf\nc_finalize`](../../docs/core_catalog/bindings/document.lm2#L71519)

  This function may be called to force the library to cleanup global memory so that memory checkers will not report errors. It is not required, however.

  **Результат:** ::NC_NOERR No error.
  ::NC_EXXX An error occurred during finalization.

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_finalize()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [nc_initialize.c:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/liblib/nc_initialize.c#L150) · [netcdf.h:2161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2161)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_bcea38f8f8aa2765).

- [`document\netcdf\nc_initialize`](../../docs/core_catalog/bindings/document.lm2#L71525)

  This function may be called to force the library to initialize itself. It is not required, however.

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_initialize()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [netcdf.h:2156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2156) · [netcdf.h:2159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2159)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_c0231d51edf9740a).

- [`document\netcdf\nc_rc_get`](../../docs/core_catalog/bindings/document.lm2#L63557)

  Get the value corresponding to key | return NULL; caller frees result

  **Результат:** value matching the key -- caller frees
  NULL if no entry of the form key=value exists

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_rc_get(key := input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [drc.c:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/drc.c#L67) · [netcdf.h:2169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2169)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_d543c83e660c4612).

- [`document\netcdf\nc_rc_set`](../../docs/core_catalog/bindings/document.lm2#L63570)

  Set/overwrite the value corresponding to key

  **Результат:** NC_NOERR if success
  NC_EINVAL if fail

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_rc_set(key := input_key; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [drc.c:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/drc.c#L96) · [netcdf.h:2172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2172)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_6f80f1824e2da9bf).

- [`document\netcdf\nc_set_default_format`](../../docs/core_catalog/bindings/document.lm2#L70701)

  Set the default nc_create format to NC_FORMAT_CLASSIC, NC_FORMAT_64BIT, NC_FORMAT_CDF5, NC_FORMAT_NETCDF4, or NC_FORMAT_NETCDF4_CLASSIC

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_set_default_format(format := input_format; old_formatp := input_old_formatp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [netcdf.h:1025](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1025) · [netcdf.h:1028](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1028)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_e6289c52e78f81f8).

- [`document\netcdf\nc_set_log_level`](../../docs/core_catalog/bindings/document.lm2#L64015)

  Set the log level. 0 shows only errors, 1 only major messages, etc., to 5, which shows way too much information.

  **Результат:** ::NC_NOERR No error.

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\nc_set_log_level(new_level := input_new_level)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [nc4internal.c:1802](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libsrc4/nc4internal.c#L1802) · [netcdf.h:1944](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1944)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_f1e5f414577b454d).

- [`document\netcdf\nc_strerror`](../../docs/core_catalog/bindings/document.lm2#L63706)

  Given an error number, return an error message.

  **Результат:** short string containing error message.

  Here is an example of a simple error handling function that uses
  nc_strerror() to print the error message corresponding to the netCDF
  error status returned from any netCDF function call and then exit:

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

  Example included in the pinned source documentation; not executed here.

  Источник: [derror.c:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/derror.c#L61) · [netcdf.h:623](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L623)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_9c6330ec89bf90b7).

- [`document\netcdf\util_initialize`](../../docs/core_catalog/bindings/document.lm2#L71556)

  **Форма вызова:**

  ```lm2
  document\netcdf\netcdf\util_initialize()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [netcdf_vutils.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L34)

  [Полная справка](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_ff5310808baab0d2).

[Все группы операторов](../operators.ru.md) · [Многомерные научные данные](document-netcdf.ru.md)
