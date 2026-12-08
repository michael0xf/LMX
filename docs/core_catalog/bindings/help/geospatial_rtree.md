# geospatial:rtree — method reference

Pinned source version: `0.6.1`. License: MIT.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

<a id="method-capi_e17f29fd21dfb122"></a>
## `rtree_clone`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tr` | `@struct_rtree` | Spatial index holding bounding rectangles and their associated application item pointers. † |

**LMX result type:** `@struct_rtree`.

```c
struct rtree * rtree_clone ( struct rtree * tr )
```

rtree_clone makes an instant copy of the btree.

This operation uses shadowing / copy-on-write.

**Native result:** `struct rtree *`.

**Call shape [`rtree_clone`](../geo.lm2#L4335):**

```lm2
geo\rtree\rtree_clone(input_tr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [rtree.c:792](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=en#line-792)

Source: [rtree.h:25](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L25) · [rtree.h:28](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L28)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: R-tree](https://en.wikipedia.org/wiki/R-tree) · [Repository: rtree: rtree_clone](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L28)


<a id="method-capi_d9aef1298360f406"></a>
## `rtree_count`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tr` | `@const_struct_rtree` | Spatial index holding bounding rectangles and their associated application item pointers. † |

**LMX result type:** `size_t`.

```c
size_t rtree_count ( const struct rtree * tr )
```

rtree_count returns the number of items in the rtree.

**Native result:** `size_t`.

**Call shape [`rtree_count`](../geo.lm2#L4324):**

```lm2
geo\rtree\rtree_count(input_tr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [rtree.c:627](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=en#line-627)

Source: [rtree.h:77](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L77) · [rtree.h:78](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L78)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: R-tree](https://en.wikipedia.org/wiki/R-tree) · [Repository: rtree: rtree_count](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L78)


<a id="method-capi_7a3095ca44af00de"></a>
## `rtree_delete`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tr` | `@struct_rtree` | Spatial index holding bounding rectangles and their associated application item pointers. † |
| `min` | `const_double_ptr` | Minimum coordinate on each axis of the item or search rectangle. † |
| `max` | `const_double_ptr` | Maximum coordinate on each axis of the item or search rectangle. † |
| `data` | `const_void_ptr` | Application item used to identify the entry to remove, by pointer identity or the supplied comparator. † |

**LMX result type:** `native_bool`.

```c
bool rtree_delete ( struct rtree * tr , const double * min , const double * max , const void * data )
```

rtree_delete deletes an item from the rtree.

This searches the tree for an item that is contained within the provided
rectangle, and perform a binary comparison of its data to the provided
data. The first item that is found is deleted.

Returns false if the system is out of memory.

**Native result:** `bool`.

**Call shape [`rtree_delete`](../geo.lm2#L4253):**

```lm2
geo\rtree\rtree_delete(input_tr input_min input_max input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [rtree.c:778](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=en#line-778)

Source: [rtree.h:80](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L80) · [rtree.h:87](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L87)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: R-tree](https://en.wikipedia.org/wiki/R-tree) · [Repository: rtree: rtree_delete](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L87)


<a id="method-capi_884a07bfa7f092bb"></a>
## `rtree_delete_with_comparator`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tr` | `@struct_rtree` | Spatial index holding bounding rectangles and their associated application item pointers. † |
| `min` | `const_double_ptr` | Minimum coordinate on each axis of the item or search rectangle. † |
| `max` | `const_double_ptr` | Maximum coordinate on each axis of the item or search rectangle. † |
| `data` | `const_void_ptr` | Application item used to identify the entry to remove, by pointer identity or the supplied comparator. † |
| `compare` | `rtree_delete_with_comparator_compare_callback` | Callback comparing a candidate stored item with the requested deletion item. † |
| `udata` | `@` | Application context passed to the iteration or comparison callback. † |

**LMX result type:** `native_bool`.

```c
bool rtree_delete_with_comparator ( struct rtree * tr , const double * min , const double * max , const void * data , int ( * compare ) ( const void * a , const void * b , void * udata ) , void * udata )
```

rtree_delete_with_comparator deletes an item from the rtree. This searches the tree for an item that is contained within the provided rectangle, and perform a comparison of its data to the provided data using a compare function. The first item that is found is deleted.

Returns false if the system is out of memory.

**Native result:** `bool`.

**Call shape [`rtree_delete_with_comparator`](../geo.lm2#L4236):**

```lm2
geo\rtree\rtree_delete_with_comparator(input_tr input_min input_max input_data input_compare input_udata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [rtree.c:784](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=en#line-784)

Source: [rtree.h:89](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L89) · [rtree.h:95](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L95)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: R-tree](https://en.wikipedia.org/wiki/R-tree) · [Repository: rtree: rtree_delete_with_comparator](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L95)


<a id="method-capi_249f3d97d609fe05"></a>
## `rtree_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tr` | `@struct_rtree` | Spatial index holding bounding rectangles and their associated application item pointers. † |

```c
void rtree_free ( struct rtree * tr )
```

rtree_free frees an rtree

**Native result:** `void`.

**Call shape [`rtree_free`](../geo.lm2#L4344):**

```lm2
geo\rtree\rtree_free(input_tr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [rtree.c:544](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=en#line-544)

Source: [rtree.h:22](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L22) · [rtree.h:23](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L23)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: R-tree](https://en.wikipedia.org/wiki/R-tree) · [Repository: rtree: rtree_free](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L23)


<a id="method-capi_4d096ee227d83779"></a>
## `rtree_insert`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tr` | `@struct_rtree` | Spatial index holding bounding rectangles and their associated application item pointers. † |
| `min` | `const_double_ptr` | Minimum coordinate on each axis of the item or search rectangle. † |
| `max` | `const_double_ptr` | Maximum coordinate on each axis of the item or search rectangle. † |
| `data` | `const_void_ptr` | Application item pointer associated with the inserted bounding rectangle. † |

**LMX result type:** `native_bool`.

```c
bool rtree_insert ( struct rtree * tr , const double * min , const double * max , const void * data )
```

rtree_insert inserts an item into the rtree.

This operation performs a copy of the data that is pointed to in the second
and third arguments. The R-tree expects a rectangle, which is two arrays of
doubles. The first N values as the minimum corner of the rect, and the next
N values as the maximum corner of the rect, where N is the number of
dimensions.

When inserting points, the max coordinates is optional (set to NULL).

Returns false if the system is out of memory.

**Native result:** `bool`.

**Call shape [`rtree_insert`](../geo.lm2#L4262):**

```lm2
geo\rtree\rtree_insert(input_tr input_min input_max input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [rtree.c:482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=en#line-482)

Source: [rtree.h:48](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L48) · [rtree.h:59](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L59)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: R-tree](https://en.wikipedia.org/wiki/R-tree) · [Repository: rtree: rtree_insert](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L59)


<a id="method-capi_ccc9036738a89c4a"></a>
## `rtree_new`

### Arguments

No arguments.

**LMX result type:** `@struct_rtree`.

```c
struct rtree * rtree_new ( void )
```

rtree_new returns a new rtree

Returns NULL if the system is out of memory.

**Native result:** `struct rtree *`.

**Call shape [`rtree_new`](../geo.lm2#L4313):**

```lm2
geo\rtree\rtree_new()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [rtree.c:470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=en#line-470)

Source: [rtree.h:11](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L11) · [rtree.h:14](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L14)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: R-tree](https://en.wikipedia.org/wiki/R-tree) · [Repository: rtree: rtree_new](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L14)


<a id="method-capi_5fe0027fb179e342"></a>
## `rtree_new_with_allocator`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `malloc` | `allocator` | Allocation callback creating dynamic storage for the tree and its nodes. † |
| `free` | `rtree_new_with_allocator_free_callback` | Deallocation callback paired with the tree's allocation callback. † |

**LMX result type:** `@struct_rtree`.

```c
struct rtree * rtree_new_with_allocator ( void * ( * malloc ) ( size_t ) , void ( * free ) ( void * ) )
```

rtree_new returns a new rtree using a custom allocator

Returns NULL if the system is out of memory.

**Native result:** `struct rtree *`.

**Call shape [`rtree_new_with_allocator`](../geo.lm2#L4181):**

```lm2
geo\rtree\rtree_new_with_allocator(input_malloc input_free)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [rtree.c:457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=en#line-457)

Source: [rtree.h:17](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L17) · [rtree.h:20](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L20)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: R-tree](https://en.wikipedia.org/wiki/R-tree) · [Repository: rtree: rtree_new_with_allocator](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L20)


<a id="method-capi_2a90151301899328"></a>
## `rtree_opt_relaxed_atomics`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tr` | `@struct_rtree` | Spatial index holding bounding rectangles and their associated application item pointers. † |

```c
void rtree_opt_relaxed_atomics ( struct rtree * tr )
```

deprecated

**Native result:** `void`.

**Call shape [`rtree_opt_relaxed_atomics`](../geo.lm2#L4350):**

```lm2
geo\rtree\rtree_opt_relaxed_atomics(input_tr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [rtree.c:809](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=en#line-809)

Source: [rtree.c:808](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.c#L808) · [rtree.h:105](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L105) · [rtree.h:106](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L106)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: R-tree](https://en.wikipedia.org/wiki/R-tree) · [Repository: rtree: rtree_opt_relaxed_atomics](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L106)


<a id="method-capi_2c0a805aa5987e82"></a>
## `rtree_rect`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tr` | `@struct_rtree` | Spatial index holding bounding rectangles and their associated application item pointers. † |
| `min` | `@double` | Receives the minimum coordinate on each axis of the tree's overall bounding rectangle. † |
| `max` | `@double` | Receives the maximum coordinate on each axis of the tree's overall bounding rectangle. † |

```c
void rtree_rect ( struct rtree * tr , double * min , double * max )
```

rtree_rect returns the MBR.

**Native result:** `void`.

**Call shape [`rtree_rect`](../geo.lm2#L4288):**

```lm2
geo\rtree\rtree_rect(input_tr input_min input_max)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [rtree.c:801](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=en#line-801)

Source: [rtree.h:101](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L101) · [rtree.h:102](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L102)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: R-tree](https://en.wikipedia.org/wiki/R-tree) · [Repository: rtree: rtree_rect](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L102)


<a id="method-capi_06279c98eef81c4c"></a>
## `rtree_scan`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tr` | `@const_struct_rtree` | Spatial index holding bounding rectangles and their associated application item pointers. † |
| `iter` | `rtree_scan_iter_callback` | Callback receiving each selected rectangle and item; false stops iteration. † |
| `udata` | `@` | Application context passed to the iteration or comparison callback. † |

```c
void rtree_scan ( const struct rtree * tr , bool ( * iter ) ( const double * min , const double * max , const void * data , void * udata ) , void * udata )
```

rtree_scan iterates over every item in the rtree.

Returning false from the iter will stop the scan.

**Native result:** `void`.

**Call shape [`rtree_scan`](../geo.lm2#L4213):**

```lm2
geo\rtree\rtree_scan(input_tr input_iter input_udata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [rtree.c:617](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=en#line-617)

Source: [rtree.h:70](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L70) · [rtree.h:73](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L73)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: R-tree](https://en.wikipedia.org/wiki/R-tree) · [Repository: rtree: rtree_scan](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L73)


<a id="method-capi_56aedb6d5e9b2e25"></a>
## `rtree_search`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tr` | `@const_struct_rtree` | Spatial index holding bounding rectangles and their associated application item pointers. † |
| `min` | `const_double_ptr` | Minimum coordinate on each axis of the item or search rectangle. † |
| `max` | `const_double_ptr` | Maximum coordinate on each axis of the item or search rectangle. † |
| `iter` | `rtree_search_iter_callback` | Callback receiving each selected rectangle and item; false stops iteration. † |
| `udata` | `@` | Application context passed to the iteration or comparison callback. † |

```c
void rtree_search ( const struct rtree * tr , const double * min , const double * max , bool ( * iter ) ( const double * min , const double * max , const void * data , void * udata ) , void * udata )
```

rtree_search searches the rtree and iterates over each item that intersect the provided rectangle.

Returning false from the iter will stop the search.

**Native result:** `void`.

**Call shape [`rtree_search`](../geo.lm2#L4199):**

```lm2
geo\rtree\rtree_search(input_tr input_min input_max input_iter input_udata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [rtree.c:578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=en#line-578)

Source: [rtree.h:62](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L62) · [rtree.h:66](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L66)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: R-tree](https://en.wikipedia.org/wiki/R-tree) · [Repository: rtree: rtree_search](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L66)


<a id="method-capi_28d05c0f42570c11"></a>
## `rtree_set_item_callbacks`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tr` | `@struct_rtree` | Spatial index holding bounding rectangles and their associated application item pointers. † |
| `clone` | `rtree_set_item_callbacks_clone_callback` | Callback copying an item into tree-owned storage and reporting whether the copy succeeded. † |
| `free` | `rtree_set_item_callbacks_free_callback` | Callback releasing an item when the tree no longer retains it. † |

```c
void rtree_set_item_callbacks ( struct rtree * tr , bool ( * clone ) ( const void * item , void * * into , void * udata ) , void ( * free ) ( const void * item , void * udata ) )
```

rtree_set_item_callbacks sets the item clone and free callbacks that will be called internally by the rtree when items are inserted and removed.

These callbacks are optional but may be needed by programs that require
copy-on-write support by using the rtree_clone function.

The clone function should return true if the clone succeeded or false if the
system is out of memory.

**Native result:** `void`.

**Call shape [`rtree_set_item_callbacks`](../geo.lm2#L4303):**

```lm2
geo\rtree\rtree_set_item_callbacks(input_tr input_clone input_free)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [rtree.c:474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=en#line-474)

Source: [rtree.h:30](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L30) · [rtree.h:38](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L38)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: R-tree](https://en.wikipedia.org/wiki/R-tree) · [Repository: rtree: rtree_set_item_callbacks](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L38)


<a id="method-capi_12f5649112263d49"></a>
## `rtree_set_udata`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tr` | `@struct_rtree` | Spatial index holding bounding rectangles and their associated application item pointers. † |
| `udata` | `@` | Application context retained for the tree's item-clone and item-free callbacks. † |

```c
void rtree_set_udata ( struct rtree * tr , void * udata )
```

rtree_set_udata sets the user-defined data.

This should be called once after rtree_new() and is only used for
the item callbacks as defined in rtree_set_item_callbacks().

**Native result:** `void`.

**Call shape [`rtree_set_udata`](../geo.lm2#L4274):**

```lm2
geo\rtree\rtree_set_udata(input_tr input_udata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [rtree.c:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Frtree%2Frtree.c&lang=en#line-131)

Source: [rtree.h:42](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L42) · [rtree.h:46](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L46)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: R-tree](https://en.wikipedia.org/wiki/R-tree) · [Repository: rtree: rtree_set_udata](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L46)
