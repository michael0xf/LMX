# Attributes

Attributes — the netCDF and PnetCDF libraries.

[All operator groups](../operators.en.md) · [Multidimensional scientific data](document-netcdf.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\netcdf`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| netCDF | [Help](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lm2) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L70192) | Reading and writing scientific arrays, dimensions, variables and metadata. |
| PnetCDF | [Help](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.help.lm2) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L79789) | Parallel NetCDF exposes scientific-array metadata and I/O through MPI-aware file handles. |

<a id="purpose-attributes"></a>
## Attributes

An attribute is a named value attached to a variable or file. Typed get/put variants select the in-memory representation; copying and renaming are separate metadata operations.

### Reading attribute values

| Arguments | Meaning and use |
| --- | --- |
| `ncid`, `varid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `name` | An object/attribute name or file path. For inq operations, a name is either a lookup key or a returned value as defined by the method signature. |
| `ip`, `value` | The buffer in which get_att reads attribute values; the function suffix selects the in-memory element type. |

- [`document\netcdf\nc_get_att`](../../docs/core_catalog/bindings/document.lm2#L72230)

  Read an attribute of any type.

  **Result:** ::NC_NOERR for success.
  ::NC_EBADID Bad ncid.
  ::NC_ENOTVAR Bad varid.
  ::NC_EBADNAME Bad name. See `object_name`.
  ::NC_EINVAL Invalid parameters.
  ::NC_ENOTATT Can't find attribute.
  ::NC_ECHAR Can't convert to or from NC_CHAR.
  ::NC_ENOMEM Out of memory.
  ::NC_ERANGE Data conversion went out of range.

  **Upstream example:**

  ```c
  #define FILE_NAME "tst_vl.nc"
  #define VLEN_NAME "vlen_name"
  #define ATT_NAME "att_name"

        int ncid, typeid;
        nc_vlen_t data[DIM_LEN], data_in[DIM_LEN];
        ...

        if (nc_create(FILE_NAME, NC_NETCDF4, &ncid)) ERR;
        if (nc_def_vlen(ncid, VLEN_NAME, NC_INT, &typeid)) ERR;
        ...
        if (nc_put_att(ncid, NC_GLOBAL, ATT_NAME, typeid, DIM_LEN, data)) ERR;
        if (nc_close(ncid)) ERR;

        ...
        if (nc_open(FILE_NAME, NC_NOWRITE, &ncid)) ERR;
        if (nc_get_att(ncid, NC_GLOBAL, ATT_NAME, data_in)) ERR;
        ...
        if (nc_close(ncid)) ERR;
  ```

  Example included in the pinned source documentation; not executed here.

  **Call shape [`nc_get_att`](../../docs/core_catalog/bindings/document.lm2#L72230):**

  ```lm2
  document\netcdf\netcdf\nc_get_att(input_ncid input_varid input_name input_ip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dattget.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=en#line-133)

  Source: [dattget.c:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattget.c#L73) · [netcdf.h:848](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L848)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_ec90447970c63479).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_att_double`](../../docs/core_catalog/bindings/document.lm2#L72277)

  **Result:** ::NC_NOERR for success.
  ::NC_EBADID Bad ncid.
  ::NC_ENOTVAR Bad varid.
  ::NC_EBADNAME Bad name. See `object_name`.
  ::NC_EINVAL Invalid parameters.
  ::NC_ENOTATT Can't find attribute.
  ::NC_ECHAR Can't convert to or from NC_CHAR.
  ::NC_ENOMEM Out of memory.
  ::NC_ERANGE Data conversion went out of range.

  **Call shape [`nc_get_att_double`](../../docs/core_catalog/bindings/document.lm2#L72277):**

  ```lm2
  document\netcdf\netcdf\nc_get_att_double(input_ncid input_varid input_name input_ip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dattget.c:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=en#line-453)

  Source: [dattget.c:429](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattget.c#L429) · [netcdf.h:1206](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1206)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_d0bb6a1b91793fc7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_att_float`](../../docs/core_catalog/bindings/document.lm2#L72296)

  **Result:** ::NC_NOERR for success.
  ::NC_EBADID Bad ncid.
  ::NC_ENOTVAR Bad varid.
  ::NC_EBADNAME Bad name. See `object_name`.
  ::NC_EINVAL Invalid parameters.
  ::NC_ENOTATT Can't find attribute.
  ::NC_ECHAR Can't convert to or from NC_CHAR.
  ::NC_ENOMEM Out of memory.
  ::NC_ERANGE Data conversion went out of range.

  **Call shape [`nc_get_att_float`](../../docs/core_catalog/bindings/document.lm2#L72296):**

  ```lm2
  document\netcdf\netcdf\nc_get_att_float(input_ncid input_varid input_name input_ip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dattget.c:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=en#line-420)

  Source: [dattget.c:396](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattget.c#L396) · [netcdf.h:1199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1199)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_3de94b188d5ef7d4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_att_int`](../../docs/core_catalog/bindings/document.lm2#L72336)

  **Result:** ::NC_NOERR for success.
  ::NC_EBADID Bad ncid.
  ::NC_ENOTVAR Bad varid.
  ::NC_EBADNAME Bad name. See `object_name`.
  ::NC_EINVAL Invalid parameters.
  ::NC_ENOTATT Can't find attribute.
  ::NC_ECHAR Can't convert to or from NC_CHAR.
  ::NC_ENOMEM Out of memory.
  ::NC_ERANGE Data conversion went out of range.

  **Call shape [`nc_get_att_int`](../../docs/core_catalog/bindings/document.lm2#L72336):**

  ```lm2
  document\netcdf\netcdf\nc_get_att_int(input_ncid input_varid input_name input_ip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dattget.c:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=en#line-354)

  Source: [dattget.c:330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattget.c#L330) · [netcdf.h:1185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1185)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_f0633a4ea3210327).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_att_long`](../../docs/core_catalog/bindings/document.lm2#L72355)

  **Result:** ::NC_NOERR for success.
  ::NC_EBADID Bad ncid.
  ::NC_ENOTVAR Bad varid.
  ::NC_EBADNAME Bad name. See `object_name`.
  ::NC_EINVAL Invalid parameters.
  ::NC_ENOTATT Can't find attribute.
  ::NC_ECHAR Can't convert to or from NC_CHAR.
  ::NC_ENOMEM Out of memory.
  ::NC_ERANGE Data conversion went out of range.

  **Call shape [`nc_get_att_long`](../../docs/core_catalog/bindings/document.lm2#L72355):**

  ```lm2
  document\netcdf\netcdf\nc_get_att_long(input_ncid input_varid input_name input_ip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dattget.c:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=en#line-387)

  Source: [dattget.c:363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattget.c#L363) · [netcdf.h:1192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1192)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_ec36786a402d453f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_att_longlong`](../../docs/core_catalog/bindings/document.lm2#L72374)

  **Result:** ::NC_NOERR for success.
  ::NC_EBADID Bad ncid.
  ::NC_ENOTVAR Bad varid.
  ::NC_EBADNAME Bad name. See `object_name`.
  ::NC_EINVAL Invalid parameters.
  ::NC_ENOTATT Can't find attribute.
  ::NC_ECHAR Can't convert to or from NC_CHAR.
  ::NC_ENOMEM Out of memory.
  ::NC_ERANGE Data conversion went out of range.

  **Call shape [`nc_get_att_longlong`](../../docs/core_catalog/bindings/document.lm2#L72374):**

  ```lm2
  document\netcdf\netcdf\nc_get_att_longlong(input_ncid input_varid input_name input_ip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dattget.c:585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=en#line-585)

  Source: [dattget.c:561](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattget.c#L561) · [netcdf.h:1227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1227)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_53c73747f21528fb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_att_schar`](../../docs/core_catalog/bindings/document.lm2#L72482)

  **Result:** ::NC_NOERR for success.
  ::NC_EBADID Bad ncid.
  ::NC_ENOTVAR Bad varid.
  ::NC_EBADNAME Bad name. See `object_name`.
  ::NC_EINVAL Invalid parameters.
  ::NC_ENOTATT Can't find attribute.
  ::NC_ECHAR Can't convert to or from NC_CHAR.
  ::NC_ENOMEM Out of memory.
  ::NC_ERANGE Data conversion went out of range.

  **Call shape [`nc_get_att_schar`](../../docs/core_catalog/bindings/document.lm2#L72482):**

  ```lm2
  document\netcdf\netcdf\nc_get_att_schar(input_ncid input_varid input_name input_ip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dattget.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=en#line-255)

  Source: [dattget.c:231](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattget.c#L231) · [netcdf.h:1171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1171)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_6328fb1c4aebce5b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_att_short`](../../docs/core_catalog/bindings/document.lm2#L72501)

  **Result:** ::NC_NOERR for success.
  ::NC_EBADID Bad ncid.
  ::NC_ENOTVAR Bad varid.
  ::NC_EBADNAME Bad name. See `object_name`.
  ::NC_EINVAL Invalid parameters.
  ::NC_ENOTATT Can't find attribute.
  ::NC_ECHAR Can't convert to or from NC_CHAR.
  ::NC_ENOMEM Out of memory.
  ::NC_ERANGE Data conversion went out of range.

  **Call shape [`nc_get_att_short`](../../docs/core_catalog/bindings/document.lm2#L72501):**

  ```lm2
  document\netcdf\netcdf\nc_get_att_short(input_ncid input_varid input_name input_ip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dattget.c:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=en#line-321)

  Source: [dattget.c:297](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattget.c#L297) · [netcdf.h:1178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1178)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_a99313390cdc41d8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_att_string`](../../docs/core_catalog/bindings/document.lm2#L72463)

  nc_get_att_string_example Example

  **Result:** ::NC_NOERR for success.
  ::NC_EBADID Bad ncid.
  ::NC_ENOTVAR Bad varid.
  ::NC_EBADNAME Bad name. See `object_name`.
  ::NC_EINVAL Invalid parameters.
  ::NC_ENOTATT Can't find attribute.
  ::NC_ECHAR Can't convert to or from NC_CHAR.
  ::NC_ENOMEM Out of memory.
  ::NC_ERANGE Data conversion went out of range.

  **Upstream example:**

  ```c
  #include <stdlib.h>
  #include <stdio.h>
  #include <string.h>

  #include <netcdf.h>

  void check(int stat) {
    if (stat != NC_NOERR) {
      printf("NetCDF error: %s\n", nc_strerror(stat));
      exit(1);
    }
  }

  int main(int argc, char ** argv) {
    int stat = 0;

    int ncid = 0;
    stat = nc_open("test.nc", NC_NOWRITE, &ncid); check(stat);

    int varid = 0;
    stat = nc_inq_varid(ncid, "variable", &varid); check(stat);

    size_t attlen = 0;
    stat = nc_inq_attlen(ncid, varid, "attribute", &attlen); check(stat);

    char **string_attr = (char**)malloc(attlen * sizeof(char*));
    memset(string_attr, 0, attlen * sizeof(char*));

    stat = nc_get_att_string(ncid, varid, "attribute", string_attr); check(stat);

    for (size_t k = 0; k < attlen; ++k) {
      printf("variable:attribute[%d] = %s\n", k, string_attr[k]);
    }

    stat = nc_free_string(attlen, string_attr); check(stat);

    free(string_attr);

    stat = nc_close(ncid); check(stat);

    return 0;
  }
  ```

  Example included in the pinned source documentation; not executed here.

  **Call shape [`nc_get_att_string`](../../docs/core_catalog/bindings/document.lm2#L72463):**

  ```lm2
  document\netcdf\netcdf\nc_get_att_string(input_ncid input_varid input_name input_ip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dattget.c:711](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=en#line-711)

  Source: [dattget.c:627](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattget.c#L627) · [netcdf.h:1157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1157)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_9956775815528f87).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_att_text`](../../docs/core_catalog/bindings/document.lm2#L72258)

  **Result:** ::NC_NOERR for success.
  ::NC_EBADID Bad ncid.
  ::NC_ENOTVAR Bad varid.
  ::NC_EBADNAME Bad name. See `object_name`.
  ::NC_EINVAL Invalid parameters.
  ::NC_ENOTATT Can't find attribute.
  ::NC_ECHAR Can't convert to or from NC_CHAR.
  ::NC_ENOMEM Out of memory.
  ::NC_ERANGE Data conversion went out of range.

  **Upstream example:**

  ```c
       #include <netcdf.h>
          ...
       int  status;
       int  ncid;
       int  rh_id;
       int  t_len;
       char *title;

          ...
       status = nc_open("foo.nc", NC_NOWRITE, &ncid);
       if (status != NC_NOERR) handle_error(status);
          ...
       status = nc_inq_varid (ncid, "rh", &rh_id);
       if (status != NC_NOERR) handle_error(status);
          ...
       status = nc_inq_attlen (ncid, NC_GLOBAL, "title", &t_len);
       if (status != NC_NOERR) handle_error(status);

       title = (char *) malloc(t_len + 1);
       status = nc_get_att_text(ncid, NC_GLOBAL, "title", title);
       if (status != NC_NOERR) handle_error(status);
       title[t_len] = '\0';
          ...
  ```

  Example included in the pinned source documentation; not executed here.

  **Call shape [`nc_get_att_text`](../../docs/core_catalog/bindings/document.lm2#L72258):**

  ```lm2
  document\netcdf\netcdf\nc_get_att_text(input_ncid input_varid input_name input_ip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dattget.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=en#line-222)

  Source: [dattget.c:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattget.c#L150) · [netcdf.h:1150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1150)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_8ef9a8dbf6087055).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_att_ubyte`](../../docs/core_catalog/bindings/document.lm2#L72542)

  **Result:** ::NC_NOERR for success.
  ::NC_EBADID Bad ncid.
  ::NC_ENOTVAR Bad varid.
  ::NC_EBADNAME Bad name. See `object_name`.
  ::NC_EINVAL Invalid parameters.
  ::NC_ENOTATT Can't find attribute.
  ::NC_ECHAR Can't convert to or from NC_CHAR.
  ::NC_ENOMEM Out of memory.
  ::NC_ERANGE Data conversion went out of range.

  **Call shape [`nc_get_att_ubyte`](../../docs/core_catalog/bindings/document.lm2#L72542):**

  ```lm2
  document\netcdf\netcdf\nc_get_att_ubyte(input_ncid input_varid input_name input_ip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dattget.c:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=en#line-486)

  Source: [dattget.c:462](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattget.c#L462) · [netcdf.h:1906](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1906)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_e698beff0b16c2a8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_att_uchar`](../../docs/core_catalog/bindings/document.lm2#L72553)

  **Result:** ::NC_NOERR for success.
  ::NC_EBADID Bad ncid.
  ::NC_ENOTVAR Bad varid.
  ::NC_EBADNAME Bad name. See `object_name`.
  ::NC_EINVAL Invalid parameters.
  ::NC_ENOTATT Can't find attribute.
  ::NC_ECHAR Can't convert to or from NC_CHAR.
  ::NC_ENOMEM Out of memory.
  ::NC_ERANGE Data conversion went out of range.

  **Call shape [`nc_get_att_uchar`](../../docs/core_catalog/bindings/document.lm2#L72553):**

  ```lm2
  document\netcdf\netcdf\nc_get_att_uchar(input_ncid input_varid input_name input_ip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dattget.c:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=en#line-288)

  Source: [dattget.c:264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattget.c#L264) · [netcdf.h:1164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1164)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_febe2ac4a6da117b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_att_uint`](../../docs/core_catalog/bindings/document.lm2#L72572)

  **Result:** ::NC_NOERR for success.
  ::NC_EBADID Bad ncid.
  ::NC_ENOTVAR Bad varid.
  ::NC_EBADNAME Bad name. See `object_name`.
  ::NC_EINVAL Invalid parameters.
  ::NC_ENOTATT Can't find attribute.
  ::NC_ECHAR Can't convert to or from NC_CHAR.
  ::NC_ENOMEM Out of memory.
  ::NC_ERANGE Data conversion went out of range.

  **Call shape [`nc_get_att_uint`](../../docs/core_catalog/bindings/document.lm2#L72572):**

  ```lm2
  document\netcdf\netcdf\nc_get_att_uint(input_ncid input_varid input_name input_ip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dattget.c:552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=en#line-552)

  Source: [dattget.c:528](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattget.c#L528) · [netcdf.h:1220](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1220)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_8147d1a8226717e6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_att_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L72592)

  **Result:** ::NC_NOERR for success.
  ::NC_EBADID Bad ncid.
  ::NC_ENOTVAR Bad varid.
  ::NC_EBADNAME Bad name. See `object_name`.
  ::NC_EINVAL Invalid parameters.
  ::NC_ENOTATT Can't find attribute.
  ::NC_ECHAR Can't convert to or from NC_CHAR.
  ::NC_ENOMEM Out of memory.
  ::NC_ERANGE Data conversion went out of range.

  **Call shape [`nc_get_att_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L72592):**

  ```lm2
  document\netcdf\netcdf\nc_get_att_ulonglong(input_ncid input_varid input_name input_ip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dattget.c:618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=en#line-618)

  Source: [dattget.c:594](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattget.c#L594) · [netcdf.h:1234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1234)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_34b7c3a634759ab0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_att_ushort`](../../docs/core_catalog/bindings/document.lm2#L72611)

  **Result:** ::NC_NOERR for success.
  ::NC_EBADID Bad ncid.
  ::NC_ENOTVAR Bad varid.
  ::NC_EBADNAME Bad name. See `object_name`.
  ::NC_EINVAL Invalid parameters.
  ::NC_ENOTATT Can't find attribute.
  ::NC_ECHAR Can't convert to or from NC_CHAR.
  ::NC_ENOMEM Out of memory.
  ::NC_ERANGE Data conversion went out of range.

  **Call shape [`nc_get_att_ushort`](../../docs/core_catalog/bindings/document.lm2#L72611):**

  ```lm2
  document\netcdf\netcdf\nc_get_att_ushort(input_ncid input_varid input_name input_ip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dattget.c:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=en#line-519)

  Source: [dattget.c:495](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattget.c#L495) · [netcdf.h:1213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1213)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_70e5a6c455b0500a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncmpi_get_att`](../../docs/core_catalog/bindings/document.lm2#L80598)

  **Call shape [`ncmpi_get_att`](../../docs/core_catalog/bindings/document.lm2#L80598):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_att(input_ncid input_varid input_name input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:995](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L995) · [pnetcdf.m4:1103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1103)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_5bf26d665cbf8279).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_att_double`](../../docs/core_catalog/bindings/document.lm2#L80646)

  **Call shape [`ncmpi_get_att_double`](../../docs/core_catalog/bindings/document.lm2#L80646):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_att_double(input_ncid input_varid input_name input_ip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1013](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1013) · [pnetcdf.m4:986](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L986)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_d1b6bfac3c6537d5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_att_float`](../../docs/core_catalog/bindings/document.lm2#L80662)

  **Call shape [`ncmpi_get_att_float`](../../docs/core_catalog/bindings/document.lm2#L80662):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_att_float(input_ncid input_varid input_name input_ip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1010](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1010) · [pnetcdf.m4:986](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L986)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_1740771b0e4394de).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_att_int`](../../docs/core_catalog/bindings/document.lm2#L80694)

  **Call shape [`ncmpi_get_att_int`](../../docs/core_catalog/bindings/document.lm2#L80694):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_att_int(input_ncid input_varid input_name input_ip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1007](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1007) · [pnetcdf.m4:986](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L986)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_ea97b15686a91967).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_att_long`](../../docs/core_catalog/bindings/document.lm2#L80735)

  **Call shape [`ncmpi_get_att_long`](../../docs/core_catalog/bindings/document.lm2#L80735):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_att_long(input_ncid input_varid input_name input_ip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1058](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1058) · [pnetcdf.m4:986](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L986)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_26ed0cbee9afa836).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_att_longlong`](../../docs/core_catalog/bindings/document.lm2#L80751)

  **Call shape [`ncmpi_get_att_longlong`](../../docs/core_catalog/bindings/document.lm2#L80751):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_att_longlong(input_ncid input_varid input_name input_ip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1016](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1016) · [pnetcdf.m4:986](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L986)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_80fd42f2678b8283).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_att_schar`](../../docs/core_catalog/bindings/document.lm2#L80802)

  **Call shape [`ncmpi_get_att_schar`](../../docs/core_catalog/bindings/document.lm2#L80802):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_att_schar(input_ncid input_varid input_name input_ip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1001](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1001) · [pnetcdf.m4:986](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L986)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_7dda4ae3200fccd4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_att_short`](../../docs/core_catalog/bindings/document.lm2#L80818)

  **Call shape [`ncmpi_get_att_short`](../../docs/core_catalog/bindings/document.lm2#L80818):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_att_short(input_ncid input_varid input_name input_ip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1004](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1004) · [pnetcdf.m4:986](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L986)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_055d6cd8d81dcf88).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_att_text`](../../docs/core_catalog/bindings/document.lm2#L80630)

  **Call shape [`ncmpi_get_att_text`](../../docs/core_catalog/bindings/document.lm2#L80630):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_att_text(input_ncid input_varid input_name input_ip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:998](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L998) · [pnetcdf.m4:986](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L986)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_045b503b18f64a36).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_att_ubyte`](../../docs/core_catalog/bindings/document.lm2#L80834)

  **Call shape [`ncmpi_get_att_ubyte`](../../docs/core_catalog/bindings/document.lm2#L80834):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_att_ubyte(input_ncid input_varid input_name input_ip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1049](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1049) · [pnetcdf.m4:986](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L986)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_875893ba4bb37c80).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_att_uchar`](../../docs/core_catalog/bindings/document.lm2#L80842)

  **Call shape [`ncmpi_get_att_uchar`](../../docs/core_catalog/bindings/document.lm2#L80842):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_att_uchar(input_ncid input_varid input_name input_ip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1046](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1046) · [pnetcdf.m4:986](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L986)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_4c898ce0862af804).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_att_uint`](../../docs/core_catalog/bindings/document.lm2#L80858)

  **Call shape [`ncmpi_get_att_uint`](../../docs/core_catalog/bindings/document.lm2#L80858):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_att_uint(input_ncid input_varid input_name input_ip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1055](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1055) · [pnetcdf.m4:986](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L986)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c4707be97a933ca1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_att_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L80874)

  **Call shape [`ncmpi_get_att_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L80874):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_att_ulonglong(input_ncid input_varid input_name input_ip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1061](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1061) · [pnetcdf.m4:986](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L986)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_2447f8c699d27391).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_att_ushort`](../../docs/core_catalog/bindings/document.lm2#L80890)

  **Call shape [`ncmpi_get_att_ushort`](../../docs/core_catalog/bindings/document.lm2#L80890):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_att_ushort(input_ncid input_varid input_name input_ip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1052](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1052) · [pnetcdf.m4:986](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L986)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_ec080dca2424f02a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

### Writing attribute values

| Arguments | Meaning and use |
| --- | --- |
| `ncid`, `varid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `name` | An object/attribute name or file path. For inq operations, a name is either a lookup key or a returned value as defined by the method signature. |
| `xtype`, `datatype` | The stored/transferred value’s type. Arguments ending in p return a type ID where the method creates or queries one. |
| `len`, `op`, `value`, `nelems` | Source attribute values and their count. Text attributes use a char-element length; numeric attributes count elements of the selected type. |

- [`document\netcdf\NC_RO_put_att`](../../docs/core_catalog/bindings/document.lm2#L72196)

  Not allowed for read-only access.

  **Result:** ::NC_EPERM Not allowed.

  **Call shape [`NC_RO_put_att`](../../docs/core_catalog/bindings/document.lm2#L72196):**

  ```lm2
  document\netcdf\netcdf\NC_RO_put_att(input_ncid input_varid input_name input_datatype input_len input_value input_arg7)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dreadonly.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdreadonly.c&lang=en#line-61)

  Source: [dreadonly.c:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dreadonly.c#L46) · [netcdf_dispatch.h.in:174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L174)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_959176b3a72a5430).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_att`](../../docs/core_catalog/bindings/document.lm2#L72172)

  Write an attribute of any type.

  **Result:** ::NC_NOERR No error.
  ::NC_EINVAL Invalid or global _FillValue.
  ::NC_ENOTVAR Couldn't find varid.
  ::NC_EBADTYPE Fill value and var must be same type.
  ::NC_ENOMEM Out of memory
  ::NC_ELATEFILL Too late to set fill value.

  **Upstream example:**

  ```c
       #include <netcdf.h>
          ...
       int  status;
       int  ncid;
       int  rh_id;
       static double rh_range[] = {0.0, 100.0};
       static char title[] = "example netCDF dataset";
          ...
       status = nc_open("foo.nc", NC_WRITE, &ncid);
       if (status != NC_NOERR) handle_error(status);
          ...
       status = nc_redef(ncid);
       if (status != NC_NOERR) handle_error(status);
       status = nc_inq_varid (ncid, "rh", &rh_id);
       if (status != NC_NOERR) handle_error(status);
          ...
       status = nc_put_att_double (ncid, rh_id, "valid_range",
                                   NC_DOUBLE, 2, rh_range);
       if (status != NC_NOERR) handle_error(status);
       status = nc_put_att_text (ncid, NC_GLOBAL, "title",
                                 strlen(title), title)
       if (status != NC_NOERR) handle_error(status);
          ...
       status = nc_enddef(ncid);
       if (status != NC_NOERR) handle_error(status);
  ```

  Example included in the pinned source documentation; not executed here.

  **Call shape [`nc_put_att`](../../docs/core_catalog/bindings/document.lm2#L72172):**

  ```lm2
  document\netcdf\netcdf\nc_put_att(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dattput.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=en#line-222)

  Source: [dattput.c:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattput.c#L163) · [netcdf.h:843](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L843)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_eebf060127c71c90).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_att_double`](../../docs/core_catalog/bindings/document.lm2#L71904)

  **Result:** ::NC_NOERR No error.
  ::NC_EINVAL Invalid or global _FillValue.
  ::NC_ENOTVAR Couldn't find varid.
  ::NC_EBADTYPE Fill value and var must be same type.
  ::NC_ENOMEM Out of memory
  ::NC_ELATEFILL Too late to set fill value.

  **Call shape [`nc_put_att_double`](../../docs/core_catalog/bindings/document.lm2#L71904):**

  ```lm2
  document\netcdf\netcdf\nc_put_att_double(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dattput.c:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=en#line-460)

  Source: [dattput.c:436](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattput.c#L436) · [netcdf.h:1202](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1202)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_dfbd7069f7a99e8a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_att_float`](../../docs/core_catalog/bindings/document.lm2#L71927)

  **Result:** ::NC_NOERR No error.
  ::NC_EINVAL Invalid or global _FillValue.
  ::NC_ENOTVAR Couldn't find varid.
  ::NC_EBADTYPE Fill value and var must be same type.
  ::NC_ENOMEM Out of memory
  ::NC_ELATEFILL Too late to set fill value.

  **Call shape [`nc_put_att_float`](../../docs/core_catalog/bindings/document.lm2#L71927):**

  ```lm2
  document\netcdf\netcdf\nc_put_att_float(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dattput.c:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=en#line-426)

  Source: [dattput.c:402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattput.c#L402) · [netcdf.h:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1195)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_66a0407552c51613).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_att_int`](../../docs/core_catalog/bindings/document.lm2#L71950)

  **Result:** ::NC_NOERR No error.
  ::NC_EINVAL Invalid or global _FillValue.
  ::NC_ENOTVAR Couldn't find varid.
  ::NC_EBADTYPE Fill value and var must be same type.
  ::NC_ENOMEM Out of memory
  ::NC_ELATEFILL Too late to set fill value.

  **Call shape [`nc_put_att_int`](../../docs/core_catalog/bindings/document.lm2#L71950):**

  ```lm2
  document\netcdf\netcdf\nc_put_att_int(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dattput.c:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=en#line-358)

  Source: [dattput.c:334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattput.c#L334) · [netcdf.h:1181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1181)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_7ee46ba28cc7dcb6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_att_long`](../../docs/core_catalog/bindings/document.lm2#L71973)

  **Result:** ::NC_NOERR No error.
  ::NC_EINVAL Invalid or global _FillValue.
  ::NC_ENOTVAR Couldn't find varid.
  ::NC_EBADTYPE Fill value and var must be same type.
  ::NC_ENOMEM Out of memory
  ::NC_ELATEFILL Too late to set fill value.

  **Call shape [`nc_put_att_long`](../../docs/core_catalog/bindings/document.lm2#L71973):**

  ```lm2
  document\netcdf\netcdf\nc_put_att_long(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dattput.c:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=en#line-392)

  Source: [dattput.c:368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattput.c#L368) · [netcdf.h:1188](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1188)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_605c14f0ea21384e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_att_longlong`](../../docs/core_catalog/bindings/document.lm2#L71996)

  **Result:** ::NC_NOERR No error.
  ::NC_EINVAL Invalid or global _FillValue.
  ::NC_ENOTVAR Couldn't find varid.
  ::NC_EBADTYPE Fill value and var must be same type.
  ::NC_ENOMEM Out of memory
  ::NC_ELATEFILL Too late to set fill value.

  **Call shape [`nc_put_att_longlong`](../../docs/core_catalog/bindings/document.lm2#L71996):**

  ```lm2
  document\netcdf\netcdf\nc_put_att_longlong(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dattput.c:596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=en#line-596)

  Source: [dattput.c:572](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattput.c#L572) · [netcdf.h:1223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1223)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_983b6ea09ddacccb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_att_schar`](../../docs/core_catalog/bindings/document.lm2#L72019)

  **Result:** ::NC_NOERR No error.
  ::NC_EINVAL Invalid or global _FillValue.
  ::NC_ENOTVAR Couldn't find varid.
  ::NC_EBADTYPE Fill value and var must be same type.
  ::NC_ENOMEM Out of memory
  ::NC_ELATEFILL Too late to set fill value.

  **Call shape [`nc_put_att_schar`](../../docs/core_catalog/bindings/document.lm2#L72019):**

  ```lm2
  document\netcdf\netcdf\nc_put_att_schar(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dattput.c:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=en#line-256)

  Source: [dattput.c:232](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattput.c#L232) · [netcdf.h:1167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1167)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_036eaa37e78da882).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_att_short`](../../docs/core_catalog/bindings/document.lm2#L72042)

  **Result:** ::NC_NOERR No error.
  ::NC_EINVAL Invalid or global _FillValue.
  ::NC_ENOTVAR Couldn't find varid.
  ::NC_EBADTYPE Fill value and var must be same type.
  ::NC_ENOMEM Out of memory
  ::NC_ELATEFILL Too late to set fill value.

  **Call shape [`nc_put_att_short`](../../docs/core_catalog/bindings/document.lm2#L72042):**

  ```lm2
  document\netcdf\netcdf\nc_put_att_short(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dattput.c:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=en#line-324)

  Source: [dattput.c:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattput.c#L300) · [netcdf.h:1174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1174)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_f20388807a49f1ee).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_att_string`](../../docs/core_catalog/bindings/document.lm2#L72654)

  **Result:** ::NC_NOERR No error.
  ::NC_EINVAL Invalid or global _FillValue.
  ::NC_ENOTVAR Couldn't find varid.
  ::NC_EBADTYPE Fill value and var must be same type.
  ::NC_ENOMEM Out of memory
  ::NC_ELATEFILL Too late to set fill value.

  **Call shape [`nc_put_att_string`](../../docs/core_catalog/bindings/document.lm2#L72654):**

  ```lm2
  document\netcdf\netcdf\nc_put_att_string(input_ncid input_varid input_name input_len input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dattput.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=en#line-75)

  Source: [dattput.c:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattput.c#L48) · [netcdf.h:1153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1153)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_aa640125aac65fd6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_att_text`](../../docs/core_catalog/bindings/document.lm2#L72633)

  Begin {put,get}_att

  **Result:** ::NC_NOERR No error.
  ::NC_EINVAL Invalid or global _FillValue.
  ::NC_ENOTVAR Couldn't find varid.
  ::NC_EBADTYPE Fill value and var must be same type.
  ::NC_ENOMEM Out of memory
  ::NC_ELATEFILL Too late to set fill value.

  **Upstream example:**

  ```c
       #include <netcdf.h>
          ...
       int  status;
       int  ncid;
       int  rh_id;
       static double rh_range[] = {0.0, 100.0};
       static char title[] = "example netCDF dataset";
          ...
       status = nc_open("foo.nc", NC_WRITE, &ncid);
       if (status != NC_NOERR) handle_error(status);
          ...
       status = nc_redef(ncid);
       if (status != NC_NOERR) handle_error(status);
       status = nc_inq_varid (ncid, "rh", &rh_id);
       if (status != NC_NOERR) handle_error(status);
          ...
       status = nc_put_att_double (ncid, rh_id, "valid_range",
                                   NC_DOUBLE, 2, rh_range);
       if (status != NC_NOERR) handle_error(status);
       status = nc_put_att_text (ncid, NC_GLOBAL, "title",
                                 strlen(title), title)
       if (status != NC_NOERR) handle_error(status);
          ...
       status = nc_enddef(ncid);
       if (status != NC_NOERR) handle_error(status);
  ```

  Example included in the pinned source documentation; not executed here.

  **Call shape [`nc_put_att_text`](../../docs/core_catalog/bindings/document.lm2#L72633):**

  ```lm2
  document\netcdf\netcdf\nc_put_att_text(input_ncid input_varid input_name input_len input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dattput.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=en#line-153)

  Source: [dattput.c:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattput.c#L85) · [netcdf.h:1144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1144)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_090a6d7088166c4a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_att_ubyte`](../../docs/core_catalog/bindings/document.lm2#L72066)

  Begin Deprecated, same as functions with "_ubyte" replaced by "_uchar"

  **Result:** ::NC_NOERR No error.
  ::NC_EINVAL Invalid or global _FillValue.
  ::NC_ENOTVAR Couldn't find varid.
  ::NC_EBADTYPE Fill value and var must be same type.
  ::NC_ENOMEM Out of memory
  ::NC_ELATEFILL Too late to set fill value.

  **Call shape [`nc_put_att_ubyte`](../../docs/core_catalog/bindings/document.lm2#L72066):**

  ```lm2
  document\netcdf\netcdf\nc_put_att_ubyte(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dattput.c:494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=en#line-494)

  Source: [dattput.c:470](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattput.c#L470) · [netcdf.h:1901](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1901)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_7b5964304d38f6c4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_att_uchar`](../../docs/core_catalog/bindings/document.lm2#L72079)

  **Result:** ::NC_NOERR No error.
  ::NC_EINVAL Invalid or global _FillValue.
  ::NC_ENOTVAR Couldn't find varid.
  ::NC_EBADTYPE Fill value and var must be same type.
  ::NC_ENOMEM Out of memory
  ::NC_ELATEFILL Too late to set fill value.

  **Call shape [`nc_put_att_uchar`](../../docs/core_catalog/bindings/document.lm2#L72079):**

  ```lm2
  document\netcdf\netcdf\nc_put_att_uchar(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dattput.c:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=en#line-290)

  Source: [dattput.c:266](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattput.c#L266) · [netcdf.h:1160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1160)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_329fa4ee191b3574).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_att_uint`](../../docs/core_catalog/bindings/document.lm2#L72102)

  **Result:** ::NC_NOERR No error.
  ::NC_EINVAL Invalid or global _FillValue.
  ::NC_ENOTVAR Couldn't find varid.
  ::NC_EBADTYPE Fill value and var must be same type.
  ::NC_ENOMEM Out of memory
  ::NC_ELATEFILL Too late to set fill value.

  **Call shape [`nc_put_att_uint`](../../docs/core_catalog/bindings/document.lm2#L72102):**

  ```lm2
  document\netcdf\netcdf\nc_put_att_uint(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dattput.c:562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=en#line-562)

  Source: [dattput.c:538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattput.c#L538) · [netcdf.h:1216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1216)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_87a553618a5233ab).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_att_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L72125)

  **Result:** ::NC_NOERR No error.
  ::NC_EINVAL Invalid or global _FillValue.
  ::NC_ENOTVAR Couldn't find varid.
  ::NC_EBADTYPE Fill value and var must be same type.
  ::NC_ENOMEM Out of memory
  ::NC_ELATEFILL Too late to set fill value.

  **Call shape [`nc_put_att_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L72125):**

  ```lm2
  document\netcdf\netcdf\nc_put_att_ulonglong(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dattput.c:631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=en#line-631)

  Source: [dattput.c:607](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattput.c#L607) · [netcdf.h:1230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1230)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_6890c5a73bcbb01a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_att_ushort`](../../docs/core_catalog/bindings/document.lm2#L72148)

  **Result:** ::NC_NOERR No error.
  ::NC_EINVAL Invalid or global _FillValue.
  ::NC_ENOTVAR Couldn't find varid.
  ::NC_EBADTYPE Fill value and var must be same type.
  ::NC_ENOMEM Out of memory
  ::NC_ELATEFILL Too late to set fill value.

  **Call shape [`nc_put_att_ushort`](../../docs/core_catalog/bindings/document.lm2#L72148):**

  ```lm2
  document\netcdf\netcdf\nc_put_att_ushort(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dattput.c:528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=en#line-528)

  Source: [dattput.c:504](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattput.c#L504) · [netcdf.h:1209](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1209)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_0f56d712779c364d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncmpi_put_att`](../../docs/core_catalog/bindings/document.lm2#L80582)

  **Call shape [`ncmpi_put_att`](../../docs/core_catalog/bindings/document.lm2#L80582):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_att(input_ncid input_varid input_name input_xtype input_nelems input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:963](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L963) · [pnetcdf.m4:1103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1103)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_8ec9eb08aaecd495).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_att_double`](../../docs/core_catalog/bindings/document.lm2#L80351)

  **Call shape [`ncmpi_put_att_double`](../../docs/core_catalog/bindings/document.lm2#L80351):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_att_double(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:987](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L987) · [pnetcdf.m4:995](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L995)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_f0140ee0def37938).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_att_float`](../../docs/core_catalog/bindings/document.lm2#L80371)

  **Call shape [`ncmpi_put_att_float`](../../docs/core_catalog/bindings/document.lm2#L80371):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_att_float(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:983](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L983) · [pnetcdf.m4:995](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L995)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_6dd9df466869fac7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_att_int`](../../docs/core_catalog/bindings/document.lm2#L80391)

  **Call shape [`ncmpi_put_att_int`](../../docs/core_catalog/bindings/document.lm2#L80391):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_att_int(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:979](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L979) · [pnetcdf.m4:995](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L995)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_caa623482c9e28f0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_att_long`](../../docs/core_catalog/bindings/document.lm2#L80411)

  **Call shape [`ncmpi_put_att_long`](../../docs/core_catalog/bindings/document.lm2#L80411):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_att_long(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1038](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1038) · [pnetcdf.m4:995](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L995)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_6cdf1a4bb1b2c804).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_att_longlong`](../../docs/core_catalog/bindings/document.lm2#L80431)

  **Call shape [`ncmpi_put_att_longlong`](../../docs/core_catalog/bindings/document.lm2#L80431):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_att_longlong(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:991](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L991) · [pnetcdf.m4:995](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L995)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_ede3eaa28a54b8e1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_att_schar`](../../docs/core_catalog/bindings/document.lm2#L80451)

  **Call shape [`ncmpi_put_att_schar`](../../docs/core_catalog/bindings/document.lm2#L80451):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_att_schar(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:971](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L971) · [pnetcdf.m4:995](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L995)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_218d8299d9b48f08).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_att_short`](../../docs/core_catalog/bindings/document.lm2#L80471)

  **Call shape [`ncmpi_put_att_short`](../../docs/core_catalog/bindings/document.lm2#L80471):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_att_short(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:975](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L975) · [pnetcdf.m4:995](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L995)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_3983461961fa37fd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_att_text`](../../docs/core_catalog/bindings/document.lm2#L80292)

  **Call shape [`ncmpi_put_att_text`](../../docs/core_catalog/bindings/document.lm2#L80292):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_att_text(input_ncid input_varid input_name input_len input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:967](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L967) · [pnetcdf.m4:995](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L995)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_0dff5c4a57943f4e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_att_ubyte`](../../docs/core_catalog/bindings/document.lm2#L80491)

  **Call shape [`ncmpi_put_att_ubyte`](../../docs/core_catalog/bindings/document.lm2#L80491):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_att_ubyte(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1026) · [pnetcdf.m4:995](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L995)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_ef8dfec9877f05f9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_att_uchar`](../../docs/core_catalog/bindings/document.lm2#L80502)

  skip types: uchar, ubyte, ushort, uint, long, ulonglong string

  **Call shape [`ncmpi_put_att_uchar`](../../docs/core_catalog/bindings/document.lm2#L80502):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_att_uchar(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1019](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1019) · [pnetcdf.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1022)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_66a4a48c8069dba1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_att_uint`](../../docs/core_catalog/bindings/document.lm2#L80522)

  **Call shape [`ncmpi_put_att_uint`](../../docs/core_catalog/bindings/document.lm2#L80522):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_att_uint(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1034](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1034) · [pnetcdf.m4:995](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L995)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_a8f51d4f55b153f7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_att_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L80542)

  **Call shape [`ncmpi_put_att_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L80542):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_att_ulonglong(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1042](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1042) · [pnetcdf.m4:995](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L995)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_cce02e20ad83951a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_att_ushort`](../../docs/core_catalog/bindings/document.lm2#L80562)

  **Call shape [`ncmpi_put_att_ushort`](../../docs/core_catalog/bindings/document.lm2#L80562):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_att_ushort(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pnetcdf.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L1030) · [pnetcdf.m4:995](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L995)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_02bd2e9a24e21ea7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

### Attribute names, types and changes

| Arguments | Meaning and use |
| --- | --- |
| `ncid`, `varid`, `ncid_in`, `ncid_out`, `varid_in`, `varid_out`, `hid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `name`, `newname` | An object/attribute name or file path. For inq operations, a name is either a lookup key or a returned value as defined by the method signature. |
| `xtypep`, `xtype` | The stored/transferred value’s type. Arguments ending in p return a type ID where the method creates or queries one. |
| `xtypep`, `lenp`, `newname`, `attnum`, `idp`, `attrid`, `bufsize` | An attribute index/ID, type and length or a new name for renaming; bufsize bounds the buffer in generic interfaces that take it. |

- [`document\netcdf\NC_RO_del_att`](../../docs/core_catalog/bindings/document.lm2#L71718)

  Not allowed for read-only access.

  **Result:** ::NC_EPERM Not allowed.

  **Call shape [`NC_RO_del_att`](../../docs/core_catalog/bindings/document.lm2#L71718):**

  ```lm2
  document\netcdf\netcdf\NC_RO_del_att(input_ncid input_varid input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dreadonly.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdreadonly.c&lang=en#line-41)

  Source: [dreadonly.c:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dreadonly.c#L30) · [netcdf_dispatch.h.in:173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L173)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_5e6c2d94647a7e11).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\NC_RO_rename_att`](../../docs/core_catalog/bindings/document.lm2#L71805)

  Not allowed for read-only access.

  **Result:** ::NC_EPERM Not allowed.

  **Call shape [`NC_RO_rename_att`](../../docs/core_catalog/bindings/document.lm2#L71805):**

  ```lm2
  document\netcdf\netcdf\NC_RO_rename_att(input_ncid input_varid input_name input_newname)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dreadonly.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdreadonly.c&lang=en#line-25)

  Source: [dreadonly.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dreadonly.c#L13) · [netcdf_dispatch.h.in:171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf_dispatch.h.in#L171)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_4e6bf0e50a261b9a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\cdl_hdr_inq_attr`](../../docs/core_catalog/bindings/document.lm2#L83330)

  Returns the metadata of an attribute of a given attribute ID, specified by it ID 'attrid' of a given variable, specified by its ID, 'varid'. The returned metadata includes the attribute's name, external netCDF data type, number of elements, and a pointer to its contents in the external format, i.e. in Big-Endian. Note users should not alter the contents pointed by arguments 'name' and 'value'.

  **Call shape [`cdl_hdr_inq_attr`](../../docs/core_catalog/bindings/document.lm2#L83330):**

  ```lm2
  document\netcdf\pnetcdf\cdl_hdr_inq_attr(input_hid input_varid input_attrid input_name input_xtype input_nelems input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cdl_header_parser.c:892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fcdl_header_parser.c&lang=en#line-892)

  Source: [cdl_header_parser.c:885](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/cdl_header_parser.c#L885) · [pnetcdf.h.in:4603](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L4603)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_1247483f74d200c0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\nc_copy_att`](../../docs/core_catalog/bindings/document.lm2#L71850)

  Copy an attribute from one open file to another.

  **Result:** ::NC_NOERR No error.

  **Call shape [`nc_copy_att`](../../docs/core_catalog/bindings/document.lm2#L71850):**

  ```lm2
  document\netcdf\netcdf\nc_copy_att(input_ncid_in input_varid_in input_name input_ncid_out input_varid_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dcopy.c:587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdcopy.c&lang=en#line-587)

  Source: [dcopy.c:565](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dcopy.c#L565) · [netcdf.h:1135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1135)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_432dc4b2bdbb89f9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_del_att`](../../docs/core_catalog/bindings/document.lm2#L71746)

  Delete an attribute.

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Bad ncid.
  ::NC_ENOTVAR Bad varid.
  ::NC_EBADNAME Bad name.
  ::NC_EINVAL Name not provided.
  ::NC_EPERM File was opened read only.
  ::NC_ENOTINDEFINE File is not in define mode.
  ::NC_ENOTATT Attribute not found.
  ::NC_EATTMETA Failure at HDF5 layer.

  **Upstream example:**

  ```c
       #include <netcdf.h>
          ...
       int  status;
       int  ncid;
       int  rh_id;
          ...
       status = nc_open("foo.nc", NC_WRITE, &ncid);
       if (status != NC_NOERR) handle_error(status);
          ...
       status = nc_inq_varid (ncid, "rh", &rh_id);
       if (status != NC_NOERR) handle_error(status);
          ...
       status = nc_redef(ncid);
       if (status != NC_NOERR) handle_error(status);
       status = nc_del_att(ncid, rh_id, "Units");
       if (status != NC_NOERR) handle_error(status);
       status = nc_enddef(ncid);
       if (status != NC_NOERR) handle_error(status);
  ```

  Example included in the pinned source documentation; not executed here.

  **Call shape [`nc_del_att`](../../docs/core_catalog/bindings/document.lm2#L71746):**

  ```lm2
  document\netcdf\netcdf\nc_del_att(input_ncid input_varid input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [datt.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdatt.c&lang=en#line-177)

  Source: [datt.c:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/datt.c#L122) · [netcdf.h:1141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1141)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_8b2d1b01827551b1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_att`](../../docs/core_catalog/bindings/document.lm2#L72443)

  Begin _att

  **Result:** ::NC_NOERR no error.
  ::NC_EBADID bad ncid.
  ::NC_ENOTVAR bad varid.
  ::NC_EBADGRPID bad group ID.
  ::NC_EBADNAME bad name.
  ::NC_ENOTATT attribute not found.
  ::NC_ECHAR illegal conversion to or from NC_CHAR.
  ::NC_ENOMEM out of memory.
  ::NC_ERANGE range error when converting data.

  **Upstream example:**

  ```c
       #include <netcdf.h>
          ...
       int  status;
       int  ncid;
       int  rh_id;
       nc_type vr_type, t_type;
       size_t  vr_len, t_len;

          ...
       status = nc_open("foo.nc", NC_NOWRITE, &ncid);
       if (status != NC_NOERR) handle_error(status);
          ...
       status = nc_inq_varid (ncid, "rh", &rh_id);
       if (status != NC_NOERR) handle_error(status);
          ...
       status = nc_inq_att (ncid, rh_id, "valid_range", &vr_type, &vr_len);
       if (status != NC_NOERR) handle_error(status);
       status = nc_inq_att (ncid, NC_GLOBAL, "title", &t_type, &t_len);
       if (status != NC_NOERR) handle_error(status);
  ```

  Example included in the pinned source documentation; not executed here.

  **Call shape [`nc_inq_att`](../../docs/core_catalog/bindings/document.lm2#L72443):**

  ```lm2
  document\netcdf\netcdf\nc_inq_att(input_ncid input_varid input_name input_xtypep input_lenp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dattinq.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattinq.c&lang=en#line-86)

  Source: [dattinq.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattinq.c#L17) · [netcdf.h:1116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1116)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_134d1bc1992ff74a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_attid`](../../docs/core_catalog/bindings/document.lm2#L72318)

  nc_inq_attid_example Example

  **Result:** ::NC_NOERR no error.
  ::NC_EBADID bad ncid.
  ::NC_ENOTVAR bad varid.
  ::NC_EBADGRPID bad group ID.
  ::NC_EBADNAME bad name.
  ::NC_ENOTATT attribute not found.
  ::NC_ENOMEM out of memory.

  **Upstream example:**

  ```c
       #include <netcdf.h>
       ...
       printf("**** testing fill value with three other attributes...");
       {
  #define NUM_LEADERS 3
           char leader[NUM_LEADERS][NC_MAX_NAME + 1] = {"hair_length_of_strategoi",
                                                        "hair_length_of_Miltiades",
                                                        "hair_length_of_Darius_I"};
           short hair_length[NUM_LEADERS] = {3, 11, 4};
           short short_in;
           int a;

           if (nc_create(FILE_NAME, cmode, &ncid)) ERR;
           if (nc_def_dim(ncid, DIM1_NAME, DIM1_LEN, &dimids[0])) ERR;
           if (nc_def_var(ncid, VAR_NAME, NC_BYTE, NUM_DIMS, dimids, &varid)) ERR;
           for (a = 0; a < NUM_LEADERS; a++)
              if (nc_put_att_short(ncid, varid, leader[a], NC_SHORT, 1, &hair_length[a])) ERR;
           if (nc_put_att_schar(ncid, varid, _FillValue, NC_BYTE, 1, &fill_value)) ERR;
           if (nc_close(ncid)) ERR;

           if (nc_open(FILE_NAME, NC_NOWRITE, &ncid)) ERR;
           for (a = 0; a < NUM_LEADERS; a++)
           {
              ...
              if (nc_inq_attid(ncid, 0, leader[a], &attnum_in)) ERR;
              if (attnum_in != a) ERR;
           }

           if (nc_close(ncid)) ERR;
  ```

  Example included in the pinned source documentation; not executed here.

  **Call shape [`nc_inq_attid`](../../docs/core_catalog/bindings/document.lm2#L72318):**

  ```lm2
  document\netcdf\netcdf\nc_inq_attid(input_ncid input_varid input_name input_idp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dattinq.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattinq.c&lang=en#line-164)

  Source: [dattinq.c:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattinq.c#L95) · [netcdf.h:1123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1123)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_df6952c08ae1e43c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_attlen`](../../docs/core_catalog/bindings/document.lm2#L72523)

  nc_inq_attlen_example Example

  **Result:** ::NC_NOERR no error.
  ::NC_EBADID bad ncid.
  ::NC_ENOTVAR bad varid.
  ::NC_EBADGRPID bad group ID.
  ::NC_EBADNAME bad name.
  ::NC_ENOTATT attribute not found.
  ::NC_ECHAR illegal conversion to or from NC_CHAR.
  ::NC_ENOMEM out of memory.
  ::NC_ERANGE range error when converting data.

  **Upstream example:**

  ```c
       #include <netcdf.h>
       ...
  int
  check_attrs(int ncid, int obj)
  {
      int attid;
      int natts = 0;
      size_t len;
      nc_type type;
      char *vlstr;
      char fixstr[10];
      int x;

      ...
      if (nc_inq_attlen(ncid, obj, VSTR_ATT1_NAME, &len)) ERR_GOTO;
      if (len != 1) ERR_GOTO;
      ...
      if (nc_inq_attlen(ncid, obj, VSTR_ATT2_NAME, &len)) ERR_GOTO;
      if (len != 1) ERR_GOTO;

  ```

  Example included in the pinned source documentation; not executed here.

  **Call shape [`nc_inq_attlen`](../../docs/core_catalog/bindings/document.lm2#L72523):**

  ```lm2
  document\netcdf\netcdf\nc_inq_attlen(input_ncid input_varid input_name input_lenp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dattinq.c:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattinq.c&lang=en#line-424)

  Source: [dattinq.c:366](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattinq.c#L366) · [netcdf.h:1129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1129)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_063563c6093871fa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_attname`](../../docs/core_catalog/bindings/document.lm2#L75817)

  nc_inq_attname_example Example

  **Result:** ::NC_NOERR no error.
  ::NC_EBADID bad ncid.
  ::NC_ENOTVAR bad varid.
  ::NC_EBADGRPID bad group ID.
  ::NC_EBADNAME bad name.
  ::NC_ENOTATT attribute not found.
  ::NC_ECHAR illegal conversion to or from NC_CHAR.
  ::NC_ENOMEM out of memory.
  ::NC_ERANGE range error when converting data.

  **Upstream example:**

  ```c
       #include <netcdf.h>
       ...
  #define NUM_ATTS 8
  #define ATT_MAX_NAME 25
  int
  tst_att_ordering(int cmode)
  {
     int ncid;
     char name[NUM_ATTS][ATT_MAX_NAME + 1] = {"Gc", "Gb", "Gs", "Gi", "Gf",
                                              "Gd", "Gatt-name-dashes", "Gatt.name.dots"};
     int len[NUM_ATTS] = {0, 2, 3, 3, 3, 3, 1, 1};
     signed char b[2] = {-128, 127};
     short s[3] = {-32768, 0, 32767};
     int i[3] = {42, 0, -42};
     float f[3] = {42.0, -42.0, 42.0};
     double d[3] = {420.0, -420.0, 420.0};
     int att_name_dashes = -1, att_name_dots = -2;
     char name_in[NC_MAX_NAME];
     int j;

     if (nc_create(FILE_NAME, cmode, &ncid)) ERR;
     ...
     if (nc_put_att_text(ncid, NC_GLOBAL, name[0], len[0], NULL)) ERR;
     if (nc_put_att_schar(ncid, NC_GLOBAL, name[1], NC_BYTE, len[1], b)) ERR;
     if (nc_put_att_short(ncid, NC_GLOBAL, name[2], NC_SHORT, len[2], s)) ERR;
     if (nc_put_att_int(ncid, NC_GLOBAL, name[3], NC_INT, len[3], i)) ERR;
     if (nc_put_att_float(ncid, NC_GLOBAL, name[4], NC_FLOAT, len[4], f)) ERR;
     if (nc_put_att_double(ncid, NC_GLOBAL, name[5], NC_DOUBLE, len[5], d)) ERR;
     if (nc_put_att_int(ncid, NC_GLOBAL, name[6], NC_INT, len[6], &att_name_dashes)) ERR;
     if (nc_put_att_int(ncid, NC_GLOBAL, name[7], NC_INT, len[7], &att_name_dots)) ERR;
     if (nc_close(ncid)) ERR;

     ...
     if (nc_open(FILE_NAME, 0, &ncid)) ERR;
     for (j = 0; j < NUM_ATTS; j++)
     {
        if (nc_inq_attname(ncid, NC_GLOBAL, j, name_in)) ERR;
        if (strcmp(name_in, name[j])) ERR;
     }

     if (nc_close(ncid)) ERR;

  ```

  Example included in the pinned source documentation; not executed here.

  **Call shape [`nc_inq_attname`](../../docs/core_catalog/bindings/document.lm2#L75817):**

  ```lm2
  document\netcdf\netcdf\nc_inq_attname(input_ncid input_varid input_attnum input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dattinq.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattinq.c&lang=en#line-255)

  Source: [dattinq.c:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattinq.c#L172) · [netcdf.h:1132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1132)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_9f7f07c4ca4727eb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_atttype`](../../docs/core_catalog/bindings/document.lm2#L72396)

  nc_inq_atttype_example Example

  **Result:** ::NC_NOERR no error.
  ::NC_EBADID bad ncid.
  ::NC_ENOTVAR bad varid.
  ::NC_EBADGRPID bad group ID.
  ::NC_EBADNAME bad name.
  ::NC_ENOTATT attribute not found.
  ::NC_ECHAR illegal conversion to or from NC_CHAR.
  ::NC_ENOMEM out of memory.
  ::NC_ERANGE range error when converting data.

  **Upstream example:**

  ```c
       #include <netcdf.h>
       ...
      printf("*** Checking accessing file through netCDF-4 API...");
      {
          int ncid, varid, attid;
          nc_type type;

          if (nc_open(FILE_NAME, NC_NOWRITE, &ncid)) ERR;
          ...
          if (nc_inq_atttype(ncid, NC_GLOBAL, INT_ATT_NAME, &type)) ERR;
          if (type != NC_INT) ERR;

  ```

  Example included in the pinned source documentation; not executed here.

  **Call shape [`nc_inq_atttype`](../../docs/core_catalog/bindings/document.lm2#L72396):**

  ```lm2
  document\netcdf\netcdf\nc_inq_atttype(input_ncid input_varid input_name input_xtypep)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dattinq.c:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattinq.c&lang=en#line-358)

  Source: [dattinq.c:309](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dattinq.c#L309) · [netcdf.h:1126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1126)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_d1e231228cbede5c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_rename_att`](../../docs/core_catalog/bindings/document.lm2#L71821)

  Rename an attribute.

  **Result:** ::NC_NOERR No error.
  ::NC_EBADID Bad ncid.
  ::NC_ENOTVAR Bad varid.
  ::NC_EBADNAME Bad name.
  ::NC_EMAXNAME New name too long.
  ::NC_EINVAL Name or new name not provided.
  ::NC_ENAMEINUSE Name already in use.
  ::NC_EPERM File was opened read only.
  ::NC_ENOTINDEFINE File is not in define mode.
  ::NC_ENOTATT Attribute not found.
  ::NC_EHDFERR Failure at HDF5 layer.
  ::NC_ENOMEM Out of memory.

  **Upstream example:**

  ```c
       #include <netcdf.h>
          ...
       int  status;
       int  ncid;
       int  rh_id;
          ...
       status = nc_open("foo.nc", NC_NOWRITE, &ncid);
       if (status != NC_NOERR) handle_error(status);
          ...
       status = nc_inq_varid (ncid, "rh", &rh_id);
       if (status != NC_NOERR) handle_error(status);
          ...
       status = nc_rename_att(ncid, rh_id, "units", "Units");
       if (status != NC_NOERR) handle_error(status);
  ```

  Example included in the pinned source documentation; not executed here.

  **Call shape [`nc_rename_att`](../../docs/core_catalog/bindings/document.lm2#L71821):**

  ```lm2
  document\netcdf\netcdf\nc_rename_att(input_ncid input_varid input_name input_newname)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [datt.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdatt.c&lang=en#line-113)

  Source: [datt.c:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/datt.c#L56) · [netcdf.h:1138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L1138)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_dafab09c9d2a89fb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncattcopy`](../../docs/core_catalog/bindings/document.lm2#L71860)

  **Result:** 0 for success or -1 for failure.

  **Call shape [`ncattcopy`](../../docs/core_catalog/bindings/document.lm2#L71860):**

  ```lm2
  document\netcdf\netcdf\ncattcopy(input_ncid_in input_varid_in input_name input_ncid_out input_varid_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dv2i.c:1511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=en#line-1511)

  Source: [dv2i.c:1495](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L1495) · [netcdf.h:2091](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2091)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_8e9783c87486e1a2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncattdel`](../../docs/core_catalog/bindings/document.lm2#L71765)

  **Result:** 1 for success or -1 for failure.

  **Call shape [`ncattdel`](../../docs/core_catalog/bindings/document.lm2#L71765):**

  ```lm2
  document\netcdf\netcdf\ncattdel(input_ncid input_varid input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dv2i.c:1604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=en#line-1604)

  Source: [dv2i.c:1590](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L1590) · [netcdf.h:2101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2101)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_9d2a5e2658d08006).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncattget`](../../docs/core_catalog/bindings/document.lm2#L72239)

  **Result:** 1 for success or -1 for failure.

  **Call shape [`ncattget`](../../docs/core_catalog/bindings/document.lm2#L72239):**

  ```lm2
  document\netcdf\netcdf\ncattget(input_ncid input_varid input_name input_ip)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dv2i.c:1479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=en#line-1479)

  Source: [dv2i.c:1464](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L1464) · [netcdf.h:2088](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2088)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_b57e992ea353a4f4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncattinq`](../../docs/core_catalog/bindings/document.lm2#L72416)

  **Result:** 1 for success or -1 for failure. (That's a delightful
  artifact of a by-gone era of C programming, isn't it?)

  **Call shape [`ncattinq`](../../docs/core_catalog/bindings/document.lm2#L72416):**

  ```lm2
  document\netcdf\netcdf\ncattinq(input_ncid input_varid input_name input_xtypep input_lenp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dv2i.c:1440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=en#line-1440)

  Source: [dv2i.c:1423](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L1423) · [netcdf.h:2085](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2085)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_39f60bce86f569df).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncattname`](../../docs/core_catalog/bindings/document.lm2#L75826)

  **Result:** attnum for success or -1 for failure.

  **Call shape [`ncattname`](../../docs/core_catalog/bindings/document.lm2#L75826):**

  ```lm2
  document\netcdf\netcdf\ncattname(input_ncid input_varid input_attnum input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dv2i.c:1543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=en#line-1543)

  Source: [dv2i.c:1528](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L1528) · [netcdf.h:2095](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2095)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_7197bf271aee6b6a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncattput`](../../docs/core_catalog/bindings/document.lm2#L71881)

  **Result:** dimid or -1 for failure.

  **Call shape [`ncattput`](../../docs/core_catalog/bindings/document.lm2#L71881):**

  ```lm2
  document\netcdf\netcdf\ncattput(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dv2i.c:1405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=en#line-1405)

  Source: [dv2i.c:1388](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L1388) · [netcdf.h:2081](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2081)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_33cbc6002fe23da1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncattrename`](../../docs/core_catalog/bindings/document.lm2#L71830)

  **Result:** 1 for success or -1 for failure.

  **Call shape [`ncattrename`](../../docs/core_catalog/bindings/document.lm2#L71830):**

  ```lm2
  document\netcdf\netcdf\ncattrename(input_ncid input_varid input_name input_newname)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dv2i.c:1574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=en#line-1574)

  Source: [dv2i.c:1559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/libdispatch/dv2i.c#L1559) · [netcdf.h:2098](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/netcdf/include/netcdf.h#L2098)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_2aabf8533281692c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncmpi_buffer_attach`](../../docs/core_catalog/bindings/document.lm2#L80045)

  **Call shape [`ncmpi_buffer_attach`](../../docs/core_catalog/bindings/document.lm2#L80045):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_buffer_attach(input_ncid input_bufsize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [file.c:2756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=en#line-2756)

  Source: [pnetcdf.h.in:2359](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L2359) · [ncmpio_bput.c:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/drivers/ncmpio/ncmpio_bput.c#L36)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_d44df06b0844984f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_copy_att`](../../docs/core_catalog/bindings/document.lm2#L80331)

  This is a collective subroutine. ncid_out must be in define mode. If varid_in's attribute name has already existed in varid_out, it means to overwrite the attribute in varid_out. In this case, if the space used by varid_in's attribute is larger than varid_out's, then this API must be called when the file is in define mode.

  **Call shape [`ncmpi_copy_att`](../../docs/core_catalog/bindings/document.lm2#L80331):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_copy_att(input_ncid_in input_varid_in input_name input_ncid_out input_varid_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [attribute.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fattribute.c&lang=en#line-128)

  Source: [attribute.c:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/attribute.c#L121) · [pnetcdf.h.in:953](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L953)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_4dc5cedf13904416).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_del_att`](../../docs/core_catalog/bindings/document.lm2#L80247)

  This is a collective subroutine. This API must be called in define mode.

  **Call shape [`ncmpi_del_att`](../../docs/core_catalog/bindings/document.lm2#L80247):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_del_att(input_ncid input_varid input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [attribute.c:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fattribute.c&lang=en#line-363)

  Source: [attribute.c:359](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/attribute.c#L359) · [pnetcdf.h.in:960](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L960)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c4182c5ff9cd4987).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_att`](../../docs/core_catalog/bindings/document.lm2#L80786)

  Begin _att

  **Call shape [`ncmpi_inq_att`](../../docs/core_catalog/bindings/document.lm2#L80786):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_att(input_ncid input_varid input_name input_xtypep input_lenp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [attribute.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fattribute.c&lang=en#line-23)

  Source: [pnetcdf.h.in:934](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L934) · [pnetcdf.h.in:937](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L937)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_bf81029f20c0b446).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_attid`](../../docs/core_catalog/bindings/document.lm2#L80679)

  This is an independent subroutine.

  **Call shape [`ncmpi_inq_attid`](../../docs/core_catalog/bindings/document.lm2#L80679):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_attid(input_ncid input_varid input_name input_idp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [attribute.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fattribute.c&lang=en#line-73)

  Source: [attribute.c:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/attribute.c#L71) · [pnetcdf.h.in:941](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L941)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_5b393f524c68bdf7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_attlen`](../../docs/core_catalog/bindings/document.lm2#L80614)

  **Call shape [`ncmpi_inq_attlen`](../../docs/core_catalog/bindings/document.lm2#L80614):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_attlen(input_ncid input_varid input_name input_lenp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [attribute.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fattribute.c&lang=en#line-62)

  Source: [pnetcdf.h.in:947](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L947) · [attribute.c:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/attribute.c#L59)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_9c1ea272f2a3f1ec).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_attname`](../../docs/core_catalog/bindings/document.lm2#L83302)

  **Call shape [`ncmpi_inq_attname`](../../docs/core_catalog/bindings/document.lm2#L83302):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_attname(input_ncid input_varid input_attnum input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [attribute.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fattribute.c&lang=en#line-100)

  Source: [pnetcdf.h.in:950](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L950) · [attribute.c:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/attribute.c#L97)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_597e9806f1e1c288).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_atttype`](../../docs/core_catalog/bindings/document.lm2#L80767)

  **Call shape [`ncmpi_inq_atttype`](../../docs/core_catalog/bindings/document.lm2#L80767):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_atttype(input_ncid input_varid input_name input_xtypep)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [attribute.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fattribute.c&lang=en#line-51)

  Source: [pnetcdf.h.in:944](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L944) · [pnetcdf.m4:1103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1103)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_4d005fc3566de7cf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_rename_att`](../../docs/core_catalog/bindings/document.lm2#L80310)

  This is a collective subroutine. If the new name is longer than the old name, this API must be called in define mode.

  **Call shape [`ncmpi_rename_att`](../../docs/core_catalog/bindings/document.lm2#L80310):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_rename_att(input_ncid input_varid input_name input_newname)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [attribute.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fattribute.c&lang=en#line-238)

  Source: [attribute.c:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/dispatchers/attribute.c#L234) · [pnetcdf.h.in:957](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/src/include/pnetcdf.h.in#L957)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_4e68fc05ebf35908).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

[All operator groups](../operators.en.md) · [Multidimensional scientific data](document-netcdf.en.md)
