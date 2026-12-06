# geospatial:rtree — method reference

Pinned source version: `0.6.1`. License: MIT.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

<a id="method-capi_e17f29fd21dfb122"></a>
## `rtree_clone`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tr` | `struct rtree *` | Parameter of the source C declaration. |

```c
struct rtree * rtree_clone ( struct rtree * tr )
```

rtree_clone makes an instant copy of the btree.

This operation uses shadowing / copy-on-write.

**Native result:** `struct rtree *`.

**Call shape:**

```lm2
geo\rtree\rtree_clone(tr := input_tr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [rtree.h:25](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L25) · [rtree.h:28](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L28)


<a id="method-capi_d9aef1298360f406"></a>
## `rtree_count`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tr` | `const struct rtree *` | Parameter of the source C declaration. |

```c
size_t rtree_count ( const struct rtree * tr )
```

rtree_count returns the number of items in the rtree.

**Native result:** `size_t`.

**Call shape:**

```lm2
geo\rtree\rtree_count(tr := input_tr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [rtree.h:77](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L77) · [rtree.h:78](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L78)


<a id="method-capi_7a3095ca44af00de"></a>
## `rtree_delete`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tr` | `struct rtree *` | Parameter of the source C declaration. |
| `min` | `const double *` | Parameter of the source C declaration. |
| `max` | `const double *` | Parameter of the source C declaration. |
| `data` | `const void *` | Parameter of the source C declaration. |

```c
bool rtree_delete ( struct rtree * tr , const double * min , const double * max , const void * data )
```

rtree_delete deletes an item from the rtree.

This searches the tree for an item that is contained within the provided
rectangle, and perform a binary comparison of its data to the provided
data. The first item that is found is deleted.

Returns false if the system is out of memory.

**Native result:** `bool`.

**Call shape:**

```lm2
geo\rtree\rtree_delete(tr := input_tr; min := input_min; max := input_max; data := input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [rtree.h:80](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L80) · [rtree.h:87](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L87)


<a id="method-capi_884a07bfa7f092bb"></a>
## `rtree_delete_with_comparator`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tr` | `struct rtree *` | Parameter of the source C declaration. |
| `min` | `const double *` | Parameter of the source C declaration. |
| `max` | `const double *` | Parameter of the source C declaration. |
| `data` | `const void *` | Parameter of the source C declaration. |
| `compare` | `int ( * ) ( const void * a , const void * b , void * udata )` | Parameter of the source C declaration. |
| `udata` | `void *` | Parameter of the source C declaration. |

```c
bool rtree_delete_with_comparator ( struct rtree * tr , const double * min , const double * max , const void * data , int ( * compare ) ( const void * a , const void * b , void * udata ) , void * udata )
```

rtree_delete_with_comparator deletes an item from the rtree. This searches the tree for an item that is contained within the provided rectangle, and perform a comparison of its data to the provided data using a compare function. The first item that is found is deleted.

Returns false if the system is out of memory.

**Native result:** `bool`.

**Call shape:**

```lm2
geo\rtree\rtree_delete_with_comparator(tr := input_tr; min := input_min; max := input_max; data := input_data; compare := input_compare; udata := input_udata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [rtree.h:89](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L89) · [rtree.h:95](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L95)


<a id="method-capi_249f3d97d609fe05"></a>
## `rtree_free`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tr` | `struct rtree *` | Parameter of the source C declaration. |

```c
void rtree_free ( struct rtree * tr )
```

rtree_free frees an rtree

**Native result:** `void`.

**Call shape:**

```lm2
geo\rtree\rtree_free(tr := input_tr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [rtree.h:22](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L22) · [rtree.h:23](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L23)


<a id="method-capi_4d096ee227d83779"></a>
## `rtree_insert`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tr` | `struct rtree *` | Parameter of the source C declaration. |
| `min` | `const double *` | Parameter of the source C declaration. |
| `max` | `const double *` | Parameter of the source C declaration. |
| `data` | `const void *` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
geo\rtree\rtree_insert(tr := input_tr; min := input_min; max := input_max; data := input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [rtree.h:48](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L48) · [rtree.h:59](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L59)


<a id="method-capi_ccc9036738a89c4a"></a>
## `rtree_new`

### Arguments

No arguments.

```c
struct rtree * rtree_new ( void )
```

rtree_new returns a new rtree

Returns NULL if the system is out of memory.

**Native result:** `struct rtree *`.

**Call shape:**

```lm2
geo\rtree\rtree_new()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [rtree.h:11](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L11) · [rtree.h:14](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L14)


<a id="method-capi_5fe0027fb179e342"></a>
## `rtree_new_with_allocator`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `malloc` | `void * ( * ) ( size_t )` | Parameter of the source C declaration. |
| `free` | `void ( * ) ( void * )` | Parameter of the source C declaration. |

```c
struct rtree * rtree_new_with_allocator ( void * ( * malloc ) ( size_t ) , void ( * free ) ( void * ) )
```

rtree_new returns a new rtree using a custom allocator

Returns NULL if the system is out of memory.

**Native result:** `struct rtree *`.

**Call shape:**

```lm2
geo\rtree\rtree_new_with_allocator(malloc := input_malloc; free := input_free)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [rtree.h:17](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L17) · [rtree.h:20](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L20)


<a id="method-capi_2a90151301899328"></a>
## `rtree_opt_relaxed_atomics`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tr` | `struct rtree *` | Parameter of the source C declaration. |

```c
void rtree_opt_relaxed_atomics ( struct rtree * tr )
```

deprecated

**Native result:** `void`.

**Call shape:**

```lm2
geo\rtree\rtree_opt_relaxed_atomics(tr := input_tr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [rtree.c:808](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.c#L808) · [rtree.h:105](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L105) · [rtree.h:106](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L106)


<a id="method-capi_2c0a805aa5987e82"></a>
## `rtree_rect`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tr` | `struct rtree *` | Parameter of the source C declaration. |
| `min` | `double *` | Parameter of the source C declaration. |
| `max` | `double *` | Parameter of the source C declaration. |

```c
void rtree_rect ( struct rtree * tr , double * min , double * max )
```

rtree_rect returns the MBR.

**Native result:** `void`.

**Call shape:**

```lm2
geo\rtree\rtree_rect(tr := input_tr; min := input_min; max := input_max)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [rtree.h:101](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L101) · [rtree.h:102](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L102)


<a id="method-capi_06279c98eef81c4c"></a>
## `rtree_scan`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tr` | `const struct rtree *` | Parameter of the source C declaration. |
| `iter` | `bool ( * ) ( const double * min , const double * max , const void * data , void * udata )` | Parameter of the source C declaration. |
| `udata` | `void *` | Parameter of the source C declaration. |

```c
void rtree_scan ( const struct rtree * tr , bool ( * iter ) ( const double * min , const double * max , const void * data , void * udata ) , void * udata )
```

rtree_scan iterates over every item in the rtree.

Returning false from the iter will stop the scan.

**Native result:** `void`.

**Call shape:**

```lm2
geo\rtree\rtree_scan(tr := input_tr; iter := input_iter; udata := input_udata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [rtree.h:70](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L70) · [rtree.h:73](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L73)


<a id="method-capi_56aedb6d5e9b2e25"></a>
## `rtree_search`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tr` | `const struct rtree *` | Parameter of the source C declaration. |
| `min` | `const double *` | Parameter of the source C declaration. |
| `max` | `const double *` | Parameter of the source C declaration. |
| `iter` | `bool ( * ) ( const double * min , const double * max , const void * data , void * udata )` | Parameter of the source C declaration. |
| `udata` | `void *` | Parameter of the source C declaration. |

```c
void rtree_search ( const struct rtree * tr , const double * min , const double * max , bool ( * iter ) ( const double * min , const double * max , const void * data , void * udata ) , void * udata )
```

rtree_search searches the rtree and iterates over each item that intersect the provided rectangle.

Returning false from the iter will stop the search.

**Native result:** `void`.

**Call shape:**

```lm2
geo\rtree\rtree_search(tr := input_tr; min := input_min; max := input_max; iter := input_iter; udata := input_udata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [rtree.h:62](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L62) · [rtree.h:66](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L66)


<a id="method-capi_28d05c0f42570c11"></a>
## `rtree_set_item_callbacks`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tr` | `struct rtree *` | Parameter of the source C declaration. |
| `clone` | `bool ( * ) ( const void * item , void * * into , void * udata )` | Parameter of the source C declaration. |
| `free` | `void ( * ) ( const void * item , void * udata )` | Parameter of the source C declaration. |

```c
void rtree_set_item_callbacks ( struct rtree * tr , bool ( * clone ) ( const void * item , void * * into , void * udata ) , void ( * free ) ( const void * item , void * udata ) )
```

rtree_set_item_callbacks sets the item clone and free callbacks that will be called internally by the rtree when items are inserted and removed.

These callbacks are optional but may be needed by programs that require
copy-on-write support by using the rtree_clone function.

The clone function should return true if the clone succeeded or false if the
system is out of memory.

**Native result:** `void`.

**Call shape:**

```lm2
geo\rtree\rtree_set_item_callbacks(tr := input_tr; clone := input_clone; free := input_free)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [rtree.h:30](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L30) · [rtree.h:38](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L38)


<a id="method-capi_12f5649112263d49"></a>
## `rtree_set_udata`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tr` | `struct rtree *` | Parameter of the source C declaration. |
| `udata` | `void *` | Parameter of the source C declaration. |

```c
void rtree_set_udata ( struct rtree * tr , void * udata )
```

rtree_set_udata sets the user-defined data.

This should be called once after rtree_new() and is only used for
the item callbacks as defined in rtree_set_item_callbacks().

**Native result:** `void`.

**Call shape:**

```lm2
geo\rtree\rtree_set_udata(tr := input_tr; udata := input_udata)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [rtree.h:42](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L42) · [rtree.h:46](https://github.com/tidwall/rtree.c/blob/eebc774929f89fd5f4095f7c8835a87f2d2fb73f/rtree.h#L46)
