# Opening, creation and closing

Opening, creation and closing — the netCDF and PnetCDF libraries.

[All operator groups](../operators.en.md) · [Multidimensional scientific data](document-netcdf.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\netcdf`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| netCDF | [Help](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lm2) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L70192) | Reading and writing scientific arrays, dimensions, variables and metadata. |
| PnetCDF | [Help](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.help.lm2) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L79789) | Parallel NetCDF exposes scientific-array metadata and I/O through MPI-aware file handles. |

<a id="purpose-files"></a>
## Opening, creation and closing

Creation selects file format and mode. Define dimensions, types and variables in define mode, then transfer data; sync flushes changes and close ends use of the handle.

### Opening, creating and closing

| Arguments | Meaning and use |
| --- | --- |
| `ncid`, `hid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `path`, `filename` | An object/attribute name or file path. For inq operations, a name is either a lookup key or a returned value as defined by the method signature. |
| `ncidp`, `mode`, `cmode`, `chunksizehintp`, `initialsz`, `initialsize`, `memory`, `size` | Create/open mode and file-ID result storage; memory plus size supplies an in-memory source. Parallel opening takes MPI comm and info. |

- [`document\netcdf\NC_RO_create`](../../docs/core_catalog/bindings/document.lm2#L71076)

  Read-only dispatch layers can use these functions to return NC_EPERM to all attempts to modify a file.

  **Result:** ::NC_EPERM Cannot create files.

  **Call shape [`NC_RO_create`](../../docs/core_catalog/bindings/document.lm2#L71076):**

  ```lm2
  document\netcdf\netcdf\NC_RO_create(input_path input_cmode input_initialsz input_basepe input_chunksizehintp input_parameters input_arg7 input_arg8)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dreadonly.c:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdreadonly.c&lang=en#line-254)

  Source: [dreadonly.c:237](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dreadonly.c#L237) · [netcdf_dispatch.h.in:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L161)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_76348b0f03daed75).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\cdl_hdr_close`](../../docs/core_catalog/bindings/document.lm2#L79893)

  **Call shape [`cdl_hdr_close`](../../docs/core_catalog/bindings/document.lm2#L79893):**

  ```lm2
  document\netcdf\pnetcdf\cdl_hdr_close(input_hid)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cdl_header_parser.c:659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fcdl_header_parser.c&lang=en#line-659)

  Source: [pnetcdf.h.in:4581](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L4581) · [cdl_header_parser.c:680](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/cdl_header_parser.c#L680)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_1a5f665a92754bc1).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\cdl_hdr_open`](../../docs/core_catalog/bindings/document.lm2#L80033)

  Prototypes for CDF file header parser APIs

  **Call shape [`cdl_hdr_open`](../../docs/core_catalog/bindings/document.lm2#L80033):**

  ```lm2
  document\netcdf\pnetcdf\cdl_hdr_open(input_filename input_hid)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cdl_header_parser.c:683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fcdl_header_parser.c&lang=en#line-683)

  Source: [cdl_header_parser.c:680](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/cdl_header_parser.c#L680) · [pnetcdf.h.in:4576](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L4576)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_56867f82b2eaafe5).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\nc__create`](../../docs/core_catalog/bindings/document.lm2#L71179)

  Create a netCDF file with some extra parameters controlling classic file caching.

  **Result:** ::NC_NOERR No error.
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

  **Upstream example:**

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

  **Call shape [`nc__create`](../../docs/core_catalog/bindings/document.lm2#L71179):**

  ```lm2
  document\netcdf\netcdf\nc__create(input_path input_cmode input_initialsz input_chunksizehintp input_ncidp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dfile.c:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=en#line-500)

  Source: [dfile.c:433](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L433) · [netcdf.h:649](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L649)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_3f15c36ca4a938b3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc__create_mp`](../../docs/core_catalog/bindings/document.lm2#L71100)

  The following functions were written to accommodate the old Cray systems. Modern HPC systems do not use these functions any more, but use the nc_open_par()/nc_create_par() functions instead. These functions are retained for backward compatibibility. These functions work as advertised, but you can only use "processor element" 0.

  **Result:** ::NC_NOERR No error.

  **Call shape [`nc__create_mp`](../../docs/core_catalog/bindings/document.lm2#L71100):**

  ```lm2
  document\netcdf\netcdf\nc__create_mp(input_path input_cmode input_initialsz input_basepe input_chunksizehintp input_ncidp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dfile.c:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=en#line-573)

  Source: [dfile.c:553](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L553) · [netcdf.h:1963](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1963)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_eaf33541d77a35cb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc__open`](../../docs/core_catalog/bindings/document.lm2#L71050)

  **Result:** ::NC_NOERR No error.

  ::NC_ENOMEM Out of memory.

  ::NC_EHDFERR HDF5 error. (NetCDF-4 files only.)

  ::NC_EDIMMETA Error in netCDF-4 dimension metadata. (NetCDF-4
  files only.)

  **Call shape [`nc__open`](../../docs/core_catalog/bindings/document.lm2#L71050):**

  ```lm2
  document\netcdf\netcdf\nc__open(input_path input_mode input_chunksizehintp input_ncidp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dfile.c:751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=en#line-751)

  Source: [dfile.c:699](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L699) · [netcdf.h:656](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L656)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_99ad0d15b4ed6f15).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc__open_mp`](../../docs/core_catalog/bindings/document.lm2#L70899)

  Open a netCDF file with extra parameters for Cray.

  **Result:** ::NC_NOERR

  **Call shape [`nc__open_mp`](../../docs/core_catalog/bindings/document.lm2#L70899):**

  ```lm2
  document\netcdf\netcdf\nc__open_mp(input_path input_mode input_basepe input_chunksizehintp input_ncidp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dfile.c:904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=en#line-904)

  Source: [dfile.c:885](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L885) · [netcdf.h:1977](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1977)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_362da34bf8e407c2).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_abort`](../../docs/core_catalog/bindings/document.lm2#L70423)

  **Result:** ::NC_NOERR No error.

  <h1>Example</h1>

  Here is an example using nc_abort to back out of redefinitions of a
  dataset named foo.nc:

  **Upstream example:**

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

  **Call shape [`nc_abort`](../../docs/core_catalog/bindings/document.lm2#L70423):**

  ```lm2
  document\netcdf\netcdf\nc_abort(input_ncid)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dfile.c:1277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=en#line-1277)

  Source: [dfile.c:1233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L1233) · [netcdf.h:1063](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1063)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_ec7e4b862b136104).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_close`](../../docs/core_catalog/bindings/document.lm2#L70431)

  **Result:** ::NC_NOERR No error.

  ::NC_EBADID Invalid id passed.

  ::NC_EBADGRPID ncid did not contain the root group id of this
  file. (NetCDF-4 only).

  <h1>Example</h1>

  Here is an example using nc_close to finish the definitions of a new
  netCDF dataset named foo.nc and release its netCDF ID:

  **Upstream example:**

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

  **Call shape [`nc_close`](../../docs/core_catalog/bindings/document.lm2#L70431):**

  ```lm2
  document\netcdf\netcdf\nc_close(input_ncid)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dfile.c:1330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=en#line-1330)

  Source: [dfile.c:1289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L1289) · [netcdf.h:1066](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1066)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_f1bbc81e42c605ea).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_create`](../../docs/core_catalog/bindings/document.lm2#L70973)

  **Result:** ::NC_NOERR No error.
  ::NC_EEXIST Specifying a file name of a file that exists and also specifying NC_NOCLOBBER.
  ::NC_EPERM Attempting to create a netCDF file in a directory where you do not have permission to create files.
  ::NC_ENOMEM System out of memory.
  ::NC_ENFILE Too many files open.
  ::NC_EHDFERR HDF5 error (netCDF-4 files only).
  ::NC_EFILEMETA Error writing netCDF-4 file-level metadata in
  HDF5 file. (netCDF-4 files only).
  ::NC_EDISKLESS if there was an error in creating the
  in-memory file.

  **Upstream example:**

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

  **Call shape [`nc_create`](../../docs/core_catalog/bindings/document.lm2#L70973):**

  ```lm2
  document\netcdf\netcdf\nc_create(input_path input_cmode input_ncidp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dfile.c:428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=en#line-428)

  Source: [dfile.c:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L234) · [netcdf.h:653](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L653)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_1e904b975530482c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_create_mem`](../../docs/core_catalog/bindings/document.lm2#L71144)

  **Result:** ::NC_NOERR No error.

  ::NC_ENOMEM Out of memory.

  ::NC_EDISKLESS diskless io is not enabled for fails.

  ::NC_EINVAL, etc. other errors also returned by nc_open.

  <h1>Examples</h1>

  In this example we use nc_create_mem() to create a classic netCDF dataset
  named foo.nc. The initial size is set to 4096.

  **Upstream example:**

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

  **Call shape [`nc_create_mem`](../../docs/core_catalog/bindings/document.lm2#L71144):**

  ```lm2
  document\netcdf\netcdf\nc_create_mem(input_path input_mode input_initialsize input_ncidp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dfile.c:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=en#line-546)

  Source: [dfile.c:507](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L507) · [netcdf_mem.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_mem.h#L36)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_8a6d7bbdb15dd32f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_delete`](../../docs/core_catalog/bindings/document.lm2#L70305)

  Delete a file.

  **Call shape [`nc_delete`](../../docs/core_catalog/bindings/document.lm2#L70305):**

  ```lm2
  document\netcdf\netcdf\nc_delete(input_path)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nc3internal.c:1687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibsrc%2Fnc3internal.c&lang=en#line-1687)

  Source: [netcdf.h:1959](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1959) · [netcdf.h:1961](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1961)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_86c302af97ea08fa).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_delete_mp`](../../docs/core_catalog/bindings/document.lm2#L70751)

  This is an obsolete form of nc_delete(), supported for backwards compatibility.

  **Result:** ::NC_NOERR No error.
  ::NC_EIO Couldn't delete file.
  ::NC_EINVAL Invaliod basepe. Must be 0.

  **Call shape [`nc_delete_mp`](../../docs/core_catalog/bindings/document.lm2#L70751):**

  ```lm2
  document\netcdf\netcdf\nc_delete_mp(input_path input_basepe)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nc3internal.c:1661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibsrc%2Fnc3internal.c&lang=en#line-1661)

  Source: [nc3internal.c:1648](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libsrc/nc3internal.c#L1648) · [netcdf.h:1981](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1981)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_5ca74d61fabe8e7b).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_open`](../../docs/core_catalog/bindings/document.lm2#L71021)

  Open an existing netCDF file.

  **Result:** ::NC_NOERR No error.
  ::NC_EPERM Attempting to create a netCDF file in a directory where you do not have permission to open files.
  ::NC_ENFILE Too many files open
  ::NC_ENOMEM Out of memory.
  ::NC_EHDFERR HDF5 error. (NetCDF-4 files only.)
  ::NC_EDIMMETA Error in netCDF-4 dimension metadata. (NetCDF-4 files only.)

  <h1>Examples</h1>

  Here is an example using nc_open()to open an existing netCDF dataset
  named foo.nc for read-only, non-shared access:

  **Upstream example:**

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

  **Call shape [`nc_open`](../../docs/core_catalog/bindings/document.lm2#L71021):**

  ```lm2
  document\netcdf\netcdf\nc_open(input_path input_mode input_ncidp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dfile.c:694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=en#line-694)

  Source: [dfile.c:580](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L580) · [netcdf.h:660](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L660)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_64d4f869fd1f1cf2).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_open_mem`](../../docs/core_catalog/bindings/document.lm2#L71124)

  Treat a memory block as a file; read-only

  **Result:** ::NC_NOERR No error.

  ::NC_ENOMEM Out of memory.

  ::NC_EDISKLESS diskless io is not enabled for fails.

  ::NC_EINVAL, etc. other errors also returned by nc_open.

  <h1>Examples</h1>

  Here is an example using nc_open_mem() to open an existing netCDF dataset
  named foo.nc for read-only, non-shared access. It differs from the nc_open()
  example in that it assumes the contents of foo.nc have been read into memory.

  **Upstream example:**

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

  **Call shape [`nc_open_mem`](../../docs/core_catalog/bindings/document.lm2#L71124):**

  ```lm2
  document\netcdf\netcdf\nc_open_mem(input_path input_mode input_size input_memory input_ncidp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dfile.c:806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=en#line-806)

  Source: [dfile.c:760](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L760) · [netcdf_mem.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_mem.h#L33)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_20de77c96a571ac0).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncabort`](../../docs/core_catalog/bindings/document.lm2#L70468)

  **Result:** 0 for success, -1 for failure.

  **Call shape [`ncabort`](../../docs/core_catalog/bindings/document.lm2#L70468):**

  ```lm2
  document\netcdf\netcdf\ncabort(input_ncid)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dv2i.c:700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=en#line-700)

  Source: [dv2i.c:689](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L689) · [netcdf.h:2060](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2060)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_b335966267a3c2e3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncclose`](../../docs/core_catalog/bindings/document.lm2#L70474)

  **Result:** 0 for success, -1 for failure.

  **Call shape [`ncclose`](../../docs/core_catalog/bindings/document.lm2#L70474):**

  ```lm2
  document\netcdf\netcdf\ncclose(input_ncid)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dv2i.c:606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=en#line-606)

  Source: [dv2i.c:594](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L594) · [netcdf.h:2063](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2063)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_a8ca283c58604453).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nccreate`](../../docs/core_catalog/bindings/document.lm2#L70763)

  **Result:** the ncid of the created file.

  **Call shape [`nccreate`](../../docs/core_catalog/bindings/document.lm2#L70763):**

  ```lm2
  document\netcdf\netcdf\nccreate(input_path input_cmode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dv2i.c:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=en#line-511)

  Source: [dv2i.c:498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L498) · [netcdf.h:2042](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2042)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_ab9dd7cc6b30b010).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncopen`](../../docs/core_catalog/bindings/document.lm2#L70775)

  **Result:** the ncid of the created file.

  **Call shape [`ncopen`](../../docs/core_catalog/bindings/document.lm2#L70775):**

  ```lm2
  document\netcdf\netcdf\ncopen(input_path input_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dv2i.c:536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=en#line-536)

  Source: [dv2i.c:523](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L523) · [netcdf.h:2045](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2045)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_20b4cd0583b3b357).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

### Definition mode, fill and synchronization

| Arguments | Meaning and use |
| --- | --- |
| `ncid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `fillmode`, `old_modep`, `h_minfree`, `v_align`, `v_minfree`, `r_align` | Fill mode and its previous value; enddef settings reserve header/data space and align variable/record placement. |

- [`document\netcdf\NC_RO__enddef`](../../docs/core_catalog/bindings/document.lm2#L78224)

  Not allowed for read-only access.

  **Result:** ::NC_EPERM Not allowed.

  **Call shape [`NC_RO__enddef`](../../docs/core_catalog/bindings/document.lm2#L78224):**

  ```lm2
  document\netcdf\netcdf\NC_RO__enddef(input_ncid input_h_minfree input_v_align input_v_minfree input_r_align)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dreadonly.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdreadonly.c&lang=en#line-217)

  Source: [dreadonly.c:204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dreadonly.c#L204) · [netcdf_dispatch.h.in:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L167)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_9d3ee5b5091df00f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\NC_RO_redef`](../../docs/core_catalog/bindings/document.lm2#L70409)

  Not allowed for read-only access.

  **Result:** ::NC_EPERM Not allowed.

  **Call shape [`NC_RO_redef`](../../docs/core_catalog/bindings/document.lm2#L70409):**

  ```lm2
  document\netcdf\netcdf\NC_RO_redef(input_ncid)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dreadonly.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdreadonly.c&lang=en#line-199)

  Source: [dreadonly.c:190](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dreadonly.c#L190) · [netcdf_dispatch.h.in:166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L166)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_9a52372ebf3f8af0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\NC_RO_set_fill`](../../docs/core_catalog/bindings/document.lm2#L76086)

  Not allowed for read-only access.

  **Result:** ::NC_EPERM Not allowed.

  **Call shape [`NC_RO_set_fill`](../../docs/core_catalog/bindings/document.lm2#L76086):**

  ```lm2
  document\netcdf\netcdf\NC_RO_set_fill(input_ncid input_fillmode input_old_modep)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dreadonly.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdreadonly.c&lang=en#line-185)

  Source: [dreadonly.c:174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dreadonly.c#L174) · [netcdf_dispatch.h.in:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L184)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_358e8a32148ae5e7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\NC_RO_sync`](../../docs/core_catalog/bindings/document.lm2#L70416)

  Not allowed for read-only access.

  **Result:** ::NC_EPERM Not allowed.

  **Call shape [`NC_RO_sync`](../../docs/core_catalog/bindings/document.lm2#L70416):**

  ```lm2
  document\netcdf\netcdf\NC_RO_sync(input_ncid)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dreadonly.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdreadonly.c&lang=en#line-232)

  Source: [dreadonly.c:223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dreadonly.c#L223) · [netcdf_dispatch.h.in:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L169)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_887618405f44f786).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc__enddef`](../../docs/core_catalog/bindings/document.lm2#L78236)

  Is this ever used? Convert to parameter form

  **Result:** ::NC_NOERR No error.

  ::NC_EBADID Invalid ncid passed.

  **Upstream example:**

  ```c
      nc_enddef(ncid);
  ```

  Example included in the pinned source documentation; not executed here.

  **Call shape [`nc__enddef`](../../docs/core_catalog/bindings/document.lm2#L78236):**

  ```lm2
  document\netcdf\netcdf\nc__enddef(input_ncid input_h_minfree input_v_align input_v_minfree input_r_align)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dfile.c:1148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=en#line-1148)

  Source: [dfile.c:1066](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L1066) · [netcdf.h:1051](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1051)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_6c066dc0d275b99a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_enddef`](../../docs/core_catalog/bindings/document.lm2#L70440)

  **Result:** ::NC_NOERR no error

  ::NC_EBADID Invalid ncid passed.

  <h1>Example</h1>

  Here is an example using nc_enddef() to finish the definitions of a new
  netCDF dataset named foo.nc and put it into data mode:

  **Upstream example:**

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

  **Call shape [`nc_enddef`](../../docs/core_catalog/bindings/document.lm2#L70440):**

  ```lm2
  document\netcdf\netcdf\nc_enddef(input_ncid)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dfile.c:1057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=en#line-1057)

  Source: [dfile.c:1001](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L1001) · [netcdf.h:1057](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1057)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_b14bd5db968bd059).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_redef`](../../docs/core_catalog/bindings/document.lm2#L70449)

  **Result:** ::NC_NOERR No error.

  ::NC_EBADID Bad ncid.

  ::NC_EBADGRPID The ncid must refer to the root group of the
  file, that is, the group returned by nc_open() or nc_create().

  ::NC_EINDEFINE Already in define mode.

  ::NC_EPERM File is read-only.

  <h1>Example</h1>

  Here is an example using nc_redef to open an existing netCDF dataset
  named foo.nc and put it into define mode:

  **Upstream example:**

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

  **Call shape [`nc_redef`](../../docs/core_catalog/bindings/document.lm2#L70449):**

  ```lm2
  document\netcdf\netcdf\nc_redef(input_ncid)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dfile.c:993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=en#line-993)

  Source: [dfile.c:944](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L944) · [netcdf.h:1049](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1049)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_c6b88487eb0d176d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_set_fill`](../../docs/core_catalog/bindings/document.lm2#L76099)

  Set the fill mode (classic or 64-bit offset files only).

  **Result:** ::NC_NOERR No error.

  ::NC_EBADID The specified netCDF ID does not refer to an open
  netCDF dataset.

  ::NC_EPERM The specified netCDF ID refers to a dataset open for
  read-only access.

  ::NC_EINVAL The fill mode argument is neither ::NC_NOFILL nor
  ::NC_FILL.

  <h1>Example</h1>

  Here is an example using nc_set_fill() to set nofill mode for subsequent
  writes of a netCDF dataset named foo.nc:

  **Upstream example:**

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

  **Call shape [`nc_set_fill`](../../docs/core_catalog/bindings/document.lm2#L76099):**

  ```lm2
  document\netcdf\netcdf\nc_set_fill(input_ncid input_fillmode input_old_modep)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dfile.c:1504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=en#line-1504)

  Source: [dfile.c:1405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L1405) · [netcdf.h:1021](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1021)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_575abd1be018824e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_sync`](../../docs/core_catalog/bindings/document.lm2#L70462)

  **Result:** ::NC_NOERR No error.

  ::NC_EBADID Invalid ncid passed.

  **Call shape [`nc_sync`](../../docs/core_catalog/bindings/document.lm2#L70462):**

  ```lm2
  document\netcdf\netcdf\nc_sync(input_ncid)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dfile.c:1225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=en#line-1225)

  Source: [dfile.c:1157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L1157) · [netcdf.h:1060](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1060)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_af9b767d51e2f314).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncendef`](../../docs/core_catalog/bindings/document.lm2#L70480)

  **Result:** 0 for success, -1 for failure.

  **Call shape [`ncendef`](../../docs/core_catalog/bindings/document.lm2#L70480):**

  ```lm2
  document\netcdf\netcdf\ncendef(input_ncid)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dv2i.c:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=en#line-583)

  Source: [dv2i.c:571](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L571) · [netcdf.h:2054](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2054)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_6b48f5eeb584e14c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncredef`](../../docs/core_catalog/bindings/document.lm2#L70486)

  **Result:** 0 for success, -1 for failure.

  **Call shape [`ncredef`](../../docs/core_catalog/bindings/document.lm2#L70486):**

  ```lm2
  document\netcdf\netcdf\ncredef(input_ncid)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dv2i.c:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=en#line-560)

  Source: [dv2i.c:548](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L548) · [netcdf.h:2051](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2051)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_118e895dd40cf210).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncsetfill`](../../docs/core_catalog/bindings/document.lm2#L70504)

  **Result:** oldmode for success or -1 for failure.

  **Call shape [`ncsetfill`](../../docs/core_catalog/bindings/document.lm2#L70504):**

  ```lm2
  document\netcdf\netcdf\ncsetfill(input_ncid input_fillmode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dv2i.c:1636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=en#line-1636)

  Source: [dv2i.c:1623](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L1623) · [netcdf.h:2048](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2048)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_b1bc7d42896f665e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncsync`](../../docs/core_catalog/bindings/document.lm2#L70492)

  **Result:** 0 for success, -1 for failure.

  **Call shape [`ncsync`](../../docs/core_catalog/bindings/document.lm2#L70492):**

  ```lm2
  document\netcdf\netcdf\ncsync(input_ncid)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dv2i.c:677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=en#line-677)

  Source: [dv2i.c:665](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L665) · [netcdf.h:2057](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2057)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_c0e9b3ce4e55df32).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

### File and variable information

| Arguments | Meaning and use |
| --- | --- |
| `ncid`, `hid`, `varid`, `grp_ncid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `name` | An object/attribute name or file path. For inq operations, a name is either a lookup key or a returned value as defined by the method signature. |
| `xtypep` | The stored/transferred value’s type. Arguments ending in p return a type ID where the method creates or queries one. |
| `ndimsp`, `nattsp`, `nvarsp`, `formatp`, `unlimdimidp`, `modep`, `xtypep`, `dimidsp` | File/variable information outputs: dimension, variable and attribute counts, format, type and dimension list. |

- [`document\netcdf\NC_NOTNC4_inq_ncid`](../../docs/core_catalog/bindings/document.lm2#L71504)

  Not implemented for a dispatch table.

  **Result:** ::NC_ENOTNC4 Not implemented for a dispatch table.

  **Call shape [`NC_NOTNC4_inq_ncid`](../../docs/core_catalog/bindings/document.lm2#L71504):**

  ```lm2
  document\netcdf\netcdf\NC_NOTNC4_inq_ncid(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dnotnc4.c:576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-576)

  Source: [dnotnc4.c:565](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L565) · [netcdf_dispatch.h.in:221](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L221)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_2cc33b6dc1943f53).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\cdl_hdr_inq_format`](../../docs/core_catalog/bindings/document.lm2#L96288)

  Returns the format ID of an opened CDL header file ID. 1: classic CDF-1 format 2: classic CDF-2 format 5: classic CDF-5 format

  **Call shape [`cdl_hdr_inq_format`](../../docs/core_catalog/bindings/document.lm2#L96288):**

  ```lm2
  document\netcdf\pnetcdf\cdl_hdr_inq_format(input_hid input_format)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cdl_header_parser.c:792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fcdl_header_parser.c&lang=en#line-792)

  Source: [cdl_header_parser.c:787](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/cdl_header_parser.c#L787) · [pnetcdf.h.in:4584](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L4584)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_bc3cdc8305814780).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\cdl_hdr_inq_nattrs`](../../docs/core_catalog/bindings/document.lm2#L90525)

  Returns the number of attributes of a given variable, specified by its ID, 'varid'.

  **Call shape [`cdl_hdr_inq_nattrs`](../../docs/core_catalog/bindings/document.lm2#L90525):**

  ```lm2
  document\netcdf\pnetcdf\cdl_hdr_inq_nattrs(input_hid input_varid input_nattrs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cdl_header_parser.c:861](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fcdl_header_parser.c&lang=en#line-861)

  Source: [cdl_header_parser.c:858](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/cdl_header_parser.c#L858) · [pnetcdf.h.in:4600](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L4600)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_6b4cbbce4d953263).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\cdl_hdr_inq_ndims`](../../docs/core_catalog/bindings/document.lm2#L96300)

  Returns the number of dimensions defined in the CDL header file.

  **Call shape [`cdl_hdr_inq_ndims`](../../docs/core_catalog/bindings/document.lm2#L96300):**

  ```lm2
  document\netcdf\pnetcdf\cdl_hdr_inq_ndims(input_hid input_ndims)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cdl_header_parser.c:812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fcdl_header_parser.c&lang=en#line-812)

  Source: [cdl_header_parser.c:811](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/cdl_header_parser.c#L811) · [pnetcdf.h.in:4587](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L4587)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_7541e6cdf6b0aa6e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\cdl_hdr_inq_nvars`](../../docs/core_catalog/bindings/document.lm2#L96312)

  Returns the number of variables defined in the CDL file, specified by its header ID, 'hid'.

  **Call shape [`cdl_hdr_inq_nvars`](../../docs/core_catalog/bindings/document.lm2#L96312):**

  ```lm2
  document\netcdf\pnetcdf\cdl_hdr_inq_nvars(input_hid input_nvars)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cdl_header_parser.c:936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fcdl_header_parser.c&lang=en#line-936)

  Source: [cdl_header_parser.c:933](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/cdl_header_parser.c#L933) · [pnetcdf.h.in:4593](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L4593)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_6b9601766babfaa3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\nc_inq`](../../docs/core_catalog/bindings/document.lm2#L78009)

  **Result:** ::NC_NOERR No error.

  ::NC_EBADID Invalid ncid passed.

  <h1>Example</h1>

  Here is an example using nc_inq to find out about a netCDF dataset
  named foo.nc:

  **Upstream example:**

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

  **Call shape [`nc_inq`](../../docs/core_catalog/bindings/document.lm2#L78009):**

  ```lm2
  document\netcdf\netcdf\nc_inq(input_ncid input_ndimsp input_nvarsp input_nattsp input_unlimdimidp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dfile.c:1665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=en#line-1665)

  Source: [dfile.c:1620](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L1620) · [netcdf.h:1069](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1069)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_60a868c8ec5f6d35).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_format`](../../docs/core_catalog/bindings/document.lm2#L77748)

  Added in 3.6.1 to return format of netCDF file.

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Invalid ncid passed.

  **Call shape [`nc_inq_format`](../../docs/core_catalog/bindings/document.lm2#L77748):**

  ```lm2
  document\netcdf\netcdf\nc_inq_format(input_ncid input_formatp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dfile.c:1577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=en#line-1577)

  Source: [dfile.c:1559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L1559) · [netcdf.h:1087](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1087)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_f41b490b149467c2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_format_extended`](../../docs/core_catalog/bindings/document.lm2#L77880)

  Added in 4.3.1 to return additional format info

  **Result:** ::NC_NOERR No error.

  ::NC_EBADID Invalid ncid passed.

  **Call shape [`nc_inq_format_extended`](../../docs/core_catalog/bindings/document.lm2#L77880):**

  ```lm2
  document\netcdf\netcdf\nc_inq_format_extended(input_ncid input_formatp input_modep)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dfile.c:1612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=en#line-1612)

  Source: [dfile.c:1585](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L1585) · [netcdf.h:1091](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1091)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_e8920bac6d220f01).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_libvers`](../../docs/core_catalog/bindings/document.lm2#L78642)

  Return the library version.

  **Result:** short string that contains the version information for the
  library.

  **Call shape [`nc_inq_libvers`](../../docs/core_catalog/bindings/document.lm2#L78642):**

  ```lm2
  document\netcdf\netcdf\nc_inq_libvers()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [derror.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fderror.c&lang=en#line-27)

  Source: [derror.c:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/derror.c#L20) · [netcdf.h:620](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L620)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_9a20060c44cb1494).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_natts`](../../docs/core_catalog/bindings/document.lm2#L77762)

  nc_inq_natts_example Example

  **Result:** ::NC_NOERR no error.
  ::NC_EBADID bad ncid.
  ::NC_EBADGRPID bad group ID.

  **Upstream example:**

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

  **Call shape [`nc_inq_natts`](../../docs/core_catalog/bindings/document.lm2#L77762):**

  ```lm2
  document\netcdf\netcdf\nc_inq_natts(input_ncid input_nattsp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dattinq.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattinq.c&lang=en#line-300)

  Source: [dattinq.c:263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattinq.c#L263) · [netcdf.h:1078](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1078)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_1f5b04e95649ad17).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_ncid`](../../docs/core_catalog/bindings/document.lm2#L71552)

  Given an ncid and group name (NULL gets root group), return locid.

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Bad ncid.
  ::NC_ENOTNC4 Not a netCDF-4 file.
  ::NC_ENOGRP Group not found.

  **Call shape [`nc_inq_ncid`](../../docs/core_catalog/bindings/document.lm2#L71552):**

  ```lm2
  document\netcdf\netcdf\nc_inq_ncid(input_ncid input_name input_grp_ncid)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dgroup.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdgroup.c&lang=en#line-58)

  Source: [dgroup.c:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dgroup.c#L46) · [netcdf.h:666](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L666)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_abfc6c2d0476f6b6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_ndims`](../../docs/core_catalog/bindings/document.lm2#L77776)

  Find the number of dimensions.

  **Result:** ::NC_NOERR  No error.
  ::NC_EBADID Not a valid ID.

  **Call shape [`nc_inq_ndims`](../../docs/core_catalog/bindings/document.lm2#L77776):**

  ```lm2
  document\netcdf\netcdf\nc_inq_ndims(input_ncid input_ndimsp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ddim.c:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fddim.c&lang=en#line-317)

  Source: [ddim.c:294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ddim.c#L294) · [netcdf.h:1072](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1072)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_ce1e2b60932617d0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_nvars`](../../docs/core_catalog/bindings/document.lm2#L77789)

  Learn the number of variables in a file or group.

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Bad ncid.

  **Call shape [`nc_inq_nvars`](../../docs/core_catalog/bindings/document.lm2#L77789):**

  ```lm2
  document\netcdf\netcdf\nc_inq_nvars(input_ncid input_nvarsp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dfile.c:1684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=en#line-1684)

  Source: [dfile.c:1673](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L1673) · [netcdf.h:1075](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1075)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_39d1e2b9b731cc3e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_user_format`](../../docs/core_catalog/bindings/document.lm2#L78063)

  Inquire about user-defined format.

  **Result:** ::NC_NOERR No error.
  ::NC_EINVAL Invalid input.

  **Call shape [`nc_inq_user_format`](../../docs/core_catalog/bindings/document.lm2#L78063):**

  ```lm2
  document\netcdf\netcdf\nc_inq_user_format(input_mode_flag input_dispatch_table input_magic_number)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dfile.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=en#line-216)

  Source: [dfile.c:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L203) · [netcdf.h:630](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L630)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_d24db48542007b5d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncinquire`](../../docs/core_catalog/bindings/document.lm2#L78028)

  **Result:** 0 for success, -1 for failure.

  **Call shape [`ncinquire`](../../docs/core_catalog/bindings/document.lm2#L78028):**

  ```lm2
  document\netcdf\netcdf\ncinquire(input_ncid input_ndimsp input_nvarsp input_nattsp input_unlimdimp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dv2i.c:635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=en#line-635)

  Source: [dv2i.c:618](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L618) · [netcdf.h:2066](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2066)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_02c910be073afcca).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncrecinq`](../../docs/core_catalog/bindings/document.lm2#L78045)

  **Result:** oldmode for success or -1 for failure.

  **Call shape [`ncrecinq`](../../docs/core_catalog/bindings/document.lm2#L78045):**

  ```lm2
  document\netcdf\netcdf\ncrecinq(input_ncid input_nrecvarsp input_recvaridsp input_recsizesp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dv2i.c:1666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=en#line-1666)

  Source: [dv2i.c:1651](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L1651) · [netcdf.h:2148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2148)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_8d3813c95704c0f5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncvarinq`](../../docs/core_catalog/bindings/document.lm2#L76017)

  **Result:** varid or -1 for failure.

  **Call shape [`ncvarinq`](../../docs/core_catalog/bindings/document.lm2#L76017):**

  ```lm2
  document\netcdf\netcdf\ncvarinq(input_ncid input_varid input_name input_xtypep input_ndimsp input_dimidsp input_nattsp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dv2i.c:920](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=en#line-920)

  Source: [dv2i.c:902](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L902) · [netcdf.h:2111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2111)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_bd9405dc21467ce6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

### Initialization, settings and diagnostics

| Arguments | Meaning and use |
| --- | --- |
| `key` | An object/attribute name or file path. For inq operations, a name is either a lookup key or a returned value as defined by the method signature. |
| `key`, `value`, `new_level`, `ncerr`, `format`, `old_formatp`, `mode_flag`, `dispatch_table` | A runtime setting, log level or error code; user-format registration supplies mode, dispatch table and identifying initial bytes. |

- [`document\netcdf\nc_def_user_format`](../../docs/core_catalog/bindings/document.lm2#L77648)

  Add handling of user-defined format.

  **Result:** ::NC_NOERR No error.
  ::NC_EINVAL Invalid input.

  **Call shape [`nc_def_user_format`](../../docs/core_catalog/bindings/document.lm2#L77648):**

  ```lm2
  document\netcdf\netcdf\nc_def_user_format(input_mode_flag input_dispatch_table input_magic_number)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dfile.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=en#line-166)

  Source: [dfile.c:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L136) · [netcdf.h:627](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L627)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_4419b7bcba0a89ef).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_finalize`](../../docs/core_catalog/bindings/document.lm2#L78653)

  This function may be called to force the library to cleanup global memory so that memory checkers will not report errors. It is not required, however.

  **Result:** ::NC_NOERR No error.
  ::NC_EXXX An error occurred during finalization.

  **Call shape [`nc_finalize`](../../docs/core_catalog/bindings/document.lm2#L78653):**

  ```lm2
  document\netcdf\netcdf\nc_finalize()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [nc_initialize.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Fliblib%2Fnc_initialize.c&lang=en#line-170)

  Source: [nc_initialize.c:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/liblib/nc_initialize.c#L150) · [netcdf.h:2161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2161)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_bcea38f8f8aa2765).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_initialize`](../../docs/core_catalog/bindings/document.lm2#L78659)

  This function may be called to force the library to initialize itself. It is not required, however.

  **Call shape [`nc_initialize`](../../docs/core_catalog/bindings/document.lm2#L78659):**

  ```lm2
  document\netcdf\netcdf\nc_initialize()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [nc_initialize.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Fliblib%2Fnc_initialize.c&lang=en#line-102)

  Source: [netcdf.h:2156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2156) · [netcdf.h:2159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2159)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_c0231d51edf9740a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_rc_get`](../../docs/core_catalog/bindings/document.lm2#L70282)

  Get the value corresponding to key | return NULL; caller frees result

  **Result:** value matching the key -- caller frees
  NULL if no entry of the form key=value exists

  **Call shape [`nc_rc_get`](../../docs/core_catalog/bindings/document.lm2#L70282):**

  ```lm2
  document\netcdf\netcdf\nc_rc_get(input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [drc.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdrc.c&lang=en#line-80)

  Source: [drc.c:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/drc.c#L67) · [netcdf.h:2169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2169)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_d543c83e660c4612).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_rc_set`](../../docs/core_catalog/bindings/document.lm2#L70295)

  Set/overwrite the value corresponding to key

  **Result:** NC_NOERR if success
  NC_EINVAL if fail

  **Call shape [`nc_rc_set`](../../docs/core_catalog/bindings/document.lm2#L70295):**

  ```lm2
  document\netcdf\netcdf\nc_rc_set(input_key input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [drc.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdrc.c&lang=en#line-106)

  Source: [drc.c:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/drc.c#L96) · [netcdf.h:2172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2172)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_6f80f1824e2da9bf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_set_default_format`](../../docs/core_catalog/bindings/document.lm2#L77734)

  Set the default nc_create format to NC_FORMAT_CLASSIC, NC_FORMAT_64BIT, NC_FORMAT_CDF5, NC_FORMAT_NETCDF4, or NC_FORMAT_NETCDF4_CLASSIC

  **Call shape [`nc_set_default_format`](../../docs/core_catalog/bindings/document.lm2#L77734):**

  ```lm2
  document\netcdf\netcdf\nc_set_default_format(input_format input_old_formatp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [nc.c:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fnc.c&lang=en#line-120) · [nc3internal.c:1124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibsrc%2Fnc3internal.c&lang=en#line-1124)

  Source: [netcdf.h:1025](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1025) · [netcdf.h:1028](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1028)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_e6289c52e78f81f8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_set_log_level`](../../docs/core_catalog/bindings/document.lm2#L70707)

  Set the log level. 0 shows only errors, 1 only major messages, etc., to 5, which shows way too much information.

  **Result:** ::NC_NOERR No error.

  **Call shape [`nc_set_log_level`](../../docs/core_catalog/bindings/document.lm2#L70707):**

  ```lm2
  document\netcdf\netcdf\nc_set_log_level(input_new_level)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nc4internal.c:1816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibsrc4%2Fnc4internal.c&lang=en#line-1816)

  Source: [nc4internal.c:1802](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libsrc4/nc4internal.c#L1802) · [netcdf.h:1944](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1944)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_f1e5f414577b454d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_strerror`](../../docs/core_catalog/bindings/document.lm2#L70398)

  Given an error number, return an error message.

  **Result:** short string containing error message.

  Here is an example of a simple error handling function that uses
  nc_strerror() to print the error message corresponding to the netCDF
  error status returned from any netCDF function call and then exit:

  **Upstream example:**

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

  **Call shape [`nc_strerror`](../../docs/core_catalog/bindings/document.lm2#L70398):**

  ```lm2
  document\netcdf\netcdf\nc_strerror(input_ncerr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [tst_h_mem.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Fh5_test%2Ftst_h_mem.c&lang=en#line-20) · [derror.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fderror.c&lang=en#line-87)

  Source: [derror.c:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/derror.c#L61) · [netcdf.h:623](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L623)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_9c6330ec89bf90b7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\util_initialize`](../../docs/core_catalog/bindings/document.lm2#L78690)

  **Call shape [`util_initialize`](../../docs/core_catalog/bindings/document.lm2#L78690):**

  ```lm2
  document\netcdf\netcdf\util_initialize()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **Implementation in header:** [netcdf_vutils.h:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=en#line-419)

  Source: [netcdf_vutils.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L34)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_ff5310808baab0d2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

[All operator groups](../operators.en.md) · [Multidimensional scientific data](document-netcdf.en.md)
