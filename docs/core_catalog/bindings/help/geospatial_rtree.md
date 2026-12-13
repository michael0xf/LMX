# geospatial:rtree — method reference

Pinned source version: `0.6.1`. License: MIT.

<a id="example"></a>
## LMX example · `rtree_count`

Insert two disjoint rectangles into a spatial index, from (0, 0) to (1, 1) and from (2, 2) to (3, 3). Query its size.

```lm2
IndexedObjects:
    const: @geo\rtree\struct_rtree: tree
    return: size_t
    run:
        return: geo\rtree\rtree_count(tree)
```

The count is 2. Each object contributes one entry regardless of its area.

[`rtree_count`](#method-capi_d9aef1298360f406)

## Practical examples

- [Finding objects in a rectangle](#scenario-more_science_rectangle_search)

## Function examples

[`rtree_delete`](#worked-capi_7a3095ca44af00de)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_e17f29fd21dfb122"></a>
## `rtree_clone`

rtree_clone makes an instant copy of the btree.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tr` | `@struct_rtree` | Spatial index holding bounding rectangles and their associated application item pointers. † |

**LMX result type:** `@struct_rtree`.

```c
struct rtree * rtree_clone ( struct rtree * tr )
```

**Native result:** `struct rtree *`.

**Call shape [`rtree_clone`](../geo.lm2#L4357):**

```lm2
geo\rtree\rtree_clone(input_tr)
```

<details>
<summary>Details from the library documentation</summary>

This operation uses shadowing / copy-on-write.

</details>

**C implementation:** [rtree.c:792](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=en#line-792)

Source: [rtree.h:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=en#line-25) · [LMX adapter: geo.lm2:4351](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4351) · [rtree.h:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=en#line-28) · [LMX adapter: geo.lm2:4351](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4351)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: R-tree](https://en.wikipedia.org/wiki/R-tree) · [C source: rtree.h:28 (rtree: rtree_clone)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=en#line-28) · [LMX adapter: geo.lm2:4351](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4351)


<a id="method-capi_d9aef1298360f406"></a>
## `rtree_count`

rtree_count returns the number of items in the rtree.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tr` | `const: @struct_rtree` | Spatial index holding bounding rectangles and their associated application item pointers. † |

**LMX result type:** `size_t`.

```c
size_t rtree_count ( const struct rtree * tr )
```

**Native result:** `size_t`.

**Call shape [`rtree_count`](../geo.lm2#L4346):**

```lm2
geo\rtree\rtree_count(input_tr)
```

**C implementation:** [rtree.c:627](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=en#line-627)

Source: [rtree.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=en#line-77) · [LMX adapter: geo.lm2:4339](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4339) · [rtree.h:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=en#line-78) · [LMX adapter: geo.lm2:4339](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4339)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: R-tree](https://en.wikipedia.org/wiki/R-tree) · [C source: rtree.h:78 (rtree: rtree_count)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=en#line-78) · [LMX adapter: geo.lm2:4339](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4339)


<a id="method-capi_7a3095ca44af00de"></a>
## `rtree_delete`

rtree_delete deletes an item from the rtree.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tr` | `@struct_rtree` | Spatial index holding bounding rectangles and their associated application item pointers. † |
| `min` | `const: @double` | Minimum coordinate on each axis of the item or search rectangle. † |
| `max` | `const: @double` | Maximum coordinate on each axis of the item or search rectangle. † |
| `data` | `const: @` | Application item used to identify the entry to remove, by pointer identity or the supplied comparator. † |

**LMX result type:** `native_bool`.

```c
bool rtree_delete ( struct rtree * tr , const double * min , const double * max , const void * data )
```

**Native result:** `bool`.

**Call shape [`rtree_delete`](../geo.lm2#L4272):**

```lm2
geo\rtree\rtree_delete(input_tr input_min input_max input_data)
```

<a id="worked-capi_7a3095ca44af00de"></a>
**LMX example · `rtree_delete`**

Record the answer from `rtree_delete` and count true results.

```lm2
int: matches := 0
native_bool: flag := geo\rtree\rtree_delete(tr min max data)
if: flag
    matches += 1
```

After this call the count is 1 for true and 0 for false.

<details>
<summary>Details from the library documentation</summary>

This searches the tree for an item that is contained within the provided
rectangle, and perform a binary comparison of its data to the provided
data. The first item that is found is deleted.

Returns false if the system is out of memory.

</details>

**C implementation:** [rtree.c:778](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=en#line-778)

Source: [rtree.h:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=en#line-80) · [LMX adapter: geo.lm2:4259](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4259) · [rtree.h:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=en#line-87) · [LMX adapter: geo.lm2:4259](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4259)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: R-tree](https://en.wikipedia.org/wiki/R-tree) · [C source: rtree.h:87 (rtree: rtree_delete)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=en#line-87) · [LMX adapter: geo.lm2:4259](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4259)


<a id="method-capi_884a07bfa7f092bb"></a>
## `rtree_delete_with_comparator`

rtree_delete_with_comparator deletes an item from the rtree. This searches the tree for an item that is contained within the provided rectangle, and perform a comparison of its data to the provided data using a compare function. The first item that is found is deleted.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tr` | `@struct_rtree` | Spatial index holding bounding rectangles and their associated application item pointers. † |
| `min` | `const: @double` | Minimum coordinate on each axis of the item or search rectangle. † |
| `max` | `const: @double` | Maximum coordinate on each axis of the item or search rectangle. † |
| `data` | `const: @` | Application item used to identify the entry to remove, by pointer identity or the supplied comparator. † |
| `compare` | `rtree_delete_with_comparator_compare_callback` | Callback comparing a candidate stored item with the requested deletion item. † |
| `udata` | `@` | Application context passed to the iteration or comparison callback. † |

**LMX result type:** `native_bool`.

```c
bool rtree_delete_with_comparator ( struct rtree * tr , const double * min , const double * max , const void * data , int ( * compare ) ( const void * a , const void * b , void * udata ) , void * udata )
```

**Native result:** `bool`.

**Call shape [`rtree_delete_with_comparator`](../geo.lm2#L4254):**

```lm2
geo\rtree\rtree_delete_with_comparator(input_tr input_min input_max input_data input_compare input_udata)
```

<details>
<summary>Details from the library documentation</summary>

Returns false if the system is out of memory.

</details>

**C implementation:** [rtree.c:784](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=en#line-784)

Source: [rtree.h:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=en#line-89) · [LMX adapter: geo.lm2:4234](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4234) · [rtree.h:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=en#line-95) · [LMX adapter: geo.lm2:4234](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4234)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: R-tree](https://en.wikipedia.org/wiki/R-tree) · [C source: rtree.h:95 (rtree: rtree_delete_with_comparator)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=en#line-95) · [LMX adapter: geo.lm2:4234](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4234)


<a id="method-capi_249f3d97d609fe05"></a>
## `rtree_free`

rtree_free frees an rtree

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tr` | `@struct_rtree` | Spatial index holding bounding rectangles and their associated application item pointers. † |

```c
void rtree_free ( struct rtree * tr )
```

**Native result:** `void`.

**Call shape [`rtree_free`](../geo.lm2#L4366):**

```lm2
geo\rtree\rtree_free(input_tr)
```

**C implementation:** [rtree.c:544](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=en#line-544)

Source: [rtree.h:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=en#line-22) · [LMX adapter: geo.lm2:4361](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4361) · [rtree.h:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=en#line-23) · [LMX adapter: geo.lm2:4361](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4361)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: R-tree](https://en.wikipedia.org/wiki/R-tree) · [C source: rtree.h:23 (rtree: rtree_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=en#line-23) · [LMX adapter: geo.lm2:4361](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4361)


<a id="method-capi_4d096ee227d83779"></a>
## `rtree_insert`

rtree_insert inserts an item into the rtree.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tr` | `@struct_rtree` | Spatial index holding bounding rectangles and their associated application item pointers. † |
| `min` | `const: @double` | Minimum coordinate on each axis of the item or search rectangle. † |
| `max` | `const: @double` | Maximum coordinate on each axis of the item or search rectangle. † |
| `data` | `const: @` | Application item pointer associated with the inserted bounding rectangle. † |

**LMX result type:** `native_bool`.

```c
bool rtree_insert ( struct rtree * tr , const double * min , const double * max , const void * data )
```

**Native result:** `bool`.

**Call shape [`rtree_insert`](../geo.lm2#L4281):**

```lm2
geo\rtree\rtree_insert(input_tr input_min input_max input_data)
```

<details>
<summary>Details from the library documentation</summary>

This operation performs a copy of the data that is pointed to in the second
and third arguments. The R-tree expects a rectangle, which is two arrays of
doubles. The first N values as the minimum corner of the rect, and the next
N values as the maximum corner of the rect, where N is the number of
dimensions.

When inserting points, the max coordinates is optional (set to NULL).

Returns false if the system is out of memory.

</details>

**C implementation:** [rtree.c:482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=en#line-482)

Source: [rtree.h:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=en#line-48) · [LMX adapter: geo.lm2:4259](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4259) · [rtree.h:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=en#line-59) · [LMX adapter: geo.lm2:4259](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4259)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: R-tree](https://en.wikipedia.org/wiki/R-tree) · [C source: rtree.h:59 (rtree: rtree_insert)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=en#line-59) · [LMX adapter: geo.lm2:4259](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4259)


<a id="method-capi_ccc9036738a89c4a"></a>
## `rtree_new`

rtree_new returns a new rtree

### Arguments

No arguments.

**LMX result type:** `@struct_rtree`.

```c
struct rtree * rtree_new ( void )
```

**Native result:** `struct rtree *`.

**Call shape [`rtree_new`](../geo.lm2#L4334):**

```lm2
geo\rtree\rtree_new()
```

<details>
<summary>Details from the library documentation</summary>

Returns NULL if the system is out of memory.

</details>

**C implementation:** [rtree.c:470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=en#line-470)

Source: [rtree.h:11](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=en#line-11) · [LMX adapter: geo.lm2:4328](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4328) · [rtree.h:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=en#line-14) · [LMX adapter: geo.lm2:4328](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4328)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: R-tree](https://en.wikipedia.org/wiki/R-tree) · [C source: rtree.h:14 (rtree: rtree_new)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=en#line-14) · [LMX adapter: geo.lm2:4328](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4328)


<a id="method-capi_5fe0027fb179e342"></a>
## `rtree_new_with_allocator`

rtree_new returns a new rtree using a custom allocator

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `malloc` | `allocator` | Allocation callback creating dynamic storage for the tree and its nodes. † |
| `free` | `rtree_new_with_allocator_free_callback` | Deallocation callback paired with the tree's allocation callback. † |

**LMX result type:** `@struct_rtree`.

```c
struct rtree * rtree_new_with_allocator ( void * ( * malloc ) ( size_t ) , void ( * free ) ( void * ) )
```

**Native result:** `struct rtree *`.

**Call shape [`rtree_new_with_allocator`](../geo.lm2#L4193):**

```lm2
geo\rtree\rtree_new_with_allocator(input_malloc input_free)
```

<details>
<summary>Details from the library documentation</summary>

Returns NULL if the system is out of memory.

</details>

**C implementation:** [rtree.c:457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=en#line-457)

Source: [rtree.h:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=en#line-17) · [LMX adapter: geo.lm2:4185](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4185) · [rtree.h:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=en#line-20) · [LMX adapter: geo.lm2:4185](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4185)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: R-tree](https://en.wikipedia.org/wiki/R-tree) · [C source: rtree.h:20 (rtree: rtree_new_with_allocator)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=en#line-20) · [LMX adapter: geo.lm2:4185](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4185)


<a id="method-capi_2a90151301899328"></a>
## `rtree_opt_relaxed_atomics`

deprecated

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tr` | `@struct_rtree` | Spatial index holding bounding rectangles and their associated application item pointers. † |

```c
void rtree_opt_relaxed_atomics ( struct rtree * tr )
```

**Native result:** `void`.

**Call shape [`rtree_opt_relaxed_atomics`](../geo.lm2#L4372):**

```lm2
geo\rtree\rtree_opt_relaxed_atomics(input_tr)
```

**C implementation:** [rtree.c:809](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=en#line-809)

Source: [rtree.c:808](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=en#line-808) · [rtree.h:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=en#line-105) · [LMX adapter: geo.lm2:4361](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4361) · [rtree.h:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=en#line-106) · [LMX adapter: geo.lm2:4361](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4361)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: R-tree](https://en.wikipedia.org/wiki/R-tree) · [C source: rtree.h:106 (rtree: rtree_opt_relaxed_atomics)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=en#line-106) · [LMX adapter: geo.lm2:4361](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4361)


<a id="method-capi_2c0a805aa5987e82"></a>
## `rtree_rect`

rtree_rect returns the MBR.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tr` | `@struct_rtree` | Spatial index holding bounding rectangles and their associated application item pointers. † |
| `min` | `@double` | Receives the minimum coordinate on each axis of the tree's overall bounding rectangle. † |
| `max` | `@double` | Receives the maximum coordinate on each axis of the tree's overall bounding rectangle. † |

```c
void rtree_rect ( struct rtree * tr , double * min , double * max )
```

**Native result:** `void`.

**Call shape [`rtree_rect`](../geo.lm2#L4307):**

```lm2
geo\rtree\rtree_rect(input_tr input_min input_max)
```

**C implementation:** [rtree.c:801](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=en#line-801)

Source: [rtree.h:101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=en#line-101) · [LMX adapter: geo.lm2:4298](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4298) · [rtree.h:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=en#line-102) · [LMX adapter: geo.lm2:4298](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4298)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: R-tree](https://en.wikipedia.org/wiki/R-tree) · [C source: rtree.h:102 (rtree: rtree_rect)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=en#line-102) · [LMX adapter: geo.lm2:4298](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4298)


<a id="method-capi_06279c98eef81c4c"></a>
## `rtree_scan`

rtree_scan iterates over every item in the rtree.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tr` | `const: @struct_rtree` | Spatial index holding bounding rectangles and their associated application item pointers. † |
| `iter` | `rtree_scan_iter_callback` | Callback receiving each selected rectangle and item; false stops iteration. † |
| `udata` | `@` | Application context passed to the iteration or comparison callback. † |

```c
void rtree_scan ( const struct rtree * tr , bool ( * iter ) ( const double * min , const double * max , const void * data , void * udata ) , void * udata )
```

**Native result:** `void`.

**Call shape [`rtree_scan`](../geo.lm2#L4229):**

```lm2
geo\rtree\rtree_scan(input_tr input_iter input_udata)
```

<details>
<summary>Details from the library documentation</summary>

Returning false from the iter will stop the scan.

</details>

**C implementation:** [rtree.c:617](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=en#line-617)

Source: [rtree.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=en#line-70) · [LMX adapter: geo.lm2:4218](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4218) · [rtree.h:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=en#line-73) · [LMX adapter: geo.lm2:4218](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4218)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: R-tree](https://en.wikipedia.org/wiki/R-tree) · [C source: rtree.h:73 (rtree: rtree_scan)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=en#line-73) · [LMX adapter: geo.lm2:4218](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4218)


<a id="method-capi_56aedb6d5e9b2e25"></a>
## `rtree_search`

rtree_search searches the rtree and iterates over each item that intersect the provided rectangle.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tr` | `const: @struct_rtree` | Spatial index holding bounding rectangles and their associated application item pointers. † |
| `min` | `const: @double` | Minimum coordinate on each axis of the item or search rectangle. † |
| `max` | `const: @double` | Maximum coordinate on each axis of the item or search rectangle. † |
| `iter` | `rtree_search_iter_callback` | Callback receiving each selected rectangle and item; false stops iteration. † |
| `udata` | `@` | Application context passed to the iteration or comparison callback. † |

```c
void rtree_search ( const struct rtree * tr , const double * min , const double * max , bool ( * iter ) ( const double * min , const double * max , const void * data , void * udata ) , void * udata )
```

**Native result:** `void`.

**Call shape [`rtree_search`](../geo.lm2#L4213):**

```lm2
geo\rtree\rtree_search(input_tr input_min input_max input_iter input_udata)
```

<details>
<summary>Details from the library documentation</summary>

Returning false from the iter will stop the search.

</details>

**C implementation:** [rtree.c:578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=en#line-578)

Source: [rtree.h:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=en#line-62) · [LMX adapter: geo.lm2:4198](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4198) · [rtree.h:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=en#line-66) · [LMX adapter: geo.lm2:4198](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4198)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: R-tree](https://en.wikipedia.org/wiki/R-tree) · [C source: rtree.h:66 (rtree: rtree_search)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=en#line-66) · [LMX adapter: geo.lm2:4198](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4198)

<a id="scenario-more_science_rectangle_search"></a>
**Finding objects in a rectangle**

Insert two rectangles with IDs 7 and 9 into an R-tree. Query [0.5,0.5]–[1.5,1.5] intersects only the first; a callback counts matches and their IDs.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/extensions/geospatial_rtree.lm2"

RectangleSearch:
    return: int
    run:
        @geo\rtree\struct_rtree: tree := geo\rtree_new()
        Standard\assert(tree != 0)
        [2]double: amin := [0, 0]
        [2]double: amax := [1, 1]
        [2]double: bmin := [3, 3]
        [2]double: bmax := [4, 4]
        [2]double: qmin := [0.5, 0.5]
        [2]double: qmax := [1.5, 1.5]
        int: first := 7
        int: second := 9
        [2]int: result := [0, 0]
        Standard\assert(geo\rtree_insert(tree @amin[0] @amax[0] @first))
        Standard\assert(geo\rtree_insert(tree @bmin[0] @bmax[0] @second))
        Standard\assert(geo\rtree_count(tree) = 2)
        geo\rtree_search(tree @qmin[0] @qmax[0] RtreeNative\collectMatchedIds() @result[0])
        Standard\assert(result[0] = 1 && result[1] = 7)
        geo\rtree_free(tree)
        Standard\puts("R-tree: 2 objects; query matched ID 7")
        return: 0
```

The tree contains two objects and the query returns one object with ID 7. It stores pointers to application data, so the local IDs remain alive until the tree is freed.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_rectangle_search.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_rectangle_search.lm3&lang=en&ref=main#line-1)


<a id="method-capi_28d05c0f42570c11"></a>
## `rtree_set_item_callbacks`

rtree_set_item_callbacks sets the item clone and free callbacks that will be called internally by the rtree when items are inserted and removed.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tr` | `@struct_rtree` | Spatial index holding bounding rectangles and their associated application item pointers. † |
| `clone` | `rtree_set_item_callbacks_clone_callback` | Callback copying an item into tree-owned storage and reporting whether the copy succeeded. † |
| `free` | `rtree_set_item_callbacks_free_callback` | Callback releasing an item when the tree no longer retains it. † |

```c
void rtree_set_item_callbacks ( struct rtree * tr , bool ( * clone ) ( const void * item , void * * into , void * udata ) , void ( * free ) ( const void * item , void * udata ) )
```

**Native result:** `void`.

**Call shape [`rtree_set_item_callbacks`](../geo.lm2#L4324):**

```lm2
geo\rtree\rtree_set_item_callbacks(input_tr input_clone input_free)
```

<details>
<summary>Details from the library documentation</summary>

These callbacks are optional but may be needed by programs that require
copy-on-write support by using the rtree_clone function.

The clone function should return true if the clone succeeded or false if the
system is out of memory.

</details>

**C implementation:** [rtree.c:474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=en#line-474)

Source: [rtree.h:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=en#line-30) · [LMX adapter: geo.lm2:4312](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4312) · [rtree.h:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=en#line-38) · [LMX adapter: geo.lm2:4312](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4312)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: R-tree](https://en.wikipedia.org/wiki/R-tree) · [C source: rtree.h:38 (rtree: rtree_set_item_callbacks)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=en#line-38) · [LMX adapter: geo.lm2:4312](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4312)


<a id="method-capi_12f5649112263d49"></a>
## `rtree_set_udata`

rtree_set_udata sets the user-defined data.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tr` | `@struct_rtree` | Spatial index holding bounding rectangles and their associated application item pointers. † |
| `udata` | `@` | Application context retained for the tree's item-clone and item-free callbacks. † |

```c
void rtree_set_udata ( struct rtree * tr , void * udata )
```

**Native result:** `void`.

**Call shape [`rtree_set_udata`](../geo.lm2#L4293):**

```lm2
geo\rtree\rtree_set_udata(input_tr input_udata)
```

<details>
<summary>Details from the library documentation</summary>

This should be called once after rtree_new() and is only used for
the item callbacks as defined in rtree_set_item_callbacks().

</details>

**C implementation:** [rtree.c:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=en#line-131)

Source: [rtree.h:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=en#line-42) · [LMX adapter: geo.lm2:4286](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4286) · [rtree.h:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=en#line-46) · [LMX adapter: geo.lm2:4286](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4286)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: R-tree](https://en.wikipedia.org/wiki/R-tree) · [C source: rtree.h:46 (rtree: rtree_set_udata)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.h&lang=en#line-46) · [LMX adapter: geo.lm2:4286](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-4286)
