# Attributes

Attributes — the netCDF and PnetCDF libraries.

[All operator groups](../operators.en.md) · [Multidimensional scientific data](document-netcdf.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\netcdf`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| netCDF | [Help](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lm2) · [Example](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L71031) | Reading and writing scientific arrays, dimensions, variables and metadata. |
| PnetCDF | [Help](../../docs/core_catalog/bindings/scientific_formats_pnetcdf.help.lm2) · [Example](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#example) | [Adapters](../../docs/core_catalog/bindings/document.lm2#L80203) | Parallel NetCDF exposes scientific-array metadata and I/O through MPI-aware file handles. |

<a id="purpose-attributes"></a>
## Attributes

An attribute is a named value attached to a variable or file. Typed get/put variants select the in-memory representation; copying and renaming are separate metadata operations.

### Reading attribute values

| Arguments | Meaning and use |
| --- | --- |
| `ncid`, `varid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `name` | An object/attribute name or file path. For inq operations, a name is either a lookup key or a returned value as defined by the method signature. |
| `ip`, `value` | The buffer in which get_att reads attribute values; the function suffix selects the in-memory element type. |

- [`document\netcdf\nc_get_att`](../../docs/core_catalog/bindings/document.lm2#L73002)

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

  **Call shape [`nc_get_att`](../../docs/core_catalog/bindings/document.lm2#L73002):**

  ```lm2
  document\netcdf\netcdf\nc_get_att(input_ncid input_varid input_name input_ip)
  ```

  <a id="worked-capi_ec90447970c63479"></a>
  **LMX example · `nc_get_att`**

  Check whether `nc_get_att` succeeded.

  ```lm2
  int:
      status := document\netcdf\netcdf\nc_get_att(ncid varid name ip)
      succeeded := status = 0
  ```

  Success gives 1. On failure `status` retains the original diagnostic code.

  <details>
  <summary>Details from the library documentation</summary>

  note: See documentation for nc_get_att_string() regarding a special
  case where memory must be explicitly released.

  <h1>Example</h1>

  Here is an example using nc_get_att() from nc_test4/tst_vl.c
  creates a VLEN attribute, then uses nc_get_att() to read it.

  </details>

  **C implementation:** [dattget.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=en#line-133)

  Source: [dattget.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=en#line-73) · [netcdf.h:848](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-848) · [LMX adapter: document.lm2:72988](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72988)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_ec90447970c63479).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_att_double`](../../docs/core_catalog/bindings/document.lm2#L73047)

  **Result:** ::NC_NOERR for success.
  ::NC_EBADID Bad ncid.
  ::NC_ENOTVAR Bad varid.
  ::NC_EBADNAME Bad name. See `object_name`.
  ::NC_EINVAL Invalid parameters.
  ::NC_ENOTATT Can't find attribute.
  ::NC_ECHAR Can't convert to or from NC_CHAR.
  ::NC_ENOMEM Out of memory.
  ::NC_ERANGE Data conversion went out of range.

  **Call shape [`nc_get_att_double`](../../docs/core_catalog/bindings/document.lm2#L73047):**

  ```lm2
  document\netcdf\netcdf\nc_get_att_double(input_ncid input_varid input_name input_ip)
  ```

  **C implementation:** [dattget.c:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=en#line-453)

  Source: [dattget.c:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=en#line-429) · [netcdf.h:1206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1206) · [LMX adapter: document.lm2:73034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73034)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_d0bb6a1b91793fc7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_att_float`](../../docs/core_catalog/bindings/document.lm2#L73065)

  **Result:** ::NC_NOERR for success.
  ::NC_EBADID Bad ncid.
  ::NC_ENOTVAR Bad varid.
  ::NC_EBADNAME Bad name. See `object_name`.
  ::NC_EINVAL Invalid parameters.
  ::NC_ENOTATT Can't find attribute.
  ::NC_ECHAR Can't convert to or from NC_CHAR.
  ::NC_ENOMEM Out of memory.
  ::NC_ERANGE Data conversion went out of range.

  **Call shape [`nc_get_att_float`](../../docs/core_catalog/bindings/document.lm2#L73065):**

  ```lm2
  document\netcdf\netcdf\nc_get_att_float(input_ncid input_varid input_name input_ip)
  ```

  **C implementation:** [dattget.c:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=en#line-420)

  Source: [dattget.c:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=en#line-396) · [netcdf.h:1199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1199) · [LMX adapter: document.lm2:73052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73052)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_3de94b188d5ef7d4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_att_int`](../../docs/core_catalog/bindings/document.lm2#L73103)

  **Result:** ::NC_NOERR for success.
  ::NC_EBADID Bad ncid.
  ::NC_ENOTVAR Bad varid.
  ::NC_EBADNAME Bad name. See `object_name`.
  ::NC_EINVAL Invalid parameters.
  ::NC_ENOTATT Can't find attribute.
  ::NC_ECHAR Can't convert to or from NC_CHAR.
  ::NC_ENOMEM Out of memory.
  ::NC_ERANGE Data conversion went out of range.

  **Call shape [`nc_get_att_int`](../../docs/core_catalog/bindings/document.lm2#L73103):**

  ```lm2
  document\netcdf\netcdf\nc_get_att_int(input_ncid input_varid input_name input_ip)
  ```

  **C implementation:** [dattget.c:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=en#line-354)

  Source: [dattget.c:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=en#line-330) · [netcdf.h:1185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1185) · [LMX adapter: document.lm2:73090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73090)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_f0633a4ea3210327).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_att_long`](../../docs/core_catalog/bindings/document.lm2#L73121)

  **Result:** ::NC_NOERR for success.
  ::NC_EBADID Bad ncid.
  ::NC_ENOTVAR Bad varid.
  ::NC_EBADNAME Bad name. See `object_name`.
  ::NC_EINVAL Invalid parameters.
  ::NC_ENOTATT Can't find attribute.
  ::NC_ECHAR Can't convert to or from NC_CHAR.
  ::NC_ENOMEM Out of memory.
  ::NC_ERANGE Data conversion went out of range.

  **Call shape [`nc_get_att_long`](../../docs/core_catalog/bindings/document.lm2#L73121):**

  ```lm2
  document\netcdf\netcdf\nc_get_att_long(input_ncid input_varid input_name input_ip)
  ```

  **C implementation:** [dattget.c:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=en#line-387)

  Source: [dattget.c:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=en#line-363) · [netcdf.h:1192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1192) · [LMX adapter: document.lm2:73108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73108)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_ec36786a402d453f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_att_longlong`](../../docs/core_catalog/bindings/document.lm2#L73139)

  **Result:** ::NC_NOERR for success.
  ::NC_EBADID Bad ncid.
  ::NC_ENOTVAR Bad varid.
  ::NC_EBADNAME Bad name. See `object_name`.
  ::NC_EINVAL Invalid parameters.
  ::NC_ENOTATT Can't find attribute.
  ::NC_ECHAR Can't convert to or from NC_CHAR.
  ::NC_ENOMEM Out of memory.
  ::NC_ERANGE Data conversion went out of range.

  **Call shape [`nc_get_att_longlong`](../../docs/core_catalog/bindings/document.lm2#L73139):**

  ```lm2
  document\netcdf\netcdf\nc_get_att_longlong(input_ncid input_varid input_name input_ip)
  ```

  **C implementation:** [dattget.c:585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=en#line-585)

  Source: [dattget.c:561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=en#line-561) · [netcdf.h:1227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1227) · [LMX adapter: document.lm2:73126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73126)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_53c73747f21528fb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_att_schar`](../../docs/core_catalog/bindings/document.lm2#L73242)

  **Result:** ::NC_NOERR for success.
  ::NC_EBADID Bad ncid.
  ::NC_ENOTVAR Bad varid.
  ::NC_EBADNAME Bad name. See `object_name`.
  ::NC_EINVAL Invalid parameters.
  ::NC_ENOTATT Can't find attribute.
  ::NC_ECHAR Can't convert to or from NC_CHAR.
  ::NC_ENOMEM Out of memory.
  ::NC_ERANGE Data conversion went out of range.

  **Call shape [`nc_get_att_schar`](../../docs/core_catalog/bindings/document.lm2#L73242):**

  ```lm2
  document\netcdf\netcdf\nc_get_att_schar(input_ncid input_varid input_name input_ip)
  ```

  **C implementation:** [dattget.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=en#line-255)

  Source: [dattget.c:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=en#line-231) · [netcdf.h:1171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1171) · [LMX adapter: document.lm2:73229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73229)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_6328fb1c4aebce5b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_att_short`](../../docs/core_catalog/bindings/document.lm2#L73260)

  **Result:** ::NC_NOERR for success.
  ::NC_EBADID Bad ncid.
  ::NC_ENOTVAR Bad varid.
  ::NC_EBADNAME Bad name. See `object_name`.
  ::NC_EINVAL Invalid parameters.
  ::NC_ENOTATT Can't find attribute.
  ::NC_ECHAR Can't convert to or from NC_CHAR.
  ::NC_ENOMEM Out of memory.
  ::NC_ERANGE Data conversion went out of range.

  **Call shape [`nc_get_att_short`](../../docs/core_catalog/bindings/document.lm2#L73260):**

  ```lm2
  document\netcdf\netcdf\nc_get_att_short(input_ncid input_varid input_name input_ip)
  ```

  **C implementation:** [dattget.c:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=en#line-321)

  Source: [dattget.c:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=en#line-297) · [netcdf.h:1178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1178) · [LMX adapter: document.lm2:73247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73247)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_a99313390cdc41d8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_att_string`](../../docs/core_catalog/bindings/document.lm2#L73224)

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

  **Call shape [`nc_get_att_string`](../../docs/core_catalog/bindings/document.lm2#L73224):**

  ```lm2
  document\netcdf\netcdf\nc_get_att_string(input_ncid input_varid input_name input_ip)
  ```

  **C implementation:** [dattget.c:711](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=en#line-711)

  Source: [dattget.c:627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=en#line-627) · [netcdf.h:1157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1157) · [LMX adapter: document.lm2:73210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73210)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_9956775815528f87).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_att_text`](../../docs/core_catalog/bindings/document.lm2#L73029)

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

  **Call shape [`nc_get_att_text`](../../docs/core_catalog/bindings/document.lm2#L73029):**

  ```lm2
  document\netcdf\netcdf\nc_get_att_text(input_ncid input_varid input_name input_ip)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: The handling of NULL terminators is not specified by
  netCDF. C programs can write attributes with or without NULL
  terminators. It is up to the reader to know whether NULL
  terminators have been used, and, if not, to add a NULL terminator
  when reading text attributes.

  <h1>Example</h1>

  Here is an example using nc_get_att_text() to read a global
  attribute named title in an existing netCDF dataset named foo.nc.

  In this example we learn the length of the attribute, so that an
  array may be allocated, adding 1 in case a NULL terminator is
  needed. We then take the precaution of setting the last element of
  the array to 0, to NULL terminate the string. If a NULL terminator
  was written with this attribute, strlen(title) will show the
  correct length (the number of chars before the first NULL
  terminator).

  </details>

  **C implementation:** [dattget.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=en#line-222)

  Source: [dattget.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=en#line-150) · [netcdf.h:1150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1150) · [LMX adapter: document.lm2:73016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73016)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_8ef9a8dbf6087055).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_att_ubyte`](../../docs/core_catalog/bindings/document.lm2#L73299)

  **Result:** ::NC_NOERR for success.
  ::NC_EBADID Bad ncid.
  ::NC_ENOTVAR Bad varid.
  ::NC_EBADNAME Bad name. See `object_name`.
  ::NC_EINVAL Invalid parameters.
  ::NC_ENOTATT Can't find attribute.
  ::NC_ECHAR Can't convert to or from NC_CHAR.
  ::NC_ENOMEM Out of memory.
  ::NC_ERANGE Data conversion went out of range.

  **Call shape [`nc_get_att_ubyte`](../../docs/core_catalog/bindings/document.lm2#L73299):**

  ```lm2
  document\netcdf\netcdf\nc_get_att_ubyte(input_ncid input_varid input_name input_ip)
  ```

  **C implementation:** [dattget.c:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=en#line-486)

  Source: [dattget.c:462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=en#line-462) · [netcdf.h:1906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1906) · [LMX adapter: document.lm2:73286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73286)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_e698beff0b16c2a8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_att_uchar`](../../docs/core_catalog/bindings/document.lm2#L73310)

  **Result:** ::NC_NOERR for success.
  ::NC_EBADID Bad ncid.
  ::NC_ENOTVAR Bad varid.
  ::NC_EBADNAME Bad name. See `object_name`.
  ::NC_EINVAL Invalid parameters.
  ::NC_ENOTATT Can't find attribute.
  ::NC_ECHAR Can't convert to or from NC_CHAR.
  ::NC_ENOMEM Out of memory.
  ::NC_ERANGE Data conversion went out of range.

  **Call shape [`nc_get_att_uchar`](../../docs/core_catalog/bindings/document.lm2#L73310):**

  ```lm2
  document\netcdf\netcdf\nc_get_att_uchar(input_ncid input_varid input_name input_ip)
  ```

  **C implementation:** [dattget.c:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=en#line-288)

  Source: [dattget.c:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=en#line-264) · [netcdf.h:1164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1164) · [LMX adapter: document.lm2:73286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73286)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_febe2ac4a6da117b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_att_uint`](../../docs/core_catalog/bindings/document.lm2#L73328)

  **Result:** ::NC_NOERR for success.
  ::NC_EBADID Bad ncid.
  ::NC_ENOTVAR Bad varid.
  ::NC_EBADNAME Bad name. See `object_name`.
  ::NC_EINVAL Invalid parameters.
  ::NC_ENOTATT Can't find attribute.
  ::NC_ECHAR Can't convert to or from NC_CHAR.
  ::NC_ENOMEM Out of memory.
  ::NC_ERANGE Data conversion went out of range.

  **Call shape [`nc_get_att_uint`](../../docs/core_catalog/bindings/document.lm2#L73328):**

  ```lm2
  document\netcdf\netcdf\nc_get_att_uint(input_ncid input_varid input_name input_ip)
  ```

  **C implementation:** [dattget.c:552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=en#line-552)

  Source: [dattget.c:528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=en#line-528) · [netcdf.h:1220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1220) · [LMX adapter: document.lm2:73315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73315)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_8147d1a8226717e6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_att_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L73347)

  **Result:** ::NC_NOERR for success.
  ::NC_EBADID Bad ncid.
  ::NC_ENOTVAR Bad varid.
  ::NC_EBADNAME Bad name. See `object_name`.
  ::NC_EINVAL Invalid parameters.
  ::NC_ENOTATT Can't find attribute.
  ::NC_ECHAR Can't convert to or from NC_CHAR.
  ::NC_ENOMEM Out of memory.
  ::NC_ERANGE Data conversion went out of range.

  **Call shape [`nc_get_att_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L73347):**

  ```lm2
  document\netcdf\netcdf\nc_get_att_ulonglong(input_ncid input_varid input_name input_ip)
  ```

  **C implementation:** [dattget.c:618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=en#line-618)

  Source: [dattget.c:594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=en#line-594) · [netcdf.h:1234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1234) · [LMX adapter: document.lm2:73333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73333)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_34b7c3a634759ab0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_get_att_ushort`](../../docs/core_catalog/bindings/document.lm2#L73365)

  **Result:** ::NC_NOERR for success.
  ::NC_EBADID Bad ncid.
  ::NC_ENOTVAR Bad varid.
  ::NC_EBADNAME Bad name. See `object_name`.
  ::NC_EINVAL Invalid parameters.
  ::NC_ENOTATT Can't find attribute.
  ::NC_ECHAR Can't convert to or from NC_CHAR.
  ::NC_ENOMEM Out of memory.
  ::NC_ERANGE Data conversion went out of range.

  **Call shape [`nc_get_att_ushort`](../../docs/core_catalog/bindings/document.lm2#L73365):**

  ```lm2
  document\netcdf\netcdf\nc_get_att_ushort(input_ncid input_varid input_name input_ip)
  ```

  **C implementation:** [dattget.c:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=en#line-519)

  Source: [dattget.c:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattget.c&lang=en#line-495) · [netcdf.h:1213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1213) · [LMX adapter: document.lm2:73352](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73352)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_70e5a6c455b0500a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncmpi_get_att`](../../docs/core_catalog/bindings/document.lm2#L80965)

  **Call shape [`ncmpi_get_att`](../../docs/core_catalog/bindings/document.lm2#L80965):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_att(input_ncid input_varid input_name input_value)
  ```

  Source: [pnetcdf.h.in:995](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-995) · [LMX adapter: document.lm2:80955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80955) · [pnetcdf.m4:1103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1103)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_5bf26d665cbf8279).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_att_double`](../../docs/core_catalog/bindings/document.lm2#L81010)

  **Call shape [`ncmpi_get_att_double`](../../docs/core_catalog/bindings/document.lm2#L81010):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_att_double(input_ncid input_varid input_name input_ip)
  ```

  Source: [pnetcdf.h.in:1013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1013) · [LMX adapter: document.lm2:81000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81000) · [pnetcdf.m4:986](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L986)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_d1b6bfac3c6537d5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_att_float`](../../docs/core_catalog/bindings/document.lm2#L81025)

  **Call shape [`ncmpi_get_att_float`](../../docs/core_catalog/bindings/document.lm2#L81025):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_att_float(input_ncid input_varid input_name input_ip)
  ```

  Source: [pnetcdf.h.in:1010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1010) · [LMX adapter: document.lm2:81015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81015) · [pnetcdf.m4:986](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L986)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_1740771b0e4394de).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_att_int`](../../docs/core_catalog/bindings/document.lm2#L81055)

  **Call shape [`ncmpi_get_att_int`](../../docs/core_catalog/bindings/document.lm2#L81055):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_att_int(input_ncid input_varid input_name input_ip)
  ```

  Source: [pnetcdf.h.in:1007](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1007) · [LMX adapter: document.lm2:81045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81045) · [pnetcdf.m4:986](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L986)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_ea97b15686a91967).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_att_long`](../../docs/core_catalog/bindings/document.lm2#L81094)

  **Call shape [`ncmpi_get_att_long`](../../docs/core_catalog/bindings/document.lm2#L81094):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_att_long(input_ncid input_varid input_name input_ip)
  ```

  Source: [pnetcdf.h.in:1058](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1058) · [LMX adapter: document.lm2:81084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81084) · [pnetcdf.m4:986](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L986)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_26ed0cbee9afa836).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_att_longlong`](../../docs/core_catalog/bindings/document.lm2#L81109)

  **Call shape [`ncmpi_get_att_longlong`](../../docs/core_catalog/bindings/document.lm2#L81109):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_att_longlong(input_ncid input_varid input_name input_ip)
  ```

  Source: [pnetcdf.h.in:1016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1016) · [LMX adapter: document.lm2:81099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81099) · [pnetcdf.m4:986](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L986)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_80fd42f2678b8283).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_att_schar`](../../docs/core_catalog/bindings/document.lm2#L81157)

  **Call shape [`ncmpi_get_att_schar`](../../docs/core_catalog/bindings/document.lm2#L81157):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_att_schar(input_ncid input_varid input_name input_ip)
  ```

  Source: [pnetcdf.h.in:1001](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1001) · [LMX adapter: document.lm2:81147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81147) · [pnetcdf.m4:986](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L986)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_7dda4ae3200fccd4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_att_short`](../../docs/core_catalog/bindings/document.lm2#L81172)

  **Call shape [`ncmpi_get_att_short`](../../docs/core_catalog/bindings/document.lm2#L81172):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_att_short(input_ncid input_varid input_name input_ip)
  ```

  Source: [pnetcdf.h.in:1004](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1004) · [LMX adapter: document.lm2:81162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81162) · [pnetcdf.m4:986](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L986)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_055d6cd8d81dcf88).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_att_text`](../../docs/core_catalog/bindings/document.lm2#L80995)

  **Call shape [`ncmpi_get_att_text`](../../docs/core_catalog/bindings/document.lm2#L80995):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_att_text(input_ncid input_varid input_name input_ip)
  ```

  Source: [pnetcdf.h.in:998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-998) · [LMX adapter: document.lm2:80985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80985) · [pnetcdf.m4:986](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L986)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_045b503b18f64a36).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_att_ubyte`](../../docs/core_catalog/bindings/document.lm2#L81187)

  **Call shape [`ncmpi_get_att_ubyte`](../../docs/core_catalog/bindings/document.lm2#L81187):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_att_ubyte(input_ncid input_varid input_name input_ip)
  ```

  Source: [pnetcdf.h.in:1049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1049) · [LMX adapter: document.lm2:81177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81177) · [pnetcdf.m4:986](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L986)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_875893ba4bb37c80).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_att_uchar`](../../docs/core_catalog/bindings/document.lm2#L81195)

  **Call shape [`ncmpi_get_att_uchar`](../../docs/core_catalog/bindings/document.lm2#L81195):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_att_uchar(input_ncid input_varid input_name input_ip)
  ```

  Source: [pnetcdf.h.in:1046](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1046) · [LMX adapter: document.lm2:81177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81177) · [pnetcdf.m4:986](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L986)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_4c898ce0862af804).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_att_uint`](../../docs/core_catalog/bindings/document.lm2#L81210)

  **Call shape [`ncmpi_get_att_uint`](../../docs/core_catalog/bindings/document.lm2#L81210):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_att_uint(input_ncid input_varid input_name input_ip)
  ```

  Source: [pnetcdf.h.in:1055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1055) · [LMX adapter: document.lm2:81200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81200) · [pnetcdf.m4:986](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L986)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c4707be97a933ca1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_att_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L81225)

  **Call shape [`ncmpi_get_att_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L81225):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_att_ulonglong(input_ncid input_varid input_name input_ip)
  ```

  Source: [pnetcdf.h.in:1061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1061) · [LMX adapter: document.lm2:81215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81215) · [pnetcdf.m4:986](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L986)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_2447f8c699d27391).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_get_att_ushort`](../../docs/core_catalog/bindings/document.lm2#L81240)

  **Call shape [`ncmpi_get_att_ushort`](../../docs/core_catalog/bindings/document.lm2#L81240):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_get_att_ushort(input_ncid input_varid input_name input_ip)
  ```

  Source: [pnetcdf.h.in:1052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1052) · [LMX adapter: document.lm2:81230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81230) · [pnetcdf.m4:986](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L986)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_ec080dca2424f02a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

### Writing attribute values

| Arguments | Meaning and use |
| --- | --- |
| `ncid`, `varid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `name` | An object/attribute name or file path. For inq operations, a name is either a lookup key or a returned value as defined by the method signature. |
| `xtype`, `datatype` | The stored/transferred value’s type. Arguments ending in p return a type ID where the method creates or queries one. |
| `len`, `op`, `value`, `nelems` | Source attribute values and their count. Text attributes use a char-element length; numeric attributes count elements of the selected type. |

- [`document\netcdf\NC_RO_put_att`](../../docs/core_catalog/bindings/document.lm2#L72970)

  Not allowed for read-only access.

  **Result:** ::NC_EPERM Not allowed.

  **Call shape [`NC_RO_put_att`](../../docs/core_catalog/bindings/document.lm2#L72970):**

  ```lm2
  document\netcdf\netcdf\NC_RO_put_att(input_ncid input_varid input_name input_datatype input_len input_value input_arg7)
  ```

  **C implementation:** [dreadonly.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdreadonly.c&lang=en#line-61)

  Source: [dreadonly.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdreadonly.c&lang=en#line-46) · [netcdf_dispatch.h.in:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=en#line-174) · [LMX adapter: document.lm2:72951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72951)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_959176b3a72a5430).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_att`](../../docs/core_catalog/bindings/document.lm2#L72946)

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

  **Call shape [`nc_put_att`](../../docs/core_catalog/bindings/document.lm2#L72946):**

  ```lm2
  document\netcdf\netcdf\nc_put_att(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  nc_put_att_double_example Example

  Here is an example using nc_put_att_double() to add a variable
  attribute named valid_range for a netCDF variable named rh and
  nc_put_att_text() to add a global attribute named title to an
  existing netCDF dataset named foo.nc:

  </details>

  **C implementation:** [dattput.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=en#line-222)

  Source: [dattput.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=en#line-163) · [netcdf.h:843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-843) · [LMX adapter: document.lm2:72928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72928)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_eebf060127c71c90).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_att_double`](../../docs/core_catalog/bindings/document.lm2#L72689)

  **Result:** ::NC_NOERR No error.
  ::NC_EINVAL Invalid or global _FillValue.
  ::NC_ENOTVAR Couldn't find varid.
  ::NC_EBADTYPE Fill value and var must be same type.
  ::NC_ENOMEM Out of memory
  ::NC_ELATEFILL Too late to set fill value.

  **Call shape [`nc_put_att_double`](../../docs/core_catalog/bindings/document.lm2#L72689):**

  ```lm2
  document\netcdf\netcdf\nc_put_att_double(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  **C implementation:** [dattput.c:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=en#line-460)

  Source: [dattput.c:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=en#line-436) · [netcdf.h:1202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1202) · [LMX adapter: document.lm2:72672](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72672)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_dfbd7069f7a99e8a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_att_float`](../../docs/core_catalog/bindings/document.lm2#L72711)

  **Result:** ::NC_NOERR No error.
  ::NC_EINVAL Invalid or global _FillValue.
  ::NC_ENOTVAR Couldn't find varid.
  ::NC_EBADTYPE Fill value and var must be same type.
  ::NC_ENOMEM Out of memory
  ::NC_ELATEFILL Too late to set fill value.

  **Call shape [`nc_put_att_float`](../../docs/core_catalog/bindings/document.lm2#L72711):**

  ```lm2
  document\netcdf\netcdf\nc_put_att_float(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  **C implementation:** [dattput.c:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=en#line-426)

  Source: [dattput.c:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=en#line-402) · [netcdf.h:1195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1195) · [LMX adapter: document.lm2:72694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72694)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_66a0407552c51613).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_att_int`](../../docs/core_catalog/bindings/document.lm2#L72733)

  **Result:** ::NC_NOERR No error.
  ::NC_EINVAL Invalid or global _FillValue.
  ::NC_ENOTVAR Couldn't find varid.
  ::NC_EBADTYPE Fill value and var must be same type.
  ::NC_ENOMEM Out of memory
  ::NC_ELATEFILL Too late to set fill value.

  **Call shape [`nc_put_att_int`](../../docs/core_catalog/bindings/document.lm2#L72733):**

  ```lm2
  document\netcdf\netcdf\nc_put_att_int(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  **C implementation:** [dattput.c:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=en#line-358)

  Source: [dattput.c:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=en#line-334) · [netcdf.h:1181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1181) · [LMX adapter: document.lm2:72716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72716)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_7ee46ba28cc7dcb6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_att_long`](../../docs/core_catalog/bindings/document.lm2#L72755)

  **Result:** ::NC_NOERR No error.
  ::NC_EINVAL Invalid or global _FillValue.
  ::NC_ENOTVAR Couldn't find varid.
  ::NC_EBADTYPE Fill value and var must be same type.
  ::NC_ENOMEM Out of memory
  ::NC_ELATEFILL Too late to set fill value.

  **Call shape [`nc_put_att_long`](../../docs/core_catalog/bindings/document.lm2#L72755):**

  ```lm2
  document\netcdf\netcdf\nc_put_att_long(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  **C implementation:** [dattput.c:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=en#line-392)

  Source: [dattput.c:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=en#line-368) · [netcdf.h:1188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1188) · [LMX adapter: document.lm2:72738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72738)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_605c14f0ea21384e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_att_longlong`](../../docs/core_catalog/bindings/document.lm2#L72777)

  **Result:** ::NC_NOERR No error.
  ::NC_EINVAL Invalid or global _FillValue.
  ::NC_ENOTVAR Couldn't find varid.
  ::NC_EBADTYPE Fill value and var must be same type.
  ::NC_ENOMEM Out of memory
  ::NC_ELATEFILL Too late to set fill value.

  **Call shape [`nc_put_att_longlong`](../../docs/core_catalog/bindings/document.lm2#L72777):**

  ```lm2
  document\netcdf\netcdf\nc_put_att_longlong(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  **C implementation:** [dattput.c:596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=en#line-596)

  Source: [dattput.c:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=en#line-572) · [netcdf.h:1223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1223) · [LMX adapter: document.lm2:72760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72760)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_983b6ea09ddacccb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_att_schar`](../../docs/core_catalog/bindings/document.lm2#L72799)

  **Result:** ::NC_NOERR No error.
  ::NC_EINVAL Invalid or global _FillValue.
  ::NC_ENOTVAR Couldn't find varid.
  ::NC_EBADTYPE Fill value and var must be same type.
  ::NC_ENOMEM Out of memory
  ::NC_ELATEFILL Too late to set fill value.

  **Call shape [`nc_put_att_schar`](../../docs/core_catalog/bindings/document.lm2#L72799):**

  ```lm2
  document\netcdf\netcdf\nc_put_att_schar(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  **C implementation:** [dattput.c:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=en#line-256)

  Source: [dattput.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=en#line-232) · [netcdf.h:1167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1167) · [LMX adapter: document.lm2:72782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72782)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_036eaa37e78da882).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_att_short`](../../docs/core_catalog/bindings/document.lm2#L72821)

  **Result:** ::NC_NOERR No error.
  ::NC_EINVAL Invalid or global _FillValue.
  ::NC_ENOTVAR Couldn't find varid.
  ::NC_EBADTYPE Fill value and var must be same type.
  ::NC_ENOMEM Out of memory
  ::NC_ELATEFILL Too late to set fill value.

  **Call shape [`nc_put_att_short`](../../docs/core_catalog/bindings/document.lm2#L72821):**

  ```lm2
  document\netcdf\netcdf\nc_put_att_short(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  **C implementation:** [dattput.c:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=en#line-324)

  Source: [dattput.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=en#line-300) · [netcdf.h:1174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1174) · [LMX adapter: document.lm2:72804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72804)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_f20388807a49f1ee).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_att_string`](../../docs/core_catalog/bindings/document.lm2#L73406)

  **Result:** ::NC_NOERR No error.
  ::NC_EINVAL Invalid or global _FillValue.
  ::NC_ENOTVAR Couldn't find varid.
  ::NC_EBADTYPE Fill value and var must be same type.
  ::NC_ENOMEM Out of memory
  ::NC_ELATEFILL Too late to set fill value.

  **Call shape [`nc_put_att_string`](../../docs/core_catalog/bindings/document.lm2#L73406):**

  ```lm2
  document\netcdf\netcdf\nc_put_att_string(input_ncid input_varid input_name input_len input_op)
  ```

  **C implementation:** [dattput.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=en#line-75)

  Source: [dattput.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=en#line-48) · [netcdf.h:1153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1153) · [LMX adapter: document.lm2:73391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73391)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_aa640125aac65fd6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_att_text`](../../docs/core_catalog/bindings/document.lm2#L73386)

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

  **Call shape [`nc_put_att_text`](../../docs/core_catalog/bindings/document.lm2#L73386):**

  ```lm2
  document\netcdf\netcdf\nc_put_att_text(input_ncid input_varid input_name input_len input_op)
  ```

  <a id="worked-capi_090a6d7088166c4a"></a>
  **LMX example · `nc_put_att_text`**

  Check whether `nc_put_att_text` succeeded.

  ```lm2
  int:
      status := document\netcdf\netcdf\nc_put_att_text(ncid varid name len op)
      succeeded := status = 0
  ```

  Success gives 1. On failure `status` retains the original diagnostic code.

  <details>
  <summary>Details from the library documentation</summary>

  nc_put_att_text_example Example

  Here is an example using nc_put_att_double() to add a variable
  attribute named valid_range for a netCDF variable named rh and
  nc_put_att_text() to add a global attribute named title to an
  existing netCDF dataset named foo.nc:

  </details>

  **C implementation:** [dattput.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=en#line-153)

  Source: [dattput.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=en#line-85) · [netcdf.h:1144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1144) · [LMX adapter: document.lm2:73370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73370)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_090a6d7088166c4a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_att_ubyte`](../../docs/core_catalog/bindings/document.lm2#L72844)

  Begin Deprecated, same as functions with "_ubyte" replaced by "_uchar"

  **Result:** ::NC_NOERR No error.
  ::NC_EINVAL Invalid or global _FillValue.
  ::NC_ENOTVAR Couldn't find varid.
  ::NC_EBADTYPE Fill value and var must be same type.
  ::NC_ENOMEM Out of memory
  ::NC_ELATEFILL Too late to set fill value.

  **Call shape [`nc_put_att_ubyte`](../../docs/core_catalog/bindings/document.lm2#L72844):**

  ```lm2
  document\netcdf\netcdf\nc_put_att_ubyte(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  **C implementation:** [dattput.c:494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=en#line-494)

  Source: [dattput.c:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=en#line-470) · [netcdf.h:1901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1901) · [LMX adapter: document.lm2:72826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72826)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_7b5964304d38f6c4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_att_uchar`](../../docs/core_catalog/bindings/document.lm2#L72857)

  **Result:** ::NC_NOERR No error.
  ::NC_EINVAL Invalid or global _FillValue.
  ::NC_ENOTVAR Couldn't find varid.
  ::NC_EBADTYPE Fill value and var must be same type.
  ::NC_ENOMEM Out of memory
  ::NC_ELATEFILL Too late to set fill value.

  **Call shape [`nc_put_att_uchar`](../../docs/core_catalog/bindings/document.lm2#L72857):**

  ```lm2
  document\netcdf\netcdf\nc_put_att_uchar(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  **C implementation:** [dattput.c:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=en#line-290)

  Source: [dattput.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=en#line-266) · [netcdf.h:1160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1160) · [LMX adapter: document.lm2:72826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72826)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_329fa4ee191b3574).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_att_uint`](../../docs/core_catalog/bindings/document.lm2#L72879)

  **Result:** ::NC_NOERR No error.
  ::NC_EINVAL Invalid or global _FillValue.
  ::NC_ENOTVAR Couldn't find varid.
  ::NC_EBADTYPE Fill value and var must be same type.
  ::NC_ENOMEM Out of memory
  ::NC_ELATEFILL Too late to set fill value.

  **Call shape [`nc_put_att_uint`](../../docs/core_catalog/bindings/document.lm2#L72879):**

  ```lm2
  document\netcdf\netcdf\nc_put_att_uint(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  **C implementation:** [dattput.c:562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=en#line-562)

  Source: [dattput.c:538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=en#line-538) · [netcdf.h:1216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1216) · [LMX adapter: document.lm2:72862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72862)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_87a553618a5233ab).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_att_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L72901)

  **Result:** ::NC_NOERR No error.
  ::NC_EINVAL Invalid or global _FillValue.
  ::NC_ENOTVAR Couldn't find varid.
  ::NC_EBADTYPE Fill value and var must be same type.
  ::NC_ENOMEM Out of memory
  ::NC_ELATEFILL Too late to set fill value.

  **Call shape [`nc_put_att_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L72901):**

  ```lm2
  document\netcdf\netcdf\nc_put_att_ulonglong(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  **C implementation:** [dattput.c:631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=en#line-631)

  Source: [dattput.c:607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=en#line-607) · [netcdf.h:1230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1230) · [LMX adapter: document.lm2:72884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72884)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_6890c5a73bcbb01a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_put_att_ushort`](../../docs/core_catalog/bindings/document.lm2#L72923)

  **Result:** ::NC_NOERR No error.
  ::NC_EINVAL Invalid or global _FillValue.
  ::NC_ENOTVAR Couldn't find varid.
  ::NC_EBADTYPE Fill value and var must be same type.
  ::NC_ENOMEM Out of memory
  ::NC_ELATEFILL Too late to set fill value.

  **Call shape [`nc_put_att_ushort`](../../docs/core_catalog/bindings/document.lm2#L72923):**

  ```lm2
  document\netcdf\netcdf\nc_put_att_ushort(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  **C implementation:** [dattput.c:528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=en#line-528)

  Source: [dattput.c:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattput.c&lang=en#line-504) · [netcdf.h:1209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1209) · [LMX adapter: document.lm2:72906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72906)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_0f56d712779c364d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncmpi_put_att`](../../docs/core_catalog/bindings/document.lm2#L80950)

  **Call shape [`ncmpi_put_att`](../../docs/core_catalog/bindings/document.lm2#L80950):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_att(input_ncid input_varid input_name input_xtype input_nelems input_value)
  ```

  Source: [pnetcdf.h.in:963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-963) · [LMX adapter: document.lm2:80936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80936) · [pnetcdf.m4:1103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1103)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_8ec9eb08aaecd495).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_att_double`](../../docs/core_catalog/bindings/document.lm2#L80730)

  **Call shape [`ncmpi_put_att_double`](../../docs/core_catalog/bindings/document.lm2#L80730):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_att_double(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  Source: [pnetcdf.h.in:987](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-987) · [LMX adapter: document.lm2:80716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80716) · [pnetcdf.m4:995](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L995)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_f0140ee0def37938).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_att_float`](../../docs/core_catalog/bindings/document.lm2#L80749)

  **Call shape [`ncmpi_put_att_float`](../../docs/core_catalog/bindings/document.lm2#L80749):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_att_float(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  Source: [pnetcdf.h.in:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-983) · [LMX adapter: document.lm2:80735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80735) · [pnetcdf.m4:995](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L995)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_6dd9df466869fac7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_att_int`](../../docs/core_catalog/bindings/document.lm2#L80768)

  **Call shape [`ncmpi_put_att_int`](../../docs/core_catalog/bindings/document.lm2#L80768):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_att_int(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  Source: [pnetcdf.h.in:979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-979) · [LMX adapter: document.lm2:80754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80754) · [pnetcdf.m4:995](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L995)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_caa623482c9e28f0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_att_long`](../../docs/core_catalog/bindings/document.lm2#L80787)

  **Call shape [`ncmpi_put_att_long`](../../docs/core_catalog/bindings/document.lm2#L80787):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_att_long(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  Source: [pnetcdf.h.in:1038](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1038) · [LMX adapter: document.lm2:80773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80773) · [pnetcdf.m4:995](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L995)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_6cdf1a4bb1b2c804).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_att_longlong`](../../docs/core_catalog/bindings/document.lm2#L80806)

  **Call shape [`ncmpi_put_att_longlong`](../../docs/core_catalog/bindings/document.lm2#L80806):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_att_longlong(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  Source: [pnetcdf.h.in:991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-991) · [LMX adapter: document.lm2:80792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80792) · [pnetcdf.m4:995](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L995)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_ede3eaa28a54b8e1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_att_schar`](../../docs/core_catalog/bindings/document.lm2#L80825)

  **Call shape [`ncmpi_put_att_schar`](../../docs/core_catalog/bindings/document.lm2#L80825):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_att_schar(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  Source: [pnetcdf.h.in:971](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-971) · [LMX adapter: document.lm2:80811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80811) · [pnetcdf.m4:995](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L995)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_218d8299d9b48f08).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_att_short`](../../docs/core_catalog/bindings/document.lm2#L80844)

  **Call shape [`ncmpi_put_att_short`](../../docs/core_catalog/bindings/document.lm2#L80844):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_att_short(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  Source: [pnetcdf.h.in:975](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-975) · [LMX adapter: document.lm2:80830](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80830) · [pnetcdf.m4:995](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L995)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_3983461961fa37fd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_att_text`](../../docs/core_catalog/bindings/document.lm2#L80676)

  **Call shape [`ncmpi_put_att_text`](../../docs/core_catalog/bindings/document.lm2#L80676):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_att_text(input_ncid input_varid input_name input_len input_op)
  ```

  Source: [pnetcdf.h.in:967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-967) · [LMX adapter: document.lm2:80664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80664) · [pnetcdf.m4:995](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L995)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_0dff5c4a57943f4e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_att_ubyte`](../../docs/core_catalog/bindings/document.lm2#L80863)

  **Call shape [`ncmpi_put_att_ubyte`](../../docs/core_catalog/bindings/document.lm2#L80863):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_att_ubyte(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  Source: [pnetcdf.h.in:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1026) · [LMX adapter: document.lm2:80849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80849) · [pnetcdf.m4:995](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L995)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_ef8dfec9877f05f9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_att_uchar`](../../docs/core_catalog/bindings/document.lm2#L80874)

  skip types: uchar, ubyte, ushort, uint, long, ulonglong string

  **Call shape [`ncmpi_put_att_uchar`](../../docs/core_catalog/bindings/document.lm2#L80874):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_att_uchar(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  Source: [pnetcdf.h.in:1019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1019) · [LMX adapter: document.lm2:80849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80849) · [pnetcdf.h.in:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1022) · [LMX adapter: document.lm2:80849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80849)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_66a4a48c8069dba1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_att_uint`](../../docs/core_catalog/bindings/document.lm2#L80893)

  **Call shape [`ncmpi_put_att_uint`](../../docs/core_catalog/bindings/document.lm2#L80893):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_att_uint(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  Source: [pnetcdf.h.in:1034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1034) · [LMX adapter: document.lm2:80879](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80879) · [pnetcdf.m4:995](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L995)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_a8f51d4f55b153f7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_att_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L80912)

  **Call shape [`ncmpi_put_att_ulonglong`](../../docs/core_catalog/bindings/document.lm2#L80912):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_att_ulonglong(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  Source: [pnetcdf.h.in:1042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1042) · [LMX adapter: document.lm2:80898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80898) · [pnetcdf.m4:995](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L995)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_cce02e20ad83951a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_put_att_ushort`](../../docs/core_catalog/bindings/document.lm2#L80931)

  **Call shape [`ncmpi_put_att_ushort`](../../docs/core_catalog/bindings/document.lm2#L80931):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_put_att_ushort(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  Source: [pnetcdf.h.in:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-1030) · [LMX adapter: document.lm2:80917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80917) · [pnetcdf.m4:995](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L995)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_02bd2e9a24e21ea7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

### Attribute names, types and changes

| Arguments | Meaning and use |
| --- | --- |
| `ncid`, `varid`, `ncid_in`, `ncid_out`, `varid_in`, `varid_out`, `hid` | A file/group ID and, for data operations, a variable ID. In/out suffixes distinguish copy source and destination. |
| `name`, `newname` | An object/attribute name or file path. For inq operations, a name is either a lookup key or a returned value as defined by the method signature. |
| `xtypep`, `xtype` | The stored/transferred value’s type. Arguments ending in p return a type ID where the method creates or queries one. |
| `xtypep`, `lenp`, `newname`, `attnum`, `idp`, `attrid`, `bufsize` | An attribute index/ID, type and length or a new name for renaming; bufsize bounds the buffer in generic interfaces that take it. |

- [`document\netcdf\NC_RO_del_att`](../../docs/core_catalog/bindings/document.lm2#L72511)

  Not allowed for read-only access.

  **Result:** ::NC_EPERM Not allowed.

  **Call shape [`NC_RO_del_att`](../../docs/core_catalog/bindings/document.lm2#L72511):**

  ```lm2
  document\netcdf\netcdf\NC_RO_del_att(input_ncid input_varid input_arg3)
  ```

  **C implementation:** [dreadonly.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdreadonly.c&lang=en#line-41)

  Source: [dreadonly.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdreadonly.c&lang=en#line-30) · [netcdf_dispatch.h.in:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=en#line-173) · [LMX adapter: document.lm2:72501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72501)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_5e6c2d94647a7e11).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\NC_RO_rename_att`](../../docs/core_catalog/bindings/document.lm2#L72594)

  Not allowed for read-only access.

  **Result:** ::NC_EPERM Not allowed.

  **Call shape [`NC_RO_rename_att`](../../docs/core_catalog/bindings/document.lm2#L72594):**

  ```lm2
  document\netcdf\netcdf\NC_RO_rename_att(input_ncid input_varid input_name input_newname)
  ```

  **C implementation:** [dreadonly.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdreadonly.c&lang=en#line-25)

  Source: [dreadonly.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdreadonly.c&lang=en#line-13) · [netcdf_dispatch.h.in:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf_dispatch.h.in&lang=en#line-171) · [LMX adapter: document.lm2:72583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72583)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_4e6bf0e50a261b9a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\cdl_hdr_inq_attr`](../../docs/core_catalog/bindings/document.lm2#L83491)

  Returns the metadata of an attribute of a given attribute ID, specified by it ID 'attrid' of a given variable, specified by its ID, 'varid'. The returned metadata includes the attribute's name, external netCDF data type, number of elements, and a pointer to its contents in the external format, i.e. in Big-Endian. Note users should not alter the contents pointed by arguments 'name' and 'value'.

  **Call shape [`cdl_hdr_inq_attr`](../../docs/core_catalog/bindings/document.lm2#L83491):**

  ```lm2
  document\netcdf\pnetcdf\cdl_hdr_inq_attr(input_hid input_varid input_attrid input_name input_xtype input_nelems input_value)
  ```

  **C implementation:** [cdl_header_parser.c:892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fcdl_header_parser.c&lang=en#line-892)

  Source: [cdl_header_parser.c:885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fcdl_header_parser.c&lang=en#line-885) · [pnetcdf.h.in:4603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-4603) · [LMX adapter: document.lm2:83470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83470)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_1247483f74d200c0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\nc_copy_att`](../../docs/core_catalog/bindings/document.lm2#L72637)

  Copy an attribute from one open file to another.

  **Result:** ::NC_NOERR No error.

  **Call shape [`nc_copy_att`](../../docs/core_catalog/bindings/document.lm2#L72637):**

  ```lm2
  document\netcdf\netcdf\nc_copy_att(input_ncid_in input_varid_in input_name input_ncid_out input_varid_out)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Special programming challenge: this function must work even if one
  of the other of the files is a netcdf version 1.0 file (i.e. not
  HDF5). So only use top level netcdf api functions.

  From the netcdf-3 docs: The output netCDF dataset should be in
  define mode if the attribute to be copied does not already exist
  for the target variable, or if it would cause an existing target
  attribute to grow.

  </details>

  **C implementation:** [dcopy.c:587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdcopy.c&lang=en#line-587)

  Source: [dcopy.c:565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdcopy.c&lang=en#line-565) · [netcdf.h:1135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1135) · [LMX adapter: document.lm2:72624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72624)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_432dc4b2bdbb89f9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_del_att`](../../docs/core_catalog/bindings/document.lm2#L72538)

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

  **Call shape [`nc_del_att`](../../docs/core_catalog/bindings/document.lm2#L72538):**

  ```lm2
  document\netcdf\netcdf\nc_del_att(input_ncid input_varid input_name)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The function nc_del_att() deletes a netCDF attribute from an open
  netCDF dataset. For classic netCDF formats, the dataset must be in
  define mode to delete an attribute. In netCDF-4/HDF5 files,
  attributes may be deleted at any time.

  </details>

  **C implementation:** [datt.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdatt.c&lang=en#line-177)

  Source: [datt.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdatt.c&lang=en#line-122) · [netcdf.h:1141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1141) · [LMX adapter: document.lm2:72515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72515)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_8b2d1b01827551b1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_att`](../../docs/core_catalog/bindings/document.lm2#L73205)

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

  **Call shape [`nc_inq_att`](../../docs/core_catalog/bindings/document.lm2#L73205):**

  ```lm2
  document\netcdf\netcdf\nc_inq_att(input_ncid input_varid input_name input_xtypep input_lenp)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  nc_inq_att_example Example

  Here is an example using nc_inq_att() to find out the type and
  length of a variable attribute named valid_range for a netCDF
  variable named rh and a global attribute named title in an existing
  netCDF dataset named foo.nc:

  </details>

  **C implementation:** [dattinq.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattinq.c&lang=en#line-86)

  Source: [dattinq.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattinq.c&lang=en#line-17) · [netcdf.h:1116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1116) · [LMX adapter: document.lm2:73184](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73184)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_134d1bc1992ff74a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_attid`](../../docs/core_catalog/bindings/document.lm2#L73086)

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

  **Call shape [`nc_inq_attid`](../../docs/core_catalog/bindings/document.lm2#L73086):**

  ```lm2
  document\netcdf\netcdf\nc_inq_attid(input_ncid input_varid input_name input_idp)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Here is an example using nc_inq_attid() from
  nc_test4/tst_vars2.c. In this example three attributes are created
  in a file. Then it is re-opened, and their IDs are checked. They
  will be 0, 1, and 2, in the order that the attributes were written
  to the file.

  </details>

  **C implementation:** [dattinq.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattinq.c&lang=en#line-164)

  Source: [dattinq.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattinq.c&lang=en#line-95) · [netcdf.h:1123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1123) · [LMX adapter: document.lm2:73070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73070)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_df6952c08ae1e43c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_attlen`](../../docs/core_catalog/bindings/document.lm2#L73281)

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

  **Call shape [`nc_inq_attlen`](../../docs/core_catalog/bindings/document.lm2#L73281):**

  ```lm2
  document\netcdf\netcdf\nc_inq_attlen(input_ncid input_varid input_name input_lenp)
  ```

  <a id="worked-capi_063563c6093871fa"></a>
  **LMX example · `nc_inq_attlen`**

  Check whether `nc_inq_attlen` succeeded.

  ```lm2
  int:
      status := document\netcdf\netcdf\nc_inq_attlen(ncid varid name lenp)
      succeeded := status = 0
  ```

  Success gives 1. On failure `status` retains the original diagnostic code.

  <details>
  <summary>Details from the library documentation</summary>

  Here is an example from nc_test4/tst_h_scalar.c which checks the
  attributes of an already-open netCDF file. In this code, the length
  of two attributes are checked, and found to be 1.

  </details>

  **C implementation:** [dattinq.c:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattinq.c&lang=en#line-424)

  Source: [dattinq.c:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattinq.c&lang=en#line-366) · [netcdf.h:1129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1129) · [LMX adapter: document.lm2:73265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73265)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_063563c6093871fa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_attname`](../../docs/core_catalog/bindings/document.lm2#L76296)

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

  **Call shape [`nc_inq_attname`](../../docs/core_catalog/bindings/document.lm2#L76296):**

  ```lm2
  document\netcdf\netcdf\nc_inq_attname(input_ncid input_varid input_attnum input_name)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Here is an example from nc_test4/tst_atts3.c a variable of every
  type is added to a file, with names from the 'names' array. Then
  the file is re-opened, and the names of the attributes are checked
  in a for loop.

  </details>

  **C implementation:** [dattinq.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattinq.c&lang=en#line-255)

  Source: [dattinq.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattinq.c&lang=en#line-172) · [netcdf.h:1132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1132) · [LMX adapter: document.lm2:76280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-76280)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_9f7f07c4ca4727eb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_inq_atttype`](../../docs/core_catalog/bindings/document.lm2#L73160)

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

  **Call shape [`nc_inq_atttype`](../../docs/core_catalog/bindings/document.lm2#L73160):**

  ```lm2
  document\netcdf\netcdf\nc_inq_atttype(input_ncid input_varid input_name input_xtypep)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Here is an example from nc_test4/tst_h_refs.c. In this example, a
  file with an integer attribute is open. It's type is confirmed to
  be NC_INT.

  </details>

  **C implementation:** [dattinq.c:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattinq.c&lang=en#line-358)

  Source: [dattinq.c:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdattinq.c&lang=en#line-309) · [netcdf.h:1126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1126) · [LMX adapter: document.lm2:73144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73144)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_d1e231228cbede5c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\nc_rename_att`](../../docs/core_catalog/bindings/document.lm2#L72610)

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

  **Call shape [`nc_rename_att`](../../docs/core_catalog/bindings/document.lm2#L72610):**

  ```lm2
  document\netcdf\netcdf\nc_rename_att(input_ncid input_varid input_name input_newname)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The function nc_rename_att() changes the name of an attribute. In
  classic formats, if the new name is longer than the original name,
  the netCDF dataset must be in define mode. In netCDF-4/HDF5 files,
  attributes may be renamed at any time. You cannot rename an
  attribute to have the same name as another attribute of the same
  variable.

  </details>

  **C implementation:** [datt.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdatt.c&lang=en#line-113)

  Source: [datt.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdatt.c&lang=en#line-56) · [netcdf.h:1138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-1138) · [LMX adapter: document.lm2:72583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72583)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_dafab09c9d2a89fb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncattcopy`](../../docs/core_catalog/bindings/document.lm2#L72647)

  **Result:** 0 for success or -1 for failure.

  **Call shape [`ncattcopy`](../../docs/core_catalog/bindings/document.lm2#L72647):**

  ```lm2
  document\netcdf\netcdf\ncattcopy(input_ncid_in input_varid_in input_name input_ncid_out input_varid_out)
  ```

  **C implementation:** [dv2i.c:1511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=en#line-1511)

  Source: [dv2i.c:1495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=en#line-1495) · [netcdf.h:2091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-2091) · [LMX adapter: document.lm2:72624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72624)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_8e9783c87486e1a2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncattdel`](../../docs/core_catalog/bindings/document.lm2#L72557)

  **Result:** 1 for success or -1 for failure.

  **Call shape [`ncattdel`](../../docs/core_catalog/bindings/document.lm2#L72557):**

  ```lm2
  document\netcdf\netcdf\ncattdel(input_ncid input_varid input_name)
  ```

  **C implementation:** [dv2i.c:1604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=en#line-1604)

  Source: [dv2i.c:1590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=en#line-1590) · [netcdf.h:2101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-2101) · [LMX adapter: document.lm2:72515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72515)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_9d2a5e2658d08006).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncattget`](../../docs/core_catalog/bindings/document.lm2#L73011)

  **Result:** 1 for success or -1 for failure.

  **Call shape [`ncattget`](../../docs/core_catalog/bindings/document.lm2#L73011):**

  ```lm2
  document\netcdf\netcdf\ncattget(input_ncid input_varid input_name input_ip)
  ```

  **C implementation:** [dv2i.c:1479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=en#line-1479)

  Source: [dv2i.c:1464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=en#line-1464) · [netcdf.h:2088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-2088) · [LMX adapter: document.lm2:72988](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72988)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_b57e992ea353a4f4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncattinq`](../../docs/core_catalog/bindings/document.lm2#L73179)

  **Result:** 1 for success or -1 for failure. (That's a delightful
  artifact of a by-gone era of C programming, isn't it?)

  **Call shape [`ncattinq`](../../docs/core_catalog/bindings/document.lm2#L73179):**

  ```lm2
  document\netcdf\netcdf\ncattinq(input_ncid input_varid input_name input_xtypep input_lenp)
  ```

  **C implementation:** [dv2i.c:1440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=en#line-1440)

  Source: [dv2i.c:1423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=en#line-1423) · [netcdf.h:2085](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-2085) · [LMX adapter: document.lm2:73165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-73165)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_39f60bce86f569df).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncattname`](../../docs/core_catalog/bindings/document.lm2#L76305)

  **Result:** attnum for success or -1 for failure.

  **Call shape [`ncattname`](../../docs/core_catalog/bindings/document.lm2#L76305):**

  ```lm2
  document\netcdf\netcdf\ncattname(input_ncid input_varid input_attnum input_name)
  ```

  **C implementation:** [dv2i.c:1543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=en#line-1543)

  Source: [dv2i.c:1528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=en#line-1528) · [netcdf.h:2095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-2095) · [LMX adapter: document.lm2:76280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-76280)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_7197bf271aee6b6a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncattput`](../../docs/core_catalog/bindings/document.lm2#L72667)

  **Result:** dimid or -1 for failure.

  **Call shape [`ncattput`](../../docs/core_catalog/bindings/document.lm2#L72667):**

  ```lm2
  document\netcdf\netcdf\ncattput(input_ncid input_varid input_name input_xtype input_len input_op)
  ```

  **C implementation:** [dv2i.c:1405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=en#line-1405)

  Source: [dv2i.c:1388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=en#line-1388) · [netcdf.h:2081](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-2081) · [LMX adapter: document.lm2:72652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72652)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_33cbc6002fe23da1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncattrename`](../../docs/core_catalog/bindings/document.lm2#L72619)

  **Result:** 1 for success or -1 for failure.

  **Call shape [`ncattrename`](../../docs/core_catalog/bindings/document.lm2#L72619):**

  ```lm2
  document\netcdf\netcdf\ncattrename(input_ncid input_varid input_name input_newname)
  ```

  **C implementation:** [dv2i.c:1574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=en#line-1574)

  Source: [dv2i.c:1559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Flibdispatch%2Fdv2i.c&lang=en#line-1559) · [netcdf.h:2098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fnetcdf%2Finclude%2Fnetcdf.h&lang=en#line-2098) · [LMX adapter: document.lm2:72583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-72583)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_netcdf.md#method-capi_2aabf8533281692c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: netcdf](https://github.com/Unidata/netcdf-c)

- [`document\netcdf\ncmpi_buffer_attach`](../../docs/core_catalog/bindings/document.lm2#L80439)

  **Call shape [`ncmpi_buffer_attach`](../../docs/core_catalog/bindings/document.lm2#L80439):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_buffer_attach(input_ncid input_bufsize)
  ```

  **C implementation:** [file.c:2756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Ffile.c&lang=en#line-2756)

  Source: [pnetcdf.h.in:2359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-2359) · [LMX adapter: document.lm2:80432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80432) · [ncmpio_bput.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdrivers%2Fncmpio%2Fncmpio_bput.c&lang=en#line-36)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_d44df06b0844984f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_copy_att`](../../docs/core_catalog/bindings/document.lm2#L80711)

  This is a collective subroutine. ncid_out must be in define mode. If varid_in's attribute name has already existed in varid_out, it means to overwrite the attribute in varid_out. In this case, if the space used by varid_in's attribute is larger than varid_out's, then this API must be called when the file is in define mode.

  **Call shape [`ncmpi_copy_att`](../../docs/core_catalog/bindings/document.lm2#L80711):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_copy_att(input_ncid_in input_varid_in input_name input_ncid_out input_varid_out)
  ```

  **C implementation:** [attribute.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fattribute.c&lang=en#line-128)

  Source: [attribute.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fattribute.c&lang=en#line-121) · [pnetcdf.h.in:953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-953) · [LMX adapter: document.lm2:80697](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80697)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_4dc5cedf13904416).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_del_att`](../../docs/core_catalog/bindings/document.lm2#L80633)

  This is a collective subroutine. This API must be called in define mode.

  **Call shape [`ncmpi_del_att`](../../docs/core_catalog/bindings/document.lm2#L80633):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_del_att(input_ncid input_varid input_name)
  ```

  **C implementation:** [attribute.c:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fattribute.c&lang=en#line-363)

  Source: [attribute.c:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fattribute.c&lang=en#line-359) · [pnetcdf.h.in:960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-960) · [LMX adapter: document.lm2:80624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80624)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_c4182c5ff9cd4987).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_att`](../../docs/core_catalog/bindings/document.lm2#L81142)

  Begin _att

  **Call shape [`ncmpi_inq_att`](../../docs/core_catalog/bindings/document.lm2#L81142):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_att(input_ncid input_varid input_name input_xtypep input_lenp)
  ```

  **C implementation:** [attribute.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fattribute.c&lang=en#line-23)

  Source: [pnetcdf.h.in:934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-934) · [LMX adapter: document.lm2:81129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81129) · [pnetcdf.h.in:937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-937) · [LMX adapter: document.lm2:81129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81129)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_bf81029f20c0b446).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_attid`](../../docs/core_catalog/bindings/document.lm2#L81041)

  This is an independent subroutine.

  **Call shape [`ncmpi_inq_attid`](../../docs/core_catalog/bindings/document.lm2#L81041):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_attid(input_ncid input_varid input_name input_idp)
  ```

  **C implementation:** [attribute.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fattribute.c&lang=en#line-73)

  Source: [attribute.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fattribute.c&lang=en#line-71) · [pnetcdf.h.in:941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-941) · [LMX adapter: document.lm2:81030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81030)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_5b393f524c68bdf7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_attlen`](../../docs/core_catalog/bindings/document.lm2#L80980)

  **Call shape [`ncmpi_inq_attlen`](../../docs/core_catalog/bindings/document.lm2#L80980):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_attlen(input_ncid input_varid input_name input_lenp)
  ```

  **C implementation:** [attribute.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fattribute.c&lang=en#line-62)

  Source: [pnetcdf.h.in:947](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-947) · [LMX adapter: document.lm2:80970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80970) · [attribute.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fattribute.c&lang=en#line-59)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_9c1ea272f2a3f1ec).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_attname`](../../docs/core_catalog/bindings/document.lm2#L83465)

  **Call shape [`ncmpi_inq_attname`](../../docs/core_catalog/bindings/document.lm2#L83465):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_attname(input_ncid input_varid input_attnum input_name)
  ```

  **C implementation:** [attribute.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fattribute.c&lang=en#line-100)

  Source: [pnetcdf.h.in:950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-950) · [LMX adapter: document.lm2:83456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-83456) · [attribute.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fattribute.c&lang=en#line-97)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_597e9806f1e1c288).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_inq_atttype`](../../docs/core_catalog/bindings/document.lm2#L81124)

  **Call shape [`ncmpi_inq_atttype`](../../docs/core_catalog/bindings/document.lm2#L81124):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_inq_atttype(input_ncid input_varid input_name input_xtypep)
  ```

  **C implementation:** [attribute.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fattribute.c&lang=en#line-51)

  Source: [pnetcdf.h.in:944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-944) · [LMX adapter: document.lm2:81114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-81114) · [pnetcdf.m4:1103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pnetcdf/man/pnetcdf.m4#L1103)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_4d005fc3566de7cf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

- [`document\netcdf\ncmpi_rename_att`](../../docs/core_catalog/bindings/document.lm2#L80692)

  This is a collective subroutine. If the new name is longer than the old name, this API must be called in define mode.

  **Call shape [`ncmpi_rename_att`](../../docs/core_catalog/bindings/document.lm2#L80692):**

  ```lm2
  document\netcdf\pnetcdf\ncmpi_rename_att(input_ncid input_varid input_name input_newname)
  ```

  **C implementation:** [attribute.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fattribute.c&lang=en#line-238)

  Source: [attribute.c:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Fdispatchers%2Fattribute.c&lang=en#line-234) · [pnetcdf.h.in:957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpnetcdf%2Fsrc%2Finclude%2Fpnetcdf.h.in&lang=en#line-957) · [LMX adapter: document.lm2:80681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-80681)

  [Full method reference](../../docs/core_catalog/bindings/help/scientific_formats_pnetcdf.md#method-capi_4e68fc05ebf35908).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Metadata](https://en.wikipedia.org/wiki/Metadata) · [Wikipedia: NetCDF](https://en.wikipedia.org/wiki/NetCDF) · [Repository: pnetcdf](https://github.com/Parallel-NetCDF/PnetCDF)

[All operator groups](../operators.en.md) · [Multidimensional scientific data](document-netcdf.en.md)
