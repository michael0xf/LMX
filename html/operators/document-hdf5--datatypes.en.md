# Datatypes

Datatypes — the HDF5 library.

[All operator groups](../operators.en.md) · [Hierarchical scientific data](document-hdf5.en.md)

Group: `document\hdf5`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| HDF5 | [Help](../../docs/core_catalog/bindings/scientific_formats_hdf5.help.lmx) | [Adapters](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3) | [Catalog](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx) |

<a id="purpose-datatypes"></a>
## Datatypes

Describe primitive and compound datatypes, their properties and conversions.

- [`document\hdf5\H5TSmutex_acquire`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1416)
- [`document\hdf5\H5TSmutex_get_attempt_count`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1417)
- [`document\hdf5\H5TSmutex_release`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1418)
- [`document\hdf5\H5TSset_internal_threads`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1419) — H5TSset_internal_threads() directs the HDF5 library to us num_threads threads to accelerate parallelizable operations.
- [`document\hdf5\H5Tarray_create1`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1423)
- [`document\hdf5\H5Tarray_create2`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1424) — H5Tarray_create2() creates a new array datatype object.\n\n base_id is the datatype of every element of the array, i.e., of the number at each position in the array.
- [`document\hdf5\H5Tclose`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1425) — H5Tclose() releases the datatype dtype_id.
- [`document\hdf5\H5Tclose_async`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1426)
- [`document\hdf5\H5Tcommit1`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1429)
- [`document\hdf5\H5Tcommit2`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1430) — H5Tcommit2() saves a transient datatype as an immutable committed datatype in a file.
- [`document\hdf5\H5Tcommit_anon`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1431)
- [`document\hdf5\H5Tcommit_async`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1432)
- [`document\hdf5\H5Tcommitted`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1434) — H5Tcommitted() queries a type to determine whether the type specified by the dtype_id identifier is a committed (formerly known as a \Emph{named}) type or a transient type.
- [`document\hdf5\H5Tcompiler_conv`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1435) — H5Tcompiler_conv() determines whether the library's conversion function from type src_id to type dst_id is a compiler (hard) conversion or not.
- [`document\hdf5\H5Tcomplex_create`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1436) — H5Tcomplex_create() creates a new complex number datatype consisting of real and imaginary number parts.
- [`document\hdf5\H5Tconvert`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1437) — H5Tconvert() converts nelmts elements from a source datatype, specified by src_id, to a destination datatype, dst_id.
- [`document\hdf5\H5Tcopy`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1438) — H5Tcopy() makes a copy of an existing datatype.
- [`document\hdf5\H5Tcreate`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1439) — H5Tcreate() creates a new datatype of the specified class with the specified number of bytes.
- [`document\hdf5\H5Tdecode1`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1441)
- [`document\hdf5\H5Tdecode2`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1442) — H5Tdecode2() Given an object description of datatype in binary in a buffer, H5Tdecode2() reconstructs the HDF5 datatype object and returns a new object handle for it.
- [`document\hdf5\H5Tdetect_class`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1443) — H5Tdetect_class() determines whether the datatype specified in type_id contains any datatypes of the datatype class specified in dtype_class.
- [`document\hdf5\H5Tencode`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1444) — H5Tencode() Given datatype identifier, H5Tencode() converts a datatype description into binary form in a buffer.
- [`document\hdf5\H5Tenum_create`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1445) — H5Tenum_create() creates a new enumeration datatype based on the specified base datatype, dtype_id, which must be an integer datatype.
- [`document\hdf5\H5Tenum_insert`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1446) — H5Tenum_insert() inserts a new enumeration datatype member into an enumeration datatype.
- [`document\hdf5\H5Tenum_nameof`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1447) — H5Tenum_nameof() finds the symbol name that corresponds to the specified value of the enumeration datatype type.
- [`document\hdf5\H5Tenum_valueof`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1448) — H5Tenum_valueof() finds the value that corresponds to the specified name of the enumeration datatype dtype_id.
- [`document\hdf5\H5Tequal`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1449) — H5Tequal() determines whether two datatype identifiers refer to the same datatype.
- [`document\hdf5\H5Tfind`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1450) — H5Tfind() finds a conversion function that can handle a conversion from type src_id to type dst_id.
- [`document\hdf5\H5Tflush`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1451) — H5Tflush() causes all buffers associated with a committed datatype type_id to be immediately flushed to disk without removing the data from the cache.
- [`document\hdf5\H5Tget_array_dims1`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1453)
- [`document\hdf5\H5Tget_array_dims2`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1454) — H5Tget_array_dims2() returns the sizes of the dimensions of the specified array datatype object in the array dims.
- [`document\hdf5\H5Tget_array_ndims`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1455) — H5Tget_array_ndims() returns the rank, i.e., the number of dimensions, of an array datatype object.
- [`document\hdf5\H5Tget_class`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1456) — H5Tget_class() returns the class of the datatype type_id.
- [`document\hdf5\H5Tget_create_plist`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1457) — H5Tget_create_plist() returns a property list identifier for the datatype creation property list associated with the datatype specified by type_id.
- [`document\hdf5\H5Tget_cset`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1458) — H5Tget_cset() retrieves the character set type of a string datatype.
- [`document\hdf5\H5Tget_ebias`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1459) — H5Tget_ebias() retrieves the exponent bias of a floating-point type.
- [`document\hdf5\H5Tget_fields`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1460) — H5Tget_fields() retrieves information about the locations of the various bit fields of a floating point datatype.
- [`document\hdf5\H5Tget_inpad`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1461) — H5Tget_inpad() retrieves the internal padding type for unused bits in floating-point datatypes.
- [`document\hdf5\H5Tget_member_class`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1462) — Returns datatype class of compound datatype member
- [`document\hdf5\H5Tget_member_index`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1463) — H5Tget_member_index() retrieves the index of a field of a compound datatype or an element of an enumeration datatype.
- [`document\hdf5\H5Tget_member_name`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1464) — H5Tget_member_name() retrieves the name of a field of a compound datatype or an element of an enumeration datatype.
- [`document\hdf5\H5Tget_member_offset`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1465) — H5Tget_member_offset() retrieves the byte offset of the beginning of a field within a compound datatype with respect to the beginning of the compound datatype datum.
- [`document\hdf5\H5Tget_member_type`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1466) — H5Tget_member_type() returns the datatype of the specified member.
- [`document\hdf5\H5Tget_member_value`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1467) — H5Tget_member_value() returns the value of the enumeration datatype member member_no.
- [`document\hdf5\H5Tget_native_type`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1468) — H5Tget_native_type() returns the equivalent native datatype identifier for the datatype specified by type_id.
- [`document\hdf5\H5Tget_nmembers`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1469) — H5Tget_nmembers() retrieves the number of fields in a compound datatype or the number of members of an enumeration datatype.
- [`document\hdf5\H5Tget_norm`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1470) — H5Tget_norm() retrieves the mantissa normalization of a floating-point datatype.
- [`document\hdf5\H5Tget_offset`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1471) — H5Tget_offset() retrieves the bit offset of the first significant bit.
- [`document\hdf5\H5Tget_order`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1472) — H5Tget_order() returns the byte order of an atomic datatype.
- [`document\hdf5\H5Tget_pad`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1473) — H5Tget_pad() retrieves the padding type of the least and most-significant bit padding.
- [`document\hdf5\H5Tget_precision`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1474) — H5Tget_precision() returns the precision of an atomic datatype (for example, integer or float) or a datatype whose base (parent) type is an atomic type (for example, array, enum and variable length).
- [`document\hdf5\H5Tget_sign`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1475) — H5Tget_sign() retrieves the sign type for an integer type.
- [`document\hdf5\H5Tget_size`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1476) — H5Tget_size() returns the size of a datatype in bytes. \li For atomic datatypes, array datatypes, compound datatypes, and other datatypes of a constant size, the returned value is the size of the actual datatype in bytes. \li For variable-length string datatypes the returned value is the size of the pointer to the actual string, or sizeof(char *).
- [`document\hdf5\H5Tget_strpad`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1477) — H5Tget_strpad() retrieves the type of padding used for a string datatype.
- [`document\hdf5\H5Tget_super`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1478) — H5Tget_super() returns the base datatype from which the datatype type_id is derived.
- [`document\hdf5\H5Tget_tag`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1479) — H5Tget_tag() returns the tag associated with the opaque datatype type.
- [`document\hdf5\H5Tinsert`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1480) — H5Tinsert() adds another member to the compound datatype, specified type_id.
- [`document\hdf5\H5Tis_variable_str`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1481) — H5Tis_variable_str() determines whether the datatype identified by dtype_id is a variable-length string.
- [`document\hdf5\H5Tlock`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1482) — H5Tlock() locks the datatype specified by the dtype_id identifier, making it read-only and non-destructible.
- [`document\hdf5\H5Topen1`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1484)
- [`document\hdf5\H5Topen2`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1485) — H5Topen2() opens a committed datatype at the location specified by loc_id and returns an identifier for the datatype. loc_id is either a file or group identifier.
- [`document\hdf5\H5Topen_async`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1486)
- [`document\hdf5\H5Tpack`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1488) — H5Tpack() recursively removes padding from within a compound datatype to make it more efficient (space-wise) to store that data.
- [`document\hdf5\H5Treclaim`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1489) — H5Treclaim() reclaims memory buffers created to store VL datatypes.
- [`document\hdf5\H5Trefresh`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1490) — H5Trefresh() causes all buffers associated with a committed datatype to be cleared and immediately re-loaded with updated contents from disk.
- [`document\hdf5\H5Tregister`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1491) — H5Tregister() registers a hard or soft conversion function for a datatype conversion path.
- [`document\hdf5\H5Tset_cset`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1492) — H5Tset_cset() sets the character set to be used in a dataset with a string or character datatype.
- [`document\hdf5\H5Tset_ebias`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1493) — H5Tset_ebias() sets the exponent bias of a floating-point type.
- [`document\hdf5\H5Tset_fields`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1494) — H5Tset_fields() sets the locations and sizes of the various floating-point bit fields.
- [`document\hdf5\H5Tset_inpad`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1495) — H5Tset_inpad() If any internal bits of a floating point-type are unused (that is, those significant bits which are not part of the sign, exponent, or mantissa), then H5Tset_inpad() will be filled according to the value of the padding value property inpad.
- [`document\hdf5\H5Tset_norm`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1496) — H5Tset_norm() sets the mantissa normalization of a floating-point datatype.
- [`document\hdf5\H5Tset_offset`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1497) — H5Tset_offset() sets the bit offset of the first significant bit.
- [`document\hdf5\H5Tset_order`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1498) — H5Tset_order() sets the byte order of a datatype.\n Byte order can currently be set to any of the following:
- [`document\hdf5\H5Tset_pad`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1499) — H5Tset_pad() sets the least and most-significant bits padding types.
- [`document\hdf5\H5Tset_precision`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1500) — H5Tset_precision() sets the precision of an atomic datatype.
- [`document\hdf5\H5Tset_sign`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1501) — H5Tset_sign() sets the sign property for an integer type: \sign_prop
- [`document\hdf5\H5Tset_size`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1502) — H5Tset_size() sets the total size, size, in bytes, for a datatype.
- [`document\hdf5\H5Tset_strpad`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1503) — H5Tset_strpad() defines the type of padding used for a string datatype.
- [`document\hdf5\H5Tset_tag`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1504) — H5Tset_tag() tags an opaque datatype type with a descriptive ASCII identifier, tag.
- [`document\hdf5\H5Tunregister`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1505) — H5Tunregister() removes a conversion function matching criteria such as soft or hard conversion, source and destination types, and the conversion function.
- [`document\hdf5\H5Tvlen_create`](../../docs/core_catalog/catalog/scientific_formats_hdf5.lmx#L1506) — H5Tvlen_create() creates a new one-dimensional array datatype of variable-length (VL) with the base datatype base_id.

[All operator groups](../operators.en.md) · [Hierarchical scientific data](document-hdf5.en.md)
