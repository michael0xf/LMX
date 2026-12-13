# Multidimensional scientific data

Multidimensional scientific data — the netCDF and PnetCDF libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\netcdf`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| netCDF | [Help](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lm2) · [Example](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L71031) | Reading and writing scientific arrays, dimensions, variables and metadata. |
| PnetCDF | [Help](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.help.lm2) · [Example](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L80203) | Parallel NetCDF exposes scientific-array metadata and I/O through MPI-aware file handles. |

## Operations by purpose

| Section | Operations |
| --- | ---: |
| [Opening, creation and closing](document-netcdf--files.en.md) | 58 |
| [Types and compound values](document-netcdf--types.en.md) | 58 |
| [Variable definitions](document-netcdf--variables.en.md) | 71 |
| [Attributes](document-netcdf--attributes.en.md) | 86 |
| [Reading variables — 1](document-netcdf--read-01.en.md) | 300 |
| [Reading variables — 2](document-netcdf--read-02.en.md) | 151 |
| [Writing variables — 1](document-netcdf--write-01.en.md) | 300 |
| [Writing variables — 2](document-netcdf--write-02.en.md) | 228 |
| [Parallel operations and requests](document-netcdf--parallel.en.md) | 53 |

## Contents

- [Groups and names](#purpose-groups)
- [Dimensions and sizes](#purpose-dimensions)
- [Storage, filters and cache](#purpose-storage)
- [Supporting lists, strings and data](#purpose-support)

<a id="purpose-groups"></a>
## Groups and names

A group associates names with variables, dimensions and child groups. Use identifiers in subsequent queries; full names differ from names relative to a parent.

| Arguments | Meaning and use |
| --- | --- |
| `ncid`, `parent_ncid`, `grp_ncid`, `varid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `name`, `path`, `full_name`, `grp_name` | An object/attribute name or file path. For inq operations, a name is either a lookup key or a returned value as defined by the method signature. |
| `dirs`, `pathlen`, `sep`, `lenp`, `numgrps`, `ncids`, `new_ncid`, `grpid` | Storage for group IDs/counts or full-name length; path/dirs helpers split path components using the specified separator. |

- [`document\netcdf\NC_NOTNC4_def_grp`](../../docs/core_catalog/bindings/document.lm2#L72281)

  Not allowed for classic model.

  **Result:** ::NC_ENOTNC4 Not implemented for a dispatch table.

  **Call shape [`NC_NOTNC4_def_grp`](../../docs/core_catalog/bindings/document.lm2#L72281):**

  ```lm2
  document\netcdf\netcdf\NC_NOTNC4_def_grp(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [dnotnc4.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-175)

  Source: [dnotnc4.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-164) · [netcdf_dispatch.h.in:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=en#line-196) · [LMX adapter: document.lm2:72270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72270)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_44b1de52e0b98cd2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\NC_NOTNC4_inq_grp_full_ncid`](../../docs/core_catalog/bindings/document.lm2#L72290)

  Not implemented for a dispatch table.

  **Result:** ::NC_ENOTNC4 Not implemented for a dispatch table.

  **Call shape [`NC_NOTNC4_inq_grp_full_ncid`](../../docs/core_catalog/bindings/document.lm2#L72290):**

  ```lm2
  document\netcdf\netcdf\NC_NOTNC4_inq_grp_full_ncid(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [dnotnc4.c:654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-654)

  Source: [dnotnc4.c:643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-643) · [netcdf_dispatch.h.in:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=en#line-226) · [LMX adapter: document.lm2:72270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72270)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_05d74f994fee11ac).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\NC_NOTNC4_inq_grp_parent`](../../docs/core_catalog/bindings/document.lm2#L78140)

  Not implemented for a dispatch table.

  **Result:** ::NC_ENOTNC4 Not implemented for a dispatch table.

  **Call shape [`NC_NOTNC4_inq_grp_parent`](../../docs/core_catalog/bindings/document.lm2#L78140):**

  ```lm2
  document\netcdf\netcdf\NC_NOTNC4_inq_grp_parent(input_arg1 input_arg2)
  ```

  **C implementation:** [dnotnc4.c:638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-638)

  Source: [dnotnc4.c:628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-628) · [netcdf_dispatch.h.in:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=en#line-225) · [LMX adapter: document.lm2:78131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-78131)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_aedc5d43267e906f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\NC_NOTNC4_inq_grpname`](../../docs/core_catalog/bindings/document.lm2#L78099)

  Not implemented for a dispatch table.

  **Result:** ::NC_ENOTNC4 Not implemented for a dispatch table.

  **Call shape [`NC_NOTNC4_inq_grpname`](../../docs/core_catalog/bindings/document.lm2#L78099):**

  ```lm2
  document\netcdf\netcdf\NC_NOTNC4_inq_grpname(input_arg1 input_arg2)
  ```

  **C implementation:** [dnotnc4.c:607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-607)

  Source: [dnotnc4.c:597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-597) · [netcdf_dispatch.h.in:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=en#line-223) · [LMX adapter: document.lm2:78090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-78090)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_1f280f2b70f77a9d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\NC_NOTNC4_inq_grpname_full`](../../docs/core_catalog/bindings/document.lm2#L78508)

  Not implemented for a dispatch table.

  **Result:** ::NC_ENOTNC4 Not implemented for a dispatch table.

  **Call shape [`NC_NOTNC4_inq_grpname_full`](../../docs/core_catalog/bindings/document.lm2#L78508):**

  ```lm2
  document\netcdf\netcdf\NC_NOTNC4_inq_grpname_full(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [dnotnc4.c:623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-623)

  Source: [dnotnc4.c:612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-612) · [netcdf_dispatch.h.in:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=en#line-224) · [LMX adapter: document.lm2:78497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-78497)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_f45c5427ba04ff01).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\NC_NOTNC4_inq_grps`](../../docs/core_catalog/bindings/document.lm2#L78264)

  Not implemented for a dispatch table.

  **Result:** ::NC_ENOTNC4 Not implemented for a dispatch table.

  **Call shape [`NC_NOTNC4_inq_grps`](../../docs/core_catalog/bindings/document.lm2#L78264):**

  ```lm2
  document\netcdf\netcdf\NC_NOTNC4_inq_grps(input_arg1 input_arg2 input_arg3)
  ```

  **C implementation:** [dnotnc4.c:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-592)

  Source: [dnotnc4.c:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-581) · [netcdf_dispatch.h.in:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=en#line-222) · [LMX adapter: document.lm2:78254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-78254)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_7810f125bc9826db).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\NC_NOTNC4_rename_grp`](../../docs/core_catalog/bindings/document.lm2#L72084)

  Not implemented for a dispatch table.

  **Result:** ::NC_ENOTNC4 Not implemented for a dispatch table.

  **Call shape [`NC_NOTNC4_rename_grp`](../../docs/core_catalog/bindings/document.lm2#L72084):**

  ```lm2
  document\netcdf\netcdf\NC_NOTNC4_rename_grp(input_arg1 input_arg2)
  ```

  **C implementation:** [dnotnc4.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-190)

  Source: [dnotnc4.c:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-180) · [netcdf_dispatch.h.in:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=en#line-197) · [LMX adapter: document.lm2:72075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72075)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_480f0ae1e09540e4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_def_grp`](../../docs/core_catalog/bindings/document.lm2#L72396)

  Create a group. its ncid is returned in the new_ncid pointer.

  **Result:** ::NC_NOERR No error.
  ::NC_ENOTNC4 Not a netCDF-4 file.
  ::NC_ENOTINDEFINE Not in define mode.
  ::NC_ESTRICTNC3 Not permissible in nc4 classic mode.
  ::NC_EPERM Write to read only.
  ::NC_ENOMEM Memory allocation (malloc) failure.
  ::NC_ENAMEINUSE String match to name in use.

  **Upstream example:**

  ```c
    #include <netcdf.h>
    ...
    int ncid, grpid, varid, dimid;

    if (nc_create("foo.nc", NC_NETCDF4, &ncid)) ERR;

    if (nc_def_grp(ncid, "my_group", &grpid)) ERR;

    if (nc_def_dim(grpid, "x", 10, &dimid)) ERR;
    if (nc_def_var(grpid, "data", NC_INT, 1, &dimid, &varid)) ERR;

    if (nc_close(ncid)) ERR;
  ```

  **Call shape [`nc_def_grp`](../../docs/core_catalog/bindings/document.lm2#L72396):**

  ```lm2
  document\netcdf\netcdf\nc_def_grp(input_parent_ncid input_name input_new_ncid)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  nc_def_grp_example Example

  Here is an example using nc_def_grp() to create a new group and
  define a variable in it.

  </details>

  **C implementation:** [dgroup.c:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdgroup.c&lang=en#line-296)

  Source: [dgroup.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdgroup.c&lang=en#line-253) · [netcdf.h:720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-720) · [LMX adapter: document.lm2:72383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72383)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_b7baa4439793bca6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_filter_path_query`](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_9a4e5a4e9ba3f22d)

  Filter path query/set

  **Call form `nc_filter_path_query`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [netcdf_filter.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_filter.h&lang=en#line-113) · [LMX description: scientific_formats_netcdf.lmx:294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fscientific_formats_netcdf.lmx&lang=en#line-294) · [netcdf_filter.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_filter.h&lang=en#line-114) · [LMX description: scientific_formats_netcdf.lmx:294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fscientific_formats_netcdf.lmx&lang=en#line-294)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_9a4e5a4e9ba3f22d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_grp_full_ncid`](../../docs/core_catalog/bindings/document.lm2#L72315)

  Given a full name and ncid, find group ncid.

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Bad ncid.
  ::NC_ENOGRP Group not found.
  ::NC_ENOMEM Out of memory.
  ::NC_EINVAL Name is required.

  **Call shape [`nc_inq_grp_full_ncid`](../../docs/core_catalog/bindings/document.lm2#L72315):**

  ```lm2
  document\netcdf\netcdf\nc_inq_grp_full_ncid(input_ncid input_full_name input_grp_ncid)
  ```

  **C implementation:** [dgroup.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdgroup.c&lang=en#line-188)

  Source: [dgroup.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdgroup.c&lang=en#line-175) · [netcdf.h:697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-697) · [LMX adapter: document.lm2:72303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72303)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_27ff7e229bf19c25).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_grp_ncid`](../../docs/core_catalog/bindings/document.lm2#L72331)

  Given a name and parent ncid, find group ncid.

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Bad ncid.
  ::NC_ENOTNC4 Not a netCDF-4 file.
  ::NC_ENOGRP Group not found.

  **Call shape [`nc_inq_grp_ncid`](../../docs/core_catalog/bindings/document.lm2#L72331):**

  ```lm2
  document\netcdf\netcdf\nc_inq_grp_ncid(input_ncid input_grp_name input_grp_ncid)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: {This has same semantics as nc_inq_ncid}

  </details>

  **C implementation:** [dgroup.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdgroup.c&lang=en#line-170)

  Source: [dgroup.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdgroup.c&lang=en#line-155) · [netcdf.h:693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-693) · [LMX adapter: document.lm2:72319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72319)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_44e1c8ab7609fc43).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_grp_parent`](../../docs/core_catalog/bindings/document.lm2#L78221)

  Given an ncid, find the ncid of its parent group.

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Bad ncid.
  ::NC_ENOGRP No parent group (i.e. the root group was given).

  **Call shape [`nc_inq_grp_parent`](../../docs/core_catalog/bindings/document.lm2#L78221):**

  ```lm2
  document\netcdf\netcdf\nc_inq_grp_parent(input_ncid input_parent_ncid)
  ```

  **C implementation:** [dgroup.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdgroup.c&lang=en#line-147)

  Source: [dgroup.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdgroup.c&lang=en#line-137) · [netcdf.h:689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-689) · [LMX adapter: document.lm2:78212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-78212)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_d9ad510360e74f23).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_grpname`](../../docs/core_catalog/bindings/document.lm2#L78112)

  Given locid, find name of group. (Root group is named "/".)

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Bad ncid.

  **Call shape [`nc_inq_grpname`](../../docs/core_catalog/bindings/document.lm2#L78112):**

  ```lm2
  document\netcdf\netcdf\nc_inq_grpname(input_ncid input_name)
  ```

  **C implementation:** [dgroup.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdgroup.c&lang=en#line-93)

  Source: [dgroup.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdgroup.c&lang=en#line-84) · [netcdf.h:676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-676) · [LMX adapter: document.lm2:78103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-78103)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_ef1978ed25729772).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_grpname_full`](../../docs/core_catalog/bindings/document.lm2#L78523)

  Given ncid, find full name and len of full name. (Root group is named "/", with length 1.)

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Bad ncid.
  ::NC_ENOMEM Out of memory.

  **Call shape [`nc_inq_grpname_full`](../../docs/core_catalog/bindings/document.lm2#L78523):**

  ```lm2
  document\netcdf\netcdf\nc_inq_grpname_full(input_ncid input_lenp input_full_name)
  ```

  **C implementation:** [dgroup.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdgroup.c&lang=en#line-113)

  Source: [dgroup.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdgroup.c&lang=en#line-101) · [netcdf.h:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-680) · [LMX adapter: document.lm2:78512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-78512)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_b1d5cb444dbbd452).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_grpname_len`](../../docs/core_catalog/bindings/document.lm2#L78492)

  Given ncid, find len of full name.

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Bad ncid.
  ::NC_ENOMEM Out of memory.

  **Call shape [`nc_inq_grpname_len`](../../docs/core_catalog/bindings/document.lm2#L78492):**

  ```lm2
  document\netcdf\netcdf\nc_inq_grpname_len(input_ncid input_lenp)
  ```

  **C implementation:** [dgroup.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdgroup.c&lang=en#line-131)

  Source: [dgroup.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdgroup.c&lang=en#line-121) · [netcdf.h:685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-685) · [LMX adapter: document.lm2:78483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-78483)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_5907fcd5bdcf6aaa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_grps`](../../docs/core_catalog/bindings/document.lm2#L78325)

  Given a location id, return the number of groups it contains, and an array of their locids.

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Bad ncid.

  **Call shape [`nc_inq_grps`](../../docs/core_catalog/bindings/document.lm2#L78325):**

  ```lm2
  document\netcdf\netcdf\nc_inq_grps(input_ncid input_numgrps input_ncids)
  ```

  **C implementation:** [dgroup.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdgroup.c&lang=en#line-76)

  Source: [dgroup.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdgroup.c&lang=en#line-66) · [netcdf.h:671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-671) · [LMX adapter: document.lm2:78315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-78315)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_d5e7218152d80b23).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_path`](../../docs/core_catalog/bindings/document.lm2#L78538)

  Learn the path used to open/create the file.

  **Result:** ::NC_NOERR No error.

  ::NC_EBADID Invalid ncid passed.

  **Call shape [`nc_inq_path`](../../docs/core_catalog/bindings/document.lm2#L78538):**

  ```lm2
  document\netcdf\netcdf\nc_inq_path(input_ncid input_pathlen input_path)
  ```

  **C implementation:** [dfile.c:928](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=en#line-928)

  Source: [dfile.c:910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=en#line-910) · [netcdf.h:662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-662) · [LMX adapter: document.lm2:78527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-78527)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_29f5874b337031ef).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_plugin_path_get`](../../docs/core_catalog/bindings/document.lm2#L79107)

  Return the current sequence of directories in the internal global plugin path list. Since this function does not modify the plugin path, it can be called at any time.

  **Result:** NC_NOERR | NC_EXXX

  **Call shape [`nc_plugin_path_get`](../../docs/core_catalog/bindings/document.lm2#L79107):**

  ```lm2
  document\netcdf\netcdf\nc_plugin_path_get(input_dirs)
  ```

  **C implementation:** [dplugins.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdplugins.c&lang=en#line-209)

  Source: [netcdf_filter.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_filter.h&lang=en#line-144) · [LMX adapter: document.lm2:79099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-79099) · [netcdf_filter.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_filter.h&lang=en#line-158) · [LMX adapter: document.lm2:79099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-79099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_32e8f265188f9575).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_plugin_path_ndirs`](../../docs/core_catalog/bindings/document.lm2#L79211)

  Return the length of the current sequence of directories in the internal global plugin path list.

  **Result:** NC_NOERR | NC_EXXX

  **Call shape [`nc_plugin_path_ndirs`](../../docs/core_catalog/bindings/document.lm2#L79211):**

  ```lm2
  document\netcdf\netcdf\nc_plugin_path_ndirs(input_ndirsp)
  ```

  **C implementation:** [dplugins.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdplugins.c&lang=en#line-162)

  Source: [netcdf_filter.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_filter.h&lang=en#line-134) · [LMX adapter: document.lm2:79204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-79204) · [netcdf_filter.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_filter.h&lang=en#line-142) · [LMX adapter: document.lm2:79204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-79204)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_ddc57a2346b53e77).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_plugin_path_set`](../../docs/core_catalog/bindings/document.lm2#L79114)

  Empty the current internal path sequence and replace with the sequence of directories argument.

  **Result:** NC_NOERR | NC_EXXX

  **Call shape [`nc_plugin_path_set`](../../docs/core_catalog/bindings/document.lm2#L79114):**

  ```lm2
  document\netcdf\netcdf\nc_plugin_path_set(input_dirs)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Using a paths argument of NULL or npaths argument of 0 will clear the set of plugin paths.

  Empty the current internal path sequence
  and replace with the sequence of directories argument.
  Using a dirs->ndirs argument of 0 will clear the set of plugin dirs.

  </details>

  **C implementation:** [dplugins.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdplugins.c&lang=en#line-271)

  Source: [dplugins.c:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdplugins.c&lang=en#line-260) · [netcdf_filter.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_filter.h&lang=en#line-160) · [LMX adapter: document.lm2:79099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-79099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_1de7e09f1ec9d46a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_rename_grp`](../../docs/core_catalog/bindings/document.lm2#L72098)

  Rename a group

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Bad ncid.
  ::NC_ENOTNC4 Not a netCDF-4 file.
  ::NC_EPERM Write to read only.
  ::NC_EBADNAME Bad name.
  ::NC_ENAMEINUSE Name already in use.

  **Call shape [`nc_rename_grp`](../../docs/core_catalog/bindings/document.lm2#L72098):**

  ```lm2
  document\netcdf\netcdf\nc_rename_grp(input_grpid input_name)
  ```

  **C implementation:** [dgroup.c:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdgroup.c&lang=en#line-317)

  Source: [dgroup.c:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdgroup.c&lang=en#line-304) · [netcdf.h:724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-724) · [LMX adapter: document.lm2:72088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72088)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_fc3a4c535165e382).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncaux_plugin_path_append`](../../docs/core_catalog/bindings/document.lm2#L78884)

  Modify a plugin path set to append a new directory to the end.

  **Result:** ::NC_NOERR
  ::NC_EINVAL for illegal arguments

  Author: Dennis Heimbigner

  **Call shape [`ncaux_plugin_path_append`](../../docs/core_catalog/bindings/document.lm2#L78884):**

  ```lm2
  document\netcdf\netcdf\ncaux_plugin_path_append(input_dirs input_dir)
  ```

  **C implementation:** [daux.c:1141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdaux.c&lang=en#line-1141)

  Source: [netcdf_aux.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_aux.h&lang=en#line-187) · [LMX adapter: document.lm2:78874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-78874) · [netcdf_aux.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_aux.h&lang=en#line-195) · [LMX adapter: document.lm2:78874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-78874)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_201c4d43a5a744e1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncaux_plugin_path_clear`](../../docs/core_catalog/bindings/document.lm2#L79236)

  Clear the contents of a NCPluginList object.

  **Result:** ::NC_NOERR
  ::NC_EINVAL for illegal arguments

  Author: Dennis Heimbigner

  **Call shape [`ncaux_plugin_path_clear`](../../docs/core_catalog/bindings/document.lm2#L79236):**

  ```lm2
  document\netcdf\netcdf\ncaux_plugin_path_clear(input_dirs)
  ```

  **C implementation:** [daux.c:1097](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdaux.c&lang=en#line-1097)

  Source: [netcdf_aux.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_aux.h&lang=en#line-166) · [LMX adapter: document.lm2:79228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-79228) · [netcdf_aux.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_aux.h&lang=en#line-174) · [LMX adapter: document.lm2:79228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-79228)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_e515e7ece6d394b3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncaux_plugin_path_parse`](../../docs/core_catalog/bindings/document.lm2#L71537)

  Parse a nul-terminated string into a sequence of path directories.

  **Result:** ::NC_NOERR | NC_EXXX
  See also the comments for ncaux_plugin_path_parsen
  Author: Dennis Heimbigner

  **Call shape [`ncaux_plugin_path_parse`](../../docs/core_catalog/bindings/document.lm2#L71537):**

  ```lm2
  document\netcdf\netcdf\ncaux_plugin_path_parse(input_pathlist input_sep input_dirs)
  ```

  **C implementation:** [daux.c:1045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdaux.c&lang=en#line-1045)

  Source: [netcdf_aux.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_aux.h&lang=en#line-129) · [LMX adapter: document.lm2:71525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-71525) · [netcdf_aux.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_aux.h&lang=en#line-138) · [LMX adapter: document.lm2:71525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-71525)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_beffc9ebcf54b58a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncaux_plugin_path_parsen`](../../docs/core_catalog/bindings/document.lm2#L78930)

  Parse a counted string into a sequence of path directories.

  **Result:** ::NC_NOERR | NC_EXXX

  Note: If dirs->dirs is not NULL, then this function
  will allocate the space for the vector of directory path.
  The user is then responsible for free'ing that vector
  (or call ncaux_plugin_path_reclaim).

  Author: Dennis Heimbigner

  **Call shape [`ncaux_plugin_path_parsen`](../../docs/core_catalog/bindings/document.lm2#L78930):**

  ```lm2
  document\netcdf\netcdf\ncaux_plugin_path_parsen(input_pathlen input_pathlist input_sep input_dirs)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The pathlist argument has the following syntax:
  paths :=   | dirlist
  dirlist := dir | dirlist separator dir
  separator := ';' | ':'
  dir := <OS specific directory path>

  </details>

  **C implementation:** [daux.c:981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdaux.c&lang=en#line-981)

  Source: [netcdf_aux.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_aux.h&lang=en#line-105) · [LMX adapter: document.lm2:78914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-78914) · [netcdf_aux.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_aux.h&lang=en#line-127) · [LMX adapter: document.lm2:78914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-78914)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_437aad0891875a8a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncaux_plugin_path_prepend`](../../docs/core_catalog/bindings/document.lm2#L78894)

  Modify a plugin path set to prepend a new directory to the front.

  **Result:** ::NC_NOERR
  ::NC_EINVAL for illegal arguments

  Author: Dennis Heimbigner

  ::NC_NOERR
  ::NC_EINVAL for illegal arguments

  WARNING: dirs->dirs may be reallocated.

  Author: Dennis Heimbigner

  **Call shape [`ncaux_plugin_path_prepend`](../../docs/core_catalog/bindings/document.lm2#L78894):**

  ```lm2
  document\netcdf\netcdf\ncaux_plugin_path_prepend(input_dirs input_dir)
  ```

  **C implementation:** [daux.c:1171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdaux.c&lang=en#line-1171)

  Source: [daux.c:1160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdaux.c&lang=en#line-1160) · [netcdf_aux.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_aux.h&lang=en#line-197) · [LMX adapter: document.lm2:78874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-78874)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_6f5c4a664aa2cc0b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncaux_plugin_path_reclaim`](../../docs/core_catalog/bindings/document.lm2#L79245)

  Reclaim a NCPluginList object possibly produced by ncaux_plugin_parse function. WARNING: do not call with a static or stack allocated object.

  **Result:** ::NC_NOERR
  ::NC_EINVAL for illegal arguments

  Author: Dennis Heimbigner

  **Call shape [`ncaux_plugin_path_reclaim`](../../docs/core_catalog/bindings/document.lm2#L79245):**

  ```lm2
  document\netcdf\netcdf\ncaux_plugin_path_reclaim(input_dirs)
  ```

  **C implementation:** [daux.c:1120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdaux.c&lang=en#line-1120)

  Source: [netcdf_aux.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_aux.h&lang=en#line-176) · [LMX adapter: document.lm2:79228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-79228) · [netcdf_aux.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_aux.h&lang=en#line-185) · [LMX adapter: document.lm2:79228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-79228)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_c967ac9f980ee3d7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncaux_plugin_path_stringget`](../../docs/core_catalog/bindings/document.lm2#L78126)

  Return the current sequence of directories in the internal global plugin path list encoded as a string path using ';' as a path separator.

  **Result:** NC_NOERR | NC_EXXX

  **Call shape [`ncaux_plugin_path_stringget`](../../docs/core_catalog/bindings/document.lm2#L78126):**

  ```lm2
  document\netcdf\netcdf\ncaux_plugin_path_stringget(input_pathlen input_path)
  ```

  **C implementation:** [daux.c:1234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdaux.c&lang=en#line-1234)

  Source: [netcdf_aux.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_aux.h&lang=en#line-223) · [LMX adapter: document.lm2:78116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-78116) · [netcdf_aux.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_aux.h&lang=en#line-233) · [LMX adapter: document.lm2:78116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-78116)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_a77d01cf8e3b8ba1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncaux_plugin_path_stringlen`](../../docs/core_catalog/bindings/document.lm2#L79060)

  Return the length (as in strlen) of the current plugin path directories encoded as a string.

  **Result:** length of the string encoded plugin path.

  length of the string encoded plugin path or -1 if failed.

  **Call shape [`ncaux_plugin_path_stringlen`](../../docs/core_catalog/bindings/document.lm2#L79060):**

  ```lm2
  document\netcdf\netcdf\ncaux_plugin_path_stringlen()
  ```

  <a id="worked-capi_0a93cb48c4b246cc"></a>
  **LMX example · `ncaux_plugin_path_stringlen`**

  Compare the result of `ncaux_plugin_path_stringlen` with a reference value `expected` of the same type.

  ```lm2
  int:
      observed := document\netcdf\netcdf\ncaux_plugin_path_stringlen()
      matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [daux.c:1204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdaux.c&lang=en#line-1204)

  Source: [daux.c:1196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdaux.c&lang=en#line-1196) · [netcdf_aux.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_aux.h&lang=en#line-214) · [LMX adapter: document.lm2:79039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-79039)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_0a93cb48c4b246cc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncaux_plugin_path_stringset`](../../docs/core_catalog/bindings/document.lm2#L72131)

  Set the current sequence of directories in the internal global plugin path list to the sequence of directories encoded as a string path using ';' as a path separator.

  **Result:** NC_NOERR | NC_EXXX

  **Call shape [`ncaux_plugin_path_stringset`](../../docs/core_catalog/bindings/document.lm2#L72131):**

  ```lm2
  document\netcdf\netcdf\ncaux_plugin_path_stringset(input_pathlen input_path)
  ```

  **C implementation:** [daux.c:1266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdaux.c&lang=en#line-1266)

  Source: [netcdf_aux.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_aux.h&lang=en#line-235) · [LMX adapter: document.lm2:72121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72121) · [netcdf_aux.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_aux.h&lang=en#line-246) · [LMX adapter: document.lm2:72121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72121)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_4ee186aa57537b40).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncaux_plugin_path_tostring`](../../docs/core_catalog/bindings/document.lm2#L78854)

  Concatenate a vector of directories with the separator between. This is more-or-less the inverse of the ncaux_plugin_path_parse function

  **Result:** ::NC_NOERR
  ::NC_EINVAL for illegal arguments

  Note: If dirs->dirs is not NULL, then this function
  will allocate the space for the vector of directory path.
  The user is then responsible for free'ing that vector
  (or call ncaux_plugin_path_reclaim).

  Author: Dennis Heimbigner

  **Call shape [`ncaux_plugin_path_tostring`](../../docs/core_catalog/bindings/document.lm2#L78854):**

  ```lm2
  document\netcdf\netcdf\ncaux_plugin_path_tostring(input_dirs input_sep input_catp)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The resulting string has following syntax:
  paths :=   | dirlist
  dirlist := dir | dirlist separator dir
  separator := ';' | ':'
  dir := <OS specific directory path>

  </details>

  **C implementation:** [daux.c:1062](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdaux.c&lang=en#line-1062)

  Source: [netcdf_aux.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_aux.h&lang=en#line-140) · [LMX adapter: document.lm2:78839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-78839) · [netcdf_aux.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_aux.h&lang=en#line-164) · [LMX adapter: document.lm2:78839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-78839)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_f3f41bd215d6c6b1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncmpi_inq_path`](../../docs/core_catalog/bindings/document.lm2#L95729)

  **Call shape [`ncmpi_inq_path`](../../docs/core_catalog/bindings/document.lm2#L95729):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_path(input_ncid input_pathlen input_path)
  ```

  **C implementation:** [file.c:2284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=en#line-2284)

  Source: [pnetcdf.h.in:930](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-930) · [LMX adapter: document.lm2:95719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-95719) · [pnetcdf.m4:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1099)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_38c63cb5ea014fc3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncvarrename`](../../docs/core_catalog/bindings/document.lm2#L72565)

  **Result:** varid or -1 for failure.

  **Call shape [`ncvarrename`](../../docs/core_catalog/bindings/document.lm2#L72565):**

  ```lm2
  document\netcdf\netcdf\ncvarrename(input_ncid input_varid input_name)
  ```

  **C implementation:** [dv2i.c:1373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=en#line-1373)

  Source: [dv2i.c:1359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=en#line-1359) · [netcdf.h:2145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-2145) · [LMX adapter: document.lm2:72515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72515)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_7bcfe96656534401).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

<a id="purpose-dimensions"></a>
## Dimensions and sizes

A dimension names one axis and its length. A variable uses a list of dimension identifiers; an unlimited dimension can grow as data is written.

| Arguments | Meaning and use |
| --- | --- |
| `ncid`, `varid`, `hid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `name` | An object/attribute name or file path. For inq operations, a name is either a lookup key or a returned value as defined by the method signature. |
| `dimid`, `lenp`, `idp`, `len`, `dimidsp`, `unlimdimidp`, `dimids`, `ndims` | A dimension and its length; a variable receives ndims entries in dimids. Include_parents includes parent-group dimensions in a query. |

- [`document\netcdf\NC_NOTNC4_inq_dimids`](../../docs/core_catalog/bindings/document.lm2#L78377)

  Not implemented for a dispatch table.

  **Result:** ::NC_ENOTNC4 Not implemented for a dispatch table.

  **Call shape [`NC_NOTNC4_inq_dimids`](../../docs/core_catalog/bindings/document.lm2#L78377):**

  ```lm2
  document\netcdf\netcdf\NC_NOTNC4_inq_dimids(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  **C implementation:** [dnotnc4.c:687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-687)

  Source: [dnotnc4.c:675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-675) · [netcdf_dispatch.h.in:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=en#line-228) · [LMX adapter: document.lm2:78365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-78365)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_af37fe006abf7a3c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\NC_RO_def_dim`](../../docs/core_catalog/bindings/document.lm2#L72446)

  Not allowed for read-only access.

  **Result:** ::NC_EPERM Not allowed.

  **Call shape [`NC_RO_def_dim`](../../docs/core_catalog/bindings/document.lm2#L72446):**

  ```lm2
  document\netcdf\netcdf\NC_RO_def_dim(input_ncid input_name input_len input_idp)
  ```

  **C implementation:** [dreadonly.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdreadonly.c&lang=en#line-79)

  Source: [dreadonly.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdreadonly.c&lang=en#line-67) · [netcdf_dispatch.h.in:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=en#line-182) · [LMX adapter: document.lm2:72433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72433)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_9447a924fe72ca1d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\NC_RO_rename_dim`](../../docs/core_catalog/bindings/document.lm2#L72476)

  Not allowed for read-only access.

  **Result:** ::NC_EPERM Not allowed.

  **Call shape [`NC_RO_rename_dim`](../../docs/core_catalog/bindings/document.lm2#L72476):**

  ```lm2
  document\netcdf\netcdf\NC_RO_rename_dim(input_ncid input_dimid input_name)
  ```

  **C implementation:** [dreadonly.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdreadonly.c&lang=en#line-95)

  Source: [dreadonly.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdreadonly.c&lang=en#line-84) · [netcdf_dispatch.h.in:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=en#line-183) · [LMX adapter: document.lm2:72466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72466)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_507b30d7d43f08ce).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\cdl_hdr_inq_dim`](../../docs/core_catalog/bindings/document.lm2#L95224)

  Returns the metadata of a given dimension, specified by its ID, 'dimid', including its name and size. Note users should not alter the contents of character string pointed by 'name'.

  **Call shape [`cdl_hdr_inq_dim`](../../docs/core_catalog/bindings/document.lm2#L95224):**

  ```lm2
  document\netcdf\pnetcdf\cdl_hdr_inq_dim(input_hid input_dimid input_name input_size)
  ```

  **C implementation:** [cdl_header_parser.c:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fcdl_header_parser.c&lang=en#line-835)

  Source: [cdl_header_parser.c:831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fcdl_header_parser.c&lang=en#line-831) · [pnetcdf.h.in:4590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-4590) · [LMX adapter: document.lm2:95211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-95211)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_d217e7ccc79f85f5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\nc_def_dim`](../../docs/core_catalog/bindings/document.lm2#L72461)

  Begin _dim

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Not a valid ID.
  ::NC_EMAXNAME Name is too long.
  ::NC_EBADNAME Name breaks netCDF name rules.
  ::NC_EINVAL Invalid input.
  ::NC_ENOTINDEFINE Not in define mode.
  ::NC_EDIMSIZE Invalid dimension size.
  ::NC_EUNLIMIT NC_UNLIMITED size already in use
  ::NC_EMAXDIMS NC_MAX_DIMS exceeded [not enforced after 4.5.0]
  ::NC_ENAMEINUSE String match to name in use
  ::NC_ENOMEM Memory allocation (malloc) failure
  ::NC_EPERM Write to read only

  **Upstream example:**

  ```c
     #include <netcdf.h>
     ...
     int status, ncid, latid, recid;
     ...
     status = nc_create("foo.nc", NC_NOCLOBBER, &ncid);
     if (status != NC_NOERR) handle_error(status);
     ...
     status = nc_def_dim(ncid, "lat", 18L, &latid);
     if (status != NC_NOERR) handle_error(status);
     status = nc_def_dim(ncid, "rec", NC_UNLIMITED, &recid);
     if (status != NC_NOERR) handle_error(status);
  ```

  **Call shape [`nc_def_dim`](../../docs/core_catalog/bindings/document.lm2#L72461):**

  ```lm2
  document\netcdf\netcdf\nc_def_dim(input_ncid input_name input_len input_idp)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Define a new dimension. The function nc_def_dim() adds a new
  dimension to an open netCDF dataset in define mode. It returns (as an
  argument) a dimension ID, given the netCDF ID, the dimension name, and
  the dimension length. At most one unlimited length dimension, called
  the record dimension, may be defined for each classic or 64-bit offset
  netCDF dataset. NetCDF-4 datasets may have multiple unlimited
  dimensions.

  nc_def_dim_example Example

  Here is an example using nc_def_dim() to create a dimension named lat of
  length 18 and a unlimited dimension named rec in a new netCDF dataset
  named foo.nc:

  </details>

  **C implementation:** [ddim.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fddim.c&lang=en#line-121)

  Source: [ddim.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fddim.c&lang=en#line-67) · [netcdf.h:1095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1095) · [LMX adapter: document.lm2:72433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72433)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_8e5e7d16ab9e1475).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_dim`](../../docs/core_catalog/bindings/document.lm2#L76507)

  Find the name and length of a dimension.

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Not a valid ID.
  ::NC_EBADDIM Invalid dimension ID or name.

  **Upstream example:**

  ```c
     #include <netcdf.h>
     ...
     int status, ncid, latid, recid;
     size_t latlength, recs;
     char recname[NC_MAX_NAME+1];
     ...
     status = nc_open("foo.nc", NC_NOWRITE, &ncid);
     if (status != NC_NOERR) handle_error(status);
     status = nc_inq_unlimdim(ncid, &recid);
     if (status != NC_NOERR) handle_error(status);
     ...
     status = nc_inq_dimid(ncid, "lat", &latid);
     if (status != NC_NOERR) handle_error(status);
     status = nc_inq_dimlen(ncid, latid, &latlength);
     if (status != NC_NOERR) handle_error(status);

     status = nc_inq_dim(ncid, recid, recname, &recs);
     if (status != NC_NOERR) handle_error(status);
  ```

  **Call shape [`nc_inq_dim`](../../docs/core_catalog/bindings/document.lm2#L76507):**

  ```lm2
  document\netcdf\netcdf\nc_inq_dim(input_ncid input_dimid input_name input_lenp)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The length for the unlimited dimension, if any, is the number of
  records written so far.

  nc_inq_dim_example Example

  Here is an example using nc_inq_dim() to determine the length of a
  dimension named lat, and the name and current maximum length of the
  unlimited dimension for an existing netCDF dataset named foo.nc:

  </details>

  **C implementation:** [ddim.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fddim.c&lang=en#line-216)

  Source: [ddim.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fddim.c&lang=en#line-161) · [netcdf.h:1104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1104) · [LMX adapter: document.lm2:76490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-76490)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_1ff737fffd18c663).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_dimid`](../../docs/core_catalog/bindings/document.lm2#L72363)

  Find the ID of a dimension from the name.

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Not a valid ID.
  ::NC_EBADDIM Invalid dimension ID.

  **Call shape [`nc_inq_dimid`](../../docs/core_catalog/bindings/document.lm2#L72363):**

  ```lm2
  document\netcdf\netcdf\nc_inq_dimid(input_ncid input_name input_idp)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The function nc_inq_dimid returns (as an argument) the ID of a
  netCDF dimension, given the name of the dimension. If ndims is the
  number of dimensions defined for a netCDF dataset, each dimension
  has an ID between 0 and ndims-1.

  </details>

  **C implementation:** [ddim.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fddim.c&lang=en#line-152)

  Source: [ddim.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fddim.c&lang=en#line-130) · [netcdf.h:1101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1101) · [LMX adapter: document.lm2:72351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72351)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_f95cea5fd37bbe92).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_dimids`](../../docs/core_catalog/bindings/document.lm2#L78393)

  Find all dimids for a location. This finds all dimensions in a group, or any of its parents.

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Bad ncid.

  **Call shape [`nc_inq_dimids`](../../docs/core_catalog/bindings/document.lm2#L78393):**

  ```lm2
  document\netcdf\netcdf\nc_inq_dimids(input_ncid input_ndims input_dimids input_include_parents)
  ```

  **C implementation:** [dgroup.c:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdgroup.c&lang=en#line-226)

  Source: [dgroup.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdgroup.c&lang=en#line-215) · [netcdf.h:705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-705) · [LMX adapter: document.lm2:78381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-78381)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_acfc975fd2a3b7f1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_dimlen`](../../docs/core_catalog/bindings/document.lm2#L76923)

  Find the length of a dimension.

  **Result:** ::NC_NOERR   No error.
  ::NC_EBADID  Not a valid ID.
  ::NC_EBADDIM Invalid dimension ID or name.

  **Upstream example:**

  ```c
     #include <netcdf.h>
     ...
     int status, ncid, latid, recid;
     size_t latlength, recs;
     char recname[NC_MAX_NAME+1];
     ...
     status = nc_open("foo.nc", NC_NOWRITE, &ncid);
     if (status != NC_NOERR) handle_error(status);
     status = nc_inq_unlimdim(ncid, &recid);
     if (status != NC_NOERR) handle_error(status);
     ...
     status = nc_inq_dimid(ncid, "lat", &latid);
     if (status != NC_NOERR) handle_error(status);
     status = nc_inq_dimlen(ncid, latid, &latlength);
     if (status != NC_NOERR) handle_error(status);

     status = nc_inq_dim(ncid, recid, recname, &recs);
     if (status != NC_NOERR) handle_error(status);
  ```

  **Call shape [`nc_inq_dimlen`](../../docs/core_catalog/bindings/document.lm2#L76923):**

  ```lm2
  document\netcdf\netcdf\nc_inq_dimlen(input_ncid input_dimid input_lenp)
  ```

  <a id="worked-capi_23dfbdd1c1a18237"></a>
  **LMX example · `nc_inq_dimlen`**

  Check whether `nc_inq_dimlen` succeeded.

  ```lm2
  int:
      status := document\netcdf\netcdf\nc_inq_dimlen(ncid dimid lenp)
      succeeded := status = 0
  ```

  Success gives 1. On failure `status` retains the original diagnostic code.

  <details>
  <summary>Details from the library documentation</summary>

  The length for the unlimited dimension, if any, is the number of
  records written so far.

  nc_inq_dim_example3 Example

  Here is an example using nc_inq_dim() to determine the length of a
  dimension named lat, and the name and current maximum length of the
  unlimited dimension for an existing netCDF dataset named foo.nc:

  </details>

  **C implementation:** [ddim.c:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fddim.c&lang=en#line-467)

  Source: [ddim.c:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fddim.c&lang=en#line-419) · [netcdf.h:1110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1110) · [LMX adapter: document.lm2:76912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-76912)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_23dfbdd1c1a18237).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_dimname`](../../docs/core_catalog/bindings/document.lm2#L76407)

  Find out the name of a dimension.

  **Result:** ::NC_NOERR   No error.
  ::NC_EBADID  Not a valid ID.
  ::NC_EBADDIM Invalid dimension ID or name.

  **Upstream example:**

  ```c
     #include <netcdf.h>
     ...
     int status, ncid, latid, recid;
     size_t latlength, recs;
     char recname[NC_MAX_NAME+1];
     ...
     status = nc_open("foo.nc", NC_NOWRITE, &ncid);
     if (status != NC_NOERR) handle_error(status);
     status = nc_inq_unlimdim(ncid, &recid);
     if (status != NC_NOERR) handle_error(status);
     ...
     status = nc_inq_dimid(ncid, "lat", &latid);
     if (status != NC_NOERR) handle_error(status);
     status = nc_inq_dimlen(ncid, latid, &latlength);
     if (status != NC_NOERR) handle_error(status);

     status = nc_inq_dim(ncid, recid, recname, &recs);
     if (status != NC_NOERR) handle_error(status);
  ```

  **Call shape [`nc_inq_dimname`](../../docs/core_catalog/bindings/document.lm2#L76407):**

  ```lm2
  document\netcdf\netcdf\nc_inq_dimname(input_ncid input_dimid input_name)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  nc_inq_dim_example2 Example

  Here is an example using nc_inq_dim() to determine the length of a
  dimension named lat, and the name and current maximum length of the
  unlimited dimension for an existing netCDF dataset named foo.nc:

  </details>

  **C implementation:** [ddim.c:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fddim.c&lang=en#line-409)

  Source: [ddim.c:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fddim.c&lang=en#line-359) · [netcdf.h:1107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1107) · [LMX adapter: document.lm2:76393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-76393)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_b5ac0c795e290872).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_unlimdim`](../../docs/core_catalog/bindings/document.lm2#L78249)

  Find the ID of the unlimited dimension.

  **Result:** ::NC_NOERR  No error.
  ::NC_EBADID Not a valid ID.

  **Call shape [`nc_inq_unlimdim`](../../docs/core_catalog/bindings/document.lm2#L78249):**

  ```lm2
  document\netcdf\netcdf\nc_inq_unlimdim(input_ncid input_unlimdimidp)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function finds the ID of the unlimited dimension. For
  netCDF-4/HDF5 files (which may have more than one unlimited
  dimension), the ID of the first unlimited dimension is
  returned. For these files, nc_inq_unlimdims() will return all the
  unlimited dimension IDs.

  </details>

  **C implementation:** [ddim.c:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fddim.c&lang=en#line-350)

  Source: [ddim.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fddim.c&lang=en#line-327) · [netcdf.h:1081](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1081) · [LMX adapter: document.lm2:78238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-78238)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_5a931a36b0346fd9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_unlimdims`](../../docs/core_catalog/bindings/document.lm2#L78346)

  The next function is for NetCDF-4 only

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Bad group id.
  ::NC_ENOTNC4 Attempting a netCDF-4 operation on a netCDF-3
  file. NetCDF-4 operations can only be performed on files defined with
  a create mode which includes flag HDF5. (see nc_open).
  ::NC_ESTRICTNC3 This file was created with the strict
  netcdf-3 flag, therefore netcdf-4 operations are not allowed. (see
  nc_open).
  ::NC_EHDFERR An error was reported by the HDF5 layer.

  **Upstream example:**

  ```c
       #include <netcdf.h>
          ...
  #define ROMULUS "Romulus"
  #define REMUS "Remus"
  #define DIMS2 2
     printf("*** Testing file with two unlimited dimensions...");
     {
        int ncid, dimid[DIMS2];
        int unlimdimid_in[DIMS2];
        int nunlimdims_in;

        if (nc_create(FILE_NAME, NC_NETCDF4, &ncid)) ERR;
        if (nc_def_dim(ncid, REMUS, NC_UNLIMITED, &dimid[0])) ERR;
        if (nc_def_dim(ncid, ROMULUS, NC_UNLIMITED, &dimid[1])) ERR;

        ...
        if (nc_inq_unlimdims(ncid, &nunlimdims_in, unlimdimid_in)) ERR;
        if (nunlimdims_in != 2 || unlimdimid_in[0] != 0 || unlimdimid_in[1] != 1) ERR;
  ```

  **Call shape [`nc_inq_unlimdims`](../../docs/core_catalog/bindings/document.lm2#L78346):**

  ```lm2
  document\netcdf\netcdf\nc_inq_unlimdims(input_ncid input_nunlimdimsp input_unlimdimidsp)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Return number and list of unlimited dimensions.

  In netCDF-4 files, it's possible to have multiple unlimited
  dimensions. This function returns a list of the unlimited dimension
  ids visible in a group.

  Dimensions are visible in a group if they have been defined in that
  group, or any ancestor group.

  nc_inq_unlimdims_example Example

  Here is an example from nc_test4/tst_dims.c. In this example we create
  a file with two unlimited dimensions, and then call nc_inq_unlimdims()
  to check that there are 2 unlimited dimensions, and that they have
  dimids 0 and 1.

  This function will return one of the following values.

  </details>

  **C implementation:** [dvarinq.c:673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarinq.c&lang=en#line-673)

  Source: [dvarinq.c:608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarinq.c&lang=en#line-608) · [netcdf.h:1083](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1083) · [LMX adapter: document.lm2:78329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-78329)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_10452ccd88de5671).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_vardimid`](../../docs/core_catalog/bindings/document.lm2#L76578)

  Learn the dimension IDs associated with a variable.

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Bad ncid.
  ::NC_ENOTVAR Invalid variable ID.

  **Call shape [`nc_inq_vardimid`](../../docs/core_catalog/bindings/document.lm2#L76578):**

  ```lm2
  document\netcdf\netcdf\nc_inq_vardimid(input_ncid input_varid input_dimidsp)
  ```

  **C implementation:** [dvarinq.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarinq.c&lang=en#line-225)

  Source: [dvarinq.c:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdvarinq.c&lang=en#line-207) · [netcdf.h:1262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1262) · [LMX adapter: document.lm2:76567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-76567)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_d7116352207c3952).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_rename_dim`](../../docs/core_catalog/bindings/document.lm2#L72489)

  Rename a dimension.

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Not a valid ID.
  ::NC_EBADDIM Invalid dimension ID or name.
  ::NC_ENAMEINUSE String match to name in use
  ::NC_ENOMEM Memory allocation (malloc) failure
  ::NC_EPERM Write to read only
  ::NC_ENOTINDEFINE Not in define mode and new name is longer
  than old.

  **Upstream example:**

  ```c
     #include <netcdf.h>
     ...
     int status, ncid, latid;
     ...
     status = nc_open("foo.nc", NC_WRITE, &ncid);
     if (status != NC_NOERR) handle_error(status);
     ...
     status = nc_redef(ncid);
     if (status != NC_NOERR) handle_error(status);
     status = nc_inq_dimid(ncid, "lat", &latid);
     if (status != NC_NOERR) handle_error(status);
     status = nc_rename_dim(ncid, latid, "latitude");
     if (status != NC_NOERR) handle_error(status);
     status = nc_enddef(ncid);
     if (status != NC_NOERR) handle_error(status);
  ```

  **Call shape [`nc_rename_dim`](../../docs/core_catalog/bindings/document.lm2#L72489):**

  ```lm2
  document\netcdf\netcdf\nc_rename_dim(input_ncid input_dimid input_name)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function renames an existing dimension in a netCDF dataset
  open for writing. You cannot rename a dimension to have the same
  name as another dimension.

  For netCDF classic and 64-bit offset files, if the new name is
  longer than the old name, which has been flushed to disk, the
  netCDF dataset must be in define mode.

  For netCDF-4 files the length of the name is not checked against
  the length of the old name, even for classic model files. This is
  due to the difficulty of exactly reproducing classic library
  behavior in this case.

  nc_rename_dim_example Example

  Here is an example using nc_rename_dim to rename the dimension lat
  to latitude in an existing netCDF dataset named foo.nc:

  </details>

  **C implementation:** [ddim.c:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fddim.c&lang=en#line-285)

  Source: [ddim.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fddim.c&lang=en#line-225) · [netcdf.h:1113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1113) · [LMX adapter: document.lm2:72466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72466)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_340875e933582206).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncdimdef`](../../docs/core_catalog/bindings/document.lm2#L72163)

  **Result:** dimid or -1 for failure.

  **Call shape [`ncdimdef`](../../docs/core_catalog/bindings/document.lm2#L72163):**

  ```lm2
  document\netcdf\netcdf\ncdimdef(input_ncid input_name input_len)
  ```

  **C implementation:** [dv2i.c:726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=en#line-726)

  Source: [dv2i.c:711](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=en#line-711) · [netcdf.h:2069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-2069) · [LMX adapter: document.lm2:72153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72153)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_76001eb823c0d983).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncdimid`](../../docs/core_catalog/bindings/document.lm2#L72110)

  **Result:** dimid or -1 for failure.

  **Call shape [`ncdimid`](../../docs/core_catalog/bindings/document.lm2#L72110):**

  ```lm2
  document\netcdf\netcdf\ncdimid(input_ncid input_name)
  ```

  **C implementation:** [dv2i.c:761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=en#line-761)

  Source: [dv2i.c:748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=en#line-748) · [netcdf.h:2072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-2072) · [LMX adapter: document.lm2:72102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72102)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_da7b0194b430fe69).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncdiminq`](../../docs/core_catalog/bindings/document.lm2#L76451)

  **Result:** dimid or -1 for failure.

  **Call shape [`ncdiminq`](../../docs/core_catalog/bindings/document.lm2#L76451):**

  ```lm2
  document\netcdf\netcdf\ncdiminq(input_ncid input_dimid input_name input_lenp)
  ```

  **C implementation:** [dv2i.c:788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=en#line-788)

  Source: [dv2i.c:773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=en#line-773) · [netcdf.h:2075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-2075) · [LMX adapter: document.lm2:76440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-76440)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_db0ec307a8912372).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncdimrename`](../../docs/core_catalog/bindings/document.lm2#L72497)

  **Result:** dimid or -1 for failure.

  **Call shape [`ncdimrename`](../../docs/core_catalog/bindings/document.lm2#L72497):**

  ```lm2
  document\netcdf\netcdf\ncdimrename(input_ncid input_dimid input_name)
  ```

  **C implementation:** [dv2i.c:825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=en#line-825)

  Source: [dv2i.c:811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=en#line-811) · [netcdf.h:2078](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-2078) · [LMX adapter: document.lm2:72466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72466)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_f899902f4a83870e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncmpi_def_dim`](../../docs/core_catalog/bindings/document.lm2#L80474)

  Begin Define Mode Functions

  **Call shape [`ncmpi_def_dim`](../../docs/core_catalog/bindings/document.lm2#L80474):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_def_dim(input_ncid input_name input_len input_idp)
  ```

  **C implementation:** [dimension.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fdimension.c&lang=en#line-23)

  Source: [pnetcdf.h.in:808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-808) · [LMX adapter: document.lm2:80462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80462) · [pnetcdf.h.in:811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-811) · [LMX adapter: document.lm2:80462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80462)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_9c4267a96b0062c6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_dim`](../../docs/core_catalog/bindings/document.lm2#L83628)

  **Call shape [`ncmpi_inq_dim`](../../docs/core_catalog/bindings/document.lm2#L83628):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_dim(input_ncid input_dimid input_name input_lenp)
  ```

  **C implementation:** [dimension.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fdimension.c&lang=en#line-193)

  Source: [pnetcdf.h.in:866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-866) · [LMX adapter: document.lm2:83618](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83618) · [pnetcdf.m4:1145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1145)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_bac128a63afcf374).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_dimid`](../../docs/core_catalog/bindings/document.lm2#L80509)

  **Call shape [`ncmpi_inq_dimid`](../../docs/core_catalog/bindings/document.lm2#L80509):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_dimid(input_ncid input_name input_idp)
  ```

  **C implementation:** [dimension.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fdimension.c&lang=en#line-171)

  Source: [pnetcdf.h.in:863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-863) · [LMX adapter: document.lm2:80500](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80500) · [dimension.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fdimension.c&lang=en#line-168)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_d2045b7890a80e19).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_dimlen`](../../docs/core_catalog/bindings/document.lm2#L83505)

  This is an independent subroutine.

  **Call shape [`ncmpi_inq_dimlen`](../../docs/core_catalog/bindings/document.lm2#L83505):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_dimlen(input_ncid input_dimid input_lenp)
  ```

  **C implementation:** [dimension.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fdimension.c&lang=en#line-224)

  Source: [dimension.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fdimension.c&lang=en#line-222) · [pnetcdf.h.in:872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-872) · [LMX adapter: document.lm2:83496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83496)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_d735dc383d14dcd4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_dimname`](../../docs/core_catalog/bindings/document.lm2#L83582)

  **Call shape [`ncmpi_inq_dimname`](../../docs/core_catalog/bindings/document.lm2#L83582):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_dimname(input_ncid input_dimid input_name)
  ```

  **C implementation:** [dimension.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fdimension.c&lang=en#line-214)

  Source: [pnetcdf.h.in:869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-869) · [LMX adapter: document.lm2:83574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83574) · [pnetcdf.m4:1145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1145)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_a9c22d12ff2728bb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_unlimdim`](../../docs/core_catalog/bindings/document.lm2#L95714)

  ----< ncmpi_inq_unlimdim() >-----------------------------------------------

  **Call shape [`ncmpi_inq_unlimdim`](../../docs/core_catalog/bindings/document.lm2#L95714):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_unlimdim(input_ncid input_unlimdimidp)
  ```

  **C implementation:** [file.c:2272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=en#line-2272)

  Source: [file.c:2270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=en#line-2270) · [pnetcdf.h.in:860](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-860) · [LMX adapter: document.lm2:95706](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-95706)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_ea91c410cd862f36).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_vardimid`](../../docs/core_catalog/bindings/document.lm2#L90169)

  **Call shape [`ncmpi_inq_vardimid`](../../docs/core_catalog/bindings/document.lm2#L90169):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_vardimid(input_ncid input_varid input_dimidsp)
  ```

  **C implementation:** [variable.c:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fvariable.c&lang=en#line-436)

  Source: [pnetcdf.h.in:891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-891) · [LMX adapter: document.lm2:90161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-90161) · [variable.c:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fvariable.c&lang=en#line-433)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_ed6b17b4bb4922af).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_rename_dim`](../../docs/core_catalog/bindings/document.lm2#L80620)

  **Call shape [`ncmpi_rename_dim`](../../docs/core_catalog/bindings/document.lm2#L80620):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_rename_dim(input_ncid input_dimid input_name)
  ```

  **C implementation:** [dimension.c:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fdimension.c&lang=en#line-234)

  Source: [pnetcdf.h.in:818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-818) · [LMX adapter: document.lm2:80612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80612) · [pnetcdf.m4:1145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1145)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_d14f76aa6740801d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Array (data type)](https://en.wikipedia.org/wiki/Array_%28data_type%29) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Wikipedia: Array (data structure)](https://en.wikipedia.org/wiki/Array_%28data_structure%29) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

<a id="purpose-storage"></a>
## Storage, filters and cache

Alignment, chunk caches and filters configure storage and access. File-level and variable-level settings have different scopes.

| Arguments | Meaning and use |
| --- | --- |
| `ncid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `path` | An object/attribute name or file path. For inq operations, a name is either a lookup key or a returned value as defined by the method signature. |
| `size`, `sizep`, `id`, `nelems`, `nelemsp`, `preemption`, `preemptionp`, `threshold` | Chunk-cache capacity/entry count, eviction policy, alignment or a filter and parameter array. Inq retrieves current settings; set/def supplies new ones. |
| `info`, `thresholdp`, `alignmentp`, `mode`, `ncidp`, `mem` | Current-alignment outputs, open mode and file-ID result; mem describes in-memory input, and info supplies parallel-open settings. |

- [`document\netcdf\NC_NOOP_inq_filter_avail`](../../docs/core_catalog/bindings/document.lm2#L78652)

  No-op for filter availability check. Always returns NC_ENOFILTER.

  **Result:** ::NC_ENOFILTER No filter available.

  **Call shape [`NC_NOOP_inq_filter_avail`](../../docs/core_catalog/bindings/document.lm2#L78652):**

  ```lm2
  document\netcdf\netcdf\NC_NOOP_inq_filter_avail(input_ncid input_id)
  ```

  **C implementation:** [dnotnc4.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-157)

  Source: [dnotnc4.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdnotnc4.c&lang=en#line-147) · [netcdf_dispatch.h.in:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=en#line-194) · [LMX adapter: document.lm2:78643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-78643)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_feeadc2aedcec297).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_close_memio`](../../docs/core_catalog/bindings/document.lm2#L78085)

  Close memory file and return the final memory state

  **Result:** ::NC_NOERR No error.

  ::NC_EBADID Invalid id passed.

  ::NC_ENOMEM Out of memory.

  ::NC_EDISKLESS if the file was not created as an inmemory file.

  ::NC_EBADGRPID ncid did not contain the root group id of this
  file. (NetCDF-4 only).

  <h1>Example</h1>

  Here is an example using nc_close_mem to finish the definitions of a new
  netCDF dataset named foo.nc, return the final memory,
  and release its netCDF ID:

  **Upstream example:**

  ```c
      #include <netcdf.h>
      ...
      int status = NC_NOERR;
      int ncid;
      NC_memio finalmem;
      size_t initialsize = 65000;
      ...
      status = nc_create_mem("foo.nc", NC_NOCLOBBER, initialsize, &ncid);
      if (status != NC_NOERR) handle_error(status);
      ...   create dimensions, variables, attributes
      status = nc_close_memio(ncid,&finalmem);
      if (status != NC_NOERR) handle_error(status);
  ```

  **Call shape [`nc_close_memio`](../../docs/core_catalog/bindings/document.lm2#L78085):**

  ```lm2
  document\netcdf\netcdf\nc_close_memio(input_ncid input_info)
  ```

  **C implementation:** [dfile.c:1389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=en#line-1389)

  Source: [dfile.c:1346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=en#line-1346) · [netcdf_mem.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_mem.h&lang=en#line-43) · [LMX adapter: document.lm2:78072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-78072)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_d08bc35e06f48d4e).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_alignment`](../../docs/core_catalog/bindings/document.lm2#L79187)

  Get the global alignment property

  **Result:** ::NC_NOERR No error.
  ::NC_EINVAL Invalid input.

  **Call shape [`nc_get_alignment`](../../docs/core_catalog/bindings/document.lm2#L79187):**

  ```lm2
  document\netcdf\netcdf\nc_get_alignment(input_thresholdp input_alignmentp)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Provide get function to retrieve global data alignment
  information.

  The nc_get_alignment function return the last values set by
  nc_set_alignment.  If nc_set_alignment has not been called, then
  it returns the value 0 for both threshold and alignment.

  </details>

  **C implementation:** [ddispatch.c:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fddispatch.c&lang=en#line-386)

  Source: [ddispatch.c:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fddispatch.c&lang=en#line-368) · [netcdf.h:636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-636) · [LMX adapter: document.lm2:79179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-79179)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_0588944245a3d8da).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_chunk_cache`](../../docs/core_catalog/bindings/document.lm2#L78869)

  Get the cache size, nelems, and preemption policy.

  **Result:** ::NC_NOERR No error.

  **Call shape [`nc_get_chunk_cache`](../../docs/core_catalog/bindings/document.lm2#L78869):**

  ```lm2
  document\netcdf\netcdf\nc_get_chunk_cache(input_sizep input_nelemsp input_preemptionp)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Get current netCDF chunk cache settings. These settings may be
  changed with nc_set_chunk_cache(). This function does not get the
  settings from HDF5, it simply reports the current netCDF chunk
  cache settings.

  </details>

  **C implementation:** [nc4cache.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibsrc4%2Fnc4cache.c&lang=en#line-95)

  Source: [nc4cache.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibsrc4%2Fnc4cache.c&lang=en#line-77) · [netcdf.h:1034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1034) · [LMX adapter: document.lm2:78859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-78859)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_2a6fb5f72a644fa5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_meta_block_size`](../../docs/core_catalog/bindings/document.lm2#L79223)

  Get the global minimum HDF5 metadata block size property.

  **Result:** ::NC_NOERR No error.

  **Call shape [`nc_get_meta_block_size`](../../docs/core_catalog/bindings/document.lm2#L79223):**

  ```lm2
  document\netcdf\netcdf\nc_get_meta_block_size(input_sizep)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Retrieve the current global minimum HDF5 metadata block size.

  Returns the value most recently set by nc_set_meta_block_size. If
  nc_set_meta_block_size has not been called, or was last called with size
  0, sizep is set to 0 on return.

  </details>

  **C implementation:** [ddispatch.c:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fddispatch.c&lang=en#line-464)

  Source: [ddispatch.c:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fddispatch.c&lang=en#line-450) · [netcdf.h:644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-644) · [LMX adapter: document.lm2:79215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-79215)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_509d295909f9df1d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_base_pe`](../../docs/core_catalog/bindings/document.lm2#L78234)

  Learn base PE.

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Invalid ncid passed.

  **Call shape [`nc_inq_base_pe`](../../docs/core_catalog/bindings/document.lm2#L78234):**

  ```lm2
  document\netcdf\netcdf\nc_inq_base_pe(input_ncid input_pe)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: This function was used in the old days with the Cray at
  NCAR. The Cray is long gone, and this call is now meaningless. The
  value returned for pe is always 0.

  </details>

  **C implementation:** [dfile.c:1527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=en#line-1527)

  Source: [dfile.c:1512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=en#line-1512) · [netcdf.h:1987](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1987) · [LMX adapter: document.lm2:78225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-78225)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_8827463b4d15fc24).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_filter_avail`](../../docs/core_catalog/bindings/document.lm2#L78661)

  See if filter is available

  **Result:** NC_NOERR if the filter is available
  NC_EBADID if ncid is invalid
  NC_ENOFILTER if filter is not available.

  **Call shape [`nc_inq_filter_avail`](../../docs/core_catalog/bindings/document.lm2#L78661):**

  ```lm2
  document\netcdf\netcdf\nc_inq_filter_avail(input_ncid input_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Test if filter is available. Would prefer
  returning a list of all available filters, but HDF5
  does not support that capability.

  </details>

  **C implementation:** [dfilter.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfilter.c&lang=en#line-209)

  Source: [dfilter.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfilter.c&lang=en#line-195) · [netcdf_filter.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_filter.h&lang=en#line-97) · [LMX adapter: document.lm2:78643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-78643)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_cff2cfe399a5d19a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_open_memio`](../../docs/core_catalog/bindings/document.lm2#L71716)

  Alternative to nc_open_mem with extended capabilities See docs/inmemory.md

  **Result:** ::NC_NOERR No error.

  ::NC_ENOMEM Out of memory.

  ::NC_EDISKLESS diskless io is not enabled for fails.

  ::NC_EINVAL, etc. other errors also returned by nc_open.

  <h1>Examples</h1>

  Here is an example using nc_open_memio() to open an existing netCDF dataset
  named foo.nc for read-only, non-shared access. It differs from the nc_open_mem()
  example in that it uses a parameter block.

  **Upstream example:**

  ```c
      #include <netcdf.h>
      #include <netcdf_mem.h>
      ...
      int status = NC_NOERR;
      int ncid;
      NC_memio params;
      ...
      params.size = <compute file size of foo.nc in bytes>;
      params.memory = malloc(size);
      params.flags = <see netcdf_mem.h>
      ...
      status = nc_open_memio("foo.nc", 0, &params, &ncid);
      if (status != NC_NOERR) handle_error(status);
  ```

  **Call shape [`nc_open_memio`](../../docs/core_catalog/bindings/document.lm2#L71716):**

  ```lm2
  document\netcdf\netcdf\nc_open_memio(input_path input_mode input_info input_ncidp)
  ```

  **C implementation:** [dfile.c:871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=en#line-871)

  Source: [dfile.c:822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=en#line-822) · [netcdf_mem.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_mem.h&lang=en#line-38) · [LMX adapter: document.lm2:71699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-71699)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_84d78c272ed4270f).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_set_alignment`](../../docs/core_catalog/bindings/document.lm2#L71520)

  Set the global alignment property

  **Result:** ::NC_NOERR No error.
  ::NC_EINVAL Invalid input.

  **Call shape [`nc_set_alignment`](../../docs/core_catalog/bindings/document.lm2#L71520):**

  ```lm2
  document\netcdf\netcdf\nc_set_alignment(input_threshold input_alignment)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Provide a function to store global data alignment
  information.
  Repeated calls to nc_set_alignment will overwrite any existing values.

  If defined, then for every file created or opened after the call to
  nc_set_alignment, and for every new variable added to the file, the
  most recently set threshold and alignment values will be applied
  to that variable.

  The nc_set_alignment function causes new data written to a
  netCDF-4 file to be aligned on disk to a specified block
  size. To be effective, alignment should be the system disk block
  size, or a multiple of it. This setting is effective with MPI
  I/O and other parallel systems.

  This is a trade-off of write speed versus file size. Alignment
  leaves holes between file objects. The default of no alignment
  writes file objects contiguously, without holes. Alignment has
  no impact on file readability.

  Alignment settings apply only indirectly, through the file open
  functions. Call nc_set_alignment first, then nc_create or
  nc_open for one or more files. Current alignment settings are
  locked in when each file is opened, then forgotten when the same
  file is closed. For illustration, it is possible to write
  different files at the same time with different alignments, by
  interleaving nc_set_alignment and nc_open calls.

  Alignment applies to all newly written low-level file objects at
  or above the threshold size, including chunks of variables,
  attributes, and internal infrastructure. Alignment is not locked
  in to a data variable. It can change between data chunks of the
  same variable, based on a file's history.

  Refer to H5Pset_alignment in HDF5 documentation for more
  specific details, interactions, and additional rules.

  </details>

  **C implementation:** [ddispatch.c:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fddispatch.c&lang=en#line-359)

  Source: [ddispatch.c:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fddispatch.c&lang=en#line-312) · [netcdf.h:632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-632) · [LMX adapter: document.lm2:71512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-71512)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_fac1dc020b16d9c4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_set_base_pe`](../../docs/core_catalog/bindings/document.lm2#L71353)

  Sets base processing element (ignored).

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Invalid ncid passed.

  **Call shape [`nc_set_base_pe`](../../docs/core_catalog/bindings/document.lm2#L71353):**

  ```lm2
  document\netcdf\netcdf\nc_set_base_pe(input_ncid input_pe)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: This function was used in the old days with the Cray at
  NCAR. The Cray is long gone, and this call is supported only for
  backward compatibility.

  </details>

  **C implementation:** [dfile.c:1551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=en#line-1551)

  Source: [dfile.c:1536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdfile.c&lang=en#line-1536) · [netcdf.h:1984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1984) · [LMX adapter: document.lm2:71345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-71345)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_24a55a77eead9bfb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_set_chunk_cache`](../../docs/core_catalog/bindings/document.lm2#L78989)

  Set the cache size, nelems, and preemption policy.

  **Result:** ::NC_NOERR No error.
  ::NC_EINVAL Bad preemption.

  **Call shape [`nc_set_chunk_cache`](../../docs/core_catalog/bindings/document.lm2#L78989):**

  ```lm2
  document\netcdf\netcdf\nc_set_chunk_cache(input_size input_nelems input_preemption)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Set chunk cache size. Only affects netCDF-4/HDF5 files
  opened/created *after* it is called.

  The HDF5 chunk cache for each dataset is used by HDF5 when reading
  and writing files. The size of the chunk cache can be set with this
  function (for all variables in the file) or on a variable basis
  with nc_set_var_chunk_cache().

  Increasing the size of the cache only helps if data access patterns
  support it. If data is read in one sequential pass through the
  file, then the cache will not help much. If data are read from the
  same file multiple times, the chunk cache can improve performance.

  The current settings for the file level chunk cache can be obtained
  with nc_get_chunk_cache().

  For more information on HDF5 caching, see
  https://support.hdfgroup.org/HDF5/doc/RM/RM_H5P.html#Property-SetCache.

  </details>

  **C implementation:** [nc4cache.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibsrc4%2Fnc4cache.c&lang=en#line-66)

  Source: [nc4cache.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibsrc4%2Fnc4cache.c&lang=en#line-16) · [netcdf.h:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1030) · [LMX adapter: document.lm2:78969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-78969)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_a5e31e3fae1c95fd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_set_meta_block_size`](../../docs/core_catalog/bindings/document.lm2#L79267)

  Set the global minimum HDF5 metadata block size property.

  **Result:** ::NC_NOERR No error.

  **Call shape [`nc_set_meta_block_size`](../../docs/core_catalog/bindings/document.lm2#L79267):**

  ```lm2
  document\netcdf\netcdf\nc_set_meta_block_size(input_size)
  ```

  <a id="worked-capi_9d464f50b7e6f1ea"></a>
  **LMX example · `nc_set_meta_block_size`**

  Check whether `nc_set_meta_block_size` succeeded.

  ```lm2
  int:
      status := document\netcdf\netcdf\nc_set_meta_block_size(size)
      succeeded := status = 0
  ```

  Success gives 1. On failure `status` retains the original diagnostic code.

  <details>
  <summary>Details from the library documentation</summary>

  Set the global minimum HDF5 metadata block size.

  If defined (size > 0), this value is passed as the FAPL meta_block_size
  argument to H5Pset_meta_block_size for every netCDF-4/HDF5 file created
  or opened after this call. Setting size to 0 disables the override and
  allows HDF5 to use its built-in default (2048 bytes).

  HDF5 writes metadata — chunk index B-trees, attribute headers, and other
  bookkeeping structures — into a contiguous block at the beginning of the
  file. When the block is exhausted, HDF5 appends a new block after the
  current data and records its address at the end of the previous block,
  creating a linked chain. A reader must issue one additional I/O request
  per link in the chain, which is costly over remote storage. A
  sufficiently large meta_block_size keeps all metadata in a single
  allocation and eliminates that traversal overhead.

  Repeated calls overwrite the previous value. The setting is global and
  not per-file; it applies to all files created or opened after this call
  until the process exits or the setting is changed.

  Call nc_set_meta_block_size before nc_create or nc_open. The setting is
  locked in when the file is opened and forgotten when the file is closed.
  Multiple files with different values can coexist by interleaving
  nc_set_meta_block_size and nc_create/nc_open calls.

  Refer to H5Pset_meta_block_size in the HDF5 documentation for
  implementation specifics, defaults, and interactions with other FAPL
  properties.

  </details>

  **C implementation:** [ddispatch.c:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fddispatch.c&lang=en#line-442)

  Source: [ddispatch.c:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fddispatch.c&lang=en#line-405) · [netcdf.h:640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-640) · [LMX adapter: document.lm2:79260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-79260)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_9d464f50b7e6f1ea).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_show_metadata`](../../docs/core_catalog/bindings/document.lm2#L71279)

  Show the netCDF library's in-memory metadata for a file.

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Bad ncid.

  **Call shape [`nc_show_metadata`](../../docs/core_catalog/bindings/document.lm2#L71279):**

  ```lm2
  document\netcdf\netcdf\nc_show_metadata(input_ncid)
  ```

  **C implementation:** [dgroup.c:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdgroup.c&lang=en#line-333)

  Source: [dgroup.c:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdgroup.c&lang=en#line-325) · [netcdf.h:1953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1953) · [LMX adapter: document.lm2:71225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-71225)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_c4d7a645dd224365).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncaux_class_alignment`](../../docs/core_catalog/bindings/document.lm2#L78479)

  **Call shape [`ncaux_class_alignment`](../../docs/core_catalog/bindings/document.lm2#L78479):**

  ```lm2
  document\netcdf\netcdf\ncaux_class_alignment(input_ncclass input_alignp)
  ```

  **C implementation:** [daux.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdaux.c&lang=en#line-209)

  Source: [daux.c:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdaux.c&lang=en#line-204) · [netcdf_aux.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_aux.h&lang=en#line-85) · [LMX adapter: document.lm2:78472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-78472)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_72273e0825b2e34f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncaux_h5filterspec_fix8`](../../docs/core_catalog/bindings/document.lm2#L78909)

  This function implements the 8-byte conversion algorithms for HDF5 Before calling *nc_def_var_filter* (unless *NC_parsefilterspec* was used), the client must call this function with the decode argument set to 0. Inside the filter code, this function should be called with the decode argument set to 1.

  **Call shape [`ncaux_h5filterspec_fix8`](../../docs/core_catalog/bindings/document.lm2#L78909):**

  ```lm2
  document\netcdf\netcdf\ncaux_h5filterspec_fix8(input_mem input_decode)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mem8 is a pointer to the 8-byte value either to fix.
  decode is 1 if the function should apply the 8-byte decoding algorithm
  else apply the encoding algorithm.

  </details>

  **C implementation:** [daux.c:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdaux.c&lang=en#line-401)

  Source: [daux.c:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdaux.c&lang=en#line-388) · [netcdf_aux.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_aux.h&lang=en#line-73) · [LMX adapter: document.lm2:78899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-78899)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_42104e179737e248).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncaux_h5filterspec_free`](../../docs/core_catalog/bindings/document.lm2#L79255)

  **Call shape [`ncaux_h5filterspec_free`](../../docs/core_catalog/bindings/document.lm2#L79255):**

  ```lm2
  document\netcdf\netcdf\ncaux_h5filterspec_free(input_f)
  ```

  **C implementation:** [daux.c:643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdaux.c&lang=en#line-643)

  Source: [netcdf_aux.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_aux.h&lang=en#line-72) · [LMX adapter: document.lm2:79250](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-79250)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_738a2f517956e1e0).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

<a id="purpose-support"></a>
## Supporting lists, strings and data

Helper arrays, lists and field descriptions support netCDF compound data. File helpers read and write byte blocks whose buffers have separate lifetimes.

| Arguments | Meaning and use |
| --- | --- |
| `ncid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `filename`, `name` | An object/attribute name or file path. For inq operations, a name is either a lookup key or a returned value as defined by the method signature. |
| `xtypeid` | The stored/transferred value’s type. Arguments ending in p return a type ID where the method creates or queries one. |
| `vs`, `l`, `pos`, `elem`, `index`, `content`, `contents`, `memory` | A helper list/range, element index and stored data. Byte contents have a length; typed-data helpers additionally take a datatype and element count. |

- [`document\netcdf\nc_advise`](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_3f0e83a88e0a1a8b)

  **Call form `nc_advise`:** variadic arguments require a finite typed specialization

  **C implementation:** [dv2i.c:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=en#line-466)

  Source: [netcdf.h:2032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-2032) · [LMX description: scientific_formats_netcdf.lmx:260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fscientific_formats_netcdf.lmx&lang=en#line-260) · [dv2i.c:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=en#line-461)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_3f0e83a88e0a1a8b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncaux_add_field`](../../docs/core_catalog/bindings/document.lm2#L78822)

  **Call shape [`ncaux_add_field`](../../docs/core_catalog/bindings/document.lm2#L78822):**

  ```lm2
  document\netcdf\netcdf\ncaux_add_field(input_tag input_name input_field_type input_ndims input_dimsizes)
  ```

  **C implementation:** [daux.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdaux.c&lang=en#line-126)

  Source: [netcdf_aux.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_aux.h&lang=en#line-96) · [LMX adapter: document.lm2:78809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-78809)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_19e39dddf48a17da).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncaux_dump_data`](../../docs/core_catalog/bindings/document.lm2#L77820)

  **Call shape [`ncaux_dump_data`](../../docs/core_catalog/bindings/document.lm2#L77820):**

  ```lm2
  document\netcdf\netcdf\ncaux_dump_data(input_ncid input_xtypeid input_memory input_count input_buf)
  ```

  **C implementation:** [daux.c:960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdaux.c&lang=en#line-960)

  Source: [netcdf_aux.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_aux.h&lang=en#line-54) · [LMX adapter: document.lm2:77806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-77806)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_a5f90b7e05bef961).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncaux_readfile`](../../docs/core_catalog/bindings/document.lm2#L72019)

  Wrappers to export selected functions from libnetcdf

  **Call shape [`ncaux_readfile`](../../docs/core_catalog/bindings/document.lm2#L72019):**

  ```lm2
  document\netcdf\netcdf\ncaux_readfile(input_filename input_sizep input_content)
  ```

  **C implementation:** [daux.c:866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdaux.c&lang=en#line-866)

  Source: [daux.c:863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdaux.c&lang=en#line-863) · [netcdf_aux.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_aux.h&lang=en#line-76) · [LMX adapter: document.lm2:72009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72009)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_14f2615eb49721b1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncaux_writefile`](../../docs/core_catalog/bindings/document.lm2#L72070)

  **Call shape [`ncaux_writefile`](../../docs/core_catalog/bindings/document.lm2#L72070):**

  ```lm2
  document\netcdf\netcdf\ncaux_writefile(input_filename input_size input_content)
  ```

  **C implementation:** [daux.c:880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdaux.c&lang=en#line-880)

  Source: [netcdf_aux.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_aux.h&lang=en#line-79) · [LMX adapter: document.lm2:72061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72061)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_c76db778a1f93c33).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\vlistexpand`](../../docs/core_catalog/bindings/document.lm2#L79132)

  **Call shape [`vlistexpand`](../../docs/core_catalog/bindings/document.lm2#L79132):**

  ```lm2
  document\netcdf\netcdf\vlistexpand(input_l)
  ```

  **Implementation in header:** [netcdf_vutils.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=en#line-95) · [LMX adapter: document.lm2:79128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-79128)

  Source: [netcdf_vutils.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=en#line-40) · [LMX adapter: document.lm2:79128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-79128)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_5719671dd8dbbeed).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\vlistfirst`](../../docs/core_catalog/bindings/document.lm2#L79124)

  **Call shape [`vlistfirst`](../../docs/core_catalog/bindings/document.lm2#L79124):**

  ```lm2
  document\netcdf\netcdf\vlistfirst(input_l)
  ```

  **Implementation in header:** [netcdf_vutils.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=en#line-132) · [LMX adapter: document.lm2:79119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-79119)

  Source: [netcdf_vutils.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=en#line-43) · [LMX adapter: document.lm2:79119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-79119)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_c6c2856cbdb1fcd5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\vlistfree`](../../docs/core_catalog/bindings/document.lm2#L79137)

  **Call shape [`vlistfree`](../../docs/core_catalog/bindings/document.lm2#L79137):**

  ```lm2
  document\netcdf\netcdf\vlistfree(input_l)
  ```

  **Implementation in header:** [netcdf_vutils.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=en#line-87) · [LMX adapter: document.lm2:79128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-79128)

  Source: [netcdf_vutils.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=en#line-39) · [LMX adapter: document.lm2:79128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-79128)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_4b8583f265ae9656).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\vlistfreeall`](../../docs/core_catalog/bindings/document.lm2#L79142)

  **Call shape [`vlistfreeall`](../../docs/core_catalog/bindings/document.lm2#L79142):**

  ```lm2
  document\netcdf\netcdf\vlistfreeall(input_l)
  ```

  **Implementation in header:** [netcdf_vutils.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=en#line-174) · [LMX adapter: document.lm2:79128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-79128)

  Source: [netcdf_vutils.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=en#line-46) · [LMX adapter: document.lm2:79128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-79128)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_b9a04dabbb2dc566).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\vlistget`](../../docs/core_catalog/bindings/document.lm2#L78684)

  **Call shape [`vlistget`](../../docs/core_catalog/bindings/document.lm2#L78684):**

  ```lm2
  document\netcdf\netcdf\vlistget(input_l input_index)
  ```

  **Implementation in header:** [netcdf_vutils.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=en#line-115) · [LMX adapter: document.lm2:78677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-78677)

  Source: [netcdf_vutils.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=en#line-41) · [LMX adapter: document.lm2:78677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-78677)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_c3dc5c0526ad8445).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\vlistinsert`](../../docs/core_catalog/bindings/document.lm2#L78708)

  **Call shape [`vlistinsert`](../../docs/core_catalog/bindings/document.lm2#L78708):**

  ```lm2
  document\netcdf\netcdf\vlistinsert(input_l input_pos input_elem)
  ```

  **Implementation in header:** [netcdf_vutils.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=en#line-145) · [LMX adapter: document.lm2:78700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-78700)

  Source: [netcdf_vutils.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=en#line-44) · [LMX adapter: document.lm2:78700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-78700)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_ea16cc0be2a84f21).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\vlistnew`](../../docs/core_catalog/bindings/document.lm2#L79069)

  Forward

  **Call shape [`vlistnew`](../../docs/core_catalog/bindings/document.lm2#L79069):**

  ```lm2
  document\netcdf\netcdf\vlistnew()
  ```

  **Implementation in header:** [netcdf_vutils.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=en#line-77) · [LMX adapter: document.lm2:79063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-79063)

  Source: [netcdf_vutils.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=en#line-37) · [LMX adapter: document.lm2:79063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-79063) · [netcdf_vutils.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=en#line-38) · [LMX adapter: document.lm2:79063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-79063)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_24dd40c8bff6cc62).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\vlistpush`](../../docs/core_catalog/bindings/document.lm2#L78672)

  **Call shape [`vlistpush`](../../docs/core_catalog/bindings/document.lm2#L78672):**

  ```lm2
  document\netcdf\netcdf\vlistpush(input_l input_elem)
  ```

  **Implementation in header:** [netcdf_vutils.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=en#line-123) · [LMX adapter: document.lm2:78666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-78666)

  Source: [netcdf_vutils.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=en#line-42) · [LMX adapter: document.lm2:78666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-78666)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_926620eb57bfc2e1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\vlistremove`](../../docs/core_catalog/bindings/document.lm2#L78695)

  **Call shape [`vlistremove`](../../docs/core_catalog/bindings/document.lm2#L78695):**

  ```lm2
  document\netcdf\netcdf\vlistremove(input_l input_pos)
  ```

  **Implementation in header:** [netcdf_vutils.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=en#line-159) · [LMX adapter: document.lm2:78688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-78688)

  Source: [netcdf_vutils.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=en#line-45) · [LMX adapter: document.lm2:78688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-78688)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_13977f82cee124a3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\vsappend`](../../docs/core_catalog/bindings/document.lm2#L78719)

  **Call shape [`vsappend`](../../docs/core_catalog/bindings/document.lm2#L78719):**

  ```lm2
  document\netcdf\netcdf\vsappend(input_vs input_elem)
  ```

  **Implementation in header:** [netcdf_vutils.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=en#line-242) · [LMX adapter: document.lm2:78713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-78713)

  Source: [netcdf_vutils.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=en#line-51) · [LMX adapter: document.lm2:78713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-78713)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_fd9e4e78ff86de1e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\vsappendn`](../../docs/core_catalog/bindings/document.lm2#L78732)

  **Call shape [`vsappendn`](../../docs/core_catalog/bindings/document.lm2#L78732):**

  ```lm2
  document\netcdf\netcdf\vsappendn(input_vs input_elem input_n)
  ```

  **Implementation in header:** [netcdf_vutils.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=en#line-222) · [LMX adapter: document.lm2:78724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-78724)

  Source: [netcdf_vutils.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=en#line-50) · [LMX adapter: document.lm2:78724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-78724)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_87ea651f35fc039f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\vsclone`](../../docs/core_catalog/bindings/document.lm2#L79152)

  **Call shape [`vsclone`](../../docs/core_catalog/bindings/document.lm2#L79152):**

  ```lm2
  document\netcdf\netcdf\vsclone(input_vs)
  ```

  **Implementation in header:** [netcdf_vutils.h:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=en#line-384) · [LMX adapter: document.lm2:79147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-79147)

  Source: [netcdf_vutils.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=en#line-59) · [LMX adapter: document.lm2:79147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-79147)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_6270f0a19da664c1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\vsexpand`](../../docs/core_catalog/bindings/document.lm2#L79169)

  **Call shape [`vsexpand`](../../docs/core_catalog/bindings/document.lm2#L79169):**

  ```lm2
  document\netcdf\netcdf\vsexpand(input_vs)
  ```

  **Implementation in header:** [netcdf_vutils.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=en#line-201) · [LMX adapter: document.lm2:79165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-79165)

  Source: [netcdf_vutils.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=en#line-49) · [LMX adapter: document.lm2:79165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-79165)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_882244810747fdac).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\vsextract`](../../docs/core_catalog/bindings/document.lm2#L79161)

  **Call shape [`vsextract`](../../docs/core_catalog/bindings/document.lm2#L79161):**

  ```lm2
  document\netcdf\netcdf\vsextract(input_vs)
  ```

  **Implementation in header:** [netcdf_vutils.h:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=en#line-402) · [LMX adapter: document.lm2:79156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-79156)

  Source: [netcdf_vutils.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=en#line-57) · [LMX adapter: document.lm2:79156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-79156)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_2d8a083a160de61b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\vsfree`](../../docs/core_catalog/bindings/document.lm2#L79174)

  **Call shape [`vsfree`](../../docs/core_catalog/bindings/document.lm2#L79174):**

  ```lm2
  document\netcdf\netcdf\vsfree(input_vs)
  ```

  **Implementation in header:** [netcdf_vutils.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=en#line-193) · [LMX adapter: document.lm2:79165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-79165)

  Source: [netcdf_vutils.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=en#line-48) · [LMX adapter: document.lm2:79165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-79165)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_180b42b8c2548ae1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\vsgetp`](../../docs/core_catalog/bindings/document.lm2#L78757)

  **Call shape [`vsgetp`](../../docs/core_catalog/bindings/document.lm2#L78757):**

  ```lm2
  document\netcdf\netcdf\vsgetp(input_vs input_index)
  ```

  **Implementation in header:** [netcdf_vutils.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=en#line-372) · [LMX adapter: document.lm2:78750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-78750)

  Source: [netcdf_vutils.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=en#line-58) · [LMX adapter: document.lm2:78750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-78750)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_db764dd8d4e55a47).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\vsinsertn`](../../docs/core_catalog/bindings/document.lm2#L78792)

  **Call shape [`vsinsertn`](../../docs/core_catalog/bindings/document.lm2#L78792):**

  ```lm2
  document\netcdf\netcdf\vsinsertn(input_vs input_pos input_s input_slen)
  ```

  **Implementation in header:** [netcdf_vutils.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=en#line-259) · [LMX adapter: document.lm2:78782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-78782)

  Source: [netcdf_vutils.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=en#line-52) · [LMX adapter: document.lm2:78782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-78782) · [netcdf_vutils.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=en#line-253) · [LMX adapter: document.lm2:78782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-78782)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_0ac1f4db248178f0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\vsnew`](../../docs/core_catalog/bindings/document.lm2#L79077)

  **Call shape [`vsnew`](../../docs/core_catalog/bindings/document.lm2#L79077):**

  ```lm2
  document\netcdf\netcdf\vsnew()
  ```

  **Implementation in header:** [netcdf_vutils.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=en#line-183) · [LMX adapter: document.lm2:79072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-79072)

  Source: [netcdf_vutils.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=en#line-47) · [LMX adapter: document.lm2:79072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-79072)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_373ec333ed3118bf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\vsremoven`](../../docs/core_catalog/bindings/document.lm2#L78804)

  **Call shape [`vsremoven`](../../docs/core_catalog/bindings/document.lm2#L78804):**

  ```lm2
  document\netcdf\netcdf\vsremoven(input_vs input_pos input_elide)
  ```

  **Implementation in header:** [netcdf_vutils.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=en#line-310) · [LMX adapter: document.lm2:78797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-78797)

  Source: [netcdf_vutils.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=en#line-53) · [LMX adapter: document.lm2:78797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-78797) · [netcdf_vutils.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=en#line-305) · [LMX adapter: document.lm2:78797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-78797)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_bc7e778c59af9dc7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\vssetalloc`](../../docs/core_catalog/bindings/document.lm2#L78767)

  **Call shape [`vssetalloc`](../../docs/core_catalog/bindings/document.lm2#L78767):**

  ```lm2
  document\netcdf\netcdf\vssetalloc(input_vs input_newalloc)
  ```

  **Implementation in header:** [netcdf_vutils.h:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=en#line-339) · [LMX adapter: document.lm2:78761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-78761)

  Source: [netcdf_vutils.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=en#line-54) · [LMX adapter: document.lm2:78761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-78761) · [netcdf_vutils.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=en#line-335) · [LMX adapter: document.lm2:78761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-78761)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_8f4e0e45c56aebfe).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\vssetcontents`](../../docs/core_catalog/bindings/document.lm2#L78745)

  **Call shape [`vssetcontents`](../../docs/core_catalog/bindings/document.lm2#L78745):**

  ```lm2
  document\netcdf\netcdf\vssetcontents(input_vs input_contents input_length)
  ```

  **Implementation in header:** [netcdf_vutils.h:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=en#line-360) · [LMX adapter: document.lm2:78737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-78737)

  Source: [netcdf_vutils.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=en#line-56) · [LMX adapter: document.lm2:78737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-78737)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_fb4d22ed06793bf1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\vssetlength`](../../docs/core_catalog/bindings/document.lm2#L78777)

  **Call shape [`vssetlength`](../../docs/core_catalog/bindings/document.lm2#L78777):**

  ```lm2
  document\netcdf\netcdf\vssetlength(input_vs input_newlen)
  ```

  <a id="worked-capi_b8767810bf7c623a"></a>
  **LMX example · `vssetlength`**

  Call `vssetlength` only after a settings change.

  ```lm2
  if: settingsChanged
      document\netcdf\netcdf\vssetlength(vs newlen)
      settingsChanged := 0
  ```

  The next pass skips the call. Set the flag again when the settings change.

  **Implementation in header:** [netcdf_vutils.h:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=en#line-345) · [LMX adapter: document.lm2:78771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-78771)

  Source: [netcdf_vutils.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_vutils.h&lang=en#line-55) · [LMX adapter: document.lm2:78771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-78771)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_b8767810bf7c623a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

[All operator groups](../operators.en.md)
