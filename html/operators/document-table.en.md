# Tabular data

Tabular data — the HDF5 library.

[All operator groups](../operators.en.md)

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

- `document\table\H5TBAget_fill` — Reads the table attribute fill values
- `document\table\H5TBAget_title` — Reads a table's title
- `document\table\H5TBdelete_field` — H5TBdelete_field() deletes a field named field_name from the table dset_name.
- `document\table\H5TBget_field_info` — H5TBget_field_info() gets information about a dataset named dset_name attached to the object specified by the identifier loc_id.
- `document\table\H5TBget_table_info` — H5TBget_table_info() retrieves the table dimensions from a dataset named dset_name attached to the object specified by the identifier loc_id.
- `document\table\H5TBinsert_field` — H5TBinsert_field() inserts a new field named field_name into the table dset_name.
- `document\table\H5TBread_fields_index` — H5TBread_fields_index() reads the fields identified by field_index from a dataset named dset_name attached to the object specified by the identifier loc_id.
- `document\table\H5TBread_fields_name` — H5TBread_fields_name() reads the fields identified by field_names from a dataset named dset_name attached to the object specified by the identifier loc_id.
- `document\table\H5TBread_records` — H5TBread_records() reads some records identified from a dataset named dset_name attached to the object specified by the identifier loc_id.
- `document\table\H5TBread_table` — H5TBread_table() reads a table named dset_name attached to the object specified by the identifier loc_id.

<a id="purpose-writing"></a>
## Writing data

Overwriting records preserves table structure and replaces data from a specified index. Field-only writes take field names or indexes and the corresponding buffer layout.

- `document\table\H5TBwrite_records` — H5TBwrite_records() overwrites records starting at the zero index position start of the table named dset_name attached to the object specified by the identifier loc_id.
- `document\table\H5TBwrite_fields_index` — H5TBwrite_fields_index() overwrites one or several fields specified by field_index with a buffer buf from a dataset named dset_name attached to the object specified by the identifier loc_id.
- `document\table\H5TBwrite_fields_name` — H5TBwrite_fields_name() overwrites one or several fields specified by field_names with data in buf from a dataset named dset_name attached to the object specified by the identifier loc_id.

<a id="purpose-configuration"></a>
## Creating and modifying records

Creation defines fields and initial records. Appending, insertion and deletion change the record sequence; combining builds a table from two sources.

- `document\table\H5TBadd_records_from` — H5TBadd_records_from() adds records from a dataset named dset_name1 to a dataset named dset_name2.
- `document\table\H5TBappend_records` — H5TBappend_records() adds records to the end of the table named dset_name attached to the object specified by the identifier loc_id.
- `document\table\H5TBcombine_tables` — H5TBcombine_tables() combines records from two datasets named dset_name1 and dset_name2, to a new table named dset_name3.
- `document\table\H5TBdelete_record` — H5TBdelete_record() deletes nrecords number of records starting from start from the middle of the table dset_name ("pulling up" all the records after it).
- `document\table\H5TBinsert_record` — H5TBinsert_record() inserts records into the middle of the table ("pushing down" all the records after it)
- `document\table\H5TBmake_table` — H5TBmake_table() creates and writes a dataset named dset_name attached to the object specified by the identifier loc_id.

[All operator groups](../operators.en.md)
