# Datatypes

Datatypes — the HDF5 library.

[All operator groups](../operators.en.md) · [Hierarchical scientific data](document-hdf5.en.md)

Group: `document\hdf5`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| HDF5 | [Help](../../docs/core_catalog/bindings/scientific_formats_hdf5.help.lmx) | [Adapters](../../docs/core_catalog/bindings/scientific_formats_hdf5.lm3) | Reading and writing hierarchical datasets, multidimensional arrays and metadata. |

<a id="purpose-datatypes"></a>
## Datatypes

An HDF5 datatype describes element size, byte order and structure: a number, string, array or compound. Build, compare and use it for data transfers, then close owned datatype handles.

### Library synchronization

- `document\hdf5\H5TSmutex_acquire`
- `document\hdf5\H5TSmutex_get_attempt_count`
- `document\hdf5\H5TSmutex_release`
- `document\hdf5\H5TSset_internal_threads` — H5TSset_internal_threads() directs the HDF5 library to us num_threads threads to accelerate parallelizable operations.
- `document\hdf5\H5Tset_cset` — H5Tset_cset() sets the character set to be used in a dataset with a string or character datatype.
- `document\hdf5\H5Tset_ebias` — H5Tset_ebias() sets the exponent bias of a floating-point type.
- `document\hdf5\H5Tset_fields` — H5Tset_fields() sets the locations and sizes of the various floating-point bit fields.
- `document\hdf5\H5Tset_inpad` — H5Tset_inpad() If any internal bits of a floating point-type are unused (that is, those significant bits which are not part of the sign, exponent, or mantissa), then H5Tset_inpad() will be filled according to the value of the padding value property inpad.
- `document\hdf5\H5Tset_norm` — H5Tset_norm() sets the mantissa normalization of a floating-point datatype.
- `document\hdf5\H5Tset_offset` — H5Tset_offset() sets the bit offset of the first significant bit.
- `document\hdf5\H5Tset_order` — H5Tset_order() sets the byte order of a datatype.\n Byte order can currently be set to any of the following:
- `document\hdf5\H5Tset_pad` — H5Tset_pad() sets the least and most-significant bits padding types.
- `document\hdf5\H5Tset_precision` — H5Tset_precision() sets the precision of an atomic datatype.
- `document\hdf5\H5Tset_sign` — H5Tset_sign() sets the sign property for an integer type: \sign_prop
- `document\hdf5\H5Tset_size` — H5Tset_size() sets the total size, size, in bytes, for a datatype.
- `document\hdf5\H5Tset_strpad` — H5Tset_strpad() defines the type of padding used for a string datatype.
- `document\hdf5\H5Tset_tag` — H5Tset_tag() tags an opaque datatype type with a descriptive ASCII identifier, tag.

### Creating, naming and converting types

- `document\hdf5\H5Tarray_create1`
- `document\hdf5\H5Tarray_create2` — H5Tarray_create2() creates a new array datatype object.\n\n base_id is the datatype of every element of the array, i.e., of the number at each position in the array.
- `document\hdf5\H5Tclose` — H5Tclose() releases the datatype dtype_id.
- `document\hdf5\H5Tclose_async`
- `document\hdf5\H5Tcommit1`
- `document\hdf5\H5Tcommit2` — H5Tcommit2() saves a transient datatype as an immutable committed datatype in a file.
- `document\hdf5\H5Tcommit_anon`
- `document\hdf5\H5Tcommit_async`
- `document\hdf5\H5Tcommitted` — H5Tcommitted() queries a type to determine whether the type specified by the dtype_id identifier is a committed (formerly known as a \Emph{named}) type or a transient type.
- `document\hdf5\H5Tconvert` — H5Tconvert() converts nelmts elements from a source datatype, specified by src_id, to a destination datatype, dst_id.
- `document\hdf5\H5Tcopy` — H5Tcopy() makes a copy of an existing datatype.
- `document\hdf5\H5Tcreate` — H5Tcreate() creates a new datatype of the specified class with the specified number of bytes.
- `document\hdf5\H5Tenum_create` — H5Tenum_create() creates a new enumeration datatype based on the specified base datatype, dtype_id, which must be an integer datatype.
- `document\hdf5\H5Tenum_insert` — H5Tenum_insert() inserts a new enumeration datatype member into an enumeration datatype.
- `document\hdf5\H5Tfind` — H5Tfind() finds a conversion function that can handle a conversion from type src_id to type dst_id.
- `document\hdf5\H5Tinsert` — H5Tinsert() adds another member to the compound datatype, specified type_id.
- `document\hdf5\H5Tlock` — H5Tlock() locks the datatype specified by the dtype_id identifier, making it read-only and non-destructible.
- `document\hdf5\H5Topen1`
- `document\hdf5\H5Topen2` — H5Topen2() opens a committed datatype at the location specified by loc_id and returns an identifier for the datatype. loc_id is either a file or group identifier.
- `document\hdf5\H5Topen_async`
- `document\hdf5\H5Tpack` — H5Tpack() recursively removes padding from within a compound datatype to make it more efficient (space-wise) to store that data.
- `document\hdf5\H5Tregister` — H5Tregister() registers a hard or soft conversion function for a datatype conversion path.
- `document\hdf5\H5Tunregister` — H5Tunregister() removes a conversion function matching criteria such as soft or hard conversion, source and destination types, and the conversion function.
- `document\hdf5\H5Tvlen_create` — H5Tvlen_create() creates a new one-dimensional array datatype of variable-length (VL) with the base datatype base_id.

### Type size, structure and properties

- `document\hdf5\H5Tcompiler_conv` — H5Tcompiler_conv() determines whether the library's conversion function from type src_id to type dst_id is a compiler (hard) conversion or not.
- `document\hdf5\H5Tcomplex_create` — H5Tcomplex_create() creates a new complex number datatype consisting of real and imaginary number parts.
- `document\hdf5\H5Tdecode1`
- `document\hdf5\H5Tdecode2` — H5Tdecode2() Given an object description of datatype in binary in a buffer, H5Tdecode2() reconstructs the HDF5 datatype object and returns a new object handle for it.
- `document\hdf5\H5Tdetect_class` — H5Tdetect_class() determines whether the datatype specified in type_id contains any datatypes of the datatype class specified in dtype_class.
- `document\hdf5\H5Tencode` — H5Tencode() Given datatype identifier, H5Tencode() converts a datatype description into binary form in a buffer.
- `document\hdf5\H5Tenum_nameof` — H5Tenum_nameof() finds the symbol name that corresponds to the specified value of the enumeration datatype type.
- `document\hdf5\H5Tenum_valueof` — H5Tenum_valueof() finds the value that corresponds to the specified name of the enumeration datatype dtype_id.
- `document\hdf5\H5Tequal` — H5Tequal() determines whether two datatype identifiers refer to the same datatype.
- `document\hdf5\H5Tflush` — H5Tflush() causes all buffers associated with a committed datatype type_id to be immediately flushed to disk without removing the data from the cache.
- `document\hdf5\H5Tget_array_dims1`
- `document\hdf5\H5Tget_array_dims2` — H5Tget_array_dims2() returns the sizes of the dimensions of the specified array datatype object in the array dims.
- `document\hdf5\H5Tget_array_ndims` — H5Tget_array_ndims() returns the rank, i.e., the number of dimensions, of an array datatype object.
- `document\hdf5\H5Tget_class` — H5Tget_class() returns the class of the datatype type_id.
- `document\hdf5\H5Tget_create_plist` — H5Tget_create_plist() returns a property list identifier for the datatype creation property list associated with the datatype specified by type_id.
- `document\hdf5\H5Tget_cset` — H5Tget_cset() retrieves the character set type of a string datatype.
- `document\hdf5\H5Tget_ebias` — H5Tget_ebias() retrieves the exponent bias of a floating-point type.
- `document\hdf5\H5Tget_fields` — H5Tget_fields() retrieves information about the locations of the various bit fields of a floating point datatype.
- `document\hdf5\H5Tget_inpad` — H5Tget_inpad() retrieves the internal padding type for unused bits in floating-point datatypes.
- `document\hdf5\H5Tget_member_class` — Returns datatype class of compound datatype member
- `document\hdf5\H5Tget_member_index` — H5Tget_member_index() retrieves the index of a field of a compound datatype or an element of an enumeration datatype.
- `document\hdf5\H5Tget_member_name` — H5Tget_member_name() retrieves the name of a field of a compound datatype or an element of an enumeration datatype.
- `document\hdf5\H5Tget_member_offset` — H5Tget_member_offset() retrieves the byte offset of the beginning of a field within a compound datatype with respect to the beginning of the compound datatype datum.
- `document\hdf5\H5Tget_member_type` — H5Tget_member_type() returns the datatype of the specified member.
- `document\hdf5\H5Tget_member_value` — H5Tget_member_value() returns the value of the enumeration datatype member member_no.
- `document\hdf5\H5Tget_native_type` — H5Tget_native_type() returns the equivalent native datatype identifier for the datatype specified by type_id.
- `document\hdf5\H5Tget_nmembers` — H5Tget_nmembers() retrieves the number of fields in a compound datatype or the number of members of an enumeration datatype.
- `document\hdf5\H5Tget_norm` — H5Tget_norm() retrieves the mantissa normalization of a floating-point datatype.
- `document\hdf5\H5Tget_offset` — H5Tget_offset() retrieves the bit offset of the first significant bit.
- `document\hdf5\H5Tget_order` — H5Tget_order() returns the byte order of an atomic datatype.
- `document\hdf5\H5Tget_pad` — H5Tget_pad() retrieves the padding type of the least and most-significant bit padding.
- `document\hdf5\H5Tget_precision` — H5Tget_precision() returns the precision of an atomic datatype (for example, integer or float) or a datatype whose base (parent) type is an atomic type (for example, array, enum and variable length).
- `document\hdf5\H5Tget_sign` — H5Tget_sign() retrieves the sign type for an integer type.
- `document\hdf5\H5Tget_size` — H5Tget_size() returns the size of a datatype in bytes. \li For atomic datatypes, array datatypes, compound datatypes, and other datatypes of a constant size, the returned value is the size of the actual datatype in bytes. \li For variable-length string datatypes the returned value is the size of the pointer to the actual string, or sizeof(char *).
- `document\hdf5\H5Tget_strpad` — H5Tget_strpad() retrieves the type of padding used for a string datatype.
- `document\hdf5\H5Tget_super` — H5Tget_super() returns the base datatype from which the datatype type_id is derived.
- `document\hdf5\H5Tget_tag` — H5Tget_tag() returns the tag associated with the opaque datatype type.
- `document\hdf5\H5Tis_variable_str` — H5Tis_variable_str() determines whether the datatype identified by dtype_id is a variable-length string.
- `document\hdf5\H5Treclaim` — H5Treclaim() reclaims memory buffers created to store VL datatypes.
- `document\hdf5\H5Trefresh` — H5Trefresh() causes all buffers associated with a committed datatype to be cleared and immediately re-loaded with updated contents from disk.

[All operator groups](../operators.en.md) · [Hierarchical scientific data](document-hdf5.en.md)
