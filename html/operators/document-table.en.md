# Tabular data

Tabular data — the HDF5 library.

[All operator groups](../operators.en.md)

Group: `document\table`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| HDF5 | [Help](../../docs/core_catalog/bindings/scientific_formats_hdf5.help.lmx) | [Adapters](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3) | [Catalog](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx) |

## Contents

- [Table reading and parsing](#purpose-reading)
- [Table writing](#purpose-writing)
- [Parsing options and resources](#purpose-configuration)

<a id="purpose-reading"></a>
## Table reading and parsing

- [`document\table\H5TBAget_fill`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1397) — Reads the table attribute fill values
- [`document\table\H5TBAget_title`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1398) — Reads a table's title
- [`document\table\H5TBdelete_field`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1402) — H5TBdelete_field() deletes a field named field_name from the table dset_name.
- [`document\table\H5TBget_field_info`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1404) — H5TBget_field_info() gets information about a dataset named dset_name attached to the object specified by the identifier loc_id.
- [`document\table\H5TBget_table_info`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1405) — H5TBget_table_info() retrieves the table dimensions from a dataset named dset_name attached to the object specified by the identifier loc_id.
- [`document\table\H5TBinsert_field`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1406) — H5TBinsert_field() inserts a new field named field_name into the table dset_name.
- [`document\table\H5TBread_fields_index`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1409) — H5TBread_fields_index() reads the fields identified by field_index from a dataset named dset_name attached to the object specified by the identifier loc_id.
- [`document\table\H5TBread_fields_name`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1410) — H5TBread_fields_name() reads the fields identified by field_names from a dataset named dset_name attached to the object specified by the identifier loc_id.
- [`document\table\H5TBread_records`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1411) — H5TBread_records() reads some records identified from a dataset named dset_name attached to the object specified by the identifier loc_id.
- [`document\table\H5TBread_table`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1412) — H5TBread_table() reads a table named dset_name attached to the object specified by the identifier loc_id.
- [`document\table\H5TBwrite_fields_index`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1413) — H5TBwrite_fields_index() overwrites one or several fields specified by field_index with a buffer buf from a dataset named dset_name attached to the object specified by the identifier loc_id.
- [`document\table\H5TBwrite_fields_name`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1414) — H5TBwrite_fields_name() overwrites one or several fields specified by field_names with data in buf from a dataset named dset_name attached to the object specified by the identifier loc_id.

<a id="purpose-writing"></a>
## Table writing

- [`document\table\H5TBwrite_records`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1415) — H5TBwrite_records() overwrites records starting at the zero index position start of the table named dset_name attached to the object specified by the identifier loc_id.

<a id="purpose-configuration"></a>
## Parsing options and resources

- [`document\table\H5TBadd_records_from`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1399) — H5TBadd_records_from() adds records from a dataset named dset_name1 to a dataset named dset_name2.
- [`document\table\H5TBappend_records`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1400) — H5TBappend_records() adds records to the end of the table named dset_name attached to the object specified by the identifier loc_id.
- [`document\table\H5TBcombine_tables`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1401) — H5TBcombine_tables() combines records from two datasets named dset_name1 and dset_name2, to a new table named dset_name3.
- [`document\table\H5TBdelete_record`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1403) — H5TBdelete_record() deletes nrecords number of records starting from start from the middle of the table dset_name ("pulling up" all the records after it).
- [`document\table\H5TBinsert_record`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1407) — H5TBinsert_record() inserts records into the middle of the table ("pushing down" all the records after it)
- [`document\table\H5TBmake_table`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1408) — H5TBmake_table() creates and writes a dataset named dset_name attached to the object specified by the identifier loc_id.

[All operator groups](../operators.en.md)
