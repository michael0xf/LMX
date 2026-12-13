# Opening, creation and closing

Opening, creation and closing — the netCDF and PnetCDF libraries.

[All operator groups](../operators.en.md) · [Multidimensional scientific data](document-netcdf.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\netcdf`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| netCDF | [Help](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lm2) · [Example](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L70224) | Reading and writing scientific arrays, dimensions, variables and metadata. |
| PnetCDF | [Help](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.help.lm2) · [Example](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L79809) | Parallel NetCDF exposes scientific-array metadata and I/O through MPI-aware file handles. |

<a id="purpose-files"></a>
## Opening, creation and closing

Creation selects file format and mode. Define dimensions, types and variables in define mode, then transfer data; sync flushes changes and close ends use of the handle.

### Opening, creating and closing

| Arguments | Meaning and use |
| --- | --- |
| `ncid`, `hid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `path`, `filename` | An object/attribute name or file path. For inq operations, a name is either a lookup key or a returned value as defined by the method signature. |
| `ncidp`, `mode`, `cmode`, `chunksizehintp`, `initialsz`, `initialsize`, `memory`, `size` | Create/open mode and file-ID result storage; memory plus size supplies an in-memory source. Parallel opening takes MPI comm and info. |

- [`document\netcdf\NC_RO_create`](../../docs/core_catalog/bindings/document.lm2#L71088)

  Read-only dispatch layers can use these functions to return NC_EPERM to all attempts to modify a file.

  **Result:** ::NC_EPERM Cannot create files.

  **Call shape [`NC_RO_create`](../../docs/core_catalog/bindings/document.lm2#L71088):**

  ```lm2
  document\netcdf\netcdf\NC_RO_create(input_path input_cmode input_initialsz input_basepe input_chunksizehintp input_parameters input_arg7 input_arg8)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Not allowed for read-only access.

  </details>

  **C implementation:** [dreadonly.c:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdreadonly.c&lang=en#line-254)

  Source: [dreadonly.c:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdreadonly.c&lang=en#line-237) · [netcdf_dispatch.h.in:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=en#line-161) · [LMX adapter: document.lm2:71067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-71067)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_76348b0f03daed75).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\cdl_hdr_close`](../../docs/core_catalog/bindings/document.lm2#L79883)

  **Call shape [`cdl_hdr_close`](../../docs/core_catalog/bindings/document.lm2#L79883):**

  ```lm2
  document\netcdf\pnetcdf\cdl_hdr_close(input_hid)
  ```

  **C implementation:** [cdl_header_parser.c:659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fcdl_header_parser.c&lang=en#line-659)

  Source: [pnetcdf.h.in:4581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-4581) · [LMX adapter: document.lm2:79878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-79878) · [cdl_header_parser.c:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fcdl_header_parser.c&lang=en#line-680)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_1a5f665a92754bc1).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\cdl_hdr_open`](../../docs/core_catalog/bindings/document.lm2#L80023)

  Prototypes for CDF file header parser APIs

  **Call shape [`cdl_hdr_open`](../../docs/core_catalog/bindings/document.lm2#L80023):**

  ```lm2
  document\netcdf\pnetcdf\cdl_hdr_open(input_filename input_hid)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Reads a CDL header file, parses it, and stores the metadata in an internal
  buffer. Returns an ID for future inquiry APIs to retrieve the metadata.

  </details>

  **C implementation:** [cdl_header_parser.c:683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fcdl_header_parser.c&lang=en#line-683)

  Source: [cdl_header_parser.c:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fcdl_header_parser.c&lang=en#line-680) · [pnetcdf.h.in:4576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-4576) · [LMX adapter: document.lm2:80015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80015)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_56867f82b2eaafe5).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\nc__create`](../../docs/core_catalog/bindings/document.lm2#L71191)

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

  **Call shape [`nc__create`](../../docs/core_catalog/bindings/document.lm2#L71191):**

  ```lm2
  document\netcdf\netcdf\nc__create(input_path input_cmode input_initialsz input_chunksizehintp input_ncidp)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Like nc_create(), this function creates a netCDF file.

  note: This function uses the same return codes as the nc_create()
  function.

  </details>

  **C implementation:** [dfile.c:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=en#line-500)

  Source: [dfile.c:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=en#line-433) · [netcdf.h:649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-649) · [LMX adapter: document.lm2:71161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-71161)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_3f15c36ca4a938b3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc__create_mp`](../../docs/core_catalog/bindings/document.lm2#L71112)

  The following functions were written to accommodate the old Cray systems. Modern HPC systems do not use these functions any more, but use the nc_open_par()/nc_create_par() functions instead. These functions are retained for backward compatibibility. These functions work as advertised, but you can only use "processor element" 0.

  **Result:** ::NC_NOERR No error.

  **Call shape [`nc__create_mp`](../../docs/core_catalog/bindings/document.lm2#L71112):**

  ```lm2
  document\netcdf\netcdf\nc__create_mp(input_path input_cmode input_initialsz input_basepe input_chunksizehintp input_ncidp)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Create a file with special (deprecated) Cray settings.

  deprecated: This function was used in the old days with the Cray at
  NCAR. The Cray is long gone, and this call is supported only for
  backward compatibility. Use nc_create() instead.

  </details>

  **C implementation:** [dfile.c:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=en#line-573)

  Source: [dfile.c:553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=en#line-553) · [netcdf.h:1963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1963) · [LMX adapter: document.lm2:71093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-71093)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_eaf33541d77a35cb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc__open`](../../docs/core_catalog/bindings/document.lm2#L71062)

  **Result:** ::NC_NOERR No error.

  ::NC_ENOMEM Out of memory.

  ::NC_EHDFERR HDF5 error. (NetCDF-4 files only.)

  ::NC_EDIMMETA Error in netCDF-4 dimension metadata. (NetCDF-4
  files only.)

  **Call shape [`nc__open`](../../docs/core_catalog/bindings/document.lm2#L71062):**

  ```lm2
  document\netcdf\netcdf\nc__open(input_path input_mode input_chunksizehintp input_ncidp)
  ```

  **C implementation:** [dfile.c:751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=en#line-751)

  Source: [dfile.c:699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=en#line-699) · [netcdf.h:656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-656) · [LMX adapter: document.lm2:71038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-71038)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_99ad0d15b4ed6f15).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc__open_mp`](../../docs/core_catalog/bindings/document.lm2#L70911)

  Open a netCDF file with extra parameters for Cray.

  **Result:** ::NC_NOERR

  **Call shape [`nc__open_mp`](../../docs/core_catalog/bindings/document.lm2#L70911):**

  ```lm2
  document\netcdf\netcdf\nc__open_mp(input_path input_mode input_basepe input_chunksizehintp input_ncidp)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: This function was used in the old days with the Cray at
  NCAR. The Cray is long gone, and this call is supported only for
  backward compatibility. Use nc_open() instead.

  </details>

  **C implementation:** [dfile.c:904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=en#line-904)

  Source: [dfile.c:885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=en#line-885) · [netcdf.h:1977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1977) · [LMX adapter: document.lm2:70896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70896)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_362da34bf8e407c2).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_abort`](../../docs/core_catalog/bindings/document.lm2#L70435)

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

  **Call shape [`nc_abort`](../../docs/core_catalog/bindings/document.lm2#L70435):**

  ```lm2
  document\netcdf\netcdf\nc_abort(input_ncid)
  ```

  **C implementation:** [dfile.c:1277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=en#line-1277)

  Source: [dfile.c:1233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=en#line-1233) · [netcdf.h:1063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1063) · [LMX adapter: document.lm2:70414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70414)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_ec7e4b862b136104).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_close`](../../docs/core_catalog/bindings/document.lm2#L70443)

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

  **Call shape [`nc_close`](../../docs/core_catalog/bindings/document.lm2#L70443):**

  ```lm2
  document\netcdf\netcdf\nc_close(input_ncid)
  ```

  **C implementation:** [dfile.c:1330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=en#line-1330)

  Source: [dfile.c:1289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=en#line-1289) · [netcdf.h:1066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1066) · [LMX adapter: document.lm2:70414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70414)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_f1bbc81e42c605ea).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_create`](../../docs/core_catalog/bindings/document.lm2#L70985)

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

  **Call shape [`nc_create`](../../docs/core_catalog/bindings/document.lm2#L70985):**

  ```lm2
  document\netcdf\netcdf\nc_create(input_path input_cmode input_ncidp)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: When creating a netCDF-4 file HDF5 error reporting is turned
  off, if it is on. This doesn't stop the HDF5 error stack from
  recording the errors, it simply stops their display to the user
  through stderr.

  <h1>Examples</h1>

  In this example we create a netCDF dataset named foo.nc; we want the
  dataset to be created in the current directory only if a dataset with
  that name does not already exist:

  In this example we create a netCDF dataset named foo_large.nc. It will
  be in the 64-bit offset format.

  In this example we create a netCDF dataset named foo_HDF5.nc. It will
  be in the HDF5 format.

  In this example we create a netCDF dataset named
  foo_HDF5_classic.nc. It will be in the HDF5 format, but will not allow
  the use of any netCDF-4 advanced features. That is, it will conform to
  the classic netCDF-3 data model.

  In this example we create an in-memory netCDF classic dataset named
  diskless.nc whose content will be lost when nc_close() is called.

  In this example we create a in-memory netCDF classic dataset named
  diskless.nc and specify that it should be made persistent
  in a file named diskless.nc when nc_close() is called.

  A variant of nc_create(), nc__create() (note the double underscore) allows
  users to specify two tuning parameters for the file that it is
  creating.

  </details>

  **C implementation:** [dfile.c:428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=en#line-428)

  Source: [dfile.c:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=en#line-234) · [netcdf.h:653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-653) · [LMX adapter: document.lm2:70938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70938)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_1e904b975530482c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_create_mem`](../../docs/core_catalog/bindings/document.lm2#L71156)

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

  **Call shape [`nc_create_mem`](../../docs/core_catalog/bindings/document.lm2#L71156):**

  ```lm2
  document\netcdf\netcdf\nc_create_mem(input_path input_mode input_initialsize input_ncidp)
  ```

  **C implementation:** [dfile.c:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=en#line-546)

  Source: [dfile.c:507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=en#line-507) · [netcdf_mem.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_mem.h&lang=en#line-36) · [LMX adapter: document.lm2:71141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-71141)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_8a6d7bbdb15dd32f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_delete`](../../docs/core_catalog/bindings/document.lm2#L70327)

  Delete a file.

  **Call shape [`nc_delete`](../../docs/core_catalog/bindings/document.lm2#L70327):**

  ```lm2
  document\netcdf\netcdf\nc_delete(input_path)
  ```

  **C implementation:** [nc3internal.c:1687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibsrc%2Fnc3internal.c&lang=en#line-1687)

  Source: [netcdf.h:1959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1959) · [LMX adapter: document.lm2:70321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70321) · [netcdf.h:1961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1961) · [LMX adapter: document.lm2:70321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70321)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_86c302af97ea08fa).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_delete_mp`](../../docs/core_catalog/bindings/document.lm2#L70763)

  This is an obsolete form of nc_delete(), supported for backwards compatibility.

  **Result:** ::NC_NOERR No error.
  ::NC_EIO Couldn't delete file.
  ::NC_EINVAL Invaliod basepe. Must be 0.

  **Call shape [`nc_delete_mp`](../../docs/core_catalog/bindings/document.lm2#L70763):**

  ```lm2
  document\netcdf\netcdf\nc_delete_mp(input_path input_basepe)
  ```

  **C implementation:** [nc3internal.c:1661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibsrc%2Fnc3internal.c&lang=en#line-1661)

  Source: [nc3internal.c:1648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibsrc%2Fnc3internal.c&lang=en#line-1648) · [netcdf.h:1981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1981) · [LMX adapter: document.lm2:70754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70754)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_5ca74d61fabe8e7b).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_open`](../../docs/core_catalog/bindings/document.lm2#L71033)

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

  **Call shape [`nc_open`](../../docs/core_catalog/bindings/document.lm2#L71033):**

  ```lm2
  document\netcdf\netcdf\nc_open(input_path input_mode input_ncidp)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function opens an existing netCDF dataset for access. It
  determines the underlying file format automatically. Use the same
  call to open a netCDF classic or netCDF-4 file.

  note: When opening a netCDF-4 file HDF5 error reporting is turned
  off, if it is on. This doesn't stop the HDF5 error stack from
  recording the errors, it simply stops their display to the user
  through stderr.

  nc_open()returns the value NC_NOERR if no errors
  occurred. Otherwise, the returned status indicates an
  error. Possible causes of errors include:

  Note that nc_open(path,omode,ncidp) is equivalent to the invocation
  of nc__open(path,omode,NC_SIZEHINT_DEFAULT,NULL,ncidp).

  </details>

  **C implementation:** [dfile.c:694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=en#line-694)

  Source: [dfile.c:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=en#line-580) · [netcdf.h:660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-660) · [LMX adapter: document.lm2:70989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70989)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_64d4f869fd1f1cf2).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_open_mem`](../../docs/core_catalog/bindings/document.lm2#L71136)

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

  **Call shape [`nc_open_mem`](../../docs/core_catalog/bindings/document.lm2#L71136):**

  ```lm2
  document\netcdf\netcdf\nc_open_mem(input_path input_mode input_size input_memory input_ncidp)
  ```

  **C implementation:** [dfile.c:806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=en#line-806)

  Source: [dfile.c:760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=en#line-760) · [netcdf_mem.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_mem.h&lang=en#line-33) · [LMX adapter: document.lm2:71117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-71117)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_20de77c96a571ac0).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncabort`](../../docs/core_catalog/bindings/document.lm2#L70480)

  **Result:** 0 for success, -1 for failure.

  **Call shape [`ncabort`](../../docs/core_catalog/bindings/document.lm2#L70480):**

  ```lm2
  document\netcdf\netcdf\ncabort(input_ncid)
  ```

  <a id="worked-capi_b335966267a3c2e3"></a>
  **LMX example · `ncabort`**

  Check whether `ncabort` succeeded.

  ```lm2
  int: status := document\netcdf\netcdf\ncabort(ncid)
  int: succeeded := status = 0
  ```

  Success gives 1. On failure `status` retains the original diagnostic code.

  **C implementation:** [dv2i.c:700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=en#line-700)

  Source: [dv2i.c:689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=en#line-689) · [netcdf.h:2060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-2060) · [LMX adapter: document.lm2:70414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70414)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_b335966267a3c2e3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncclose`](../../docs/core_catalog/bindings/document.lm2#L70486)

  **Result:** 0 for success, -1 for failure.

  **Call shape [`ncclose`](../../docs/core_catalog/bindings/document.lm2#L70486):**

  ```lm2
  document\netcdf\netcdf\ncclose(input_ncid)
  ```

  **C implementation:** [dv2i.c:606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=en#line-606)

  Source: [dv2i.c:594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=en#line-594) · [netcdf.h:2063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-2063) · [LMX adapter: document.lm2:70414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70414)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_a8ca283c58604453).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nccreate`](../../docs/core_catalog/bindings/document.lm2#L70775)

  **Result:** the ncid of the created file.

  **Call shape [`nccreate`](../../docs/core_catalog/bindings/document.lm2#L70775):**

  ```lm2
  document\netcdf\netcdf\nccreate(input_path input_cmode)
  ```

  **C implementation:** [dv2i.c:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=en#line-511)

  Source: [dv2i.c:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=en#line-498) · [netcdf.h:2042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-2042) · [LMX adapter: document.lm2:70767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70767)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_ab9dd7cc6b30b010).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncopen`](../../docs/core_catalog/bindings/document.lm2#L70787)

  **Result:** the ncid of the created file.

  **Call shape [`ncopen`](../../docs/core_catalog/bindings/document.lm2#L70787):**

  ```lm2
  document\netcdf\netcdf\ncopen(input_path input_mode)
  ```

  **C implementation:** [dv2i.c:536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=en#line-536)

  Source: [dv2i.c:523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=en#line-523) · [netcdf.h:2045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-2045) · [LMX adapter: document.lm2:70779](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70779)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_20b4cd0583b3b357).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

### Definition mode, fill and synchronization

| Arguments | Meaning and use |
| --- | --- |
| `ncid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `fillmode`, `old_modep`, `h_minfree`, `v_align`, `v_minfree`, `r_align` | Fill mode and its previous value; enddef settings reserve header/data space and align variable/record placement. |

- [`document\netcdf\NC_RO__enddef`](../../docs/core_catalog/bindings/document.lm2#L78252)

  Not allowed for read-only access.

  **Result:** ::NC_EPERM Not allowed.

  **Call shape [`NC_RO__enddef`](../../docs/core_catalog/bindings/document.lm2#L78252):**

  ```lm2
  document\netcdf\netcdf\NC_RO__enddef(input_ncid input_h_minfree input_v_align input_v_minfree input_r_align)
  ```

  **C implementation:** [dreadonly.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdreadonly.c&lang=en#line-217)

  Source: [dreadonly.c:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdreadonly.c&lang=en#line-204) · [netcdf_dispatch.h.in:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=en#line-167) · [LMX adapter: document.lm2:78237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-78237)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_9d3ee5b5091df00f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\NC_RO_redef`](../../docs/core_catalog/bindings/document.lm2#L70421)

  Not allowed for read-only access.

  **Result:** ::NC_EPERM Not allowed.

  **Call shape [`NC_RO_redef`](../../docs/core_catalog/bindings/document.lm2#L70421):**

  ```lm2
  document\netcdf\netcdf\NC_RO_redef(input_ncid)
  ```

  **C implementation:** [dreadonly.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdreadonly.c&lang=en#line-199)

  Source: [dreadonly.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdreadonly.c&lang=en#line-190) · [netcdf_dispatch.h.in:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=en#line-166) · [LMX adapter: document.lm2:70414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70414)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_9a52372ebf3f8af0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\NC_RO_set_fill`](../../docs/core_catalog/bindings/document.lm2#L76102)

  Not allowed for read-only access.

  **Result:** ::NC_EPERM Not allowed.

  **Call shape [`NC_RO_set_fill`](../../docs/core_catalog/bindings/document.lm2#L76102):**

  ```lm2
  document\netcdf\netcdf\NC_RO_set_fill(input_ncid input_fillmode input_old_modep)
  ```

  **C implementation:** [dreadonly.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdreadonly.c&lang=en#line-185)

  Source: [dreadonly.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdreadonly.c&lang=en#line-174) · [netcdf_dispatch.h.in:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=en#line-184) · [LMX adapter: document.lm2:76091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-76091)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_358e8a32148ae5e7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\NC_RO_sync`](../../docs/core_catalog/bindings/document.lm2#L70428)

  Not allowed for read-only access.

  **Result:** ::NC_EPERM Not allowed.

  **Call shape [`NC_RO_sync`](../../docs/core_catalog/bindings/document.lm2#L70428):**

  ```lm2
  document\netcdf\netcdf\NC_RO_sync(input_ncid)
  ```

  <a id="worked-capi_887618405f44f786"></a>
  **LMX example · `NC_RO_sync`**

  Compare the result of `NC_RO_sync` with a reference value `expected` of the same type.

  ```lm2
  int: observed := document\netcdf\netcdf\NC_RO_sync(ncid)
  int: matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [dreadonly.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdreadonly.c&lang=en#line-232)

  Source: [dreadonly.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdreadonly.c&lang=en#line-223) · [netcdf_dispatch.h.in:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=en#line-169) · [LMX adapter: document.lm2:70414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70414)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_887618405f44f786).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc__enddef`](../../docs/core_catalog/bindings/document.lm2#L78264)

  Is this ever used? Convert to parameter form

  **Result:** ::NC_NOERR No error.

  ::NC_EBADID Invalid ncid passed.

  **Upstream example:**

  ```c
      nc_enddef(ncid);
  ```

  **Call shape [`nc__enddef`](../../docs/core_catalog/bindings/document.lm2#L78264):**

  ```lm2
  document\netcdf\netcdf\nc__enddef(input_ncid input_h_minfree input_v_align input_v_minfree input_r_align)
  ```

  **C implementation:** [dfile.c:1148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=en#line-1148)

  Source: [dfile.c:1066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=en#line-1066) · [netcdf.h:1051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1051) · [LMX adapter: document.lm2:78237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-78237)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_6c066dc0d275b99a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_enddef`](../../docs/core_catalog/bindings/document.lm2#L70452)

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

  **Call shape [`nc_enddef`](../../docs/core_catalog/bindings/document.lm2#L70452):**

  ```lm2
  document\netcdf\netcdf\nc_enddef(input_ncid)
  ```

  **C implementation:** [dfile.c:1057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=en#line-1057)

  Source: [dfile.c:1001](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=en#line-1001) · [netcdf.h:1057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1057) · [LMX adapter: document.lm2:70414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70414)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_b14bd5db968bd059).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_redef`](../../docs/core_catalog/bindings/document.lm2#L70461)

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

  **Call shape [`nc_redef`](../../docs/core_catalog/bindings/document.lm2#L70461):**

  ```lm2
  document\netcdf\netcdf\nc_redef(input_ncid)
  ```

  **C implementation:** [dfile.c:993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=en#line-993)

  Source: [dfile.c:944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=en#line-944) · [netcdf.h:1049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1049) · [LMX adapter: document.lm2:70414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70414)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_c6b88487eb0d176d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_set_fill`](../../docs/core_catalog/bindings/document.lm2#L76115)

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

  **Call shape [`nc_set_fill`](../../docs/core_catalog/bindings/document.lm2#L76115):**

  ```lm2
  document\netcdf\netcdf\nc_set_fill(input_ncid input_fillmode input_old_modep)
  ```

  **C implementation:** [dfile.c:1504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=en#line-1504)

  Source: [dfile.c:1405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=en#line-1405) · [netcdf.h:1021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1021) · [LMX adapter: document.lm2:76091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-76091)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_575abd1be018824e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_sync`](../../docs/core_catalog/bindings/document.lm2#L70474)

  **Result:** ::NC_NOERR No error.

  ::NC_EBADID Invalid ncid passed.

  **Call shape [`nc_sync`](../../docs/core_catalog/bindings/document.lm2#L70474):**

  ```lm2
  document\netcdf\netcdf\nc_sync(input_ncid)
  ```

  **C implementation:** [dfile.c:1225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=en#line-1225)

  Source: [dfile.c:1157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=en#line-1157) · [netcdf.h:1060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1060) · [LMX adapter: document.lm2:70414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70414)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_af9b767d51e2f314).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncendef`](../../docs/core_catalog/bindings/document.lm2#L70492)

  **Result:** 0 for success, -1 for failure.

  **Call shape [`ncendef`](../../docs/core_catalog/bindings/document.lm2#L70492):**

  ```lm2
  document\netcdf\netcdf\ncendef(input_ncid)
  ```

  **C implementation:** [dv2i.c:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=en#line-583)

  Source: [dv2i.c:571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=en#line-571) · [netcdf.h:2054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-2054) · [LMX adapter: document.lm2:70414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70414)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_6b48f5eeb584e14c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncredef`](../../docs/core_catalog/bindings/document.lm2#L70498)

  **Result:** 0 for success, -1 for failure.

  **Call shape [`ncredef`](../../docs/core_catalog/bindings/document.lm2#L70498):**

  ```lm2
  document\netcdf\netcdf\ncredef(input_ncid)
  ```

  **C implementation:** [dv2i.c:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=en#line-560)

  Source: [dv2i.c:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=en#line-548) · [netcdf.h:2051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-2051) · [LMX adapter: document.lm2:70414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70414)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_118e895dd40cf210).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncsetfill`](../../docs/core_catalog/bindings/document.lm2#L70516)

  **Result:** oldmode for success or -1 for failure.

  **Call shape [`ncsetfill`](../../docs/core_catalog/bindings/document.lm2#L70516):**

  ```lm2
  document\netcdf\netcdf\ncsetfill(input_ncid input_fillmode)
  ```

  **C implementation:** [dv2i.c:1636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=en#line-1636)

  Source: [dv2i.c:1623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=en#line-1623) · [netcdf.h:2048](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-2048) · [LMX adapter: document.lm2:70508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70508)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_b1bc7d42896f665e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncsync`](../../docs/core_catalog/bindings/document.lm2#L70504)

  **Result:** 0 for success, -1 for failure.

  **Call shape [`ncsync`](../../docs/core_catalog/bindings/document.lm2#L70504):**

  ```lm2
  document\netcdf\netcdf\ncsync(input_ncid)
  ```

  **C implementation:** [dv2i.c:677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=en#line-677)

  Source: [dv2i.c:665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=en#line-665) · [netcdf.h:2057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-2057) · [LMX adapter: document.lm2:70414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70414)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_c0e9b3ce4e55df32).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

### File and variable information

| Arguments | Meaning and use |
| --- | --- |
| `ncid`, `hid`, `varid`, `grp_ncid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `name` | An object/attribute name or file path. For inq operations, a name is either a lookup key or a returned value as defined by the method signature. |
| `xtypep` | The stored/transferred value’s type. Arguments ending in p return a type ID where the method creates or queries one. |
| `ndimsp`, `nattsp`, `nvarsp`, `formatp`, `unlimdimidp`, `modep`, `xtypep`, `dimidsp` | File/variable information outputs: dimension, variable and attribute counts, format, type and dimension list. |

- [`document\netcdf\NC_NOTNC4_inq_ncid`](../../docs/core_catalog/bindings/document.lm2#L71516)

  Not implemented for a dispatch table.

  **Result:** ::NC_ENOTNC4 Not implemented for a dispatch table.

  **Call shape [`NC_NOTNC4_inq_ncid`](../../docs/core_catalog/bindings/document.lm2#L71516):**

  ```lm2
  document\netcdf\netcdf\NC_NOTNC4_inq_ncid(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [dnotnc4.c:576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-576)

  Source: [dnotnc4.c:565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-565) · [netcdf_dispatch.h.in:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=en#line-221) · [LMX adapter: document.lm2:71487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-71487)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_2cc33b6dc1943f53).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\cdl_hdr_inq_format`](../../docs/core_catalog/bindings/document.lm2#L96278)

  Returns the format ID of an opened CDL header file ID. 1: classic CDF-1 format 2: classic CDF-2 format 5: classic CDF-5 format

  **Call shape [`cdl_hdr_inq_format`](../../docs/core_catalog/bindings/document.lm2#L96278):**

  ```lm2
  document\netcdf\pnetcdf\cdl_hdr_inq_format(input_hid input_format)
  ```

  **C implementation:** [cdl_header_parser.c:792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fcdl_header_parser.c&lang=en#line-792)

  Source: [cdl_header_parser.c:787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fcdl_header_parser.c&lang=en#line-787) · [pnetcdf.h.in:4584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-4584) · [LMX adapter: document.lm2:96269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-96269)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_bc3cdc8305814780).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\cdl_hdr_inq_nattrs`](../../docs/core_catalog/bindings/document.lm2#L90515)

  Returns the number of attributes of a given variable, specified by its ID, 'varid'.

  **Call shape [`cdl_hdr_inq_nattrs`](../../docs/core_catalog/bindings/document.lm2#L90515):**

  ```lm2
  document\netcdf\pnetcdf\cdl_hdr_inq_nattrs(input_hid input_varid input_nattrs)
  ```

  **C implementation:** [cdl_header_parser.c:861](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fcdl_header_parser.c&lang=en#line-861)

  Source: [cdl_header_parser.c:858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fcdl_header_parser.c&lang=en#line-858) · [pnetcdf.h.in:4600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-4600) · [LMX adapter: document.lm2:90505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-90505)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_6b4cbbce4d953263).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\cdl_hdr_inq_ndims`](../../docs/core_catalog/bindings/document.lm2#L96290)

  Returns the number of dimensions defined in the CDL header file.

  **Call shape [`cdl_hdr_inq_ndims`](../../docs/core_catalog/bindings/document.lm2#L96290):**

  ```lm2
  document\netcdf\pnetcdf\cdl_hdr_inq_ndims(input_hid input_ndims)
  ```

  **C implementation:** [cdl_header_parser.c:812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fcdl_header_parser.c&lang=en#line-812)

  Source: [cdl_header_parser.c:811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fcdl_header_parser.c&lang=en#line-811) · [pnetcdf.h.in:4587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-4587) · [LMX adapter: document.lm2:96282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-96282)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_7541e6cdf6b0aa6e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\cdl_hdr_inq_nvars`](../../docs/core_catalog/bindings/document.lm2#L96302)

  Returns the number of variables defined in the CDL file, specified by its header ID, 'hid'.

  **Call shape [`cdl_hdr_inq_nvars`](../../docs/core_catalog/bindings/document.lm2#L96302):**

  ```lm2
  document\netcdf\pnetcdf\cdl_hdr_inq_nvars(input_hid input_nvars)
  ```

  **C implementation:** [cdl_header_parser.c:936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fcdl_header_parser.c&lang=en#line-936)

  Source: [cdl_header_parser.c:933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fcdl_header_parser.c&lang=en#line-933) · [pnetcdf.h.in:4593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-4593) · [LMX adapter: document.lm2:96294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-96294)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_6b9601766babfaa3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\nc_inq`](../../docs/core_catalog/bindings/document.lm2#L78036)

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

  **Call shape [`nc_inq`](../../docs/core_catalog/bindings/document.lm2#L78036):**

  ```lm2
  document\netcdf\netcdf\nc_inq(input_ncid input_ndimsp input_nvarsp input_nattsp input_unlimdimidp)
  ```

  **C implementation:** [dfile.c:1665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=en#line-1665)

  Source: [dfile.c:1620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=en#line-1620) · [netcdf.h:1069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1069) · [LMX adapter: document.lm2:78014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-78014)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_60a868c8ec5f6d35).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_format`](../../docs/core_catalog/bindings/document.lm2#L77775)

  Added in 3.6.1 to return format of netCDF file.

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Invalid ncid passed.

  **Call shape [`nc_inq_format`](../../docs/core_catalog/bindings/document.lm2#L77775):**

  ```lm2
  document\netcdf\netcdf\nc_inq_format(input_ncid input_formatp)
  ```

  **C implementation:** [dfile.c:1577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=en#line-1577)

  Source: [dfile.c:1559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=en#line-1559) · [netcdf.h:1087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1087) · [LMX adapter: document.lm2:77765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-77765)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_f41b490b149467c2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_format_extended`](../../docs/core_catalog/bindings/document.lm2#L77907)

  Added in 4.3.1 to return additional format info

  **Result:** ::NC_NOERR No error.

  ::NC_EBADID Invalid ncid passed.

  **Call shape [`nc_inq_format_extended`](../../docs/core_catalog/bindings/document.lm2#L77907):**

  ```lm2
  document\netcdf\netcdf\nc_inq_format_extended(input_ncid input_formatp input_modep)
  ```

  **C implementation:** [dfile.c:1612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=en#line-1612)

  Source: [dfile.c:1585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=en#line-1585) · [netcdf.h:1091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1091) · [LMX adapter: document.lm2:77895](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-77895)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_e8920bac6d220f01).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_libvers`](../../docs/core_catalog/bindings/document.lm2#L78661)

  Return the library version.

  **Result:** short string that contains the version information for the
  library.

  **Call shape [`nc_inq_libvers`](../../docs/core_catalog/bindings/document.lm2#L78661):**

  ```lm2
  document\netcdf\netcdf\nc_inq_libvers()
  ```

  <a id="worked-capi_9a20060c44cb1494"></a>
  **LMX example · `nc_inq_libvers`**

  Save the address returned by `nc_inq_libvers` and check it before accessing the data.

  ```lm2
  const: @char: address := document\netcdf\netcdf\nc_inq_libvers()
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [derror.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fderror.c&lang=en#line-27)

  Source: [derror.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fderror.c&lang=en#line-20) · [netcdf.h:620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-620) · [LMX adapter: document.lm2:78654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-78654)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_9a20060c44cb1494).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_natts`](../../docs/core_catalog/bindings/document.lm2#L77789)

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

  **Call shape [`nc_inq_natts`](../../docs/core_catalog/bindings/document.lm2#L77789):**

  ```lm2
  document\netcdf\netcdf\nc_inq_natts(input_ncid input_nattsp)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Here is an example from nc_test4/tst_vars.c:

  </details>

  **C implementation:** [dattinq.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattinq.c&lang=en#line-300)

  Source: [dattinq.c:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattinq.c&lang=en#line-263) · [netcdf.h:1078](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1078) · [LMX adapter: document.lm2:77779](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-77779)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_1f5b04e95649ad17).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_ncid`](../../docs/core_catalog/bindings/document.lm2#L71564)

  Given an ncid and group name (NULL gets root group), return locid.

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Bad ncid.
  ::NC_ENOTNC4 Not a netCDF-4 file.
  ::NC_ENOGRP Group not found.

  **Call shape [`nc_inq_ncid`](../../docs/core_catalog/bindings/document.lm2#L71564):**

  ```lm2
  document\netcdf\netcdf\nc_inq_ncid(input_ncid input_name input_grp_ncid)
  ```

  **C implementation:** [dgroup.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdgroup.c&lang=en#line-58)

  Source: [dgroup.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdgroup.c&lang=en#line-46) · [netcdf.h:666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-666) · [LMX adapter: document.lm2:71552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-71552)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_abfc6c2d0476f6b6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_ndims`](../../docs/core_catalog/bindings/document.lm2#L77803)

  Find the number of dimensions.

  **Result:** ::NC_NOERR  No error.
  ::NC_EBADID Not a valid ID.

  **Call shape [`nc_inq_ndims`](../../docs/core_catalog/bindings/document.lm2#L77803):**

  ```lm2
  document\netcdf\netcdf\nc_inq_ndims(input_ncid input_ndimsp)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  In a classic model netCDF file, this function returns the number of
  defined dimensions. In a netCDF-4/HDF5 file, this function returns
  the number of dimensions available in the group specified by ncid,
  which may be less than the total number of dimensions in a file. In
  a netCDF-4/HDF5 file, dimensions are in all sub-groups,
  sub-sub-groups, etc.

  </details>

  **C implementation:** [ddim.c:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fddim.c&lang=en#line-317)

  Source: [ddim.c:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fddim.c&lang=en#line-294) · [netcdf.h:1072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1072) · [LMX adapter: document.lm2:77793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-77793)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_ce1e2b60932617d0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_nvars`](../../docs/core_catalog/bindings/document.lm2#L77816)

  Learn the number of variables in a file or group.

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Bad ncid.

  **Call shape [`nc_inq_nvars`](../../docs/core_catalog/bindings/document.lm2#L77816):**

  ```lm2
  document\netcdf\netcdf\nc_inq_nvars(input_ncid input_nvarsp)
  ```

  **C implementation:** [dfile.c:1684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=en#line-1684)

  Source: [dfile.c:1673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=en#line-1673) · [netcdf.h:1075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1075) · [LMX adapter: document.lm2:77807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-77807)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_39d1e2b9b731cc3e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_user_format`](../../docs/core_catalog/bindings/document.lm2#L78090)

  Inquire about user-defined format.

  **Result:** ::NC_NOERR No error.
  ::NC_EINVAL Invalid input.

  **Call shape [`nc_inq_user_format`](../../docs/core_catalog/bindings/document.lm2#L78090):**

  ```lm2
  document\netcdf\netcdf\nc_inq_user_format(input_mode_flag input_dispatch_table input_magic_number)
  ```

  **C implementation:** [dfile.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=en#line-216)

  Source: [dfile.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=en#line-203) · [netcdf.h:630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-630) · [LMX adapter: document.lm2:78077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-78077)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_d24db48542007b5d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncinquire`](../../docs/core_catalog/bindings/document.lm2#L78055)

  **Result:** 0 for success, -1 for failure.

  **Call shape [`ncinquire`](../../docs/core_catalog/bindings/document.lm2#L78055):**

  ```lm2
  document\netcdf\netcdf\ncinquire(input_ncid input_ndimsp input_nvarsp input_nattsp input_unlimdimp)
  ```

  **C implementation:** [dv2i.c:635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=en#line-635)

  Source: [dv2i.c:618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=en#line-618) · [netcdf.h:2066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-2066) · [LMX adapter: document.lm2:78040](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-78040)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_02c910be073afcca).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncrecinq`](../../docs/core_catalog/bindings/document.lm2#L78072)

  **Result:** oldmode for success or -1 for failure.

  **Call shape [`ncrecinq`](../../docs/core_catalog/bindings/document.lm2#L78072):**

  ```lm2
  document\netcdf\netcdf\ncrecinq(input_ncid input_nrecvarsp input_recvaridsp input_recsizesp)
  ```

  **C implementation:** [dv2i.c:1666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=en#line-1666)

  Source: [dv2i.c:1651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=en#line-1651) · [netcdf.h:2148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-2148) · [LMX adapter: document.lm2:78060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-78060)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_8d3813c95704c0f5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncvarinq`](../../docs/core_catalog/bindings/document.lm2#L76033)

  **Result:** varid or -1 for failure.

  **Call shape [`ncvarinq`](../../docs/core_catalog/bindings/document.lm2#L76033):**

  ```lm2
  document\netcdf\netcdf\ncvarinq(input_ncid input_varid input_name input_xtypep input_ndimsp input_dimidsp input_nattsp)
  ```

  **C implementation:** [dv2i.c:920](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=en#line-920)

  Source: [dv2i.c:902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=en#line-902) · [netcdf.h:2111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-2111) · [LMX adapter: document.lm2:76001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-76001)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_bd9405dc21467ce6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

### Initialization, settings and diagnostics

| Arguments | Meaning and use |
| --- | --- |
| `key` | An object/attribute name or file path. For inq operations, a name is either a lookup key or a returned value as defined by the method signature. |
| `key`, `value`, `new_level`, `ncerr`, `format`, `old_formatp`, `mode_flag`, `dispatch_table` | A runtime setting, log level or error code; user-format registration supplies mode, dispatch table and identifying initial bytes. |

- [`document\netcdf\nc_def_user_format`](../../docs/core_catalog/bindings/document.lm2#L77675)

  Add handling of user-defined format.

  **Result:** ::NC_NOERR No error.
  ::NC_EINVAL Invalid input.

  **Call shape [`nc_def_user_format`](../../docs/core_catalog/bindings/document.lm2#L77675):**

  ```lm2
  document\netcdf\netcdf\nc_def_user_format(input_mode_flag input_dispatch_table input_magic_number)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  User-defined formats allow users to write a library which can read
  their own proprietary format as if it were netCDF. This allows
  existing netCDF codes to work on non-netCDF data formats.

  User-defined formats work by specifying a netCDF dispatch
  table. The dispatch table is a struct of (mostly) C function
  pointers. It contains pointers to the key functions of the netCDF
  API. Once these functions are provided, and the dispatch table is
  specified, the netcdf-c library can read any format.

  note: Unlike the public netCDF API, the dispatch table may not be
  backward compatible between netCDF releases. Instead, it contains a
  dispatch version number. If this number is not correct (i.e. does
  not match the current dispatch table version), then ::NC_EINVAL
  will be returned.

  </details>

  **C implementation:** [dfile.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=en#line-166)

  Source: [dfile.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=en#line-136) · [netcdf.h:627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-627) · [LMX adapter: document.lm2:77664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-77664)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_4419b7bcba0a89ef).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_finalize`](../../docs/core_catalog/bindings/document.lm2#L78672)

  This function may be called to force the library to cleanup global memory so that memory checkers will not report errors. It is not required, however.

  **Result:** ::NC_NOERR No error.
  ::NC_EXXX An error occurred during finalization.

  **Call shape [`nc_finalize`](../../docs/core_catalog/bindings/document.lm2#L78672):**

  ```lm2
  document\netcdf\netcdf\nc_finalize()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Finalize the netCDF library.

  This function releases all internal resources and finalizes any
  external libraries initialized by nc_initialize(). After calling
  this function, the library may be re-initialized by calling
  nc_initialize() again.

  If ::NETCDF_ENABLE_ATEXIT_FINALIZE is set, this function is
  registered with atexit() and called automatically at program exit.

  It is safe to call this function more than once; subsequent calls
  are no-ops.

  see: nc_initialize

  </details>

  **C implementation:** [nc_initialize.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Fliblib%2Fnc_initialize.c&lang=en#line-170)

  Source: [nc_initialize.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Fliblib%2Fnc_initialize.c&lang=en#line-150) · [netcdf.h:2161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-2161) · [LMX adapter: document.lm2:78664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-78664)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_bcea38f8f8aa2765).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_initialize`](../../docs/core_catalog/bindings/document.lm2#L78678)

  This function may be called to force the library to initialize itself. It is not required, however.

  **Call shape [`nc_initialize`](../../docs/core_catalog/bindings/document.lm2#L78678):**

  ```lm2
  document\netcdf\netcdf\nc_initialize()
  ```

  **C implementation:** [nc_initialize.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Fliblib%2Fnc_initialize.c&lang=en#line-102)

  Source: [netcdf.h:2156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-2156) · [LMX adapter: document.lm2:78664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-78664) · [netcdf.h:2159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-2159) · [LMX adapter: document.lm2:78664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-78664)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_c0231d51edf9740a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_rc_get`](../../docs/core_catalog/bindings/document.lm2#L70304)

  Get the value corresponding to key | return NULL; caller frees result

  **Result:** value matching the key -- caller frees
  NULL if no entry of the form key=value exists

  **Call shape [`nc_rc_get`](../../docs/core_catalog/bindings/document.lm2#L70304):**

  ```lm2
  document\netcdf\netcdf\nc_rc_get(input_key)
  ```

  <a id="worked-capi_d543c83e660c4612"></a>
  **LMX example · `nc_rc_get`**

  Save the address returned by `nc_rc_get` and check it before accessing the data.

  ```lm2
  @char: address := document\netcdf\netcdf\nc_rc_get(key)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  <details>
  <summary>Details from the library documentation</summary>

  The most common case is to get the most general value for a key,
  where most general means that the urlpath and hostport are null
  So this function returns the value associated with the key
  where the .rc entry has the simple form "key=value".
  If that entry is not found, then return NULL.

  </details>

  **C implementation:** [drc.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdrc.c&lang=en#line-80)

  Source: [drc.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdrc.c&lang=en#line-67) · [netcdf.h:2169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-2169) · [LMX adapter: document.lm2:70297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70297)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_d543c83e660c4612).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_rc_set`](../../docs/core_catalog/bindings/document.lm2#L70317)

  Set/overwrite the value corresponding to key

  **Result:** NC_NOERR if success
  NC_EINVAL if fail

  **Call shape [`nc_rc_set`](../../docs/core_catalog/bindings/document.lm2#L70317):**

  ```lm2
  document\netcdf\netcdf\nc_rc_set(input_key input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Set simple key=value in .rc table.
  Will overwrite any existing value.

  </details>

  **C implementation:** [drc.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdrc.c&lang=en#line-106)

  Source: [drc.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdrc.c&lang=en#line-96) · [netcdf.h:2172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-2172) · [LMX adapter: document.lm2:70308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70308)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_6f80f1824e2da9bf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_set_default_format`](../../docs/core_catalog/bindings/document.lm2#L77761)

  Set the default nc_create format to NC_FORMAT_CLASSIC, NC_FORMAT_64BIT, NC_FORMAT_CDF5, NC_FORMAT_NETCDF4, or NC_FORMAT_NETCDF4_CLASSIC

  **Call shape [`nc_set_default_format`](../../docs/core_catalog/bindings/document.lm2#L77761):**

  ```lm2
  document\netcdf\netcdf\nc_set_default_format(input_format input_old_formatp)
  ```

  **C implementation — source variants:** [nc.c:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fnc.c&lang=en#line-120) · [nc3internal.c:1124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibsrc%2Fnc3internal.c&lang=en#line-1124)

  Source: [netcdf.h:1025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1025) · [LMX adapter: document.lm2:77752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-77752) · [netcdf.h:1028](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1028) · [LMX adapter: document.lm2:77752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-77752)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_e6289c52e78f81f8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_set_log_level`](../../docs/core_catalog/bindings/document.lm2#L70719)

  Set the log level. 0 shows only errors, 1 only major messages, etc., to 5, which shows way too much information.

  **Result:** ::NC_NOERR No error.

  **Call shape [`nc_set_log_level`](../../docs/core_catalog/bindings/document.lm2#L70719):**

  ```lm2
  document\netcdf\netcdf\nc_set_log_level(input_new_level)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Use this to set the global log level.

  Set it to NC_TURN_OFF_LOGGING (-1) to turn off all logging. Set it
  to 0 to show only errors, and to higher numbers to show more and
  more logging details. If logging is not enabled when building
  netCDF, this function will do nothing.

  </details>

  **C implementation:** [nc4internal.c:1816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibsrc4%2Fnc4internal.c&lang=en#line-1816)

  Source: [nc4internal.c:1802](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibsrc4%2Fnc4internal.c&lang=en#line-1802) · [netcdf.h:1944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1944) · [LMX adapter: document.lm2:70712](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70712)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_f1e5f414577b454d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_strerror`](../../docs/core_catalog/bindings/document.lm2#L70410)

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

  **Call shape [`nc_strerror`](../../docs/core_catalog/bindings/document.lm2#L70410):**

  ```lm2
  document\netcdf\netcdf\nc_strerror(input_ncerr)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function returns a static reference to an error message string
  corresponding to an integer netCDF error status or to a system error
  number, presumably returned by a previous call to some other netCDF
  function. The error codes are defined in netcdf.h.

  </details>

  **C implementation — source variants:** [tst_h_mem.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Fh5_test%2Ftst_h_mem.c&lang=en#line-20) · [derror.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fderror.c&lang=en#line-87)

  Source: [derror.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fderror.c&lang=en#line-61) · [netcdf.h:623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-623) · [LMX adapter: document.lm2:70401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-70401)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_9c6330ec89bf90b7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\util_initialize`](../../docs/core_catalog/bindings/document.lm2#L78709)

  **Call shape [`util_initialize`](../../docs/core_catalog/bindings/document.lm2#L78709):**

  ```lm2
  document\netcdf\netcdf\util_initialize()
  ```

  **Implementation in header:** [netcdf_vutils.h:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=en#line-419) · [LMX adapter: document.lm2:78705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-78705)

  Source: [netcdf_vutils.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=en#line-34) · [LMX adapter: document.lm2:78705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-78705)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_ff5310808baab0d2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

[All operator groups](../operators.en.md) · [Multidimensional scientific data](document-netcdf.en.md)
