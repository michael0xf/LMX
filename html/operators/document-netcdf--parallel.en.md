# Parallel operations and requests

Parallel operations and requests — the netCDF and PnetCDF libraries.

[All operator groups](../operators.en.md) · [Multidimensional scientific data](document-netcdf.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\netcdf`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| netCDF | [Help](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lm2) · [Example](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L69552) | Reading and writing scientific arrays, dimensions, variables and metadata. |
| PnetCDF | [Help](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.help.lm2) · [Example](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L78687) | Parallel NetCDF exposes scientific-array metadata and I/O through MPI-aware file handles. |

<a id="purpose-parallel"></a>
## Parallel operations and requests

PnetCDF associates a file with an MPI communicator. Collective operations coordinate participants; nonblocking requests complete through wait or wait_all, and buffers remain valid until the required completion point.

### Files and parallel-access modes

| Arguments | Meaning and use |
| --- | --- |
| `ncid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `path`, `filename` | An object/attribute name or file path. For inq operations, a name is either a lookup key or a returned value as defined by the method signature. |
| `info`, `ncidp`, `comm`, `cmode`, `mode`, `omode` | Create/open mode and file-ID result storage; memory plus size supplies an in-memory source. Parallel opening takes MPI comm and info. |
| `fillmode`, `old_modep`, `h_minfree`, `v_align`, `v_minfree`, `r_align` | Fill mode and its previous value; enddef settings reserve header/data space and align variable/record placement. |

- [`document\netcdf\nc_create_par`](../../docs/core_catalog/bindings/document.lm2#L70111)

  Create a file and enable parallel I/O.

  **Result:** ::NC_NOERR No error.
  ::NC_ENOPAR Library was not built with parallel I/O features.
  ::NC_EPERM: Attempting to create a netCDF file in a directory where you do not have permission to create files.
  ::NC_ENOTBUILT Library was not built with NETCDF4 or PnetCDF.
  ::NC_EEXIST Specifying a file name of a file that exists and also specifying NC_NOCLOBBER.
  ::NC_EINVAL Invalid input parameters.
  ::NC_ENOMEM System out of memory.
  ::NC_EHDFERR HDF5 error (netCDF-4 files only).
  ::NC_EFILEMETA Error writing netCDF-4 file-level metadata in
  HDF5 file. (netCDF-4 files only).

  **Upstream example:**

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

  **Call shape [`nc_create_par`](../../docs/core_catalog/bindings/document.lm2#L70111):**

  ```lm2
  document\netcdf\netcdf\nc_create_par(input_path input_cmode input_comm input_info input_ncidp)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Create a netCDF file for parallel I/O.

  This function creates a new netCDF file for parallel I/O access.

  Parallel I/O access is only available in library build which support
  parallel I/O. To support parallel I/O, netCDF must be built with
  netCDF-4 enabled (configure options --enable-netcdf-4 and --enable-parallel4)
  and with a HDF5 library that supports parallel I/O, or with support for the
  PnetCDF library via the --enable-pnetcdf option.
  This function is collective, i.e. must be called by all MPI processes defined
  in the MPI communicator, argument comm. In addition,
  values of arguments of this function must be the same among all MPI processes.

  See nc_create() for a fuller discussion of file creation.

  nc_create_par_example Example

  In this example from nc_test4/tst_parallel.c, a file is created for
  parallel I/O.

  note: When opening a netCDF-4 file HDF5 error reporting is turned off,
  if it is on. This doesn't stop the HDF5 error stack from recording the
  errors, it simply stops their display to the user through stderr.

  </details>

  **C implementation:** [dparallel.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdparallel.c&lang=en#line-100)

  Source: [dparallel.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdparallel.c&lang=en#line-14) · [netcdf_par.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_par.h&lang=en#line-34) · [LMX adapter: document.lm2:70088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70088)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_1308e124b309749a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_create_par_fortran`](../../docs/core_catalog/bindings/document.lm2#L70162)

  Create a netCDF file for parallel access from the Fortran API.

  **Result:** ::NC_NOERR No error.
  ::NC_ENOPAR Library was not built with parallel I/O features.
  ::NC_EPERM: Attempting to create a netCDF file in a directory where you do not have permission to create files.
  ::NC_EINVAL Invalid input parameters.
  ::NC_ENOMEM System out of memory.
  ::NC_ENOTNC Binary format could not be determined.
  ::NC_EHDFERR HDF5 error (netCDF-4 files only).
  ::NC_EFILEMETA Error writing netCDF-4 file-level metadata in
  HDF5 file. (netCDF-4 files only).

  **Call shape [`nc_create_par_fortran`](../../docs/core_catalog/bindings/document.lm2#L70162):**

  ```lm2
  document\netcdf\netcdf\nc_create_par_fortran(input_path input_cmode input_comm input_info input_ncidp)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function calls nc_create_par() after converting the MPI comm and
  info from Fortran to C, if necessary.

  </details>

  **C implementation:** [dparallel.c:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdparallel.c&lang=en#line-438)

  Source: [dparallel.c:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdparallel.c&lang=en#line-399) · [netcdf_par.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_par.h&lang=en#line-50) · [LMX adapter: document.lm2:70142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70142)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_3b49cefdf0a58c00).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_open_par`](../../docs/core_catalog/bindings/document.lm2#L70137)

  Open a file and enable parallel I/O.

  **Result:** ::NC_NOERR No error.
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

  **Upstream example:**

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

  **Call shape [`nc_open_par`](../../docs/core_catalog/bindings/document.lm2#L70137):**

  ```lm2
  document\netcdf\netcdf\nc_open_par(input_path input_mode input_comm input_info input_ncidp)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Open an existing netCDF file for parallel I/O.

  This function opens an existing netCDF dataset for parallel I/O access. It
  determines the underlying file format automatically. Use the same call to open
  a netCDF classic, 64-bit offset, CDF-5, or netCDF-4 file.

  Parallel I/O access is only available in library build which support
  parallel I/O. To support parallel I/O, netCDF must be built with
  netCDF-4 enabled (configure options --enable-netcdf-4 and --enable-parallel4)
  and with a HDF5 library that supports parallel I/O, or with support for the
  PnetCDF library via the --enable-pnetcdf option.
  This function is collective, i.e. must be called by all MPI processes defined
  in the MPI communicator, argument comm. In addition,
  values of arguments of this function must be the same among all MPI processes.

  It is not necessary to pass any information about the format of the
  file being opened. The file type will be detected automatically by the
  netCDF library.

  As of version 4.3.1.2, multiple calls to nc_open_par() with the same
  path will return the same ncid value.

  note: When opening a netCDF-4 file HDF5 error reporting is turned off,
  if it is on. This doesn't stop the HDF5 error stack from recording the
  errors, it simply stops their display to the user through stderr.

  </details>

  **C implementation:** [dparallel.c:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdparallel.c&lang=en#line-208)

  Source: [dparallel.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdparallel.c&lang=en#line-135) · [netcdf_par.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_par.h&lang=en#line-39) · [LMX adapter: document.lm2:70115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70115)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_6a678172f828ae2e).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_open_par_fortran`](../../docs/core_catalog/bindings/document.lm2#L70183)

  This is the same as nc_open_par(), but accepts the MPI comm/info as integers.

  **Result:** ::NC_NOERR No error.
  ::NC_EINVAL Invalid parameters.
  ::NC_ENOTNC Not a netCDF file.
  ::NC_ENOMEM Out of memory.
  ::NC_EHDFERR HDF5 error. (NetCDF-4 files only.)
  ::NC_EDIMMETA Error in netCDF-4 dimension metadata. (NetCDF-4
  files only.)

  **Call shape [`nc_open_par_fortran`](../../docs/core_catalog/bindings/document.lm2#L70183):**

  ```lm2
  document\netcdf\netcdf\nc_open_par_fortran(input_path input_mode input_comm input_info input_ncidp)
  ```

  **C implementation:** [dparallel.c:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdparallel.c&lang=en#line-261)

  Source: [dparallel.c:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdparallel.c&lang=en#line-228) · [netcdf_par.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_par.h&lang=en#line-53) · [LMX adapter: document.lm2:70166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70166)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_173bc46b24a3d575).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncmpi__enddef`](../../docs/core_catalog/bindings/document.lm2#L78932)

  This is a collective subroutine.

  **Call shape [`ncmpi__enddef`](../../docs/core_catalog/bindings/document.lm2#L78932):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi__enddef(input_ncid input_h_minfree input_v_align input_v_minfree input_r_align)
  ```

  **C implementation:** [file.c:1772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=en#line-1772)

  Source: [file.c:1770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=en#line-1770) · [pnetcdf.h.in:764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-764) · [LMX adapter: document.lm2:78919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-78919)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_2bbe3f0a08878398).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_abort`](../../docs/core_catalog/bindings/document.lm2#L78772)

  This is a collective subroutine.

  **Call shape [`ncmpi_abort`](../../docs/core_catalog/bindings/document.lm2#L78772):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_abort(input_ncid)
  ```

  **C implementation:** [file.c:1907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=en#line-1907)

  Source: [file.c:1905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=en#line-1905) · [pnetcdf.h.in:786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-786) · [LMX adapter: document.lm2:78766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-78766)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_7ce6807013e94c4a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_begin_indep_data`](../../docs/core_catalog/bindings/document.lm2#L78778)

  This is a collective subroutine.

  **Call shape [`ncmpi_begin_indep_data`](../../docs/core_catalog/bindings/document.lm2#L78778):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_begin_indep_data(input_ncid)
  ```

  **C implementation:** [file.c:2530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=en#line-2530)

  Source: [file.c:2528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=en#line-2528) · [pnetcdf.h.in:789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-789) · [LMX adapter: document.lm2:78766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-78766)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_e79940a95be29d84).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_close`](../../docs/core_catalog/bindings/document.lm2#L78790)

  This is a collective subroutine.

  **Call shape [`ncmpi_close`](../../docs/core_catalog/bindings/document.lm2#L78790):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_close(input_ncid)
  ```

  **C implementation:** [file.c:1704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=en#line-1704)

  Source: [file.c:1702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=en#line-1702) · [pnetcdf.h.in:795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-795) · [LMX adapter: document.lm2:78766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-78766)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_4b5de9baee1e4d83).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_create`](../../docs/core_catalog/bindings/document.lm2#L78848)

  Begin File Functions

  **Call shape [`ncmpi_create`](../../docs/core_catalog/bindings/document.lm2#L78848):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_create(input_comm input_path input_cmode input_info input_ncidp)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This is a collective subroutine.

  </details>

  **C implementation:** [file.c:881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=en#line-881)

  Source: [file.c:879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=en#line-879) · [pnetcdf.h.in:741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-741) · [LMX adapter: document.lm2:78834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-78834)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_8b64ec608983a1a9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_delete`](../../docs/core_catalog/bindings/document.lm2#L78878)

  doesn't do anything to release resources. Users are advised to call ncmpi_close() before calling this function.

  **Call shape [`ncmpi_delete`](../../docs/core_catalog/bindings/document.lm2#L78878):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_delete(input_filename input_info)
  ```

  **C implementation:** [ncmpio_file_misc.c:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdrivers%2Fncmpio%2Fncmpio_file_misc.c&lang=en#line-459)

  Source: [ncmpio_file_misc.c:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdrivers%2Fncmpio%2Fncmpio_file_misc.c&lang=en#line-452) · [pnetcdf.h.in:758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-758) · [LMX adapter: document.lm2:78870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-78870)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_160e8c675ce5e75d).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_end_indep_data`](../../docs/core_catalog/bindings/document.lm2#L78796)

  This is a collective subroutine.

  **Call shape [`ncmpi_end_indep_data`](../../docs/core_catalog/bindings/document.lm2#L78796):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_end_indep_data(input_ncid)
  ```

  **C implementation:** [file.c:2550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=en#line-2550)

  Source: [file.c:2548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=en#line-2548) · [pnetcdf.h.in:792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-792) · [LMX adapter: document.lm2:78766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-78766)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_fb21aec95c6a6c54).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_enddef`](../../docs/core_catalog/bindings/document.lm2#L78802)

  This is a collective subroutine.

  **Call shape [`ncmpi_enddef`](../../docs/core_catalog/bindings/document.lm2#L78802):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_enddef(input_ncid)
  ```

  **C implementation:** [file.c:1740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=en#line-1740)

  Source: [file.c:1738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=en#line-1738) · [pnetcdf.h.in:761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-761) · [LMX adapter: document.lm2:78766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-78766)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_1961a1c7ee7c9d84).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_flush`](../../docs/core_catalog/bindings/document.lm2#L78809)

  This API is a collective subroutine, and must be called in data mode, no matter if it is in collective or independent data mode.

  **Call shape [`ncmpi_flush`](../../docs/core_catalog/bindings/document.lm2#L78809):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_flush(input_ncid)
  ```

  **C implementation:** [file.c:1891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=en#line-1891)

  Source: [file.c:1887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=en#line-1887) · [pnetcdf.h.in:780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-780) · [LMX adapter: document.lm2:78766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-78766)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_e05c2e98621bbde1).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_files_opened`](../../docs/core_catalog/bindings/document.lm2#L94293)

  **Call shape [`ncmpi_inq_files_opened`](../../docs/core_catalog/bindings/document.lm2#L94293):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_files_opened(input_num input_ncids)
  ```

  **C implementation:** [file.c:2658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=en#line-2658)

  Source: [pnetcdf.h.in:921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-921) · [LMX adapter: document.lm2:94287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-94287) · [file.c:2655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=en#line-2655)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c58778f897da3b90).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_open`](../../docs/core_catalog/bindings/document.lm2#L78865)

  **Call shape [`ncmpi_open`](../../docs/core_catalog/bindings/document.lm2#L78865):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_open(input_comm input_path input_omode input_info input_ncidp)
  ```

  **C implementation:** [file.c:1203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=en#line-1203)

  Source: [pnetcdf.h.in:748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-748) · [LMX adapter: document.lm2:78852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-78852) · [pnetcdf.m4:523](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L523)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_fd336819c4715567).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_redef`](../../docs/core_catalog/bindings/document.lm2#L78815)

  This is a collective subroutine.

  **Call shape [`ncmpi_redef`](../../docs/core_catalog/bindings/document.lm2#L78815):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_redef(input_ncid)
  ```

  **C implementation:** [file.c:1843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=en#line-1843)

  Source: [file.c:1841](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=en#line-1841) · [pnetcdf.h.in:768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-768) · [LMX adapter: document.lm2:78766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-78766)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_18c3c92491a3ecb7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_set_fill`](../../docs/core_catalog/bindings/document.lm2#L88632)

  **Call shape [`ncmpi_set_fill`](../../docs/core_catalog/bindings/document.lm2#L88632):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_set_fill(input_ncid input_fillmode input_old_modep)
  ```

  **C implementation:** [file.c:1941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=en#line-1941)

  Source: [pnetcdf.h.in:798](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-798) · [LMX adapter: document.lm2:88624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-88624) · [file.c:1936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=en#line-1936)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_ddd257379617587d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_sync`](../../docs/core_catalog/bindings/document.lm2#L78822)

  This API is a collective subroutine, and must be called in data mode, no matter if it is in collective or independent data mode.

  **Call shape [`ncmpi_sync`](../../docs/core_catalog/bindings/document.lm2#L78822):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_sync(input_ncid)
  ```

  **C implementation:** [file.c:1873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=en#line-1873)

  Source: [file.c:1869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=en#line-1869) · [pnetcdf.h.in:777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-777) · [LMX adapter: document.lm2:78766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-78766)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_0d01c8f676031a45).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_sync_numrecs`](../../docs/core_catalog/bindings/document.lm2#L78829)

  this API is collective, but can be called in independent data mode. Note numrecs (number of records) is always sync-ed in memory and file in collective data mode.

  **Call shape [`ncmpi_sync_numrecs`](../../docs/core_catalog/bindings/document.lm2#L78829):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_sync_numrecs(input_ncid)
  ```

  <a id="worked-capi_80af339b8f766ce5"></a>
  **LMX example · `ncmpi_sync_numrecs`**

  Check whether `ncmpi_sync_numrecs` succeeded.

  ```lm2
  int: status := document\netcdf\pnetcdf\ncmpi_sync_numrecs(ncid), succeeded := status = 0
  ```

  Success gives 1. On failure `status` retains the original diagnostic code.

  **C implementation:** [file.c:2573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=en#line-2573)

  Source: [file.c:2568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=en#line-2568) · [pnetcdf.h.in:783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-783) · [LMX adapter: document.lm2:78766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-78766)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_80af339b8f766ce5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

### Requests and nonblocking-transfer buffers

| Arguments | Meaning and use |
| --- | --- |
| `ncid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `array_of_requests`, `array_of_statuses`, `count`, `reqs`, `statuses`, `num`, `buf_size`, `usage` | Request/status arrays and their count. Wait/cancel processes each request; buffer queries return capacity, usage or the number of pending operations. |

- [`document\netcdf\ncmpi_buffer_detach`](../../docs/core_catalog/bindings/document.lm2#L78784)

  This is an independent subroutine.

  **Call shape [`ncmpi_buffer_detach`](../../docs/core_catalog/bindings/document.lm2#L78784):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_buffer_detach(input_ncid)
  ```

  **C implementation:** [file.c:2775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=en#line-2775)

  Source: [file.c:2773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=en#line-2773) · [pnetcdf.h.in:2361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2361) · [LMX adapter: document.lm2:78766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-78766)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_fec46b6b9ebb4bb2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_cancel`](../../docs/core_catalog/bindings/document.lm2#L93163)

  **Call shape [`ncmpi_cancel`](../../docs/core_catalog/bindings/document.lm2#L93163):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_cancel(input_ncid input_num input_reqs input_statuses)
  ```

  **C implementation:** [file.c:2848](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=en#line-2848)

  Source: [pnetcdf.h.in:2356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2356) · [LMX adapter: document.lm2:93153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-93153) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_f638c16274b8b2ca).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_buffer_size`](../../docs/core_catalog/bindings/document.lm2#L93974)

  **Call shape [`ncmpi_inq_buffer_size`](../../docs/core_catalog/bindings/document.lm2#L93974):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_buffer_size(input_ncid input_buf_size)
  ```

  <a id="worked-capi_3567e85cd8e1f8b2"></a>
  **LMX example · `ncmpi_inq_buffer_size`**

  Check whether `ncmpi_inq_buffer_size` succeeded.

  ```lm2
  int:
      status := document\netcdf\pnetcdf\ncmpi_inq_buffer_size(ncid buf_size)
      succeeded := status = 0
  ```

  Success gives 1. On failure `status` retains the original diagnostic code.

  **C implementation:** [file.c:2735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=en#line-2735)

  Source: [pnetcdf.h.in:2365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2365) · [LMX adapter: document.lm2:93966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-93966) · [ncmpio_file_misc.c:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdrivers%2Fncmpio%2Fncmpio_file_misc.c&lang=en#line-441)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_3567e85cd8e1f8b2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_buffer_usage`](../../docs/core_catalog/bindings/document.lm2#L94039)

  **Call shape [`ncmpi_inq_buffer_usage`](../../docs/core_catalog/bindings/document.lm2#L94039):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_buffer_usage(input_ncid input_usage)
  ```

  **C implementation:** [file.c:2714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=en#line-2714)

  Source: [pnetcdf.h.in:2363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2363) · [LMX adapter: document.lm2:94031](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-94031) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_8b6b8f922470bd7d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_nreqs`](../../docs/core_catalog/bindings/document.lm2#L94151)

  **Call shape [`ncmpi_inq_nreqs`](../../docs/core_catalog/bindings/document.lm2#L94151):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_nreqs(input_ncid input_nreqs)
  ```

  **C implementation:** [file.c:2693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=en#line-2693)

  Source: [pnetcdf.h.in:2367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2367) · [LMX adapter: document.lm2:94144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-94144) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_a5cbac679eab14db).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_wait`](../../docs/core_catalog/bindings/document.lm2#L80296)

  Begin non-blocking data access functions

  **Call shape [`ncmpi_wait`](../../docs/core_catalog/bindings/document.lm2#L80296):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_wait(input_ncid input_count input_array_of_requests input_array_of_statuses)
  ```

  **C implementation:** [file.c:2800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=en#line-2800)

  Source: [pnetcdf.h.in:2345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2345) · [LMX adapter: document.lm2:80284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80284) · [pnetcdf.h.in:2348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2348) · [LMX adapter: document.lm2:80284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80284)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_91542b5e0e96406b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_wait_all`](../../docs/core_catalog/bindings/document.lm2#L80306)

  **Call shape [`ncmpi_wait_all`](../../docs/core_catalog/bindings/document.lm2#L80306):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_wait_all(input_ncid input_count input_array_of_requests input_array_of_statuses)
  ```

  **C implementation:** [file.c:2824](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=en#line-2824)

  Source: [pnetcdf.h.in:2352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2352) · [LMX adapter: document.lm2:80284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80284) · [file.c:2821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=en#line-2821)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_2322ba7e06ba27df).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Message Passing Interface](https://en.wikipedia.org/wiki/Message_Passing_Interface) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

### Filter descriptions and provenance

| Arguments | Meaning and use |
| --- | --- |
| `txt`, `txt0`, `idp`, `nparamsp`, `paramsp`, `nuiparamsp`, `uiparams`, `formatp` | A textual filter/provenance description and outputs for parsed IDs, parameters or key/value pairs. Counts are returned separately from arrays. |

- [`document\netcdf\ncaux_h5filterspec_parse`](../../docs/core_catalog/bindings/document.lm2#L70564)

  Parse a filter spec string into a NC_FILTER_SPEC* Note that this differs from the usual case in that the function is called once to get both the number of parameters and the parameters themselves (hence the unsigned int** paramsp).

  **Result:** NC_NOERR if parse succeeded
  NC_EINVAL otherwise

  **Call shape [`ncaux_h5filterspec_parse`](../../docs/core_catalog/bindings/document.lm2#L70564):**

  ```lm2
  document\netcdf\netcdf\ncaux_h5filterspec_parse(input_txt input_idp input_nparamsp input_paramsp)
  ```

  **C implementation:** [daux.c:435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdaux.c&lang=en#line-435)

  Source: [daux.c:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdaux.c&lang=en#line-418) · [netcdf_aux.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_aux.h&lang=en#line-69) · [LMX adapter: document.lm2:70548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70548)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_e6fd62d8451795de).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncaux_h5filterspec_parse_parameter`](../../docs/core_catalog/bindings/document.lm2#L70543)

  Parse a filter parameter string into a sequence of unsigned ints.

  **Result:** NC_NOERR if parse succeeded
  NC_EINVAL otherwise

  **Call shape [`ncaux_h5filterspec_parse_parameter`](../../docs/core_catalog/bindings/document.lm2#L70543):**

  ```lm2
  document\netcdf\netcdf\ncaux_h5filterspec_parse_parameter(input_txt input_nuiparamsp input_uiparams)
  ```

  **C implementation:** [daux.c:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdaux.c&lang=en#line-518)

  Source: [daux.c:507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdaux.c&lang=en#line-507) · [netcdf_aux.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_aux.h&lang=en#line-71) · [LMX adapter: document.lm2:70532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70532)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_215c11ea1bcdc4d6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncaux_h5filterspec_parselist`](../../docs/core_catalog/bindings/document.lm2#L70498)

  **Call shape [`ncaux_h5filterspec_parselist`](../../docs/core_catalog/bindings/document.lm2#L70498):**

  ```lm2
  document\netcdf\netcdf\ncaux_h5filterspec_parselist(input_txt0 input_formatp input_nspecsp input_vectorp)
  ```

  **C implementation:** [daux.c:564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdaux.c&lang=en#line-564)

  Source: [netcdf_aux.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_aux.h&lang=en#line-70) · [LMX adapter: document.lm2:70487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70487)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_b30e0d5384cd0b1e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncaux_parse_provenance`](../../docs/core_catalog/bindings/document.lm2#L70512)

  Provide a parser for _NCProperties attribute.

  **Result:** NC_NOERR | NC_EXXX

  **Call shape [`ncaux_parse_provenance`](../../docs/core_catalog/bindings/document.lm2#L70512):**

  ```lm2
  document\netcdf\netcdf\ncaux_parse_provenance(input_ncprop input_pairsp)
  ```

  <a id="worked-capi_efdddc69cc41b8fd"></a>
  **LMX example · `ncaux_parse_provenance`**

  Compare the result of `ncaux_parse_provenance` with a reference value `expected` of the same type.

  ```lm2
  int:
      observed := document\netcdf\netcdf\ncaux_parse_provenance(ncprop pairsp)
      matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  <details>
  <summary>Details from the library documentation</summary>

  Construct the parsed provenance information
  Provide a parser for _NCProperties attribute.

  </details>

  **C implementation:** [daux.c:1317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdaux.c&lang=en#line-1317)

  Source: [daux.c:1307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdaux.c&lang=en#line-1307) · [netcdf_aux.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_aux.h&lang=en#line-248) · [LMX adapter: document.lm2:70503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70503)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_efdddc69cc41b8fd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

### Information, sizes and diagnostics

| Arguments | Meaning and use |
| --- | --- |
| `ncid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `filename` | An object/attribute name or file path. For inq operations, a name is either a lookup key or a returned value as defined by the method signature. |
| `formatp`, `ndimsp`, `nvarsp`, `ngattsp`, `unlimdimidp` | File/variable information outputs: dimension, variable and attribute counts, format, type and dimension list. |

- [`document\netcdf\ncmpi_get_file_info`](../../docs/core_catalog/bindings/document.lm2#L93953)

  deprecated

  **Call shape [`ncmpi_get_file_info`](../../docs/core_catalog/bindings/document.lm2#L93953):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_file_info(input_ncid input_info_used)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  ncmpi_get_file_info() is now deprecated, replaced by ncmpi_inq_file_info()

  </details>

  **C implementation:** [file.c:2522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=en#line-2522)

  Source: [file.c:2520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=en#line-2520) · [pnetcdf.h.in:755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-755) · [LMX adapter: document.lm2:93944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-93944)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_2f09e300b24c7e0c).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq`](../../docs/core_catalog/bindings/document.lm2#L94235)

  ----< ncmpi_inq() >--------------------------------------------------------

  **Call shape [`ncmpi_inq`](../../docs/core_catalog/bindings/document.lm2#L94235):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq(input_ncid input_ndimsp input_nvarsp input_ngattsp input_unlimdimidp)
  ```

  **C implementation:** [file.c:2229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=en#line-2229)

  Source: [file.c:2227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=en#line-2227) · [pnetcdf.h.in:830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-830) · [LMX adapter: document.lm2:94224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-94224)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_ed315f25c5730b99).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_default_format`](../../docs/core_catalog/bindings/document.lm2#L94283)

  returns a value suitable for a create flag. Will return one or more of the following values OR-ed together: NC_64BIT_OFFSET, NC_CLOBBER

  **Call shape [`ncmpi_inq_default_format`](../../docs/core_catalog/bindings/document.lm2#L94283):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_default_format(input_formatp)
  ```

  **C implementation:** [file.c:2633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=en#line-2633)

  Source: [file.c:2630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=en#line-2630) · [pnetcdf.h.in:774](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-774) · [LMX adapter: document.lm2:94276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-94276)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_1ba922bde1df651d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_file_format`](../../docs/core_catalog/bindings/document.lm2#L78890)

  **Call shape [`ncmpi_inq_file_format`](../../docs/core_catalog/bindings/document.lm2#L78890):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_file_format(input_filename input_formatp)
  ```

  **C implementation:** [file.c:2026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=en#line-2026)

  Source: [pnetcdf.h.in:836](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-836) · [LMX adapter: document.lm2:78883](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-78883) · [file.c:1287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=en#line-1287)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_ac249dc4e75204f5).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_file_info`](../../docs/core_catalog/bindings/document.lm2#L93961)

  This is an independent subroutine.

  **Call shape [`ncmpi_inq_file_info`](../../docs/core_catalog/bindings/document.lm2#L93961):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_file_info(input_ncid input_info_used)
  ```

  **C implementation:** [file.c:2503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=en#line-2503)

  Source: [file.c:2501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=en#line-2501) · [pnetcdf.h.in:752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-752) · [LMX adapter: document.lm2:93944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-93944)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_abb46c4380e52d0e).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_format`](../../docs/core_catalog/bindings/document.lm2#L94116)

  This is an independent subroutine.

  **Call shape [`ncmpi_inq_format`](../../docs/core_catalog/bindings/document.lm2#L94116):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_format(input_ncid input_formatp)
  ```

  **C implementation:** [file.c:1974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=en#line-1974)

  Source: [file.c:1972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=en#line-1972) · [pnetcdf.h.in:833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-833) · [LMX adapter: document.lm2:94108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-94108)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_cefc2c7c1275c77c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_get_size`](../../docs/core_catalog/bindings/document.lm2#L94012)

  This is an independent subroutine.

  **Call shape [`ncmpi_inq_get_size`](../../docs/core_catalog/bindings/document.lm2#L94012):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_get_size(input_ncid input_size)
  ```

  **C implementation:** [file.c:2483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=en#line-2483)

  Source: [file.c:2481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=en#line-2481) · [pnetcdf.h.in:903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-903) · [LMX adapter: document.lm2:94004](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-94004)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_cac504f901090e1a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_header_extent`](../../docs/core_catalog/bindings/document.lm2#L93987)

  This is an independent subroutine.

  **Call shape [`ncmpi_inq_header_extent`](../../docs/core_catalog/bindings/document.lm2#L93987):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_header_extent(input_ncid input_extent)
  ```

  **C implementation:** [file.c:2423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=en#line-2423)

  Source: [file.c:2421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=en#line-2421) · [pnetcdf.h.in:909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-909) · [LMX adapter: document.lm2:93978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-93978)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_02c2e6a473c0fa43).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_header_size`](../../docs/core_catalog/bindings/document.lm2#L94020)

  This is an independent subroutine.

  **Call shape [`ncmpi_inq_header_size`](../../docs/core_catalog/bindings/document.lm2#L94020):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_header_size(input_ncid input_size)
  ```

  **C implementation:** [file.c:2403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=en#line-2403)

  Source: [file.c:2401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=en#line-2401) · [pnetcdf.h.in:906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-906) · [LMX adapter: document.lm2:94004](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-94004)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_24b8824ca066c3d2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_libvers`](../../docs/core_catalog/bindings/document.lm2#L94245)

  Begin Inquiry Functions

  **Call shape [`ncmpi_inq_libvers`](../../docs/core_catalog/bindings/document.lm2#L94245):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_libvers()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  ----< ncmpi_inq_libvers() >------------------------------------------------

  </details>

  **C implementation:** [lib_version.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Flib_version.c&lang=en#line-49)

  Source: [lib_version.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Flib_version.c&lang=en#line-47) · [pnetcdf.h.in:825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-825) · [LMX adapter: document.lm2:94239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-94239)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_3622ae3a523dae3a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_malloc_list`](../../docs/core_catalog/bindings/document.lm2#L94254)

  This is an independent subroutine. walk the malloc tree and print yet-to-be-freed malloc residues

  **Call shape [`ncmpi_inq_malloc_list`](../../docs/core_catalog/bindings/document.lm2#L94254):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_malloc_list()
  ```

  **C implementation:** [mem_alloc.c:428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdrivers%2Fcommon%2Fmem_alloc.c&lang=en#line-428)

  Source: [mem_alloc.c:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdrivers%2Fcommon%2Fmem_alloc.c&lang=en#line-426) · [pnetcdf.h.in:918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-918) · [LMX adapter: document.lm2:94248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-94248)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_849df90a59001b5b).

  **Further reading:** [DevDocs: malloc (related C operation)](https://devdocs.io/c/memory/malloc) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_malloc_max_size`](../../docs/core_catalog/bindings/document.lm2#L94265)

  This is an independent subroutine. get the max watermark ever researched by malloc (aggregated amount)

  **Call shape [`ncmpi_inq_malloc_max_size`](../../docs/core_catalog/bindings/document.lm2#L94265):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_malloc_max_size(input_size)
  ```

  **C implementation:** [mem_alloc.c:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdrivers%2Fcommon%2Fmem_alloc.c&lang=en#line-409)

  Source: [mem_alloc.c:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdrivers%2Fcommon%2Fmem_alloc.c&lang=en#line-407) · [pnetcdf.h.in:915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-915) · [LMX adapter: document.lm2:94259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-94259)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_8d45cd966822ed2f).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_malloc_size`](../../docs/core_catalog/bindings/document.lm2#L94271)

  This is an independent subroutine. report the current aggregate size allocated by malloc, yet to be freed

  **Call shape [`ncmpi_inq_malloc_size`](../../docs/core_catalog/bindings/document.lm2#L94271):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_malloc_size(input_size)
  ```

  <a id="worked-capi_16d20a5122f15260"></a>
  **LMX example · `ncmpi_inq_malloc_size`**

  Check whether `ncmpi_inq_malloc_size` succeeded.

  ```lm2
  int:
      status := document\netcdf\pnetcdf\ncmpi_inq_malloc_size(size)
      succeeded := status = 0
  ```

  Success gives 1. On failure `status` retains the original diagnostic code.

  **C implementation:** [mem_alloc.c:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdrivers%2Fcommon%2Fmem_alloc.c&lang=en#line-390)

  Source: [mem_alloc.c:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdrivers%2Fcommon%2Fmem_alloc.c&lang=en#line-388) · [pnetcdf.h.in:912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-912) · [LMX adapter: document.lm2:94259](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-94259)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_16d20a5122f15260).

  **Further reading:** [DevDocs: malloc (related C operation)](https://devdocs.io/c/memory/malloc) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_natts`](../../docs/core_catalog/bindings/document.lm2#L94140)

  ----< ncmpi_inq_natts() >--------------------------------------------------

  **Call shape [`ncmpi_inq_natts`](../../docs/core_catalog/bindings/document.lm2#L94140):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_natts(input_ncid input_ngattsp)
  ```

  **C implementation:** [file.c:2264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=en#line-2264)

  Source: [file.c:2262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=en#line-2262) · [pnetcdf.h.in:857](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-857) · [LMX adapter: document.lm2:94132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-94132)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_3d497ff322970a94).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_ndims`](../../docs/core_catalog/bindings/document.lm2#L94128)

  ----< ncmpi_inq_ndims() >--------------------------------------------------

  **Call shape [`ncmpi_inq_ndims`](../../docs/core_catalog/bindings/document.lm2#L94128):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_ndims(input_ncid input_ndimsp)
  ```

  **C implementation:** [file.c:2248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=en#line-2248)

  Source: [file.c:2246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=en#line-2246) · [pnetcdf.h.in:845](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-845) · [LMX adapter: document.lm2:94120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-94120)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_af32951d168f7039).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_nvars`](../../docs/core_catalog/bindings/document.lm2#L94177)

  ----< ncmpi_inq_nvars() >--------------------------------------------------

  **Call shape [`ncmpi_inq_nvars`](../../docs/core_catalog/bindings/document.lm2#L94177):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_nvars(input_ncid input_nvarsp)
  ```

  **C implementation:** [file.c:2256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=en#line-2256)

  Source: [file.c:2254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=en#line-2254) · [pnetcdf.h.in:848](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-848) · [LMX adapter: document.lm2:94155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-94155)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_fb32205cee139e5f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_put_size`](../../docs/core_catalog/bindings/document.lm2#L94027)

  This is an independent subroutine.

  **Call shape [`ncmpi_inq_put_size`](../../docs/core_catalog/bindings/document.lm2#L94027):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_put_size(input_ncid input_size)
  ```

  **C implementation:** [file.c:2463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=en#line-2463)

  Source: [file.c:2461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=en#line-2461) · [pnetcdf.h.in:900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-900) · [LMX adapter: document.lm2:94004](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-94004)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_db6d702b77f77ce3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_recsize`](../../docs/core_catalog/bindings/document.lm2#L94000)

  This is an independent subroutine.

  **Call shape [`ncmpi_inq_recsize`](../../docs/core_catalog/bindings/document.lm2#L94000):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_recsize(input_ncid input_recsize)
  ```

  **C implementation:** [file.c:2443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=en#line-2443)

  Source: [file.c:2441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=en#line-2441) · [pnetcdf.h.in:924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-924) · [LMX adapter: document.lm2:93991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-93991)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c8cb33beb2bd2421).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_striping`](../../docs/core_catalog/bindings/document.lm2#L94219)

  This is an independent subroutine.

  **Call shape [`ncmpi_inq_striping`](../../docs/core_catalog/bindings/document.lm2#L94219):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_striping(input_ncid input_striping_size input_striping_count)
  ```

  **C implementation:** [file.c:2385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=en#line-2385)

  Source: [file.c:2383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=en#line-2383) · [pnetcdf.h.in:842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-842) · [LMX adapter: document.lm2:94209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-94209)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_eab2c7f8efd5fa58).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_version`](../../docs/core_catalog/bindings/document.lm2#L94104)

  ----< ncmpi_inq_version() >------------------------------------------------

  **Call shape [`ncmpi_inq_version`](../../docs/core_catalog/bindings/document.lm2#L94104):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_version(input_ncid input_NC_mode)
  ```

  **C implementation:** [file.c:2194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=en#line-2194)

  Source: [file.c:2192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=en#line-2192) · [pnetcdf.h.in:839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-839) · [LMX adapter: document.lm2:94096](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-94096)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_4e7476c06f6afe85).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_set_default_format`](../../docs/core_catalog/bindings/document.lm2#L94055)

  This function sets a default create file format. Valid formats are NC_FORMAT_CLASSIC, NC_FORMAT_CDF2, and NC_FORMAT_CDF5 This API is NOT collective, as there is no way to check against an MPI communicator. It should be called by all MPI processes that intend to create a file later. Consistency check will have to be done in other APIs.

  **Call shape [`ncmpi_set_default_format`](../../docs/core_catalog/bindings/document.lm2#L94055):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_set_default_format(input_format input_old_formatp)
  ```

  **C implementation:** [file.c:2594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=en#line-2594)

  Source: [file.c:2587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=en#line-2587) · [pnetcdf.h.in:771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-771) · [LMX adapter: document.lm2:94044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-94044)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_5f0b5510bb5ce3f3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_strerrno`](../../docs/core_catalog/bindings/document.lm2#L78747)

  print the NC error code name

  **Call shape [`ncmpi_strerrno`](../../docs/core_catalog/bindings/document.lm2#L78747):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_strerrno(input_err)
  ```

  **C implementation:** [error_codes.c:585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ferror_codes.c&lang=en#line-585)

  Source: [error_codes.c:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ferror_codes.c&lang=en#line-583) · [pnetcdf.h.in:739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-739) · [LMX adapter: document.lm2:78741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-78741)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_79f4b72fd7dcf6a1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_strerror`](../../docs/core_catalog/bindings/document.lm2#L78753)

  Begin Prototypes

  **Call shape [`ncmpi_strerror`](../../docs/core_catalog/bindings/document.lm2#L78753):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_strerror(input_err)
  ```

  **C implementation:** [error_codes.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ferror_codes.c&lang=en#line-74)

  Source: [pnetcdf.h.in:733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-733) · [LMX adapter: document.lm2:78741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-78741) · [pnetcdf.h.in:736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-736) · [LMX adapter: document.lm2:78741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-78741)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_368d403ccaa913f7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

[All operator groups](../operators.en.md) · [Multidimensional scientific data](document-netcdf.en.md)
