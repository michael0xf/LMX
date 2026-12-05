# Tabular data

Tabular data — the HDF5 library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `document\table`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| HDF5 | [Help](../../docs/core_catalog/bindings/scientific_formats_hdf5.help.lmx) | [Adapters](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3) | Reading and writing hierarchical datasets, multidimensional arrays and metadata. |

## Contents

- [Fields and table reads](#purpose-reading)
- [Writing data](#purpose-writing)
- [Creating and modifying records](#purpose-configuration)

<a id="purpose-reading"></a>
## Fields and table reads

H5TB represents an HDF5 table as records with named fields. Read the whole table, a record range or selected fields by name or index; field descriptions specify the in-memory layout.

| Arguments | Meaning and use |
| --- | --- |
| `loc_id`, `dset_name`, `dset_id`, `table_title` | The HDF5 location, table name and title. Suffixes 1/2/3 distinguish source tables and the merged result. |
| `nrecords`, `start`, `nfields`, `field_name`, `field_names`, `field_index`, `position` | A 0-based starting record, record count and selected fields. Select fields by names or indices; position identifies where to insert a new field. |
| `type_size`, `dst_sizes`, `field_offset`, `dst_offset`, `dst_size`, `field_sizes`, `field_offsets`, `field_type` | The in-memory record layout: total size, field byte offsets/sizes and datatypes. It maps records in buf to table fields. |
| `buf`, `dst_buf`, `fill_data` | Record data: read fills the buffer, while write/append takes its contents. Fill_data supplies fill values; chunk_size and compress configure new-table storage. |

- [`document\table\H5TBAget_fill`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L21218) — Reads the table attribute fill values
- [`document\table\H5TBAget_title`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L21233) — Reads a table's title
- [`document\table\H5TBdelete_field`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L21297) — H5TBdelete_field() deletes a field named field_name from the table dset_name.
- [`document\table\H5TBget_field_info`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L21326) — H5TBget_field_info() gets information about a dataset named dset_name attached to the object specified by the identifier loc_id.
- [`document\table\H5TBget_table_info`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L21343) — H5TBget_table_info() retrieves the table dimensions from a dataset named dset_name attached to the object specified by the identifier loc_id.
- [`document\table\H5TBinsert_field`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L21358) — H5TBinsert_field() inserts a new field named field_name into the table dset_name.
- [`document\table\H5TBread_fields_index`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L21419) — H5TBread_fields_index() reads the fields identified by field_index from a dataset named dset_name attached to the object specified by the identifier loc_id.
- [`document\table\H5TBread_fields_name`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L21440) — H5TBread_fields_name() reads the fields identified by field_names from a dataset named dset_name attached to the object specified by the identifier loc_id.
- [`document\table\H5TBread_records`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L21460) — H5TBread_records() reads some records identified from a dataset named dset_name attached to the object specified by the identifier loc_id.
- [`document\table\H5TBread_table`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L21479) — H5TBread_table() reads a table named dset_name attached to the object specified by the identifier loc_id.

<a id="purpose-writing"></a>
## Writing data

Overwriting records preserves table structure and replaces data from a specified index. Field-only writes take field names or indexes and the corresponding buffer layout.

| Arguments | Meaning and use |
| --- | --- |
| `loc_id`, `dset_name` | The HDF5 location, table name and title. Suffixes 1/2/3 distinguish source tables and the merged result. |
| `start`, `nrecords`, `nfields`, `field_names`, `field_index` | A 0-based starting record, record count and selected fields. Select fields by names or indices; position identifies where to insert a new field. |
| `type_size`, `dst_sizes`, `field_offset` | The in-memory record layout: total size, field byte offsets/sizes and datatypes. It maps records in buf to table fields. |
| `buf` | Record data: read fills the buffer, while write/append takes its contents. Fill_data supplies fill values; chunk_size and compress configure new-table storage. |

- [`document\table\H5TBwrite_records`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L21537) — H5TBwrite_records() overwrites records starting at the zero index position start of the table named dset_name attached to the object specified by the identifier loc_id.
- [`document\table\H5TBwrite_fields_index`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L21496) — H5TBwrite_fields_index() overwrites one or several fields specified by field_index with a buffer buf from a dataset named dset_name attached to the object specified by the identifier loc_id.
- [`document\table\H5TBwrite_fields_name`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L21517) — H5TBwrite_fields_name() overwrites one or several fields specified by field_names with data in buf from a dataset named dset_name attached to the object specified by the identifier loc_id.

<a id="purpose-configuration"></a>
## Creating and modifying records

Creation defines fields and initial records. Appending, insertion and deletion change the record sequence; combining builds a table from two sources.

| Arguments | Meaning and use |
| --- | --- |
| `loc_id`, `dset_name`, `dset_name1`, `dset_name2`, `loc_id1`, `loc_id2`, `dset_name3`, `table_title` | The HDF5 location, table name and title. Suffixes 1/2/3 distinguish source tables and the merged result. |
| `nrecords`, `start`, `start1`, `start2`, `nfields`, `field_names` | A 0-based starting record, record count and selected fields. Select fields by names or indices; position identifies where to insert a new field. |
| `type_size`, `dst_sizes`, `field_offset`, `dst_size`, `dst_offset`, `field_types` | The in-memory record layout: total size, field byte offsets/sizes and datatypes. It maps records in buf to table fields. |
| `buf`, `fill_data`, `chunk_size`, `compress` | Record data: read fills the buffer, while write/append takes its contents. Fill_data supplies fill values; chunk_size and compress configure new-table storage. |

- [`document\table\H5TBadd_records_from`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L21246) — H5TBadd_records_from() adds records from a dataset named dset_name1 to a dataset named dset_name2.
- [`document\table\H5TBappend_records`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L21263) — H5TBappend_records() adds records to the end of the table named dset_name attached to the object specified by the identifier loc_id.
- [`document\table\H5TBcombine_tables`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L21281) — H5TBcombine_tables() combines records from two datasets named dset_name1 and dset_name2, to a new table named dset_name3.
- [`document\table\H5TBdelete_record`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L21311) — H5TBdelete_record() deletes nrecords number of records starting from start from the middle of the table dset_name ("pulling up" all the records after it).
- [`document\table\H5TBinsert_record`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L21376) — H5TBinsert_record() inserts records into the middle of the table ("pushing down" all the records after it)
- [`document\table\H5TBmake_table`](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3#L21395) — H5TBmake_table() creates and writes a dataset named dset_name attached to the object specified by the identifier loc_id.

[All operator groups](../operators.en.md)
