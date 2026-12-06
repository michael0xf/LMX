# Multidimensional scientific data

Multidimensional scientific data — the netCDF and PnetCDF libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\netcdf`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| netCDF | [Help](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lm2) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L63547) | Reading and writing scientific arrays, dimensions, variables and metadata. |
| PnetCDF | [Help](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.help.lm2) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L72604) | Parallel NetCDF exposes scientific-array metadata and I/O through MPI-aware file handles. |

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

- [`document\netcdf\NC_NOTNC4_def_grp`](../../docs/core_catalog/bindings/document.lm2#L64885)

  Not allowed for classic model.

  **Result:** ::NC_ENOTNC4 Not implemented for a dispatch table.

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\NC_NOTNC4_def_grp(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dnotnc4.c:164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L164) · [netcdf_dispatch.h.in:196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L196)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_44b1de52e0b98cd2).

- [`document\netcdf\NC_NOTNC4_inq_grp_full_ncid`](../../docs/core_catalog/bindings/document.lm2#L64894)

  Not implemented for a dispatch table.

  **Result:** ::NC_ENOTNC4 Not implemented for a dispatch table.

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\NC_NOTNC4_inq_grp_full_ncid(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dnotnc4.c:643](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L643) · [netcdf_dispatch.h.in:226](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L226)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_05d74f994fee11ac).

- [`document\netcdf\NC_NOTNC4_inq_grp_parent`](../../docs/core_catalog/bindings/document.lm2#L70688)

  Not implemented for a dispatch table.

  **Result:** ::NC_ENOTNC4 Not implemented for a dispatch table.

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\NC_NOTNC4_inq_grp_parent(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dnotnc4.c:628](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L628) · [netcdf_dispatch.h.in:225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L225)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_aedc5d43267e906f).

- [`document\netcdf\NC_NOTNC4_inq_grpname`](../../docs/core_catalog/bindings/document.lm2#L70647)

  Not implemented for a dispatch table.

  **Result:** ::NC_ENOTNC4 Not implemented for a dispatch table.

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\NC_NOTNC4_inq_grpname(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dnotnc4.c:597](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L597) · [netcdf_dispatch.h.in:223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L223)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_1f280f2b70f77a9d).

- [`document\netcdf\NC_NOTNC4_inq_grpname_full`](../../docs/core_catalog/bindings/document.lm2#L71071)

  Not implemented for a dispatch table.

  **Result:** ::NC_ENOTNC4 Not implemented for a dispatch table.

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\NC_NOTNC4_inq_grpname_full(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dnotnc4.c:612](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L612) · [netcdf_dispatch.h.in:224](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L224)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_f45c5427ba04ff01).

- [`document\netcdf\NC_NOTNC4_inq_grps`](../../docs/core_catalog/bindings/document.lm2#L70813)

  Not implemented for a dispatch table.

  **Result:** ::NC_ENOTNC4 Not implemented for a dispatch table.

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\NC_NOTNC4_inq_grps(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dnotnc4.c:581](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L581) · [netcdf_dispatch.h.in:222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L222)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_7810f125bc9826db).

- [`document\netcdf\NC_NOTNC4_rename_grp`](../../docs/core_catalog/bindings/document.lm2#L64656)

  Not implemented for a dispatch table.

  **Result:** ::NC_ENOTNC4 Not implemented for a dispatch table.

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\NC_NOTNC4_rename_grp(arg1 := input_arg1; arg2 := input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dnotnc4.c:180](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L180) · [netcdf_dispatch.h.in:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L197)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_480f0ae1e09540e4).

- [`document\netcdf\nc_def_grp`](../../docs/core_catalog/bindings/document.lm2#L65000)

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

  Example included in the pinned source documentation; not executed here.

  Source: [dgroup.c:253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dgroup.c#L253) · [netcdf.h:720](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L720)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_b7baa4439793bca6).

- [`document\netcdf\nc_filter_path_query`](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_9a4e5a4e9ba3f22d)

  Filter path query/set

  **Call form:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [netcdf_filter.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_filter.h#L113) · [netcdf_filter.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_filter.h#L114)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_9a4e5a4e9ba3f22d).

- [`document\netcdf\nc_inq_grp_full_ncid`](../../docs/core_catalog/bindings/document.lm2#L64919)

  Given a full name and ncid, find group ncid.

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Bad ncid.
  ::NC_ENOGRP Group not found.
  ::NC_ENOMEM Out of memory.
  ::NC_EINVAL Name is required.

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_inq_grp_full_ncid(ncid := input_ncid; full_name := input_full_name; grp_ncid := input_grp_ncid)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dgroup.c:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dgroup.c#L175) · [netcdf.h:697](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L697)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_27ff7e229bf19c25).

- [`document\netcdf\nc_inq_grp_ncid`](../../docs/core_catalog/bindings/document.lm2#L64935)

  Given a name and parent ncid, find group ncid.

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Bad ncid.
  ::NC_ENOTNC4 Not a netCDF-4 file.
  ::NC_ENOGRP Group not found.

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_inq_grp_ncid(ncid := input_ncid; grp_name := input_grp_name; grp_ncid := input_grp_ncid)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dgroup.c:155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dgroup.c#L155) · [netcdf.h:693](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L693)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_44e1c8ab7609fc43).

- [`document\netcdf\nc_inq_grp_parent`](../../docs/core_catalog/bindings/document.lm2#L70769)

  Given an ncid, find the ncid of its parent group.

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Bad ncid.
  ::NC_ENOGRP No parent group (i.e. the root group was given).

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_inq_grp_parent(ncid := input_ncid; parent_ncid := input_parent_ncid)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dgroup.c:137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dgroup.c#L137) · [netcdf.h:689](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L689)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_d9ad510360e74f23).

- [`document\netcdf\nc_inq_grpname`](../../docs/core_catalog/bindings/document.lm2#L70660)

  Given locid, find name of group. (Root group is named "/".)

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Bad ncid.

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_inq_grpname(ncid := input_ncid; name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dgroup.c:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dgroup.c#L84) · [netcdf.h:676](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L676)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_ef1978ed25729772).

- [`document\netcdf\nc_inq_grpname_full`](../../docs/core_catalog/bindings/document.lm2#L71086)

  Given ncid, find full name and len of full name. (Root group is named "/", with length 1.)

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Bad ncid.
  ::NC_ENOMEM Out of memory.

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_inq_grpname_full(ncid := input_ncid; lenp := input_lenp; full_name := input_full_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dgroup.c:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dgroup.c#L101) · [netcdf.h:680](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L680)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_b1d5cb444dbbd452).

- [`document\netcdf\nc_inq_grpname_len`](../../docs/core_catalog/bindings/document.lm2#L71055)

  Given ncid, find len of full name.

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Bad ncid.
  ::NC_ENOMEM Out of memory.

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_inq_grpname_len(ncid := input_ncid; lenp := input_lenp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dgroup.c:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dgroup.c#L121) · [netcdf.h:685](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L685)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_5907fcd5bdcf6aaa).

- [`document\netcdf\nc_inq_grps`](../../docs/core_catalog/bindings/document.lm2#L70877)

  Given a location id, return the number of groups it contains, and an array of their locids.

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Bad ncid.

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_inq_grps(ncid := input_ncid; numgrps := input_numgrps; ncids := input_ncids)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dgroup.c:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dgroup.c#L66) · [netcdf.h:671](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L671)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_d5e7218152d80b23).

- [`document\netcdf\nc_inq_path`](../../docs/core_catalog/bindings/document.lm2#L71101)

  Learn the path used to open/create the file.

  **Result:** ::NC_NOERR No error.

  ::NC_EBADID Invalid ncid passed.

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_inq_path(ncid := input_ncid; pathlen := input_pathlen; path := input_path)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dfile.c:910](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L910) · [netcdf.h:662](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L662)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_29f5874b337031ef).

- [`document\netcdf\nc_plugin_path_get`](../../docs/core_catalog/bindings/document.lm2#L71579)

  Return the current sequence of directories in the internal global plugin path list. Since this function does not modify the plugin path, it can be called at any time.

  **Result:** NC_NOERR | NC_EXXX

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_plugin_path_get(dirs := input_dirs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf_filter.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_filter.h#L144) · [netcdf_filter.h:158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_filter.h#L158)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_32e8f265188f9575).

- [`document\netcdf\nc_plugin_path_ndirs`](../../docs/core_catalog/bindings/document.lm2#L71684)

  Return the length of the current sequence of directories in the internal global plugin path list.

  **Result:** NC_NOERR | NC_EXXX

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_plugin_path_ndirs(ndirsp := input_ndirsp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf_filter.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_filter.h#L134) · [netcdf_filter.h:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_filter.h#L142)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_ddc57a2346b53e77).

- [`document\netcdf\nc_plugin_path_set`](../../docs/core_catalog/bindings/document.lm2#L71586)

  Empty the current internal path sequence and replace with the sequence of directories argument.

  **Result:** NC_NOERR | NC_EXXX

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_plugin_path_set(dirs := input_dirs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dplugins.c:260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dplugins.c#L260) · [netcdf_filter.h:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_filter.h#L160)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_1de7e09f1ec9d46a).

- [`document\netcdf\nc_rename_grp`](../../docs/core_catalog/bindings/document.lm2#L64670)

  Rename a group

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Bad ncid.
  ::NC_ENOTNC4 Not a netCDF-4 file.
  ::NC_EPERM Write to read only.
  ::NC_EBADNAME Bad name.
  ::NC_ENAMEINUSE Name already in use.

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_rename_grp(grpid := input_grpid; name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dgroup.c:304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dgroup.c#L304) · [netcdf.h:724](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L724)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_fc3a4c535165e382).

- [`document\netcdf\ncaux_plugin_path_append`](../../docs/core_catalog/bindings/document.lm2#L64618)

  Modify a plugin path set to append a new directory to the end.

  **Result:** ::NC_NOERR
  ::NC_EINVAL for illegal arguments

  Author: Dennis Heimbigner

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\ncaux_plugin_path_append(dirs := input_dirs; dir := input_dir)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf_aux.h:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L187) · [netcdf_aux.h:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_201c4d43a5a744e1).

- [`document\netcdf\ncaux_plugin_path_clear`](../../docs/core_catalog/bindings/document.lm2#L63593)

  Clear the contents of a NCPluginList object.

  **Result:** ::NC_NOERR
  ::NC_EINVAL for illegal arguments

  Author: Dennis Heimbigner

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\ncaux_plugin_path_clear(dirs := input_dirs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf_aux.h:166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L166) · [netcdf_aux.h:174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L174)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_e515e7ece6d394b3).

- [`document\netcdf\ncaux_plugin_path_parse`](../../docs/core_catalog/bindings/document.lm2#L64066)

  Parse a nul-terminated string into a sequence of path directories.

  **Result:** ::NC_NOERR | NC_EXXX
  See also the comments for ncaux_plugin_path_parsen
  Author: Dennis Heimbigner

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\ncaux_plugin_path_parse(pathlist := input_pathlist; sep := input_sep; dirs := input_dirs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf_aux.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L129) · [netcdf_aux.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L138)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_beffc9ebcf54b58a).

- [`document\netcdf\ncaux_plugin_path_parsen`](../../docs/core_catalog/bindings/document.lm2#L71454)

  Parse a counted string into a sequence of path directories.

  **Result:** ::NC_NOERR | NC_EXXX

  Note: If dirs->dirs is not NULL, then this function
  will allocate the space for the vector of directory path.
  The user is then responsible for free'ing that vector
  (or call ncaux_plugin_path_reclaim).

  Author: Dennis Heimbigner

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\ncaux_plugin_path_parsen(pathlen := input_pathlen; pathlist := input_pathlist; sep := input_sep; dirs := input_dirs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf_aux.h:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L105) · [netcdf_aux.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_437aad0891875a8a).

- [`document\netcdf\ncaux_plugin_path_prepend`](../../docs/core_catalog/bindings/document.lm2#L64628)

  Modify a plugin path set to prepend a new directory to the front.

  **Result:** ::NC_NOERR
  ::NC_EINVAL for illegal arguments

  Author: Dennis Heimbigner

  ::NC_NOERR
  ::NC_EINVAL for illegal arguments

  WARNING: dirs->dirs may be reallocated.

  Author: Dennis Heimbigner

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\ncaux_plugin_path_prepend(dirs := input_dirs; dir := input_dir)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [daux.c:1160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/daux.c#L1160) · [netcdf_aux.h:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L197)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_6f5c4a664aa2cc0b).

- [`document\netcdf\ncaux_plugin_path_reclaim`](../../docs/core_catalog/bindings/document.lm2#L63602)

  Reclaim a NCPluginList object possibly produced by ncaux_plugin_parse function. WARNING: do not call with a static or stack allocated object.

  **Result:** ::NC_NOERR
  ::NC_EINVAL for illegal arguments

  Author: Dennis Heimbigner

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\ncaux_plugin_path_reclaim(dirs := input_dirs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf_aux.h:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L176) · [netcdf_aux.h:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L185)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_c967ac9f980ee3d7).

- [`document\netcdf\ncaux_plugin_path_stringget`](../../docs/core_catalog/bindings/document.lm2#L70674)

  Return the current sequence of directories in the internal global plugin path list encoded as a string path using ';' as a path separator.

  **Result:** NC_NOERR | NC_EXXX

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\ncaux_plugin_path_stringget(pathlen := input_pathlen; path := input_path)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf_aux.h:223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L223) · [netcdf_aux.h:233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L233)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_a77d01cf8e3b8ba1).

- [`document\netcdf\ncaux_plugin_path_stringlen`](../../docs/core_catalog/bindings/document.lm2#L71532)

  Return the length (as in strlen) of the current plugin path directories encoded as a string.

  **Result:** length of the string encoded plugin path.

  length of the string encoded plugin path or -1 if failed.

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\ncaux_plugin_path_stringlen()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [daux.c:1196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/daux.c#L1196) · [netcdf_aux.h:214](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L214)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_0a93cb48c4b246cc).

- [`document\netcdf\ncaux_plugin_path_stringset`](../../docs/core_catalog/bindings/document.lm2#L64703)

  Set the current sequence of directories in the internal global plugin path list to the sequence of directories encoded as a string path using ';' as a path separator.

  **Result:** NC_NOERR | NC_EXXX

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\ncaux_plugin_path_stringset(pathlen := input_pathlen; path := input_path)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf_aux.h:235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L235) · [netcdf_aux.h:246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L246)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_4ee186aa57537b40).

- [`document\netcdf\ncaux_plugin_path_tostring`](../../docs/core_catalog/bindings/document.lm2#L64603)

  Concatenate a vector of directories with the separator between. This is more-or-less the inverse of the ncaux_plugin_path_parse function

  **Result:** ::NC_NOERR
  ::NC_EINVAL for illegal arguments

  Note: If dirs->dirs is not NULL, then this function
  will allocate the space for the vector of directory path.
  The user is then responsible for free'ing that vector
  (or call ncaux_plugin_path_reclaim).

  Author: Dennis Heimbigner

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\ncaux_plugin_path_tostring(dirs := input_dirs; sep := input_sep; catp := input_catp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf_aux.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L140) · [netcdf_aux.h:164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L164)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_f3f41bd215d6c6b1).

- [`document\netcdf\ncmpi_inq_path`](../../docs/core_catalog/bindings/document.lm2#L86525)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_path(ncid := input_ncid; pathlen := input_pathlen; path := input_path)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:930](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L930)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_38c63cb5ea014fc3).

- [`document\netcdf\ncvarrename`](../../docs/core_catalog/bindings/document.lm2#L66550)

  **Result:** varid or -1 for failure.

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\ncvarrename(ncid := input_ncid; varid := input_varid; name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dv2i.c:1359](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L1359) · [netcdf.h:2145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2145)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_7bcfe96656534401).

<a id="purpose-dimensions"></a>
## Dimensions and sizes

A dimension names one axis and its length. A variable uses a list of dimension identifiers; an unlimited dimension can grow as data is written.

| Arguments | Meaning and use |
| --- | --- |
| `ncid`, `varid`, `hid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `name` | An object/attribute name or file path. For inq operations, a name is either a lookup key or a returned value as defined by the method signature. |
| `dimid`, `lenp`, `idp`, `len`, `dimidsp`, `unlimdimidp`, `dimids`, `ndims` | A dimension and its length; a variable receives ndims entries in dimids. Include_parents includes parent-group dimensions in a query. |

- [`document\netcdf\NC_NOTNC4_inq_dimids`](../../docs/core_catalog/bindings/document.lm2#L70932)

  Not implemented for a dispatch table.

  **Result:** ::NC_ENOTNC4 Not implemented for a dispatch table.

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\NC_NOTNC4_inq_dimids(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dnotnc4.c:675](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L675) · [netcdf_dispatch.h.in:228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L228)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_af37fe006abf7a3c).

- [`document\netcdf\NC_RO_def_dim`](../../docs/core_catalog/bindings/document.lm2#L65018)

  Not allowed for read-only access.

  **Result:** ::NC_EPERM Not allowed.

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\NC_RO_def_dim(ncid := input_ncid; name := input_name; len := input_len; idp := input_idp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dreadonly.c:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dreadonly.c#L67) · [netcdf_dispatch.h.in:182](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L182)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_9447a924fe72ca1d).

- [`document\netcdf\NC_RO_rename_dim`](../../docs/core_catalog/bindings/document.lm2#L66459)

  Not allowed for read-only access.

  **Result:** ::NC_EPERM Not allowed.

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\NC_RO_rename_dim(ncid := input_ncid; dimid := input_dimid; name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dreadonly.c:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dreadonly.c#L84) · [netcdf_dispatch.h.in:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L183)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_507b30d7d43f08ce).

- [`document\netcdf\cdl_hdr_inq_dim`](../../docs/core_catalog/bindings/document.lm2#L86245)

  Returns the metadata of a given dimension, specified by its ID, 'dimid', including its name and size. Note users should not alter the contents of character string pointed by 'name'.

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\cdl_hdr_inq_dim(hid := input_hid; dimid := input_dimid; name := input_name; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cdl_header_parser.c:831](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/cdl_header_parser.c#L831) · [pnetcdf.h.in:4590](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L4590)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_d217e7ccc79f85f5).

- [`document\netcdf\nc_def_dim`](../../docs/core_catalog/bindings/document.lm2#L65033)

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

  Example included in the pinned source documentation; not executed here.

  Source: [ddim.c:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ddim.c#L67) · [netcdf.h:1095](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1095)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_8e5e7d16ab9e1475).

- [`document\netcdf\nc_inq_dim`](../../docs/core_catalog/bindings/document.lm2#L69981)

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

  Example included in the pinned source documentation; not executed here.

  Source: [ddim.c:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ddim.c#L161) · [netcdf.h:1104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1104)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_1ff737fffd18c663).

- [`document\netcdf\nc_inq_dimid`](../../docs/core_catalog/bindings/document.lm2#L64967)

  Find the ID of a dimension from the name.

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Not a valid ID.
  ::NC_EBADDIM Invalid dimension ID.

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_inq_dimid(ncid := input_ncid; name := input_name; idp := input_idp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ddim.c:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ddim.c#L130) · [netcdf.h:1101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1101)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_f95cea5fd37bbe92).

- [`document\netcdf\nc_inq_dimids`](../../docs/core_catalog/bindings/document.lm2#L70949)

  Find all dimids for a location. This finds all dimensions in a group, or any of its parents.

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Bad ncid.

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_inq_dimids(ncid := input_ncid; ndims := input_ndims; dimids := input_dimids; include_parents := input_include_parents)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dgroup.c:215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dgroup.c#L215) · [netcdf.h:705](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L705)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_acfc975fd2a3b7f1).

- [`document\netcdf\nc_inq_dimlen`](../../docs/core_catalog/bindings/document.lm2#L70349)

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

  Example included in the pinned source documentation; not executed here.

  Source: [ddim.c:419](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ddim.c#L419) · [netcdf.h:1110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1110)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_23dfbdd1c1a18237).

- [`document\netcdf\nc_inq_dimname`](../../docs/core_catalog/bindings/document.lm2#L69875)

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

  Example included in the pinned source documentation; not executed here.

  Source: [ddim.c:359](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ddim.c#L359) · [netcdf.h:1107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1107)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_b5ac0c795e290872).

- [`document\netcdf\nc_inq_unlimdim`](../../docs/core_catalog/bindings/document.lm2#L70797)

  Find the ID of the unlimited dimension.

  **Result:** ::NC_NOERR  No error.
  ::NC_EBADID Not a valid ID.

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_inq_unlimdim(ncid := input_ncid; unlimdimidp := input_unlimdimidp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ddim.c:327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ddim.c#L327) · [netcdf.h:1081](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1081)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_5a931a36b0346fd9).

- [`document\netcdf\nc_inq_unlimdims`](../../docs/core_catalog/bindings/document.lm2#L70899)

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

  Example included in the pinned source documentation; not executed here.

  Source: [dvarinq.c:608](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarinq.c#L608) · [netcdf.h:1083](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1083)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_10452ccd88de5671).

- [`document\netcdf\nc_inq_vardimid`](../../docs/core_catalog/bindings/document.lm2#L70054)

  Learn the dimension IDs associated with a variable.

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Bad ncid.
  ::NC_ENOTVAR Invalid variable ID.

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_inq_vardimid(ncid := input_ncid; varid := input_varid; dimidsp := input_dimidsp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dvarinq.c:207](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dvarinq.c#L207) · [netcdf.h:1262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1262)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_d7116352207c3952).

- [`document\netcdf\nc_rename_dim`](../../docs/core_catalog/bindings/document.lm2#L66472)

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

  Example included in the pinned source documentation; not executed here.

  Source: [ddim.c:225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ddim.c#L225) · [netcdf.h:1113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1113)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_340875e933582206).

- [`document\netcdf\ncdimdef`](../../docs/core_catalog/bindings/document.lm2#L64820)

  **Result:** dimid or -1 for failure.

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\ncdimdef(ncid := input_ncid; name := input_name; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dv2i.c:711](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L711) · [netcdf.h:2069](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2069)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_76001eb823c0d983).

- [`document\netcdf\ncdimid`](../../docs/core_catalog/bindings/document.lm2#L64682)

  **Result:** dimid or -1 for failure.

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\ncdimid(ncid := input_ncid; name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dv2i.c:748](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L748) · [netcdf.h:2072](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2072)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_da7b0194b430fe69).

- [`document\netcdf\ncdiminq`](../../docs/core_catalog/bindings/document.lm2#L69921)

  **Result:** dimid or -1 for failure.

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\ncdiminq(ncid := input_ncid; dimid := input_dimid; name := input_name; lenp := input_lenp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dv2i.c:773](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L773) · [netcdf.h:2075](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2075)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_db0ec307a8912372).

- [`document\netcdf\ncdimrename`](../../docs/core_catalog/bindings/document.lm2#L66480)

  **Result:** dimid or -1 for failure.

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\ncdimrename(ncid := input_ncid; dimid := input_dimid; name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dv2i.c:811](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L811) · [netcdf.h:2078](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2078)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_f899902f4a83870e).

- [`document\netcdf\ncmpi_def_dim`](../../docs/core_catalog/bindings/document.lm2#L72836)

  Begin Define Mode Functions

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_def_dim(ncid := input_ncid; name := input_name; len := input_len; idp := input_idp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:808](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L808) · [pnetcdf.h.in:811](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L811)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_9c4267a96b0062c6).

- [`document\netcdf\ncmpi_inq_dim`](../../docs/core_catalog/bindings/document.lm2#L82020)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_dim(ncid := input_ncid; dimid := input_dimid; name := input_name; lenp := input_lenp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:866](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L866)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_bac128a63afcf374).

- [`document\netcdf\ncmpi_inq_dimid`](../../docs/core_catalog/bindings/document.lm2#L72850)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_dimid(ncid := input_ncid; name := input_name; idp := input_idp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:863](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L863)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_d2045b7890a80e19).

- [`document\netcdf\ncmpi_inq_dimlen`](../../docs/core_catalog/bindings/document.lm2#L81856)

  This is an independent subroutine.

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_dimlen(ncid := input_ncid; dimid := input_dimid; lenp := input_lenp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dimension.c:222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/dimension.c#L222) · [pnetcdf.h.in:872](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L872)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_d735dc383d14dcd4).

- [`document\netcdf\ncmpi_inq_dimname`](../../docs/core_catalog/bindings/document.lm2#L81971)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_dimname(ncid := input_ncid; dimid := input_dimid; name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:869](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L869)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_a9c22d12ff2728bb).

- [`document\netcdf\ncmpi_inq_unlimdim`](../../docs/core_catalog/bindings/document.lm2#L86511)

  ----< ncmpi_inq_unlimdim() >-----------------------------------------------

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_unlimdim(ncid := input_ncid; unlimdimidp := input_unlimdimidp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [file.c:2270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/file.c#L2270) · [pnetcdf.h.in:860](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L860)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_ea91c410cd862f36).

- [`document\netcdf\ncmpi_inq_vardimid`](../../docs/core_catalog/bindings/document.lm2#L82173)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_vardimid(ncid := input_ncid; varid := input_varid; dimidsp := input_dimidsp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:891](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L891)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_ed6b17b4bb4922af).

- [`document\netcdf\ncmpi_rename_dim`](../../docs/core_catalog/bindings/document.lm2#L79223)

  **Call shape:**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_rename_dim(ncid := input_ncid; dimid := input_dimid; name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:818](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L818)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_d14f76aa6740801d).

<a id="purpose-storage"></a>
## Storage, filters and cache

Alignment, chunk caches and filters configure storage and access. File-level and variable-level settings have different scopes.

| Arguments | Meaning and use |
| --- | --- |
| `ncid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `path` | An object/attribute name or file path. For inq operations, a name is either a lookup key or a returned value as defined by the method signature. |
| `size`, `sizep`, `id`, `nelems`, `nelemsp`, `preemption`, `preemptionp`, `threshold` | Chunk-cache capacity/entry count, eviction policy, alignment or a filter and parameter array. Inq retrieves current settings; set/def supplies new ones. |
| `info`, `thresholdp`, `alignmentp`, `mode`, `ncidp`, `mem` | Current-alignment outputs, open mode and file-ID result; mem describes in-memory input, and info supplies parallel-open settings. |

- [`document\netcdf\NC_NOOP_inq_filter_avail`](../../docs/core_catalog/bindings/document.lm2#L71217)

  No-op for filter availability check. Always returns NC_ENOFILTER.

  **Result:** ::NC_ENOFILTER No filter available.

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\NC_NOOP_inq_filter_avail(ncid := input_ncid; id := input_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dnotnc4.c:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dnotnc4.c#L147) · [netcdf_dispatch.h.in:194](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L194)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_feeadc2aedcec297).

- [`document\netcdf\nc_close_memio`](../../docs/core_catalog/bindings/document.lm2#L70633)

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

  Example included in the pinned source documentation; not executed here.

  Source: [dfile.c:1346](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L1346) · [netcdf_mem.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_mem.h#L43)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_d08bc35e06f48d4e).

- [`document\netcdf\nc_get_alignment`](../../docs/core_catalog/bindings/document.lm2#L71672)

  Get the global alignment property

  **Result:** ::NC_NOERR No error.
  ::NC_EINVAL Invalid input.

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_get_alignment(thresholdp := input_thresholdp; alignmentp := input_alignmentp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ddispatch.c:368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ddispatch.c#L368) · [netcdf.h:636](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L636)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_0588944245a3d8da).

- [`document\netcdf\nc_get_chunk_cache`](../../docs/core_catalog/bindings/document.lm2#L71416)

  Get the cache size, nelems, and preemption policy.

  **Result:** ::NC_NOERR No error.

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_get_chunk_cache(sizep := input_sizep; nelemsp := input_nelemsp; preemptionp := input_preemptionp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [nc4cache.c:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libsrc4/nc4cache.c#L77) · [netcdf.h:1034](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1034)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_2a6fb5f72a644fa5).

- [`document\netcdf\nc_get_meta_block_size`](../../docs/core_catalog/bindings/document.lm2#L71696)

  Get the global minimum HDF5 metadata block size property.

  **Result:** ::NC_NOERR No error.

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_get_meta_block_size(sizep := input_sizep)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ddispatch.c:450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ddispatch.c#L450) · [netcdf.h:644](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L644)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_509d295909f9df1d).

- [`document\netcdf\nc_inq_base_pe`](../../docs/core_catalog/bindings/document.lm2#L70782)

  Learn base PE.

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Invalid ncid passed.

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_inq_base_pe(ncid := input_ncid; pe := input_pe)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dfile.c:1512](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L1512) · [netcdf.h:1987](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1987)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_8827463b4d15fc24).

- [`document\netcdf\nc_inq_filter_avail`](../../docs/core_catalog/bindings/document.lm2#L71226)

  See if filter is available

  **Result:** NC_NOERR if the filter is available
  NC_EBADID if ncid is invalid
  NC_ENOFILTER if filter is not available.

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_inq_filter_avail(ncid := input_ncid; id := input_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dfilter.c:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfilter.c#L195) · [netcdf_filter.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_filter.h#L97)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_cff2cfe399a5d19a).

- [`document\netcdf\nc_open_memio`](../../docs/core_catalog/bindings/document.lm2#L64250)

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

  Example included in the pinned source documentation; not executed here.

  Source: [dfile.c:822](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L822) · [netcdf_mem.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_mem.h#L38)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_84d78c272ed4270f).

- [`document\netcdf\nc_set_alignment`](../../docs/core_catalog/bindings/document.lm2#L64028)

  Set the global alignment property

  **Result:** ::NC_NOERR No error.
  ::NC_EINVAL Invalid input.

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_set_alignment(threshold := input_threshold; alignment := input_alignment)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ddispatch.c:312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ddispatch.c#L312) · [netcdf.h:632](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L632)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_fac1dc020b16d9c4).

- [`document\netcdf\nc_set_base_pe`](../../docs/core_catalog/bindings/document.lm2#L63842)

  Sets base processing element (ignored).

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Invalid ncid passed.

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_set_base_pe(ncid := input_ncid; pe := input_pe)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dfile.c:1536](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dfile.c#L1536) · [netcdf.h:1984](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1984)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_24a55a77eead9bfb).

- [`document\netcdf\nc_set_chunk_cache`](../../docs/core_catalog/bindings/document.lm2#L71497)

  Set the cache size, nelems, and preemption policy.

  **Result:** ::NC_NOERR No error.
  ::NC_EINVAL Bad preemption.

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_set_chunk_cache(size := input_size; nelems := input_nelems; preemption := input_preemption)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [nc4cache.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libsrc4/nc4cache.c#L16) · [netcdf.h:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1030)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_a5e31e3fae1c95fd).

- [`document\netcdf\nc_set_meta_block_size`](../../docs/core_catalog/bindings/document.lm2#L71708)

  Set the global minimum HDF5 metadata block size property.

  **Result:** ::NC_NOERR No error.

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_set_meta_block_size(size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ddispatch.c:405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/ddispatch.c#L405) · [netcdf.h:640](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L640)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_9d464f50b7e6f1ea).

- [`document\netcdf\nc_show_metadata`](../../docs/core_catalog/bindings/document.lm2#L63764)

  Show the netCDF library's in-memory metadata for a file.

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Bad ncid.

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\nc_show_metadata(ncid := input_ncid)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [dgroup.c:325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dgroup.c#L325) · [netcdf.h:1953](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1953)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_c4d7a645dd224365).

- [`document\netcdf\ncaux_class_alignment`](../../docs/core_catalog/bindings/document.lm2#L71042)

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\ncaux_class_alignment(ncclass := input_ncclass; alignp := input_alignp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [daux.c:204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/daux.c#L204) · [netcdf_aux.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L85)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_72273e0825b2e34f).

- [`document\netcdf\ncaux_h5filterspec_fix8`](../../docs/core_catalog/bindings/document.lm2#L64642)

  This function implements the 8-byte conversion algorithms for HDF5 Before calling *nc_def_var_filter* (unless *NC_parsefilterspec* was used), the client must call this function with the decode argument set to 0. Inside the filter code, this function should be called with the decode argument set to 1.

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\ncaux_h5filterspec_fix8(mem := input_mem; decode := input_decode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [daux.c:388](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/daux.c#L388) · [netcdf_aux.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L73)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_42104e179737e248).

- [`document\netcdf\ncaux_h5filterspec_free`](../../docs/core_catalog/bindings/document.lm2#L63611)

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\ncaux_h5filterspec_free(f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf_aux.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L72)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_738a2f517956e1e0).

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

  **Call form:** variadic arguments require a finite typed specialization

  Source: [netcdf.h:2032](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2032)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_3f0e83a88e0a1a8b).

- [`document\netcdf\ncaux_add_field`](../../docs/core_catalog/bindings/document.lm2#L71244)

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\ncaux_add_field(tag := input_tag; name := input_name; field_type := input_field_type; ndims := input_ndims; dimsizes := input_dimsizes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf_aux.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L96)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_19e39dddf48a17da).

- [`document\netcdf\ncaux_dump_data`](../../docs/core_catalog/bindings/document.lm2#L65601)

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\ncaux_dump_data(ncid := input_ncid; xtypeid := input_xtypeid; memory := input_memory; count := input_count; buf := input_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf_aux.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L54)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_a5f90b7e05bef961).

- [`document\netcdf\ncaux_readfile`](../../docs/core_catalog/bindings/document.lm2#L64569)

  Wrappers to export selected functions from libnetcdf

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\ncaux_readfile(filename := input_filename; sizep := input_sizep; content := input_content)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [daux.c:863](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/daux.c#L863) · [netcdf_aux.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L76)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_14f2615eb49721b1).

- [`document\netcdf\ncaux_writefile`](../../docs/core_catalog/bindings/document.lm2#L64583)

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\ncaux_writefile(filename := input_filename; size := input_size; content := input_content)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf_aux.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_aux.h#L79)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_c76db778a1f93c33).

- [`document\netcdf\vlistexpand`](../../docs/core_catalog/bindings/document.lm2#L71604)

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\vlistexpand(l := input_l)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf_vutils.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L40)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_5719671dd8dbbeed).

- [`document\netcdf\vlistfirst`](../../docs/core_catalog/bindings/document.lm2#L71596)

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\vlistfirst(l := input_l)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf_vutils.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L43)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_c6c2856cbdb1fcd5).

- [`document\netcdf\vlistfree`](../../docs/core_catalog/bindings/document.lm2#L71609)

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\vlistfree(l := input_l)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf_vutils.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L39)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_4b8583f265ae9656).

- [`document\netcdf\vlistfreeall`](../../docs/core_catalog/bindings/document.lm2#L71614)

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\vlistfreeall(l := input_l)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf_vutils.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L46)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_b9a04dabbb2dc566).

- [`document\netcdf\vlistget`](../../docs/core_catalog/bindings/document.lm2#L71279)

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\vlistget(l := input_l; index := input_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf_vutils.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L41)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_c3dc5c0526ad8445).

- [`document\netcdf\vlistinsert`](../../docs/core_catalog/bindings/document.lm2#L71303)

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\vlistinsert(l := input_l; pos := input_pos; elem := input_elem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf_vutils.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L44)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_ea16cc0be2a84f21).

- [`document\netcdf\vlistnew`](../../docs/core_catalog/bindings/document.lm2#L71541)

  Forward

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\vlistnew()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [netcdf_vutils.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L37) · [netcdf_vutils.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L38)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_24dd40c8bff6cc62).

- [`document\netcdf\vlistpush`](../../docs/core_catalog/bindings/document.lm2#L71267)

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\vlistpush(l := input_l; elem := input_elem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf_vutils.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L42)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_926620eb57bfc2e1).

- [`document\netcdf\vlistremove`](../../docs/core_catalog/bindings/document.lm2#L71290)

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\vlistremove(l := input_l; pos := input_pos)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf_vutils.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L45)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_13977f82cee124a3).

- [`document\netcdf\vsappend`](../../docs/core_catalog/bindings/document.lm2#L71327)

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\vsappend(vs := input_vs; elem := input_elem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf_vutils.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L51)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_fd9e4e78ff86de1e).

- [`document\netcdf\vsappendn`](../../docs/core_catalog/bindings/document.lm2#L71316)

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\vsappendn(vs := input_vs; elem := input_elem; n := input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf_vutils.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L50)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_87ea651f35fc039f).

- [`document\netcdf\vsclone`](../../docs/core_catalog/bindings/document.lm2#L71624)

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\vsclone(vs := input_vs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf_vutils.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L59)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_6270f0a19da664c1).

- [`document\netcdf\vsexpand`](../../docs/core_catalog/bindings/document.lm2#L71641)

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\vsexpand(vs := input_vs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf_vutils.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L49)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_882244810747fdac).

- [`document\netcdf\vsextract`](../../docs/core_catalog/bindings/document.lm2#L71633)

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\vsextract(vs := input_vs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf_vutils.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L57)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_2d8a083a160de61b).

- [`document\netcdf\vsfree`](../../docs/core_catalog/bindings/document.lm2#L71646)

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\vsfree(vs := input_vs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf_vutils.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L48)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_180b42b8c2548ae1).

- [`document\netcdf\vsgetp`](../../docs/core_catalog/bindings/document.lm2#L71352)

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\vsgetp(vs := input_vs; index := input_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf_vutils.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L58)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_db764dd8d4e55a47).

- [`document\netcdf\vsinsertn`](../../docs/core_catalog/bindings/document.lm2#L71387)

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\vsinsertn(vs := input_vs; pos := input_pos; s := input_s; slen := input_slen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf_vutils.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L52)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_0ac1f4db248178f0).

- [`document\netcdf\vsnew`](../../docs/core_catalog/bindings/document.lm2#L71549)

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\vsnew()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [netcdf_vutils.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L47)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_373ec333ed3118bf).

- [`document\netcdf\vsremoven`](../../docs/core_catalog/bindings/document.lm2#L71400)

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\vsremoven(vs := input_vs; pos := input_pos; elide := input_elide)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf_vutils.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L53)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_bc7e778c59af9dc7).

- [`document\netcdf\vssetalloc`](../../docs/core_catalog/bindings/document.lm2#L71362)

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\vssetalloc(vs := input_vs; newalloc := input_newalloc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf_vutils.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L54)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_8f4e0e45c56aebfe).

- [`document\netcdf\vssetcontents`](../../docs/core_catalog/bindings/document.lm2#L71340)

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\vssetcontents(vs := input_vs; contents := input_contents; length := input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf_vutils.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L56)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_fb4d22ed06793bf1).

- [`document\netcdf\vssetlength`](../../docs/core_catalog/bindings/document.lm2#L71372)

  **Call shape:**

  ```lm2
  document\netcdf\netcdf\vssetlength(vs := input_vs; newlen := input_newlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [netcdf_vutils.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_vutils.h#L55)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_b8767810bf7c623a).

[All operator groups](../operators.en.md)
