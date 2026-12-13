# base:decnumber — method reference

Pinned source version: `3.68`. License: ICU License (ICU 1.8.1 and later).

<a id="example"></a>
## LMX example · `decContextTestSavedStatus`

Bits 0 and 2 are set in a saved decimal status word, giving the value 5. Mask 1 selects just the low bit.

```lm2
SavedFlag:
    return: uint32_t
    run:
        uint32_t: status := 5
        uint32_t: mask := 1
        return: number\decimal\decnumber\decContextTestSavedStatus(status mask)
```

The result is 1 because that flag is set. Mask 4 would check the other set bit.

[`decContextTestSavedStatus`](#method-capi_29b390a260c00729)

## Practical examples

- [An exact sum of decimal prices](#scenario-more_science_decimal_invoice)

## Function examples

[`decContextTestEndian`](#worked-capi_ccd6f7c45cce979e) · [`decContextTestStatus`](#worked-capi_fe75137035c1e9cb) · [`decDoubleCanonical`](#worked-capi_2eca16938b6c5ecc) · [`decDoubleClass`](#worked-capi_ac31d07fe619328e)

[`decDoubleOr`](#worked-capi_be3fc3537f6277f1) · [`decDoubleVersion`](#worked-capi_4f60a11ef1901a7d) · [`decDoubleZero`](#worked-capi_c75196c69b78055a) · [`decNumberClass`](#worked-capi_975d5892d3a7c2ba)

[`decNumberReduce`](#worked-capi_15cb34d884e11f88) · [`decNumberTrim`](#worked-capi_b489eb12714725c3) · [`decNumberZero`](#worked-capi_77e9bdf974669374) · [`decQuadCanonical`](#worked-capi_15e59e89f85bcd92)

[`decQuadClass`](#worked-capi_7c6b18ee2f4851bf) · [`decQuadOr`](#worked-capi_6c0bc4e5740f232e) · [`decQuadVersion`](#worked-capi_711a0c6df7239916) · [`decQuadZero`](#worked-capi_eff61ca56b0e4818)

[`decSingleVersion`](#worked-capi_d3220ab9fa421e28) · [`decSingleZero`](#worked-capi_db5a651b988da88e) · [`decimal128ToNumber`](#worked-capi_91a0d1217b142049) · [`decimal32Canonical`](#worked-capi_541414a139afa667)

[`decimal32IsCanonical`](#worked-capi_6a5b88abb3794986) · [`decimal32ToNumber`](#worked-capi_8efa091a8ee2e453) · [`decimal64ToNumber`](#worked-capi_2a15a16da9f5038a)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_e168a2c7676bcdcf"></a>
## `decContextClearStatus`

decContext routines

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decContext` | Decimal arithmetic context carrying precision, exponent limits, rounding mode, trap mask and accumulated condition flags. † |
| `arg2` | `uint32_t` | Bit mask selecting the decimal condition flags to clear. † |

**LMX result type:** `@decContext`.

```c
extern decContext * decContextClearStatus ( decContext * , uint32_t )
```

**Native result:** `decContext *`.

**Call shape [`decContextClearStatus`](../number.lm2#L4374):**

```lm2
number\decimal\decnumber\decContextClearStatus(input_arg1 input_arg2)
```

**C implementation:** [decContext.c:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-54)

Source: [decContext.h:236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.h&lang=en#line-236) · [LMX adapter: number.lm2:4365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4365) · [decContext.h:237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.h&lang=en#line-237) · [LMX adapter: number.lm2:4365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4365) · [decContext.c:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-54) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:4365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4365)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_b25d302a4f4d2d32"></a>
## `decContextDefault`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decContext` | Destination arithmetic context initialized with the selected standard defaults. † |
| `arg2` | `int32_t` | Default context family: DEC_INIT_BASE or DEC_INIT_DECIMAL32, DEC_INIT_DECIMAL64, DEC_INIT_DECIMAL128. † |

**LMX result type:** `@decContext`.

```c
extern decContext * decContextDefault ( decContext * , int32_t )
```

**Native result:** `decContext *`.

**Call shape [`decContextDefault`](../number.lm2#L4360):**

```lm2
number\decimal\decnumber\decContextDefault(input_arg1 input_arg2)
```

**C implementation:** [decContext.c:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-72)

Source: [decContext.h:238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.h&lang=en#line-238) · [LMX adapter: number.lm2:4352](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4352) · [decContext.c:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-72) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:4352](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4352)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_d5e2cb9251bf7022"></a>
## `decContextGetRounding`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decContext` | is the context structure to be queried |

**LMX result type:** `enum_rounding`.

```c
extern enum rounding decContextGetRounding ( decContext * )
```

**Native result:** `enum rounding`.

**Call shape [`decContextGetRounding`](../number.lm2#L6461):**

```lm2
number\decimal\decnumber\decContextGetRounding(input_arg1)
```

**C implementation:** [decContext.c:137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-137)

Source: [decContext.h:239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.h&lang=en#line-239) · [LMX adapter: number.lm2:6456](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6456) · [decContext.c:132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-132)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_674e4e21cf941e37"></a>
## `decContextGetStatus`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decContext` | is the context structure to be queried |

**LMX result type:** `uint32_t`.

```c
extern uint32_t decContextGetStatus ( decContext * )
```

**Native result:** `uint32_t`.

**Call shape [`decContextGetStatus`](../number.lm2#L6470):**

```lm2
number\decimal\decnumber\decContextGetStatus(input_arg1)
```

**C implementation:** [decContext.c:149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-149)

Source: [decContext.h:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.h&lang=en#line-240) · [LMX adapter: number.lm2:6465](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6465) · [decContext.c:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-144)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_59fc33ed9502cdf6"></a>
## `decContextRestoreStatus`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decContext` | Decimal arithmetic context carrying precision, exponent limits, rounding mode, trap mask and accumulated condition flags. † |
| `arg2` | `uint32_t` | Saved condition bits supplying replacement values for the positions selected by mask. † |
| `arg3` | `uint32_t` | Bit mask selecting the decimal condition flags to replace from newstatus. † |

**LMX result type:** `@decContext`.

```c
extern decContext * decContextRestoreStatus ( decContext * , uint32_t , uint32_t )
```

**Native result:** `decContext *`.

**Call shape [`decContextRestoreStatus`](../number.lm2#L4424):**

```lm2
number\decimal\decnumber\decContextRestoreStatus(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [decContext.c:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-165)

Source: [decContext.h:241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.h&lang=en#line-241) · [LMX adapter: number.lm2:4414](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4414) · [decContext.c:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-165) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:4414](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4414)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_064ff5fc33edb5ac"></a>
## `decContextSaveStatus`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decContext` | Decimal arithmetic context carrying precision, exponent limits, rounding mode, trap mask and accumulated condition flags. † |
| `arg2` | `uint32_t` | Bit mask selecting the decimal condition flags to retain in the returned word. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t decContextSaveStatus ( decContext * , uint32_t )
```

**Native result:** `uint32_t`.

**Call shape [`decContextSaveStatus`](../number.lm2#L4402):**

```lm2
number\decimal\decnumber\decContextSaveStatus(input_arg1 input_arg2)
```

**C implementation:** [decContext.c:182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-182)

Source: [decContext.h:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.h&lang=en#line-242) · [LMX adapter: number.lm2:4394](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4394) · [decContext.c:182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-182) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:4394](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4394)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_6fe45db96b355dd1"></a>
## `decContextSetRounding`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decContext` | is the context structure to be updated |
| `arg2` | `enum_rounding` | is the value which will replace the current mode |

**LMX result type:** `@decContext`.

```c
extern decContext * decContextSetRounding ( decContext * , enum rounding )
```

**Native result:** `decContext *`.

**Call shape [`decContextSetRounding`](../number.lm2#L4347):**

```lm2
number\decimal\decnumber\decContextSetRounding(input_arg1 input_arg2)
```

**C implementation:** [decContext.c:195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-195)

Source: [decContext.h:243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.h&lang=en#line-243) · [LMX adapter: number.lm2:4340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4340) · [decContext.c:189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-189) · [decContext.c:190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-190)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_91c6a5d7ad010199"></a>
## `decContextSetStatus`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decContext` | Decimal arithmetic context carrying precision, exponent limits, rounding mode, trap mask and accumulated condition flags. † |
| `arg2` | `uint32_t` | Decimal condition flags ORed into the context status; the nonquiet variant also raises enabled traps. † |

**LMX result type:** `@decContext`.

```c
extern decContext * decContextSetStatus ( decContext * , uint32_t )
```

**Native result:** `decContext *`.

**Call shape [`decContextSetStatus`](../number.lm2#L4382):**

```lm2
number\decimal\decnumber\decContextSetStatus(input_arg1 input_arg2)
```

**C implementation:** [decContext.c:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-211)

Source: [decContext.h:244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.h&lang=en#line-244) · [LMX adapter: number.lm2:4365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4365) · [decContext.c:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-211) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:4365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4365)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_a5387950c4e0e44a"></a>
## `decContextSetStatusFromString`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decContext` | is the context structure to be updated |
| `arg2` | `const: @char` | is a string exactly equal to one that might be returned by decContextStatusToString |

**LMX result type:** `@decContext`.

```c
extern decContext * decContextSetStatusFromString ( decContext * , const char * )
```

**Native result:** `decContext *`.

**Call shape [`decContextSetStatusFromString`](../number.lm2#L4329):**

```lm2
number\decimal\decnumber\decContextSetStatusFromString(input_arg1 input_arg2)
```

**C implementation:** [decContext.c:230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-230)

Source: [decContext.h:245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.h&lang=en#line-245) · [LMX adapter: number.lm2:4322](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4322) · [decContext.c:219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-219) · [decContext.c:220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-220)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_d2bb62770d6c37c6"></a>
## `decContextSetStatusFromStringQuiet`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decContext` | is the context structure to be updated |
| `arg2` | `const: @char` | is a string exactly equal to one that might be returned by decContextStatusToString |

**LMX result type:** `@decContext`.

```c
extern decContext * decContextSetStatusFromStringQuiet ( decContext * , const char * )
```

**Native result:** `decContext *`.

**Call shape [`decContextSetStatusFromStringQuiet`](../number.lm2#L4335):**

```lm2
number\decimal\decnumber\decContextSetStatusFromStringQuiet(input_arg1 input_arg2)
```

**C implementation:** [decContext.c:281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-281)

Source: [decContext.h:246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.h&lang=en#line-246) · [LMX adapter: number.lm2:4322](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4322) · [decContext.c:270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-270) · [decContext.c:271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-271)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_1a94f002b7163f6e"></a>
## `decContextSetStatusQuiet`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decContext` | Decimal arithmetic context carrying precision, exponent limits, rounding mode, trap mask and accumulated condition flags. † |
| `arg2` | `uint32_t` | Decimal condition flags ORed into the context status; the nonquiet variant also raises enabled traps. † |

**LMX result type:** `@decContext`.

```c
extern decContext * decContextSetStatusQuiet ( decContext * , uint32_t )
```

**Native result:** `decContext *`.

**Call shape [`decContextSetStatusQuiet`](../number.lm2#L4390):**

```lm2
number\decimal\decnumber\decContextSetStatusQuiet(input_arg1 input_arg2)
```

**C implementation:** [decContext.c:327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-327)

Source: [decContext.h:247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.h&lang=en#line-247) · [LMX adapter: number.lm2:4365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4365) · [decContext.c:327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-327) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:4365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4365)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_c71bc50fc8d7dca2"></a>
## `decContextStatusToString`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @decContext` | is a context with valid status field |

**LMX result type:** `const: @char`.

```c
extern const char * decContextStatusToString ( const decContext * )
```

**Native result:** `const char *`.

**Call shape [`decContextStatusToString`](../number.lm2#L6139):**

```lm2
number\decimal\decnumber\decContextStatusToString(input_arg1)
```

**C implementation:** [decContext.c:339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-339)

Source: [decContext.h:248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.h&lang=en#line-248) · [LMX adapter: number.lm2:6134](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6134) · [decContext.c:334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-334)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_ccd6f7c45cce979e"></a>
## `decContextTestEndian`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `uint8_t` | Set to 1 to suppress the endianness-mismatch diagnostic; 0 allows it. † |

**LMX result type:** `int32_t`.

```c
extern int32_t decContextTestEndian ( uint8_t )
```

**Native result:** `int32_t`.

**Call shape [`decContextTestEndian`](../number.lm2#L6538):**

```lm2
number\decimal\decnumber\decContextTestEndian(input_arg1)
```

<a id="worked-capi_ccd6f7c45cce979e"></a>
**LMX example · `decContextTestEndian`**

Compare the result of `decContextTestEndian` with a reference value `expected` of the same type.

```lm2
int32_t: observed := number\decimal\decnumber\decContextTestEndian(inputUint8T1)
int: matches := observed = expected
```

The call runs once. On a mismatch both the actual and expected values remain available.

**C implementation:** [decContext.c:377](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-377)

Source: [decContext.h:249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.h&lang=en#line-249) · [LMX adapter: number.lm2:6533](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6533) · [decContext.c:377](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-377) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:6533](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6533)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_29b390a260c00729"></a>
## `decContextTestSavedStatus`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `uint32_t` | Saved decimal condition word whose selected bits are tested. † |
| `arg2` | `uint32_t` | Bit mask selecting the decimal condition flags to test in oldstatus. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t decContextTestSavedStatus ( uint32_t , uint32_t )
```

**Native result:** `uint32_t`.

**Call shape [`decContextTestSavedStatus`](../number.lm2#L6528):**

```lm2
number\decimal\decnumber\decContextTestSavedStatus(input_arg1 input_arg2)
```

**C implementation:** [decContext.c:407](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-407)

Source: [decContext.h:250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.h&lang=en#line-250) · [LMX adapter: number.lm2:6521](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6521) · [decContext.c:407](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-407) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:6521](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6521)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_fe75137035c1e9cb"></a>
## `decContextTestStatus`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decContext` | Decimal arithmetic context carrying precision, exponent limits, rounding mode, trap mask and accumulated condition flags. † |
| `arg2` | `uint32_t` | Bit mask selecting the decimal condition flags to test. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t decContextTestStatus ( decContext * , uint32_t )
```

**Native result:** `uint32_t`.

**Call shape [`decContextTestStatus`](../number.lm2#L4409):**

```lm2
number\decimal\decnumber\decContextTestStatus(input_arg1 input_arg2)
```

<a id="worked-capi_fe75137035c1e9cb"></a>
**LMX example · `decContextTestStatus`**

Compare the result of `decContextTestStatus` with a reference value `expected` of the same type.

```lm2
uint32_t: observed := number\decimal\decnumber\decContextTestStatus(inputDecContext1 inputUint32T2)
int: matches := observed = expected
```

The call runs once. On a mismatch both the actual and expected values remain available.

**C implementation:** [decContext.c:421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-421)

Source: [decContext.h:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.h&lang=en#line-251) · [LMX adapter: number.lm2:4394](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4394) · [decContext.c:421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-421) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:4394](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4394)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_8f521121c6d065f1"></a>
## `decContextZeroStatus`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decContext` | is the context structure to be updated |

**LMX result type:** `@decContext`.

```c
extern decContext * decContextZeroStatus ( decContext * )
```

**Native result:** `decContext *`.

**Call shape [`decContextZeroStatus`](../number.lm2#L6452):**

```lm2
number\decimal\decnumber\decContextZeroStatus(input_arg1)
```

**C implementation:** [decContext.c:433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-433)

Source: [decContext.h:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.h&lang=en#line-252) · [LMX adapter: number.lm2:6447](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6447) · [decContext.c:428](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecContext.c&lang=en#line-428)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_884790423f84e797"></a>
## `decDoubleAbs`

Computational (result is a decDouble)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decDouble` | gets the canonicalized df with sign 0 |
| `arg2` | `const: @decDouble` | is the decFloat to abs |
| `arg3` | `@decContext` | is the context |

**LMX result type:** `@decDouble`.

```c
extern decDouble * decDoubleAbs ( decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Call shape [`decDoubleAbs`](../number.lm2#L4787):**

```lm2
number\decimal\decnumber\decDoubleAbs(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [decBasic.c:1069 (decFloatAbs)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1069)

Source: [decDouble.h:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-82) · [LMX adapter: number.lm2:4777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4777) · [decDouble.h:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-83) · [LMX adapter: number.lm2:4777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4777) · [decBasic.c:1058](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1058) · [decDouble.c:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=en#line-69) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:4777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4777) · [decBasic.c:1059](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1059) · [decBasic.c:1060](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1060)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_36a4f31cea9c97bd"></a>
## `decDoubleAdd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decDouble` | Destination decimal object receiving the rounded sum of dfl and dfr. † |
| `arg2` | `const: @decDouble` | Left (dfl) or right (dfr) decimal addend. † |
| `arg3` | `const: @decDouble` | Left (dfl) or right (dfr) decimal addend. † |
| `arg4` | `@decContext` | Arithmetic context supplying rounding/format limits and receiving decimal condition flags from this operation. † |

**LMX result type:** `@decDouble`.

```c
extern decDouble * decDoubleAdd ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Call shape [`decDoubleAdd`](../number.lm2#L4608):**

```lm2
number\decimal\decnumber\decDoubleAdd(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [decBasic.c:1102 (decFloatAdd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1102)

Source: [decDouble.h:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-84) · [LMX adapter: number.lm2:4596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4596) · [decBasic.c:1102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1102) · [decDouble.c:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=en#line-72) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:4596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4596)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)

<a id="scenario-more_science_decimal_invoice"></a>
**An exact sum of decimal prices**

Add prices 0.10 and 0.20 in the decDouble decimal format. The context supplies precision and rounding rules.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/extensions/base_decnumber.lm2"

DecimalInvoice:
    return: int
    run:
        number\decimal\decnumber\decContext: ctx
        number\decimal\decnumber\decDouble: a
        number\decimal\decnumber\decDouble: b
        number\decimal\decnumber\decDouble: total
        [25]char: text
        number\decimal\decContextDefault(@ctx DecNumberNative\decimal64Context())
        number\decimal\decDoubleFromString(@a "0.10" @ctx)
        number\decimal\decDoubleFromString(@b "0.20" @ctx)
        number\decimal\decDoubleAdd(@total @a @b @ctx)
        number\decimal\decDoubleToString(@total @text[0])
        Standard\assert(Standard\strcmp(@text[0] "0.30") = 0)
        Standard\assert(ctx\status = 0)
        Standard\puts("decimal total = 0.30")
        return: 0
```

The result is the string 0.30, without binary representation error for tenths; the context flags confirm an exact calculation.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_decimal_invoice.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_decimal_invoice.lm3&lang=en&ref=main#line-1)


<a id="method-capi_357b00c9585bd4e7"></a>
## `decDoubleAnd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decDouble` | gets the result of ANDing dfl and dfr |
| `arg2` | `const: @decDouble` | is the first decFloat (lhs) |
| `arg3` | `const: @decDouble` | is the second decFloat (rhs) |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decDouble`.

```c
extern decDouble * decDoubleAnd ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Call shape [`decDoubleAnd`](../number.lm2#L4616):**

```lm2
number\decimal\decnumber\decDoubleAnd(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [decBasic.c:1582 (decFloatAnd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1582)

Source: [decDouble.h:85](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-85) · [LMX adapter: number.lm2:4596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4596) · [decBasic.c:1573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1573) · [decDouble.c:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=en#line-73) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:4596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4596) · [decBasic.c:1574](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1574) · [decBasic.c:1575](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1575) · [decBasic.c:1576](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1576)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_2eca16938b6c5ecc"></a>
## `decDoubleCanonical`

Copies

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decDouble` | gets the canonicalized df |
| `arg2` | `const: @decDouble` | is the decFloat to copy and make canonical |

**LMX result type:** `@decDouble`.

```c
extern decDouble * decDoubleCanonical ( decDouble * , const decDouble * )
```

**Native result:** `decDouble *`.

**Call shape [`decDoubleCanonical`](../number.lm2#L4527):**

```lm2
number\decimal\decnumber\decDoubleCanonical(input_arg1 input_arg2)
```

<a id="worked-capi_2eca16938b6c5ecc"></a>
**LMX example · `decDoubleCanonical`**

Save the address returned by `decDoubleCanonical` and check it before accessing the data.

```lm2
@number\decimal\decnumber\decDouble: address := number\decimal\decnumber\decDoubleCanonical(inputDecDouble1 inputDecDouble2)
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

**C implementation:** [decBasic.c:1611 (decFloatCanonical)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1611)

Source: [decDouble.h:120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-120) · [LMX adapter: number.lm2:4519](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4519) · [decDouble.h:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-121) · [LMX adapter: number.lm2:4519](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4519) · [decBasic.c:1605](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1605) · [decDouble.c:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=en#line-107) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:4519](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4519) · [decBasic.c:1606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1606)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_ac31d07fe619328e"></a>
## `decDoubleClass`

Non-computational

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @decDouble` | is the decFloat to test |

**LMX result type:** `enum_decClass`.

```c
extern enum decClass decDoubleClass ( const decDouble * )
```

**Native result:** `enum decClass`.

**Call shape [`decDoubleClass`](../number.lm2#L6170):**

```lm2
number\decimal\decnumber\decDoubleClass(input_arg1)
```

<a id="worked-capi_ac31d07fe619328e"></a>
**LMX example · `decDoubleClass`**

Collect the inputs of `decDoubleClass` in one method description.

```lm2
ReadDecDoubleClass:
    const: @number\decimal\decnumber\decDouble: inputDecDouble1
    return: number\decimal\decnumber\enum_decClass
    run:
        return: number\decimal\decnumber\decDoubleClass(inputDecDouble1)
```

Calling `run` yields a `enum_decClass` value that another method of the same input type can receive.

**C implementation:** [decBasic.c:1621 (decFloatClass)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1621)

Source: [decDouble.h:127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-127) · [LMX adapter: number.lm2:6164](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6164) · [decDouble.h:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-128) · [LMX adapter: number.lm2:6164](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6164) · [decBasic.c:1618](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1618) · [decDouble.c:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=en#line-114) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:6164](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6164)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_58a8fdece990688d"></a>
## `decDoubleClassString`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @decDouble` | is the decFloat to test |

**LMX result type:** `const: @char`.

```c
extern const char * decDoubleClassString ( const decDouble * )
```

**Native result:** `const char *`.

**Call shape [`decDoubleClassString`](../number.lm2#L6160):**

```lm2
number\decimal\decnumber\decDoubleClassString(input_arg1)
```

**C implementation:** [decBasic.c:1653 (decFloatClassString)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1653)

Source: [decDouble.h:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-129) · [LMX adapter: number.lm2:6155](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6155) · [decBasic.c:1650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1650) · [decDouble.c:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=en#line-117) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:6155](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6155)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_e80856618a2dc53b"></a>
## `decDoubleCompare`

Comparisons

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decDouble` | gets the result of comparing dfl and dfr |
| `arg2` | `const: @decDouble` | is the first decFloat (lhs) |
| `arg3` | `const: @decDouble` | is the second decFloat (rhs) |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decDouble`.

```c
extern decDouble * decDoubleCompare ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Call shape [`decDoubleCompare`](../number.lm2#L4625):**

```lm2
number\decimal\decnumber\decDoubleCompare(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [decBasic.c:1677 (decFloatCompare)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1677)

Source: [decDouble.h:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-114) · [LMX adapter: number.lm2:4596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4596) · [decDouble.h:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-115) · [LMX adapter: number.lm2:4596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4596) · [decBasic.c:1671](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1671) · [decDouble.c:101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=en#line-101) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:4596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4596) · [decBasic.c:1672](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1672) · [decBasic.c:1673](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1673) · [decBasic.c:1674](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1674)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_e4a024fb58323a1a"></a>
## `decDoubleCompareSignal`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decDouble` | gets the result of comparing dfl and dfr |
| `arg2` | `const: @decDouble` | is the first decFloat (lhs) |
| `arg3` | `const: @decDouble` | is the second decFloat (rhs) |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decDouble`.

```c
extern decDouble * decDoubleCompareSignal ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Call shape [`decDoubleCompareSignal`](../number.lm2#L4633):**

```lm2
number\decimal\decnumber\decDoubleCompareSignal(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [decBasic.c:1701 (decFloatCompareSignal)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1701)

Source: [decDouble.h:116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-116) · [LMX adapter: number.lm2:4596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4596) · [decBasic.c:1695](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1695) · [decDouble.c:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=en#line-104) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:4596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4596) · [decBasic.c:1696](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1696) · [decBasic.c:1697](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1697) · [decBasic.c:1698](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1698)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_df373fc79bf7b89b"></a>
## `decDoubleCompareTotal`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decDouble` | gets the result of comparing dfl and dfr |
| `arg2` | `const: @decDouble` | is the first decFloat (lhs) |
| `arg3` | `const: @decDouble` | is the second decFloat (rhs) |

**LMX result type:** `@decDouble`.

```c
extern decDouble * decDoubleCompareTotal ( decDouble * , const decDouble * , const decDouble * )
```

**Native result:** `decDouble *`.

**Call shape [`decDoubleCompareTotal`](../number.lm2#L4559):**

```lm2
number\decimal\decnumber\decDoubleCompareTotal(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [decBasic.c:1727 (decFloatCompareTotal)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1727)

Source: [decDouble.h:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-117) · [LMX adapter: number.lm2:4550](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4550) · [decBasic.c:1722](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1722) · [decDouble.c:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=en#line-105) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:4550](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4550) · [decBasic.c:1723](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1723) · [decBasic.c:1724](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1724)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_43585de139fb4697"></a>
## `decDoubleCompareTotalMag`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decDouble` | gets the result of comparing abs(dfl) and abs(dfr) |
| `arg2` | `const: @decDouble` | is the first decFloat (lhs) |
| `arg3` | `const: @decDouble` | is the second decFloat (rhs) |

**LMX result type:** `@decDouble`.

```c
extern decDouble * decDoubleCompareTotalMag ( decDouble * , const decDouble * , const decDouble * )
```

**Native result:** `decDouble *`.

**Call shape [`decDoubleCompareTotalMag`](../number.lm2#L4566):**

```lm2
number\decimal\decnumber\decDoubleCompareTotalMag(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [decBasic.c:1793 (decFloatCompareTotalMag)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1793)

Source: [decDouble.h:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-118) · [LMX adapter: number.lm2:4550](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4550) · [decBasic.c:1788](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1788) · [decDouble.c:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=en#line-106) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:4550](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4550) · [decBasic.c:1789](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1789) · [decBasic.c:1790](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1790)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_62b186fcc3abcae4"></a>
## `decDoubleCopy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decDouble` | gets the copy of dfl |
| `arg2` | `const: @decDouble` | is the decFloat to copy |

**LMX result type:** `@decDouble`.

```c
extern decDouble * decDoubleCopy ( decDouble * , const decDouble * )
```

**Native result:** `decDouble *`.

**Call shape [`decDoubleCopy`](../number.lm2#L4533):**

```lm2
number\decimal\decnumber\decDoubleCopy(input_arg1 input_arg2)
```

**C implementation:** [decBasic.c:1817 (decFloatCopy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1817)

Source: [decDouble.h:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-122) · [LMX adapter: number.lm2:4519](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4519) · [decBasic.c:1811](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1811) · [decDouble.c:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=en#line-110) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:4519](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4519) · [decBasic.c:1812](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1812)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_29bc7fb87f8142ad"></a>
## `decDoubleCopyAbs`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decDouble` | gets the copy of dfl with sign bit 0 |
| `arg2` | `const: @decDouble` | is the decFloat to copy |

**LMX result type:** `@decDouble`.

```c
extern decDouble * decDoubleCopyAbs ( decDouble * , const decDouble * )
```

**Native result:** `decDouble *`.

**Call shape [`decDoubleCopyAbs`](../number.lm2#L4539):**

```lm2
number\decimal\decnumber\decDoubleCopyAbs(input_arg1 input_arg2)
```

**C implementation:** [decBasic.c:1831 (decFloatCopyAbs)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1831)

Source: [decDouble.h:123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-123) · [LMX adapter: number.lm2:4519](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4519) · [decBasic.c:1825](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1825) · [decDouble.c:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=en#line-111) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:4519](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4519) · [decBasic.c:1826](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1826)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_7bf8ed02a46de527"></a>
## `decDoubleCopyNegate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decDouble` | gets the copy of dfl with sign bit inverted |
| `arg2` | `const: @decDouble` | is the decFloat to copy |

**LMX result type:** `@decDouble`.

```c
extern decDouble * decDoubleCopyNegate ( decDouble * , const decDouble * )
```

**Native result:** `decDouble *`.

**Call shape [`decDoubleCopyNegate`](../number.lm2#L4545):**

```lm2
number\decimal\decnumber\decDoubleCopyNegate(input_arg1 input_arg2)
```

**C implementation:** [decBasic.c:1846 (decFloatCopyNegate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1846)

Source: [decDouble.h:124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-124) · [LMX adapter: number.lm2:4519](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4519) · [decBasic.c:1840](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1840) · [decDouble.c:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=en#line-112) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:4519](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4519) · [decBasic.c:1841](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1841)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_0506323f97833766"></a>
## `decDoubleCopySign`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decDouble` | gets the result of copying dfl with the sign of dfr |
| `arg2` | `const: @decDouble` | is the first decFloat (lhs) |
| `arg3` | `const: @decDouble` | is the second decFloat (rhs) |

**LMX result type:** `@decDouble`.

```c
extern decDouble * decDoubleCopySign ( decDouble * , const decDouble * , const decDouble * )
```

**Native result:** `decDouble *`.

**Call shape [`decDoubleCopySign`](../number.lm2#L4573):**

```lm2
number\decimal\decnumber\decDoubleCopySign(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [decBasic.c:1862 (decFloatCopySign)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1862)

Source: [decDouble.h:125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-125) · [LMX adapter: number.lm2:4550](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4550) · [decBasic.c:1855](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1855) · [decDouble.c:113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=en#line-113) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:4550](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4550) · [decBasic.c:1856](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1856) · [decBasic.c:1857](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1857)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_7d69e9d849e87b9c"></a>
## `decDoubleDigits`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @decDouble` | Decimal value whose coefficient digit count is returned. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t decDoubleDigits ( const decDouble * )
```

**Native result:** `uint32_t`.

**Call shape [`decDoubleDigits`](../number.lm2#L6188):**

```lm2
number\decimal\decnumber\decDoubleDigits(input_arg1)
```

**C implementation:** [decBasic.c:1891 (decFloatDigits)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1891)

Source: [decDouble.h:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-130) · [LMX adapter: number.lm2:6183](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6183) · [decBasic.c:1891](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1891)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_0f4ddd7d78ce7947"></a>
## `decDoubleDivide`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decDouble` | gets the result of dividing dfl by dfr: |
| `arg2` | `const: @decDouble` | is the first decFloat (lhs) |
| `arg3` | `const: @decDouble` | is the second decFloat (rhs) |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decDouble`.

```c
extern decDouble * decDoubleDivide ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Call shape [`decDoubleDivide`](../number.lm2#L4641):**

```lm2
number\decimal\decnumber\decDoubleDivide(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [decBasic.c:1963 (decFloatDivide)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1963)

Source: [decDouble.h:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-86) · [LMX adapter: number.lm2:4596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4596) · [decBasic.c:1955](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1955) · [decDouble.c:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=en#line-74) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:4596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4596) · [decBasic.c:1956](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1956) · [decBasic.c:1957](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1957) · [decBasic.c:1958](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1958)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_5db588c0dbc6f3d9"></a>
## `decDoubleDivideInteger`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decDouble` | gets the result of dividing dfl by dfr: |
| `arg2` | `const: @decDouble` | is the first decFloat (lhs) |
| `arg3` | `const: @decDouble` | is the second decFloat (rhs) |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decDouble`.

```c
extern decDouble * decDoubleDivideInteger ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Call shape [`decDoubleDivideInteger`](../number.lm2#L4649):**

```lm2
number\decimal\decnumber\decDoubleDivideInteger(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [decBasic.c:1979 (decFloatDivideInteger)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1979)

Source: [decDouble.h:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-87) · [LMX adapter: number.lm2:4596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4596) · [decBasic.c:1972](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1972) · [decDouble.c:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=en#line-75) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:4596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4596) · [decBasic.c:1973](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1973) · [decBasic.c:1974](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1974) · [decBasic.c:1975](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1975)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_12b474623e05e9f9"></a>
## `decDoubleFMA`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decDouble` | gets the result of (dfl*dfr)+dff with a single rounding |
| `arg2` | `const: @decDouble` | is the first decFloat (lhs) |
| `arg3` | `const: @decDouble` | is the second decFloat (rhs) |
| `arg4` | `const: @decDouble` | is the final decFloat (fhs) |
| `arg5` | `@decContext` | is the context |

**LMX result type:** `@decDouble`.

```c
extern decDouble * decDoubleFMA ( decDouble * , const decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Call shape [`decDoubleFMA`](../number.lm2#L4591):**

```lm2
number\decimal\decnumber\decDoubleFMA(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
```

**C implementation:** [decBasic.c:1996 (decFloatFMA)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1996)

Source: [decDouble.h:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-88) · [LMX adapter: number.lm2:4578](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4578) · [decBasic.c:1988](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1988) · [decDouble.c:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=en#line-76) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:4578](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4578) · [decBasic.c:1989](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1989) · [decBasic.c:1990](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1990) · [decBasic.c:1991](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1991) · [decBasic.c:1992](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1992)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_524743201b16b06f"></a>
## `decDoubleFromBCD`

Utilities and conversions, extractors, etc.)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decDouble` | is the target decFloat |
| `arg2` | `int32_t` | is the in-range unbiased exponent, q, or a special value in the form returned by decFloatGetExponent |
| `arg3` | `const: @uint8_t` | holds DECPMAX digits to set the coefficient from, one digit in each byte (BCD8 encoding); the first (MSD) is ignored if df is a NaN; all are ignored if df is infinite. All bytes must be in 0-9; results are undefined otherwise. |
| `arg4` | `int32_t` | is DECFLOAT_Sign to set the sign bit, 0 otherwise |

**LMX result type:** `@decDouble`.

```c
extern decDouble * decDoubleFromBCD ( decDouble * , int32_t , const uint8_t * , int32_t )
```

**Native result:** `decDouble *`.

**Call shape [`decDoubleFromBCD`](../number.lm2#L4514):**

```lm2
number\decimal\decnumber\decDoubleFromBCD(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [decCommon.c:577 (decFloatFromBCD)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-577)

Source: [decDouble.h:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-58) · [LMX adapter: number.lm2:4499](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4499) · [decDouble.h:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-59) · [LMX adapter: number.lm2:4499](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4499) · [decCommon.c:565](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-565) · [decDouble.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=en#line-45) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:4499](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4499) · [decCommon.c:566](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-566) · [decCommon.c:568](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-568) · [decCommon.c:572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-572)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_36cf41fa25818e0f"></a>
## `decDoubleFromInt32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decDouble` | Destination decimal object receiving the supplied native integer exactly. † |
| `arg2` | `int32_t` | Signed or unsigned 32-bit integer to convert to a decimal value. † |

**LMX result type:** `@decDouble`.

```c
extern decDouble * decDoubleFromInt32 ( decDouble * , int32_t )
```

**Native result:** `decDouble *`.

**Call shape [`decDoubleFromInt32`](../number.lm2#L4466):**

```lm2
number\decimal\decnumber\decDoubleFromInt32(input_arg1 input_arg2)
```

**C implementation:** [decBasic.c:2274 (decFloatFromInt32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2274)

Source: [decDouble.h:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-60) · [LMX adapter: number.lm2:4459](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4459) · [decBasic.c:2274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2274) · [decDouble.c:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=en#line-48) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:4459](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4459)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_af51c4a249ca3684"></a>
## `decDoubleFromPacked`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decDouble` | is the target decFloat |
| `arg2` | `int32_t` | is the in-range unbiased exponent, q, or a special value in the form returned by decFloatGetExponent |
| `arg3` | `const: @uint8_t` | holds DECPMAX packed decimal digits plus a sign nibble (all 6 codes are OK); the first (MSD) is ignored if df is a NaN and all except sign are ignored if df is infinite. For DOUBLE and QUAD the first (pad) nibble is also ignored in all cases. All coefficient nibbles must be in 0-9 and sign in A-F; results are undefined otherwise. |

**LMX result type:** `@decDouble`.

```c
extern decDouble * decDoubleFromPacked ( decDouble * , int32_t , const uint8_t * )
```

**Native result:** `decDouble *`.

**Call shape [`decDoubleFromPacked`](../number.lm2#L4484):**

```lm2
number\decimal\decnumber\decDoubleFromPacked(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [decCommon.c:664 (decFloatFromPacked)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-664)

Source: [decDouble.h:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-61) · [LMX adapter: number.lm2:4471](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4471) · [decCommon.c:651](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-651) · [decDouble.c:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=en#line-49) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:4471](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4471) · [decCommon.c:652](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-652) · [decCommon.c:654](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-654)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_26f5079771c4c267"></a>
## `decDoubleFromPackedChecked`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decDouble` | is the target decFloat |
| `arg2` | `int32_t` | is the in-range unbiased exponent, q, or a special value in the form returned by decFloatGetExponent |
| `arg3` | `const: @uint8_t` | holds DECPMAX packed decimal digits plus a sign nibble (all 6 codes are OK); the first (MSD) must be 0 if df is a NaN and all digits must be 0 if df is infinite. For DOUBLE and QUAD the first (pad) nibble must be 0. All coefficient nibbles must be in 0-9 and sign in A-F. |

**LMX result type:** `@decDouble`.

```c
extern decDouble * decDoubleFromPackedChecked ( decDouble * , int32_t , const uint8_t * )
```

**Native result:** `decDouble *`.

**Call shape [`decDoubleFromPackedChecked`](../number.lm2#L4494):**

```lm2
number\decimal\decnumber\decDoubleFromPackedChecked(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [decCommon.c:708 (decFloatFromPackedChecked)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-708)

Source: [decDouble.h:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-62) · [LMX adapter: number.lm2:4471](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4471) · [decCommon.c:693](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-693) · [decDouble.c:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=en#line-50) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:4471](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4471) · [decCommon.c:694](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-694) · [decCommon.c:696](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-696)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_d435912bf867284d"></a>
## `decDoubleFromString`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decDouble` | is the decFloat format number which gets the result of the conversion |
| `arg2` | `const: @char` | is the character string which should contain a valid number (which may be a special value), \0-terminated If there are too many significant digits in the coefficient it will be rounded. |
| `arg3` | `@decContext` | is the context |

**LMX result type:** `@decDouble`.

```c
extern decDouble * decDoubleFromString ( decDouble * , const char * , decContext * )
```

**Native result:** `decDouble *`.

**Call shape [`decDoubleFromString`](../number.lm2#L4439):**

```lm2
number\decimal\decnumber\decDoubleFromString(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [decCommon.c:776 (decFloatFromString)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-776)

Source: [decDouble.h:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-63) · [LMX adapter: number.lm2:4429](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4429) · [decCommon.c:757](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-757) · [decDouble.c:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=en#line-51) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:4429](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4429) · [decCommon.c:759](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-759) · [decCommon.c:763](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-763)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_5119b9490698e524"></a>
## `decDoubleFromUInt32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decDouble` | Destination decimal object receiving the supplied native integer exactly. † |
| `arg2` | `uint32_t` | Signed or unsigned 32-bit integer to convert to a decimal value. † |

**LMX result type:** `@decDouble`.

```c
extern decDouble * decDoubleFromUInt32 ( decDouble * , uint32_t )
```

**Native result:** `decDouble *`.

**Call shape [`decDoubleFromUInt32`](../number.lm2#L4902):**

```lm2
number\decimal\decnumber\decDoubleFromUInt32(input_arg1 input_arg2)
```

**C implementation:** [decBasic.c:2309 (decFloatFromUInt32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2309)

Source: [decDouble.h:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-64) · [LMX adapter: number.lm2:4895](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4895) · [decBasic.c:2309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2309) · [decDouble.c:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=en#line-52) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:4895](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4895)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_3616e30f80687432"></a>
## `decDoubleFromWider`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decDouble` | is the decFloat format number which gets the result of the conversion |
| `arg2` | `const: @decQuad` | is the decFloatWider format number which will be narrowed |
| `arg3` | `@decContext` | is the context |

**LMX result type:** `@decDouble`.

```c
extern decDouble * decDoubleFromWider ( decDouble * , const decQuad * , decContext * )
```

**Native result:** `decDouble *`.

**Call shape [`decDoubleFromWider`](../number.lm2#L4876):**

```lm2
number\decimal\decnumber\decDoubleFromWider(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [decCommon.c:1018 (decFloatFromWider)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1018)

Source: [decDouble.h:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-65) · [LMX adapter: number.lm2:4867](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4867) · [decCommon.c:1007](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1007) · [decDouble.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=en#line-53) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:4867](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4867) · [decCommon.c:1009](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1009) · [decCommon.c:1010](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1010)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_8cc4a09f027a89d9"></a>
## `decDoubleGetCoefficient`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @decDouble` | is the decFloat from which to extract the coefficient |
| `arg2` | `@uint8_t` | is where DECPMAX bytes will be written, one BCD digit in each byte (BCD8 encoding); if df is a NaN the first byte will be zero, and if it is infinite they will all be zero |

**LMX result type:** `int32_t`.

```c
extern int32_t decDoubleGetCoefficient ( const decDouble * , uint8_t * )
```

**Native result:** `int32_t`.

**Call shape [`decDoubleGetCoefficient`](../number.lm2#L3950):**

```lm2
number\decimal\decnumber\decDoubleGetCoefficient(input_arg1 input_arg2)
```

**C implementation:** [decCommon.c:1058 (decFloatGetCoefficient)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1058)

Source: [decDouble.h:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-66) · [LMX adapter: number.lm2:3942](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3942) · [decCommon.c:1047](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1047) · [decDouble.c:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=en#line-54) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:3942](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3942) · [decCommon.c:1048](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1048)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_4e3e66e0357ed90f"></a>
## `decDoubleGetExponent`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @decDouble` | is the decFloat from which to extract the exponent |

**LMX result type:** `int32_t`.

```c
extern int32_t decDoubleGetExponent ( const decDouble * )
```

**Native result:** `int32_t`.

**Call shape [`decDoubleGetExponent`](../number.lm2#L6179):**

```lm2
number\decimal\decnumber\decDoubleGetExponent(input_arg1)
```

**C implementation:** [decCommon.c:1078 (decFloatGetExponent)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1078)

Source: [decDouble.h:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-67) · [LMX adapter: number.lm2:6174](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6174) · [decCommon.c:1070](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1070) · [decDouble.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=en#line-55) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:6174](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6174)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_89b6ac35ada267f0"></a>
## `decDoubleInvert`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decDouble` | gets the result of INVERTing df |
| `arg2` | `const: @decDouble` | is the decFloat to invert |
| `arg3` | `@decContext` | is the context |

**LMX result type:** `@decDouble`.

```c
extern decDouble * decDoubleInvert ( decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Call shape [`decDoubleInvert`](../number.lm2#L4794):**

```lm2
number\decimal\decnumber\decDoubleInvert(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [decBasic.c:2339 (decFloatInvert)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2339)

Source: [decDouble.h:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-89) · [LMX adapter: number.lm2:4777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4777) · [decBasic.c:2331](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2331) · [decDouble.c:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=en#line-77) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:4777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4777) · [decBasic.c:2332](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2332) · [decBasic.c:2333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2333)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_4a7f56397e24ee6d"></a>
## `decDoubleIsCanonical`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @decDouble` | Decimal operand tested for canonical encoding. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t decDoubleIsCanonical ( const decDouble * )
```

**Native result:** `uint32_t`.

**Call shape [`decDoubleIsCanonical`](../number.lm2#L6193):**

```lm2
number\decimal\decnumber\decDoubleIsCanonical(input_arg1)
```

**C implementation:** [decBasic.c:2367 (decFloatIsCanonical)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2367)

Source: [decDouble.h:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-131) · [LMX adapter: number.lm2:6183](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6183) · [decBasic.c:2367](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2367) · [decDouble.c:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=en#line-119) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:6183](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6183)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_398a2b6688534158"></a>
## `decDoubleIsFinite`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @decDouble` | Decimal operand tested for finiteness. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t decDoubleIsFinite ( const decDouble * )
```

**Native result:** `uint32_t`.

**Call shape [`decDoubleIsFinite`](../number.lm2#L6198):**

```lm2
number\decimal\decnumber\decDoubleIsFinite(input_arg1)
```

**C implementation:** [decBasic.c:2409 (decFloatIsFinite)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2409)

Source: [decDouble.h:132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-132) · [LMX adapter: number.lm2:6183](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6183) · [decBasic.c:2409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2409) · [decDouble.c:120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=en#line-120) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:6183](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6183)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_1ca5b3ed73203a21"></a>
## `decDoubleIsInfinite`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @decDouble` | Decimal operand tested for infinity. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t decDoubleIsInfinite ( const decDouble * )
```

**Native result:** `uint32_t`.

**Call shape [`decDoubleIsInfinite`](../number.lm2#L6203):**

```lm2
number\decimal\decnumber\decDoubleIsInfinite(input_arg1)
```

**C implementation:** [decBasic.c:2412 (decFloatIsInfinite)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2412)

Source: [decDouble.h:133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-133) · [LMX adapter: number.lm2:6183](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6183) · [decBasic.c:2412](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2412) · [decDouble.c:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=en#line-121) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:6183](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6183)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_5cc161ad10837f8b"></a>
## `decDoubleIsInteger`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @decDouble` | Decimal operand tested for integral numerical value. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t decDoubleIsInteger ( const decDouble * )
```

**Native result:** `uint32_t`.

**Call shape [`decDoubleIsInteger`](../number.lm2#L6208):**

```lm2
number\decimal\decnumber\decDoubleIsInteger(input_arg1)
```

**C implementation:** [decBasic.c:2415 (decFloatIsInteger)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2415)

Source: [decDouble.h:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-134) · [LMX adapter: number.lm2:6183](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6183) · [decBasic.c:2415](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2415) · [decDouble.c:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=en#line-122) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:6183](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6183)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_12a28dbd936a32bc"></a>
## `decDoubleIsLogical`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @decDouble` | Decimal operand tested for nonnegative exponent-zero value containing only coefficient digits 0 and 1. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t decDoubleIsLogical ( const decDouble * )
```

**Native result:** `uint32_t`.

**Call shape [`decDoubleIsLogical`](../number.lm2#L6214):**

```lm2
number\decimal\decnumber\decDoubleIsLogical(input_arg1)
```

**C implementation:** [decBasic.c:2418 (decFloatIsLogical)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2418)

Source: [decDouble.h:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-135) · [LMX adapter: number.lm2:6183](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6183) · [decBasic.c:2418](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2418) · [decDouble.c:123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=en#line-123) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:6183](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6183)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_44a72f80968ce10c"></a>
## `decDoubleIsNaN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @decDouble` | Decimal operand tested for NaN classification. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t decDoubleIsNaN ( const decDouble * )
```

**Native result:** `uint32_t`.

**Call shape [`decDoubleIsNaN`](../number.lm2#L6219):**

```lm2
number\decimal\decnumber\decDoubleIsNaN(input_arg1)
```

**C implementation:** [decBasic.c:2421 (decFloatIsNaN)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2421)

Source: [decDouble.h:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-136) · [LMX adapter: number.lm2:6183](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6183) · [decBasic.c:2421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2421) · [decDouble.c:124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=en#line-124) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:6183](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6183)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_daa6dc5e7999144d"></a>
## `decDoubleIsNegative`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @decDouble` | Decimal operand tested for negative numerical sign. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t decDoubleIsNegative ( const decDouble * )
```

**Native result:** `uint32_t`.

**Call shape [`decDoubleIsNegative`](../number.lm2#L6224):**

```lm2
number\decimal\decnumber\decDoubleIsNegative(input_arg1)
```

**C implementation:** [decBasic.c:2424 (decFloatIsNegative)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2424)

Source: [decDouble.h:137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-137) · [LMX adapter: number.lm2:6183](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6183) · [decBasic.c:2424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2424) · [decDouble.c:125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=en#line-125) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:6183](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6183)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_cc33c931d917a987"></a>
## `decDoubleIsNormal`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @decDouble` | Decimal operand tested for normal finite classification. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t decDoubleIsNormal ( const decDouble * )
```

**Native result:** `uint32_t`.

**Call shape [`decDoubleIsNormal`](../number.lm2#L6229):**

```lm2
number\decimal\decnumber\decDoubleIsNormal(input_arg1)
```

**C implementation:** [decBasic.c:2427 (decFloatIsNormal)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2427)

Source: [decDouble.h:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-138) · [LMX adapter: number.lm2:6183](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6183) · [decBasic.c:2427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2427) · [decDouble.c:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=en#line-126) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:6183](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6183)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_5a56cc3076209d46"></a>
## `decDoubleIsPositive`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @decDouble` | Decimal operand tested for positive numerical sign. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t decDoubleIsPositive ( const decDouble * )
```

**Native result:** `uint32_t`.

**Call shape [`decDoubleIsPositive`](../number.lm2#L6234):**

```lm2
number\decimal\decnumber\decDoubleIsPositive(input_arg1)
```

**C implementation:** [decBasic.c:2436 (decFloatIsPositive)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2436)

Source: [decDouble.h:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-139) · [LMX adapter: number.lm2:6183](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6183) · [decBasic.c:2436](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2436) · [decDouble.c:127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=en#line-127) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:6183](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6183)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_8eaa789ff815b49e"></a>
## `decDoubleIsSignaling`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @decDouble` | Decimal operand tested for signaling NaN classification. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t decDoubleIsSignaling ( const decDouble * )
```

**Native result:** `uint32_t`.

**Call shape [`decDoubleIsSignaling`](../number.lm2#L6239):**

```lm2
number\decimal\decnumber\decDoubleIsSignaling(input_arg1)
```

**C implementation:** [decBasic.c:2439 (decFloatIsSignaling)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2439)

Source: [decDouble.h:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-140) · [LMX adapter: number.lm2:6183](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6183) · [decBasic.c:2439](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2439) · [decDouble.c:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=en#line-128) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:6183](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6183)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_bc4730646dcaa3da"></a>
## `decDoubleIsSignalling`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @decDouble` | Decimal operand tested for signaling NaN classification. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t decDoubleIsSignalling ( const decDouble * )
```

**Native result:** `uint32_t`.

**Call shape [`decDoubleIsSignalling`](../number.lm2#L6244):**

```lm2
number\decimal\decnumber\decDoubleIsSignalling(input_arg1)
```

**C implementation:** [decBasic.c:2442 (decFloatIsSignalling)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2442)

Source: [decDouble.h:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-141) · [LMX adapter: number.lm2:6183](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6183) · [decBasic.c:2442](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2442) · [decDouble.c:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=en#line-129) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:6183](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6183)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_df97131449046316"></a>
## `decDoubleIsSigned`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @decDouble` | Decimal operand tested for set sign bit, including signed zero or NaN. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t decDoubleIsSigned ( const decDouble * )
```

**Native result:** `uint32_t`.

**Call shape [`decDoubleIsSigned`](../number.lm2#L6249):**

```lm2
number\decimal\decnumber\decDoubleIsSigned(input_arg1)
```

**C implementation:** [decBasic.c:2445 (decFloatIsSigned)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2445)

Source: [decDouble.h:142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-142) · [LMX adapter: number.lm2:6183](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6183) · [decBasic.c:2445](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2445) · [decDouble.c:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=en#line-130) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:6183](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6183)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_7d1b531edc0266d5"></a>
## `decDoubleIsSubnormal`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @decDouble` | Decimal operand tested for subnormal classification. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t decDoubleIsSubnormal ( const decDouble * )
```

**Native result:** `uint32_t`.

**Call shape [`decDoubleIsSubnormal`](../number.lm2#L6254):**

```lm2
number\decimal\decnumber\decDoubleIsSubnormal(input_arg1)
```

**C implementation:** [decBasic.c:2448 (decFloatIsSubnormal)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2448)

Source: [decDouble.h:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-143) · [LMX adapter: number.lm2:6183](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6183) · [decBasic.c:2448](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2448) · [decDouble.c:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=en#line-131) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:6183](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6183)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_7546796e9f90586a"></a>
## `decDoubleIsZero`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @decDouble` | Decimal operand tested for zero numerical value. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t decDoubleIsZero ( const decDouble * )
```

**Native result:** `uint32_t`.

**Call shape [`decDoubleIsZero`](../number.lm2#L6259):**

```lm2
number\decimal\decnumber\decDoubleIsZero(input_arg1)
```

**C implementation:** [decBasic.c:2456 (decFloatIsZero)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2456)

Source: [decDouble.h:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-144) · [LMX adapter: number.lm2:6183](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6183) · [decBasic.c:2456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2456) · [decDouble.c:132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=en#line-132) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:6183](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6183)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_73e65a55969413d8"></a>
## `decDoubleLogB`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decDouble` | gets the adjusted exponent as an integer, or a NaN etc. |
| `arg2` | `const: @decDouble` | is the decFloat to be examined |
| `arg3` | `@decContext` | is the context |

**LMX result type:** `@decDouble`.

```c
extern decDouble * decDoubleLogB ( decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Call shape [`decDoubleLogB`](../number.lm2#L4801):**

```lm2
number\decimal\decnumber\decDoubleLogB(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [decBasic.c:2475 (decFloatLogB)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2475)

Source: [decDouble.h:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-90) · [LMX adapter: number.lm2:4777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4777) · [decBasic.c:2463](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2463) · [decDouble.c:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=en#line-78) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:4777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4777) · [decBasic.c:2464](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2464) · [decBasic.c:2465](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2465)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_2ce065a21db61d3a"></a>
## `decDoubleMax`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decDouble` | gets the chosen decFloat |
| `arg2` | `const: @decDouble` | is the first decFloat (lhs) |
| `arg3` | `const: @decDouble` | is the second decFloat (rhs) |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decDouble`.

```c
extern decDouble * decDoubleMax ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Call shape [`decDoubleMax`](../number.lm2#L4657):**

```lm2
number\decimal\decnumber\decDoubleMax(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [decBasic.c:2519 (decFloatMax)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2519)

Source: [decDouble.h:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-91) · [LMX adapter: number.lm2:4596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4596) · [decBasic.c:2511](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2511) · [decDouble.c:79](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=en#line-79) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:4596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4596) · [decBasic.c:2512](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2512) · [decBasic.c:2513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2513) · [decBasic.c:2514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2514)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_fa1213c6f40e529e"></a>
## `decDoubleMaxMag`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decDouble` | gets the chosen decFloat |
| `arg2` | `const: @decDouble` | is the first decFloat (lhs) |
| `arg3` | `const: @decDouble` | is the second decFloat (rhs) |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decDouble`.

```c
extern decDouble * decDoubleMaxMag ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Call shape [`decDoubleMaxMag`](../number.lm2#L4665):**

```lm2
number\decimal\decnumber\decDoubleMaxMag(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [decBasic.c:2552 (decFloatMaxMag)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2552)

Source: [decDouble.h:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-92) · [LMX adapter: number.lm2:4596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4596) · [decBasic.c:2543](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2543) · [decDouble.c:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=en#line-80) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:4596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4596) · [decBasic.c:2544](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2544) · [decBasic.c:2545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2545) · [decBasic.c:2546](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2546)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_10439ad64401696e"></a>
## `decDoubleMin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decDouble` | gets the chosen decFloat |
| `arg2` | `const: @decDouble` | is the first decFloat (lhs) |
| `arg3` | `const: @decDouble` | is the second decFloat (rhs) |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decDouble`.

```c
extern decDouble * decDoubleMin ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Call shape [`decDoubleMin`](../number.lm2#L4673):**

```lm2
number\decimal\decnumber\decDoubleMin(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [decBasic.c:2578 (decFloatMin)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2578)

Source: [decDouble.h:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-93) · [LMX adapter: number.lm2:4596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4596) · [decBasic.c:2570](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2570) · [decDouble.c:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=en#line-81) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:4596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4596) · [decBasic.c:2571](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2571) · [decBasic.c:2572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2572) · [decBasic.c:2573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2573)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_6b6bfe87e5664498"></a>
## `decDoubleMinMag`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decDouble` | gets the chosen decFloat |
| `arg2` | `const: @decDouble` | is the first decFloat (lhs) |
| `arg3` | `const: @decDouble` | is the second decFloat (rhs) |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decDouble`.

```c
extern decDouble * decDoubleMinMag ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Call shape [`decDoubleMinMag`](../number.lm2#L4681):**

```lm2
number\decimal\decnumber\decDoubleMinMag(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [decBasic.c:2611 (decFloatMinMag)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2611)

Source: [decDouble.h:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-94) · [LMX adapter: number.lm2:4596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4596) · [decBasic.c:2602](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2602) · [decDouble.c:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=en#line-82) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:4596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4596) · [decBasic.c:2603](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2603) · [decBasic.c:2604](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2604) · [decBasic.c:2605](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2605)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_b6b96432816e3d0a"></a>
## `decDoubleMinus`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decDouble` | gets the canonicalized 0-df |
| `arg2` | `const: @decDouble` | is the decFloat to minus |
| `arg3` | `@decContext` | is the context |

**LMX result type:** `@decDouble`.

```c
extern decDouble * decDoubleMinus ( decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Call shape [`decDoubleMinus`](../number.lm2#L4808):**

```lm2
number\decimal\decnumber\decDoubleMinus(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [decBasic.c:2640 (decFloatMinus)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2640)

Source: [decDouble.h:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-95) · [LMX adapter: number.lm2:4777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4777) · [decBasic.c:2629](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2629) · [decDouble.c:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=en#line-83) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:4777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4777) · [decBasic.c:2630](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2630) · [decBasic.c:2631](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2631)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_6a4ee95e031186d8"></a>
## `decDoubleMultiply`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decDouble` | gets the result of multiplying dfl and dfr: |
| `arg2` | `const: @decDouble` | is the first decFloat (lhs) |
| `arg3` | `const: @decDouble` | is the second decFloat (rhs) |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decDouble`.

```c
extern decDouble * decDoubleMultiply ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Call shape [`decDoubleMultiply`](../number.lm2#L4689):**

```lm2
number\decimal\decnumber\decDoubleMultiply(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [decBasic.c:2659 (decFloatMultiply)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2659)

Source: [decDouble.h:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-96) · [LMX adapter: number.lm2:4596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4596) · [decBasic.c:2652](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2652) · [decDouble.c:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=en#line-84) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:4596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4596) · [decBasic.c:2653](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2653) · [decBasic.c:2654](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2654) · [decBasic.c:2655](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2655)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_6824f6a902c4f1c3"></a>
## `decDoubleNextMinus`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decDouble` | gets the next lesser decFloat |
| `arg2` | `const: @decDouble` | is the decFloat to start with |
| `arg3` | `@decContext` | is the context |

**LMX result type:** `@decDouble`.

```c
extern decDouble * decDoubleNextMinus ( decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Call shape [`decDoubleNextMinus`](../number.lm2#L4815):**

```lm2
number\decimal\decnumber\decDoubleNextMinus(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [decBasic.c:2692 (decFloatNextMinus)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2692)

Source: [decDouble.h:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-97) · [LMX adapter: number.lm2:4777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4777) · [decBasic.c:2684](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2684) · [decDouble.c:85](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=en#line-85) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:4777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4777) · [decBasic.c:2685](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2685) · [decBasic.c:2686](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2686)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_1e0dd0d195ca26cc"></a>
## `decDoubleNextPlus`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decDouble` | gets the next larger decFloat |
| `arg2` | `const: @decDouble` | is the decFloat to start with |
| `arg3` | `@decContext` | is the context |

**LMX result type:** `@decDouble`.

```c
extern decDouble * decDoubleNextPlus ( decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Call shape [`decDoubleNextPlus`](../number.lm2#L4822):**

```lm2
number\decimal\decnumber\decDoubleNextPlus(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [decBasic.c:2735 (decFloatNextPlus)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2735)

Source: [decDouble.h:98](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-98) · [LMX adapter: number.lm2:4777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4777) · [decBasic.c:2727](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2727) · [decDouble.c:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=en#line-86) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:4777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4777) · [decBasic.c:2728](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2728) · [decBasic.c:2729](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2729)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_d9fbfde0fb537516"></a>
## `decDoubleNextToward`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decDouble` | gets the next decFloat |
| `arg2` | `const: @decDouble` | is the decFloat to start with |
| `arg3` | `const: @decDouble` | is the decFloat to move toward |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decDouble`.

```c
extern decDouble * decDoubleNextToward ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Call shape [`decDoubleNextToward`](../number.lm2#L4697):**

```lm2
number\decimal\decnumber\decDoubleNextToward(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [decBasic.c:2781 (decFloatNextToward)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2781)

Source: [decDouble.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-99) · [LMX adapter: number.lm2:4596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4596) · [decBasic.c:2771](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2771) · [decDouble.c:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=en#line-87) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:4596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4596) · [decBasic.c:2772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2772) · [decBasic.c:2773](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2773) · [decBasic.c:2774](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2774)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_be3fc3537f6277f1"></a>
## `decDoubleOr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decDouble` | gets the result of ORing dfl and dfr |
| `arg2` | `const: @decDouble` | is the first decFloat (lhs) |
| `arg3` | `const: @decDouble` | is the second decFloat (rhs) |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decDouble`.

```c
extern decDouble * decDoubleOr ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Call shape [`decDoubleOr`](../number.lm2#L4705):**

```lm2
number\decimal\decnumber\decDoubleOr(input_arg1 input_arg2 input_arg3 input_arg4)
```

<a id="worked-capi_be3fc3537f6277f1"></a>
**LMX example · `decDoubleOr`**

Save the address returned by `decDoubleOr` and check it before accessing the data.

```lm2
@number\decimal\decnumber\decDouble: address := number\decimal\decnumber\decDoubleOr(inputDecDouble1 inputDecDouble2 inputDecDouble3 inputDecContext4)
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

**C implementation:** [decBasic.c:2845 (decFloatOr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2845)

Source: [decDouble.h:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-100) · [LMX adapter: number.lm2:4596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4596) · [decBasic.c:2836](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2836) · [decDouble.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=en#line-88) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:4596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4596) · [decBasic.c:2837](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2837) · [decBasic.c:2838](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2838) · [decBasic.c:2839](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2839)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_738b98cc0c1c4be7"></a>
## `decDoublePlus`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decDouble` | gets the canonicalized 0+df |
| `arg2` | `const: @decDouble` | is the decFloat to plus |
| `arg3` | `@decContext` | is the context |

**LMX result type:** `@decDouble`.

```c
extern decDouble * decDoublePlus ( decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Call shape [`decDoublePlus`](../number.lm2#L4829):**

```lm2
number\decimal\decnumber\decDoublePlus(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [decBasic.c:2879 (decFloatPlus)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2879)

Source: [decDouble.h:101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-101) · [LMX adapter: number.lm2:4777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4777) · [decBasic.c:2868](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2868) · [decDouble.c:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=en#line-89) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:4777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4777) · [decBasic.c:2869](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2869) · [decBasic.c:2870](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2870)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_22f2977754e1214a"></a>
## `decDoubleQuantize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decDouble` | gets the result of quantizing dfl to match dfr |
| `arg2` | `const: @decDouble` | is the first decFloat (lhs) |
| `arg3` | `const: @decDouble` | is the second decFloat (rhs), which sets the exponent |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decDouble`.

```c
extern decDouble * decDoubleQuantize ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Call shape [`decDoubleQuantize`](../number.lm2#L4713):**

```lm2
number\decimal\decnumber\decDoubleQuantize(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [decBasic.c:2899 (decFloatQuantize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2899)

Source: [decDouble.h:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-102) · [LMX adapter: number.lm2:4596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4596) · [decBasic.c:2890](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2890) · [decDouble.c:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=en#line-90) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:4596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4596) · [decBasic.c:2891](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2891) · [decBasic.c:2892](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2892) · [decBasic.c:2893](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2893)

**Further reading:** [DevDocs: Numeric conversions (related C reference)](https://devdocs.io/c/language/conversion) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_20fbfc867f74baea"></a>
## `decDoubleRadix`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @decDouble` | is any decFloat of this format |

**LMX result type:** `uint32_t`.

```c
extern uint32_t decDoubleRadix ( const decDouble * )
```

**Native result:** `uint32_t`.

**Call shape [`decDoubleRadix`](../number.lm2#L6264):**

```lm2
number\decimal\decnumber\decDoubleRadix(input_arg1)
```

**C implementation:** [decCommon.c:1142 (decFloatRadix)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1142)

Source: [decDouble.h:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-145) · [LMX adapter: number.lm2:6183](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6183) · [decCommon.c:1140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1140) · [decDouble.c:133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=en#line-133) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:6183](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6183)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_5a934efc247633d3"></a>
## `decDoubleReduce`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decDouble` | gets the reduced decFloat |
| `arg2` | `const: @decDouble` | is the source decFloat |
| `arg3` | `@decContext` | is the context |

**LMX result type:** `@decDouble`.

```c
extern decDouble * decDoubleReduce ( decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Call shape [`decDoubleReduce`](../number.lm2#L4836):**

```lm2
number\decimal\decnumber\decDoubleReduce(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [decBasic.c:3189 (decFloatReduce)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3189)

Source: [decDouble.h:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-103) · [LMX adapter: number.lm2:4777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4777) · [decBasic.c:3179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3179) · [decDouble.c:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=en#line-91) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:4777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4777) · [decBasic.c:3180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3180) · [decBasic.c:3181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3181)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_378253727df59869"></a>
## `decDoubleRemainder`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decDouble` | gets the remainder of dividing dfl by dfr: |
| `arg2` | `const: @decDouble` | is the first decFloat (lhs) |
| `arg3` | `const: @decDouble` | is the second decFloat (rhs) |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decDouble`.

```c
extern decDouble * decDoubleRemainder ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Call shape [`decDoubleRemainder`](../number.lm2#L4721):**

```lm2
number\decimal\decnumber\decDoubleRemainder(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [decBasic.c:3226 (decFloatRemainder)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3226)

Source: [decDouble.h:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-104) · [LMX adapter: number.lm2:4596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4596) · [decBasic.c:3219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3219) · [decDouble.c:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=en#line-92) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:4596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4596) · [decBasic.c:3220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3220) · [decBasic.c:3221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3221) · [decBasic.c:3222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3222)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_e086ad74fbd2ba29"></a>
## `decDoubleRemainderNear`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decDouble` | gets the remainder of dividing dfl by dfr: |
| `arg2` | `const: @decDouble` | is the first decFloat (lhs) |
| `arg3` | `const: @decDouble` | is the second decFloat (rhs) |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decDouble`.

```c
extern decDouble * decDoubleRemainderNear ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Call shape [`decDoubleRemainderNear`](../number.lm2#L4729):**

```lm2
number\decimal\decnumber\decDoubleRemainderNear(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [decBasic.c:3243 (decFloatRemainderNear)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3243)

Source: [decDouble.h:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-105) · [LMX adapter: number.lm2:4596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4596) · [decBasic.c:3235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3235) · [decDouble.c:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=en#line-93) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:4596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4596) · [decBasic.c:3236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3236) · [decBasic.c:3237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3237) · [decBasic.c:3238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3238)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_09d907b2cee53d4b"></a>
## `decDoubleRotate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decDouble` | Destination receiving the decimal value with its coefficient rotated. † |
| `arg2` | `const: @decDouble` | Decimal value whose coefficient digits are rotated; its sign and exponent are preserved. † |
| `arg3` | `const: @decDouble` | Integer decimal digit count: positive rotates left and negative rotates right. † |
| `arg4` | `@decContext` | Arithmetic context supplying rounding/format limits and receiving decimal condition flags from this operation. † |

**LMX result type:** `@decDouble`.

```c
extern decDouble * decDoubleRotate ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Call shape [`decDoubleRotate`](../number.lm2#L4739):**

```lm2
number\decimal\decnumber\decDoubleRotate(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [decBasic.c:3268 (decFloatRotate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3268)

Source: [decDouble.h:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-106) · [LMX adapter: number.lm2:4596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4596) · [decBasic.c:3268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3268) · [decDouble.c:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=en#line-94) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:4596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4596)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_de9c8b8a5f57a236"></a>
## `decDoubleSameQuantum`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @decDouble` | is the first decFloat (lhs) |
| `arg2` | `const: @decDouble` | is the second decFloat (rhs) |

**LMX result type:** `uint32_t`.

```c
extern uint32_t decDoubleSameQuantum ( const decDouble * , const decDouble * )
```

**Native result:** `uint32_t`.

**Call shape [`decDoubleSameQuantum`](../number.lm2#L6151):**

```lm2
number\decimal\decnumber\decDoubleSameQuantum(input_arg1 input_arg2)
```

**C implementation:** [decBasic.c:3328 (decFloatSameQuantum)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3328)

Source: [decDouble.h:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-146) · [LMX adapter: number.lm2:6144](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6144) · [decBasic.c:3322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3322) · [decDouble.c:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=en#line-134) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:6144](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6144) · [decBasic.c:3323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3323)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_df6405f224787ee0"></a>
## `decDoubleScaleB`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decDouble` | Destination decimal object receiving dfl times ten to the power dfr. † |
| `arg2` | `const: @decDouble` | Decimal value multiplied by a power of ten. † |
| `arg3` | `const: @decDouble` | Integer decimal exponent of the power of ten multiplying dfl. † |
| `arg4` | `@decContext` | Arithmetic context supplying rounding/format limits and receiving decimal condition flags from this operation. † |

**LMX result type:** `@decDouble`.

```c
extern decDouble * decDoubleScaleB ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Call shape [`decDoubleScaleB`](../number.lm2#L4748):**

```lm2
number\decimal\decnumber\decDoubleScaleB(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [decBasic.c:3353 (decFloatScaleB)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3353)

Source: [decDouble.h:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-107) · [LMX adapter: number.lm2:4596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4596) · [decBasic.c:3353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3353) · [decDouble.c:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=en#line-95) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:4596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4596)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_021b94c1761dfde4"></a>
## `decDoubleSetCoefficient`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decDouble` | is the target decFloat (and source of exponent/special value) |
| `arg2` | `const: @uint8_t` | holds DECPMAX digits to set the coefficient from, one digit in each byte (BCD8 encoding); the first (MSD) is ignored if df is a NaN; all are ignored if df is infinite. |
| `arg3` | `int32_t` | is DECFLOAT_Sign to set the sign bit, 0 otherwise |

**LMX result type:** `@decDouble`.

```c
extern decDouble * decDoubleSetCoefficient ( decDouble * , const uint8_t * , int32_t )
```

**Native result:** `decDouble *`.

**Call shape [`decDoubleSetCoefficient`](../number.lm2#L4454):**

```lm2
number\decimal\decnumber\decDoubleSetCoefficient(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [decCommon.c:1095 (decFloatSetCoefficient)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1095)

Source: [decDouble.h:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-68) · [LMX adapter: number.lm2:4444](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4444) · [decCommon.c:1086](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1086) · [decDouble.c:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=en#line-56) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:4444](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4444) · [decCommon.c:1087](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1087) · [decCommon.c:1090](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1090)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_e40b02f1737c3cf6"></a>
## `decDoubleSetExponent`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decDouble` | is the target decFloat (and source of coefficient/payload) |
| `arg2` | `@decContext` | is the context for reporting status |
| `arg3` | `int32_t` | is the unbiased exponent, q, or a special value in the form returned by decFloatGetExponent |

**LMX result type:** `@decDouble`.

```c
extern decDouble * decDoubleSetExponent ( decDouble * , decContext * , int32_t )
```

**Native result:** `decDouble *`.

**Call shape [`decDoubleSetExponent`](../number.lm2#L4890):**

```lm2
number\decimal\decnumber\decDoubleSetExponent(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [decCommon.c:1123 (decFloatSetExponent)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1123)

Source: [decDouble.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-69) · [LMX adapter: number.lm2:4881](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4881) · [decCommon.c:1115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1115) · [decDouble.c:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=en#line-57) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:4881](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4881) · [decCommon.c:1116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1116) · [decCommon.c:1117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1117)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_cf71b2fc203e3324"></a>
## `decDoubleShift`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decDouble` | gets the result of shifting dfl |
| `arg2` | `const: @decDouble` | is the source decFloat to shift |
| `arg3` | `const: @decDouble` | is the count of digits to shift, an integer (with q=0) |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decDouble`.

```c
extern decDouble * decDoubleShift ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Call shape [`decDoubleShift`](../number.lm2#L4756):**

```lm2
number\decimal\decnumber\decDoubleShift(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [decBasic.c:3398 (decFloatShift)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3398)

Source: [decDouble.h:108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-108) · [LMX adapter: number.lm2:4596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4596) · [decBasic.c:3383](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3383) · [decDouble.c:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=en#line-96) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:4596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4596) · [decBasic.c:3384](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3384) · [decBasic.c:3385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3385) · [decBasic.c:3386](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3386)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_109c66eb999af4c4"></a>
## `decDoubleShow`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @decDouble` | is the decFloat to show |
| `arg2` | `const: @char` | is a tag string displayed with the number |

```c
extern void decDoubleShow ( const decDouble * , const char * )
```

**Native result:** `void`.

**Call shape [`decDoubleShow`](../number.lm2#L3832):**

```lm2
number\decimal\decnumber\decDoubleShow(input_arg1 input_arg2)
```

**C implementation:** [decCommon.c:1156 (decFloatShow)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1156)

Source: [decDouble.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-70) · [LMX adapter: number.lm2:3826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3826) · [decCommon.c:1151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1151) · [decDouble.c:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=en#line-58) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:3826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3826) · [decCommon.c:1152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1152)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_f2a555bf957fcad1"></a>
## `decDoubleSubtract`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decDouble` | gets the result of subtracting dfr from dfl: |
| `arg2` | `const: @decDouble` | is the first decFloat (lhs) |
| `arg3` | `const: @decDouble` | is the second decFloat (rhs) |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decDouble`.

```c
extern decDouble * decDoubleSubtract ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Call shape [`decDoubleSubtract`](../number.lm2#L4764):**

```lm2
number\decimal\decnumber\decDoubleSubtract(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [decBasic.c:3457 (decFloatSubtract)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3457)

Source: [decDouble.h:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-109) · [LMX adapter: number.lm2:4596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4596) · [decBasic.c:3450](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3450) · [decDouble.c:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=en#line-97) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:4596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4596) · [decBasic.c:3451](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3451) · [decBasic.c:3452](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3452) · [decBasic.c:3453](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3453)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_290e0a6c1e585755"></a>
## `decDoubleToBCD`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @decDouble` | is the source decFloat |
| `arg2` | `@int32_t` | will be set to the unbiased exponent, q, or to a special value in the form returned by decFloatGetExponent |
| `arg3` | `@uint8_t` | is where DECPMAX bytes will be written, one BCD digit in each byte (BCD8 encoding); if df is a NaN the first byte will be zero, and if it is infinite they will all be zero |

**LMX result type:** `int32_t`.

```c
extern int32_t decDoubleToBCD ( const decDouble * , int32_t * , uint8_t * )
```

**Native result:** `int32_t`.

**Call shape [`decDoubleToBCD`](../number.lm2#L3927):**

```lm2
number\decimal\decnumber\decDoubleToBCD(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [decCommon.c:1191 (decFloatToBCD)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1191)

Source: [decDouble.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-71) · [LMX adapter: number.lm2:3916](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3916) · [decCommon.c:1180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1180) · [decDouble.c:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=en#line-59) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:3916](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3916) · [decCommon.c:1181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1181) · [decCommon.c:1183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1183)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_6a82adc9ec62aa01"></a>
## `decDoubleToEngString`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @decDouble` | is the decFloat format number to convert |
| `arg2` | `@char` | is the string where the result will be laid out |

**LMX result type:** `@char`.

```c
extern char * decDoubleToEngString ( const decDouble * , char * )
```

**Native result:** `char *`.

**Call shape [`decDoubleToEngString`](../number.lm2#L3844):**

```lm2
number\decimal\decnumber\decDoubleToEngString(input_arg1 input_arg2)
```

**C implementation:** [decCommon.c:1221 (decFloatToEngString)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1221)

Source: [decDouble.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-72) · [LMX adapter: number.lm2:3837](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3837) · [decCommon.c:1212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1212) · [decDouble.c:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=en#line-60) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:3837](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3837) · [decCommon.c:1213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1213)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_2fb30dd9fa691868"></a>
## `decDoubleToInt32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @decDouble` | Decimal operand converted to the returned 32-bit integer. † |
| `arg2` | `@decContext` | Arithmetic context supplying rounding/format limits and receiving decimal condition flags from this operation. † |
| `arg3` | `enum_rounding` | Rounding mode used for this conversion, supplied explicitly rather than taken from the context. † |

**LMX result type:** `int32_t`.

```c
extern int32_t decDoubleToInt32 ( const decDouble * , decContext * , enum rounding )
```

**Native result:** `int32_t`.

**Call shape [`decDoubleToInt32`](../number.lm2#L3866):**

```lm2
number\decimal\decnumber\decDoubleToInt32(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [decBasic.c:3488 (decFloatToInt32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3488)

Source: [decDouble.h:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-73) · [LMX adapter: number.lm2:3855](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3855) · [decBasic.c:3488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3488) · [decDouble.c:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=en#line-61) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:3855](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3855)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_cde5c427736c1c1b"></a>
## `decDoubleToInt32Exact`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @decDouble` | Decimal operand converted to the returned 32-bit integer. † |
| `arg2` | `@decContext` | Arithmetic context supplying rounding/format limits and receiving decimal condition flags from this operation. † |
| `arg3` | `enum_rounding` | Rounding mode used for this conversion, supplied explicitly rather than taken from the context. † |

**LMX result type:** `int32_t`.

```c
extern int32_t decDoubleToInt32Exact ( const decDouble * , decContext * , enum rounding )
```

**Native result:** `int32_t`.

**Call shape [`decDoubleToInt32Exact`](../number.lm2#L3875):**

```lm2
number\decimal\decnumber\decDoubleToInt32Exact(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [decBasic.c:3492 (decFloatToInt32Exact)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3492)

Source: [decDouble.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-74) · [LMX adapter: number.lm2:3855](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3855) · [decBasic.c:3492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3492) · [decDouble.c:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=en#line-62) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:3855](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3855)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_cfc16077f99843a7"></a>
## `decDoubleToIntegralExact`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decDouble` | Destination decimal object for the integral rounded value. † |
| `arg2` | `const: @decDouble` | Decimal value to round to an integral decimal value. † |
| `arg3` | `@decContext` | Arithmetic context supplying rounding/format limits and receiving decimal condition flags from this operation. † |

**LMX result type:** `@decDouble`.

```c
extern decDouble * decDoubleToIntegralExact ( decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Call shape [`decDoubleToIntegralExact`](../number.lm2#L4844):**

```lm2
number\decimal\decnumber\decDoubleToIntegralExact(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [decBasic.c:3512 (decFloatToIntegralExact)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3512)

Source: [decDouble.h:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-111) · [LMX adapter: number.lm2:4777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4777) · [decBasic.c:3512](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3512) · [decDouble.c:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=en#line-99) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:4777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4777)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_233eabadce4a6f8e"></a>
## `decDoubleToIntegralValue`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decDouble` | Destination decimal object for the integral rounded value. † |
| `arg2` | `const: @decDouble` | Decimal value to round to an integral decimal value. † |
| `arg3` | `@decContext` | Arithmetic context supplying rounding/format limits and receiving decimal condition flags from this operation. † |
| `arg4` | `enum_rounding` | Rounding mode used for this conversion, supplied explicitly rather than taken from the context. † |

**LMX result type:** `@decDouble`.

```c
extern decDouble * decDoubleToIntegralValue ( decDouble * , const decDouble * , decContext * , enum rounding )
```

**Native result:** `decDouble *`.

**Call shape [`decDoubleToIntegralValue`](../number.lm2#L4862):**

```lm2
number\decimal\decnumber\decDoubleToIntegralValue(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [decBasic.c:3508 (decFloatToIntegralValue)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3508)

Source: [decDouble.h:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-110) · [LMX adapter: number.lm2:4849](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4849) · [decBasic.c:3508](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3508) · [decDouble.c:98](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=en#line-98) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:4849](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4849)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_61af29be22baee9a"></a>
## `decDoubleToPacked`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @decDouble` | is the source decFloat |
| `arg2` | `@int32_t` | will be set to the unbiased exponent, q, or to a special value in the form returned by decFloatGetExponent |
| `arg3` | `@uint8_t` | is where DECPMAX nibbles will be written with the sign as final nibble (0x0c for +, 0x0d for -); a NaN has a first nibble of zero, and an infinity is all zeros. decDouble and decQuad have a additional leading zero nibble, leading to result lengths of 4, 9, and 18 bytes. |

**LMX result type:** `int32_t`.

```c
extern int32_t decDoubleToPacked ( const decDouble * , int32_t * , uint8_t * )
```

**Native result:** `int32_t`.

**Call shape [`decDoubleToPacked`](../number.lm2#L3937):**

```lm2
number\decimal\decnumber\decDoubleToPacked(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [decCommon.c:1456 (decFloatToPacked)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1456)

Source: [decDouble.h:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-75) · [LMX adapter: number.lm2:3916](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3916) · [decCommon.c:1443](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1443) · [decDouble.c:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=en#line-63) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:3916](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3916) · [decCommon.c:1444](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1444) · [decCommon.c:1446](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1446)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_4e935c1108fb259f"></a>
## `decDoubleToString`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @decDouble` | is the decFloat format number to convert |
| `arg2` | `@char` | is the string where the result will be laid out |

**LMX result type:** `@char`.

```c
extern char * decDoubleToString ( const decDouble * , char * )
```

**Native result:** `char *`.

**Call shape [`decDoubleToString`](../number.lm2#L3850):**

```lm2
number\decimal\decnumber\decDoubleToString(input_arg1 input_arg2)
```

**C implementation:** [decCommon.c:1500 (decFloatToString)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1500)

Source: [decDouble.h:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-76) · [LMX adapter: number.lm2:3837](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3837) · [decCommon.c:1491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1491) · [decDouble.c:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=en#line-64) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:3837](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3837) · [decCommon.c:1492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1492)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_b4240de2602d6544"></a>
## `decDoubleToUInt32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @decDouble` | Decimal operand converted to the returned 32-bit integer. † |
| `arg2` | `@decContext` | Arithmetic context supplying rounding/format limits and receiving decimal condition flags from this operation. † |
| `arg3` | `enum_rounding` | Rounding mode used for this conversion, supplied explicitly rather than taken from the context. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t decDoubleToUInt32 ( const decDouble * , decContext * , enum rounding )
```

**Native result:** `uint32_t`.

**Call shape [`decDoubleToUInt32`](../number.lm2#L3890):**

```lm2
number\decimal\decnumber\decDoubleToUInt32(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [decBasic.c:3480 (decFloatToUInt32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3480)

Source: [decDouble.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-77) · [LMX adapter: number.lm2:3879](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3879) · [decBasic.c:3480](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3480) · [decDouble.c:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=en#line-65) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:3879](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3879)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_c92702c116dc820c"></a>
## `decDoubleToUInt32Exact`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @decDouble` | Decimal operand converted to the returned 32-bit integer. † |
| `arg2` | `@decContext` | Arithmetic context supplying rounding/format limits and receiving decimal condition flags from this operation. † |
| `arg3` | `enum_rounding` | Rounding mode used for this conversion, supplied explicitly rather than taken from the context. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t decDoubleToUInt32Exact ( const decDouble * , decContext * , enum rounding )
```

**Native result:** `uint32_t`.

**Call shape [`decDoubleToUInt32Exact`](../number.lm2#L3899):**

```lm2
number\decimal\decnumber\decDoubleToUInt32Exact(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [decBasic.c:3484 (decFloatToUInt32Exact)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3484)

Source: [decDouble.h:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-78) · [LMX adapter: number.lm2:3879](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3879) · [decBasic.c:3484](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3484) · [decDouble.c:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=en#line-66) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:3879](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3879)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_91b2d0614845c9f9"></a>
## `decDoubleToWider`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @decDouble` | is the decFloat format number which gets the result of the conversion |
| `arg2` | `@decQuad` | is the decFloatWider format number which will be narrowed |

**LMX result type:** `@decQuad`.

```c
extern decQuad * decDoubleToWider ( const decDouble * , decQuad * )
```

**Native result:** `decQuad *`.

**Call shape [`decDoubleToWider`](../number.lm2#L3911):**

```lm2
number\decimal\decnumber\decDoubleToWider(input_arg1 input_arg2)
```

**C implementation:** [decCommon.c:1714 (decFloatToWider)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1714)

Source: [decDouble.h:79](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-79) · [LMX adapter: number.lm2:3904](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3904) · [decCommon.c:1703](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1703) · [decDouble.c:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=en#line-67) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:3904](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3904) · [decCommon.c:1705](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1705)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_4f60a11ef1901a7d"></a>
## `decDoubleVersion`

### Arguments

No arguments.

**LMX result type:** `const: @char`.

```c
extern const char * decDoubleVersion ( void )
```

**Native result:** `const char *`.

**Call shape [`decDoubleVersion`](../number.lm2#L6114):**

```lm2
number\decimal\decnumber\decDoubleVersion()
```

<a id="worked-capi_4f60a11ef1901a7d"></a>
**LMX example · `decDoubleVersion`**

Save the address returned by `decDoubleVersion` and check it before accessing the data.

```lm2
const: @char: address := number\decimal\decnumber\decDoubleVersion()
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

**C implementation:** [decCommon.c:1748 (decFloatVersion)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1748)

Source: [decDouble.h:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-147) · [LMX adapter: number.lm2:6109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6109)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_999abc65b468d894"></a>
## `decDoubleXor`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decDouble` | gets the result of XORing dfl and dfr |
| `arg2` | `const: @decDouble` | is the first decFloat (lhs) |
| `arg3` | `const: @decDouble` | is the second decFloat (rhs) |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decDouble`.

```c
extern decDouble * decDoubleXor ( decDouble * , const decDouble * , const decDouble * , decContext * )
```

**Native result:** `decDouble *`.

**Call shape [`decDoubleXor`](../number.lm2#L4772):**

```lm2
number\decimal\decnumber\decDoubleXor(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [decBasic.c:3528 (decFloatXor)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3528)

Source: [decDouble.h:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-112) · [LMX adapter: number.lm2:4596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4596) · [decBasic.c:3519](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3519) · [decDouble.c:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=en#line-100) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:4596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4596) · [decBasic.c:3520](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3520) · [decBasic.c:3521](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3521) · [decBasic.c:3522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3522)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_c75196c69b78055a"></a>
## `decDoubleZero`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decDouble` | is the decFloat format number to integer +0 (q=0, c=+0) |

**LMX result type:** `@decDouble`.

```c
extern decDouble * decDoubleZero ( decDouble * )
```

**Native result:** `decDouble *`.

**Call shape [`decDoubleZero`](../number.lm2#L6480):**

```lm2
number\decimal\decnumber\decDoubleZero(input_arg1)
```

<a id="worked-capi_c75196c69b78055a"></a>
**LMX example · `decDoubleZero`**

Save the address returned by `decDoubleZero` and check it before accessing the data.

```lm2
@number\decimal\decnumber\decDouble: address := number\decimal\decnumber\decDoubleZero(inputDecDouble1)
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

**C implementation:** [decCommon.c:1760 (decFloatZero)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1760)

Source: [decDouble.h:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.h&lang=en#line-80) · [LMX adapter: number.lm2:6475](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6475) · [decCommon.c:1755](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1755) · [decDouble.c:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecDouble.c&lang=en#line-68) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:6475](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6475)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_e79e3cdf0f5aa609"></a>
## `decNumberAbs`

Operators and elementary functions

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | is C, the result. C may be A. This computes C = abs(A). |
| `arg2` | `const: @decNumber` | is A. This computes C = abs(A). |
| `arg3` | `@decContext` | is the context |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberAbs ( decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape [`decNumberAbs`](../number.lm2#L5264):**

```lm2
number\decimal\decnumber\decNumberAbs(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [decNumber.c:727](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-727)

Source: [decNumber.h:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-109) · [LMX adapter: number.lm2:5254](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5254) · [decNumber.h:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-110) · [LMX adapter: number.lm2:5254](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5254) · [decNumber.c:717](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-717) · [decNumber.c:718](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-718) · [decNumber.c:719](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-719)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_2e1fc3233e6498ba"></a>
## `decNumberAdd`

This just calls the routine shared with Subtract

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | is C, the result. C may be A and/or B (e.g., X=X+X). This computes C = A + B. |
| `arg2` | `const: @decNumber` | is A. This computes C = A + B. |
| `arg3` | `const: @decNumber` | is B. This computes C = A + B. |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberAdd ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape [`decNumberAdd`](../number.lm2#L5026):**

```lm2
number\decimal\decnumber\decNumberAdd(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [decNumber.c:759](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-759)

Source: [decNumber.c:758](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-758) · [decNumber.h:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-111) · [LMX adapter: number.lm2:5014](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5014) · [decNumber.c:751](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-751) · [decNumber.c:752](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-752) · [decNumber.c:753](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-753) · [decNumber.c:754](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-754)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_2e6cb7f0575570e1"></a>
## `decNumberAnd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | is C, the result. C may be A and/or B (e.g., X=X&X). This computes C = A & B. |
| `arg2` | `const: @decNumber` | is A. This computes C = A & B. |
| `arg3` | `const: @decNumber` | is B. This computes C = A & B. |
| `arg4` | `@decContext` | is the context (used for result length and error report) |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberAnd ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape [`decNumberAnd`](../number.lm2#L5034):**

```lm2
number\decimal\decnumber\decNumberAnd(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [decNumber.c:785](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-785)

Source: [decNumber.h:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-112) · [LMX adapter: number.lm2:5014](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5014) · [decNumber.c:775](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-775) · [decNumber.c:776](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-776) · [decNumber.c:777](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-777) · [decNumber.c:778](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-778)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_975d5892d3a7c2ba"></a>
## `decNumberClass`

Utilities

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @decNumber` | the decNumber to test |
| `arg2` | `@decContext` | the context to use for Emin |

**LMX result type:** `enum_decClass`.

```c
enum decClass decNumberClass ( const decNumber * , decContext * )
```

**Native result:** `enum decClass`.

**Call shape [`decNumberClass`](../number.lm2#L3981):**

```lm2
number\decimal\decnumber\decNumberClass(input_arg1 input_arg2)
```

<a id="worked-capi_975d5892d3a7c2ba"></a>
**LMX example · `decNumberClass`**

Collect the inputs of `decNumberClass` in one method description.

```lm2
ReadDecNumberClass:
    const: @number\decimal\decnumber\decNumber: inputDecNumber1
    @number\decimal\decnumber\decContext: inputDecContext2
    return: number\decimal\decnumber\enum_decClass
    run:
        return: number\decimal\decnumber\decNumberClass(inputDecNumber1 inputDecContext2)
```

Calling `run` yields a `enum_decClass` value that another method of the same input type can receive.

**C implementation:** [decNumber.c:3297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3297)

Source: [decNumber.h:150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-150) · [LMX adapter: number.lm2:3973](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3973) · [decNumber.h:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-151) · [LMX adapter: number.lm2:3973](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3973) · [decNumber.c:3293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3293) · [decNumber.c:3294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3294)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_2bd038f274daf88e"></a>
## `decNumberClassToString`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `enum_decClass` | is a valid decClass |

**LMX result type:** `const: @char`.

```c
const char * decNumberClassToString ( enum decClass )
```

**Native result:** `const char *`.

**Call shape [`decNumberClassToString`](../number.lm2#L3782):**

```lm2
number\decimal\decnumber\decNumberClassToString(input_arg1)
```

**C implementation:** [decNumber.c:3325](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3325)

Source: [decNumber.h:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-152) · [LMX adapter: number.lm2:3777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3777) · [decNumber.c:3322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3322)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_48a8fb30259da612"></a>
## `decNumberCompare`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | is C, the result. C may be A and/or B (e.g., X=X?X). This computes C = A ? B. |
| `arg2` | `const: @decNumber` | is A. This computes C = A ? B. |
| `arg3` | `const: @decNumber` | is B. This computes C = A ? B. |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberCompare ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape [`decNumberCompare`](../number.lm2#L5042):**

```lm2
number\decimal\decnumber\decNumberCompare(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [decNumber.c:853](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-853)

Source: [decNumber.h:113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-113) · [LMX adapter: number.lm2:5014](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5014) · [decNumber.c:846](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-846) · [decNumber.c:847](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-847) · [decNumber.c:848](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-848) · [decNumber.c:849](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-849)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_dcc5568685397e91"></a>
## `decNumberCompareSignal`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | is C, the result. C may be A and/or B (e.g., X=X?X). This computes C = A ? B. |
| `arg2` | `const: @decNumber` | is A. This computes C = A ? B. |
| `arg3` | `const: @decNumber` | is B. This computes C = A ? B. |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberCompareSignal ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape [`decNumberCompareSignal`](../number.lm2#L5050):**

```lm2
number\decimal\decnumber\decNumberCompareSignal(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [decNumber.c:873](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-873)

Source: [decNumber.h:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-114) · [LMX adapter: number.lm2:5014](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5014) · [decNumber.c:866](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-866) · [decNumber.c:867](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-867) · [decNumber.c:868](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-868) · [decNumber.c:869](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-869)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_9d9d1561aa80c83d"></a>
## `decNumberCompareTotal`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | is C, the result. C may be A and/or B (e.g., X=X?X). This computes C = A ? B, under total ordering. |
| `arg2` | `const: @decNumber` | is A. This computes C = A ? B, under total ordering. |
| `arg3` | `const: @decNumber` | is B. This computes C = A ? B, under total ordering. |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberCompareTotal ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape [`decNumberCompareTotal`](../number.lm2#L5059):**

```lm2
number\decimal\decnumber\decNumberCompareTotal(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [decNumber.c:894](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-894)

Source: [decNumber.h:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-115) · [LMX adapter: number.lm2:5014](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5014) · [decNumber.c:886](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-886) · [decNumber.c:887](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-887) · [decNumber.c:888](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-888) · [decNumber.c:889](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-889)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_295b071c8af3b68f"></a>
## `decNumberCompareTotalMag`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | is C, the result. C may be A and/or B (e.g., X=X?X). This computes C = \|A\| ? \|B\|, under total ordering. |
| `arg2` | `const: @decNumber` | is A. This computes C = \|A\| ? \|B\|, under total ordering. |
| `arg3` | `const: @decNumber` | is B. This computes C = \|A\| ? \|B\|, under total ordering. |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberCompareTotalMag ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape [`decNumberCompareTotalMag`](../number.lm2#L5068):**

```lm2
number\decimal\decnumber\decNumberCompareTotalMag(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [decNumber.c:915](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-915)

Source: [decNumber.h:116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-116) · [LMX adapter: number.lm2:5014](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5014) · [decNumber.c:907](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-907) · [decNumber.c:908](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-908) · [decNumber.c:909](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-909) · [decNumber.c:910](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-910)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_567ad1de010d57de"></a>
## `decNumberCopy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | is the target decNumber |
| `arg2` | `const: @decNumber` | is the source decNumber |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberCopy ( decNumber * , const decNumber * )
```

**Native result:** `decNumber *`.

**Call shape [`decNumberCopy`](../number.lm2#L4957):**

```lm2
number\decimal\decnumber\decNumberCopy(input_arg1 input_arg2)
```

**C implementation:** [decNumber.c:3350](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3350)

Source: [decNumber.h:153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-153) · [LMX adapter: number.lm2:4950](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4950) · [decNumber.c:3342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3342) · [decNumber.c:3343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3343)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_5a86896751c0e88c"></a>
## `decNumberCopyAbs`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | is C, the result. C may be A |
| `arg2` | `const: @decNumber` | is A |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberCopyAbs ( decNumber * , const decNumber * )
```

**Native result:** `decNumber *`.

**Call shape [`decNumberCopyAbs`](../number.lm2#L4963):**

```lm2
number\decimal\decnumber\decNumberCopyAbs(input_arg1 input_arg2)
```

**C implementation:** [decNumber.c:3390](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3390)

Source: [decNumber.h:154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-154) · [LMX adapter: number.lm2:4950](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4950) · [decNumber.c:3383](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3383) · [decNumber.c:3384](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3384)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_3b45f7cde7459643"></a>
## `decNumberCopyNegate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | is C, the result. C may be A |
| `arg2` | `const: @decNumber` | is A |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberCopyNegate ( decNumber * , const decNumber * )
```

**Native result:** `decNumber *`.

**Call shape [`decNumberCopyNegate`](../number.lm2#L4969):**

```lm2
number\decimal\decnumber\decNumberCopyNegate(input_arg1 input_arg2)
```

**C implementation:** [decNumber.c:3411](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3411)

Source: [decNumber.h:155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-155) · [LMX adapter: number.lm2:4950](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4950) · [decNumber.c:3404](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3404) · [decNumber.c:3405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3405)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_240244022eaff9d4"></a>
## `decNumberCopySign`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | is C, the result. C may be A |
| `arg2` | `const: @decNumber` | is A |
| `arg3` | `const: @decNumber` | is B |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberCopySign ( decNumber * , const decNumber * , const decNumber * )
```

**Native result:** `decNumber *`.

**Call shape [`decNumberCopySign`](../number.lm2#L4983):**

```lm2
number\decimal\decnumber\decNumberCopySign(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [decNumber.c:3432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3432)

Source: [decNumber.h:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-156) · [LMX adapter: number.lm2:4974](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4974) · [decNumber.c:3425](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3425) · [decNumber.c:3426](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3426) · [decNumber.c:3427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3427)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_0f48797d23663d75"></a>
## `decNumberDivide`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | is C, the result. C may be A and/or B (e.g., X=X/X). This computes C = A / B. |
| `arg2` | `const: @decNumber` | is A. This computes C = A / B. |
| `arg3` | `const: @decNumber` | is B. This computes C = A / B. |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberDivide ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape [`decNumberDivide`](../number.lm2#L5076):**

```lm2
number\decimal\decnumber\decNumberDivide(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [decNumber.c:980](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-980)

Source: [decNumber.h:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-117) · [LMX adapter: number.lm2:5014](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5014) · [decNumber.c:973](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-973) · [decNumber.c:974](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-974) · [decNumber.c:975](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-975) · [decNumber.c:976](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-976)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_52429a8c0d43bf1f"></a>
## `decNumberDivideInteger`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | is C, the result. C may be A and/or B (e.g., X=X#X). This computes C = A # B, where # is the integer divide operator. |
| `arg2` | `const: @decNumber` | is A. This computes C = A # B, where # is the integer divide operator. |
| `arg3` | `const: @decNumber` | is B. This computes C = A # B, where # is the integer divide operator. |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberDivideInteger ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape [`decNumberDivideInteger`](../number.lm2#L5085):**

```lm2
number\decimal\decnumber\decNumberDivideInteger(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [decNumber.c:1003](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1003)

Source: [decNumber.h:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-118) · [LMX adapter: number.lm2:5014](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5014) · [decNumber.c:996](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-996) · [decNumber.c:997](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-997) · [decNumber.c:998](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-998) · [decNumber.c:999](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-999)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_05d2a931888bce6a"></a>
## `decNumberExp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | is C, the result. C may be A. This computes C = exp(A). |
| `arg2` | `const: @decNumber` | is A. This computes C = exp(A). |
| `arg3` | `@decContext` | is the context; note that rounding mode has no effect |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberExp ( decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape [`decNumberExp`](../number.lm2#L5271):**

```lm2
number\decimal\decnumber\decNumberExp(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [decNumber.c:1036](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1036)

Source: [decNumber.h:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-119) · [LMX adapter: number.lm2:5254](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5254) · [decNumber.c:1016](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1016) · [decNumber.c:1017](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1017) · [decNumber.c:1018](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1018)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_a640bd3db377046c"></a>
## `decNumberFMA`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | is D, the result. D may be A or B or C (e.g., X=FMA(X,X,X)). This computes D = (A * B) + C with only one rounding. |
| `arg2` | `const: @decNumber` | is A. This computes D = (A * B) + C with only one rounding. |
| `arg3` | `const: @decNumber` | is B. This computes D = (A * B) + C with only one rounding. |
| `arg4` | `const: @decNumber` | is C [far hand side]. This computes D = (A * B) + C with only one rounding. |
| `arg5` | `@decContext` | is the context |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberFMA ( decNumber * , const decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape [`decNumberFMA`](../number.lm2#L5009):**

```lm2
number\decimal\decnumber\decNumberFMA(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
```

**C implementation:** [decNumber.c:1092](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1092)

Source: [decNumber.h:120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-120) · [LMX adapter: number.lm2:4995](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4995) · [decNumber.c:1081](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1081) · [decNumber.c:1082](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1082) · [decNumber.c:1083](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1083) · [decNumber.c:1084](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1084) · [decNumber.c:1085](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1085)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_a11de71ff6110661"></a>
## `decNumberFromInt32`

Conversions

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | Destination decimal object receiving the supplied native integer exactly. † |
| `arg2` | `int32_t` | Signed or unsigned 32-bit integer to convert to a decimal value. † |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberFromInt32 ( decNumber * , int32_t )
```

**Native result:** `decNumber *`.

**Call shape [`decNumberFromInt32`](../number.lm2#L4945):**

```lm2
number\decimal\decnumber\decNumberFromInt32(input_arg1 input_arg2)
```

**C implementation:** [decNumber.c:334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-334)

Source: [decNumber.h:98](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-98) · [LMX adapter: number.lm2:4937](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4937) · [decNumber.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-99) · [LMX adapter: number.lm2:4937](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4937) · [decNumber.c:334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-334) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:4937](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4937)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_cd925b4b9fb536c1"></a>
## `decNumberFromString`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | the number structure to fill |
| `arg2` | `const: @char` | the string to convert ('\0' terminated) |
| `arg3` | `@decContext` | the context used for processing any error, determining the maximum precision available (set.digits), determining the maximum and minimum exponent (set.emax and set.emin), determining if extended values are allowed, and checking the rounding mode if overflow occurs or rounding is needed. |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberFromString ( decNumber * , const char * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape [`decNumberFromString`](../number.lm2#L4918):**

```lm2
number\decimal\decnumber\decNumberFromString(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [decNumber.c:478](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-478)

Source: [decNumber.h:101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-101) · [LMX adapter: number.lm2:4907](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4907) · [decNumber.c:462](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-462) · [decNumber.c:463](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-463) · [decNumber.c:464](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-464)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_085f6cd256db992e"></a>
## `decNumberFromUInt32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | Destination decimal object receiving the supplied native integer exactly. † |
| `arg2` | `uint32_t` | Signed or unsigned 32-bit integer to convert to a decimal value. † |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberFromUInt32 ( decNumber * , uint32_t )
```

**Native result:** `decNumber *`.

**Call shape [`decNumberFromUInt32`](../number.lm2#L5383):**

```lm2
number\decimal\decnumber\decNumberFromUInt32(input_arg1 input_arg2)
```

**C implementation:** [decNumber.c:347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-347)

Source: [decNumber.h:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-100) · [LMX adapter: number.lm2:5376](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5376) · [decNumber.c:347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-347) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:5376](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5376)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_59ebd4d203e4d590"></a>
## `decNumberGetBCD`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @decNumber` | Decimal value whose coefficient is exported as one digit per byte. † |
| `arg2` | `@uint8_t` | Output array for dn->digits decimal digits, most significant first, one digit per byte. † |

**LMX result type:** `@uint8_t`.

```c
uint8_t * decNumberGetBCD ( const decNumber * , uint8_t * )
```

**Native result:** `uint8_t *`.

**Call shape [`decNumberGetBCD`](../number.lm2#L4030):**

```lm2
number\decimal\decnumber\decNumberGetBCD(input_arg1 input_arg2)
```

**C implementation:** [decNumber.c:3455](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3455)

Source: [decNumber.h:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-106) · [LMX adapter: number.lm2:4023](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4023) · [decNumber.c:3455](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3455) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:4023](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4023)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_6326a713faa602d5"></a>
## `decNumberInvert`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | is C, the result. C may be A (e.g., X=~X). This computes C = ~A. |
| `arg2` | `const: @decNumber` | is A. This computes C = ~A. |
| `arg3` | `@decContext` | is the context (used for result length and error report) |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberInvert ( decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape [`decNumberInvert`](../number.lm2#L5278):**

```lm2
number\decimal\decnumber\decNumberInvert(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [decNumber.c:1183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1183)

Source: [decNumber.h:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-121) · [LMX adapter: number.lm2:5254](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5254) · [decNumber.c:1174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1174) · [decNumber.c:1175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1175) · [decNumber.c:1176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1176)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_406b3dd40005bc77"></a>
## `decNumberIsNormal`

Functions for testing decNumbers (normality depends on context)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @decNumber` | is the decNumber to test |
| `arg2` | `@decContext` | is the context to use for Emin |

**LMX result type:** `int32_t`.

```c
int32_t decNumberIsNormal ( const decNumber * , decContext * )
```

**Native result:** `int32_t`.

**Call shape [`decNumberIsNormal`](../number.lm2#L3993):**

```lm2
number\decimal\decnumber\decNumberIsNormal(input_arg1 input_arg2)
```

**C implementation:** [decNumber.c:3514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3514)

Source: [decNumber.h:164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-164) · [LMX adapter: number.lm2:3985](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3985) · [decNumber.h:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-165) · [LMX adapter: number.lm2:3985](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3985) · [decNumber.c:3510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3510) · [decNumber.c:3511](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3511)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_64b5c74b6749fbcd"></a>
## `decNumberIsSubnormal`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @decNumber` | is the decNumber to test |
| `arg2` | `@decContext` | is the context to use for Emin |

**LMX result type:** `int32_t`.

```c
int32_t decNumberIsSubnormal ( const decNumber * , decContext * )
```

**Native result:** `int32_t`.

**Call shape [`decNumberIsSubnormal`](../number.lm2#L3999):**

```lm2
number\decimal\decnumber\decNumberIsSubnormal(input_arg1 input_arg2)
```

**C implementation:** [decNumber.c:3534](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3534)

Source: [decNumber.h:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-166) · [LMX adapter: number.lm2:3985](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3985) · [decNumber.c:3530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3530) · [decNumber.c:3531](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3531)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_60bfa78e4ccbcbfe"></a>
## `decNumberLn`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | is C, the result. C may be A. This computes C = ln(A). |
| `arg2` | `const: @decNumber` | is A. This computes C = ln(A). |
| `arg3` | `@decContext` | is the context; note that rounding mode has no effect |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberLn ( decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape [`decNumberLn`](../number.lm2#L5285):**

```lm2
number\decimal\decnumber\decNumberLn(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [decNumber.c:1256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1256)

Source: [decNumber.h:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-122) · [LMX adapter: number.lm2:5254](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5254) · [decNumber.c:1233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1233) · [decNumber.c:1234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1234) · [decNumber.c:1235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1235)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_97204599a58ce902"></a>
## `decNumberLog10`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | is C, the result. C may be A. This computes C = log10(A). |
| `arg2` | `const: @decNumber` | is A. This computes C = log10(A). |
| `arg3` | `@decContext` | is the context; note that rounding mode has no effect |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberLog10 ( decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape [`decNumberLog10`](../number.lm2#L5292):**

```lm2
number\decimal\decnumber\decNumberLog10(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [decNumber.c:1384](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1384)

Source: [decNumber.h:124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-124) · [LMX adapter: number.lm2:5254](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5254) · [decNumber.c:1358](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1358) · [decNumber.c:1359](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1359) · [decNumber.c:1360](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1360)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Exponential function](https://en.wikipedia.org/wiki/Exponential_function) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_35f30280f8353aee"></a>
## `decNumberLogB`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | Destination decimal object receiving the adjusted base-ten exponent of rhs. † |
| `arg2` | `const: @decNumber` | Source decimal value for this exponent/normalization operation. † |
| `arg3` | `@decContext` | Arithmetic context supplying rounding/format limits and receiving decimal condition flags from this operation. † |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberLogB ( decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape [`decNumberLogB`](../number.lm2#L5300):**

```lm2
number\decimal\decnumber\decNumberLogB(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [decNumber.c:1322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1322)

Source: [decNumber.h:123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-123) · [LMX adapter: number.lm2:5254](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5254) · [decNumber.c:1322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1322) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:5254](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5254)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_99f1effb978a4964"></a>
## `decNumberMax`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | is C, the result. C may be A and/or B (e.g., X=X?X). This computes C = A ? B, returning the maximum by 754 rules. |
| `arg2` | `const: @decNumber` | is A. This computes C = A ? B, returning the maximum by 754 rules. |
| `arg3` | `const: @decNumber` | is B. This computes C = A ? B, returning the maximum by 754 rules. |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberMax ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape [`decNumberMax`](../number.lm2#L5094):**

```lm2
number\decimal\decnumber\decNumberMax(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [decNumber.c:1532](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1532)

Source: [decNumber.h:125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-125) · [LMX adapter: number.lm2:5014](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5014) · [decNumber.c:1525](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1525) · [decNumber.c:1526](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1526) · [decNumber.c:1527](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1527) · [decNumber.c:1528](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1528)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_f3d8c1a3fb1c5518"></a>
## `decNumberMaxMag`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | is C, the result. C may be A and/or B (e.g., X=X?X). This computes C = A ? B, returning the maximum by 754 rules. |
| `arg2` | `const: @decNumber` | is A. This computes C = A ? B, returning the maximum by 754 rules. |
| `arg3` | `const: @decNumber` | is B. This computes C = A ? B, returning the maximum by 754 rules. |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberMaxMag ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape [`decNumberMaxMag`](../number.lm2#L5103):**

```lm2
number\decimal\decnumber\decNumberMaxMag(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [decNumber.c:1555](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1555)

Source: [decNumber.h:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-126) · [LMX adapter: number.lm2:5014](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5014) · [decNumber.c:1548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1548) · [decNumber.c:1549](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1549) · [decNumber.c:1550](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1550) · [decNumber.c:1551](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1551)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_064f0f7cdf65754d"></a>
## `decNumberMin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | is C, the result. C may be A and/or B (e.g., X=X?X). This computes C = A ? B, returning the minimum by 754 rules. |
| `arg2` | `const: @decNumber` | is A. This computes C = A ? B, returning the minimum by 754 rules. |
| `arg3` | `const: @decNumber` | is B. This computes C = A ? B, returning the minimum by 754 rules. |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberMin ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape [`decNumberMin`](../number.lm2#L5112):**

```lm2
number\decimal\decnumber\decNumberMin(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [decNumber.c:1578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1578)

Source: [decNumber.h:127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-127) · [LMX adapter: number.lm2:5014](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5014) · [decNumber.c:1571](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1571) · [decNumber.c:1572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1572) · [decNumber.c:1573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1573) · [decNumber.c:1574](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1574)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_6b36e0c0f89b2ffe"></a>
## `decNumberMinMag`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | is C, the result. C may be A and/or B (e.g., X=X?X). This computes C = A ? B, returning the minimum by 754 rules. |
| `arg2` | `const: @decNumber` | is A. This computes C = A ? B, returning the minimum by 754 rules. |
| `arg3` | `const: @decNumber` | is B. This computes C = A ? B, returning the minimum by 754 rules. |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberMinMag ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape [`decNumberMinMag`](../number.lm2#L5121):**

```lm2
number\decimal\decnumber\decNumberMinMag(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [decNumber.c:1601](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1601)

Source: [decNumber.h:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-128) · [LMX adapter: number.lm2:5014](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5014) · [decNumber.c:1594](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1594) · [decNumber.c:1595](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1595) · [decNumber.c:1596](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1596) · [decNumber.c:1597](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1597)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_e1df28337a7e007f"></a>
## `decNumberMinus`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | is C, the result. C may be A. This computes C = 0 - A. |
| `arg2` | `const: @decNumber` | is A. This computes C = 0 - A. |
| `arg3` | `@decContext` | is the context |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberMinus ( decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape [`decNumberMinus`](../number.lm2#L5307):**

```lm2
number\decimal\decnumber\decNumberMinus(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [decNumber.c:1626](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1626)

Source: [decNumber.h:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-129) · [LMX adapter: number.lm2:5254](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5254) · [decNumber.c:1617](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1617) · [decNumber.c:1618](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1618) · [decNumber.c:1619](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1619)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_3a8588dcde5585a0"></a>
## `decNumberMultiply`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | is C, the result. C may be A and/or B (e.g., X=X+X). This computes C = A x B. |
| `arg2` | `const: @decNumber` | is A. This computes C = A x B. |
| `arg3` | `const: @decNumber` | is B. This computes C = A x B. |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberMultiply ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape [`decNumberMultiply`](../number.lm2#L5129):**

```lm2
number\decimal\decnumber\decNumberMultiply(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [decNumber.c:1900](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1900)

Source: [decNumber.h:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-130) · [LMX adapter: number.lm2:5014](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5014) · [decNumber.c:1893](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1893) · [decNumber.c:1894](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1894) · [decNumber.c:1895](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1895) · [decNumber.c:1896](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1896)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_082948a9eee0edb2"></a>
## `decNumberNextMinus`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | is C, the result. C may be A. This computes C = A - infinitesimal, rounded towards -Infinity. |
| `arg2` | `const: @decNumber` | is A. This computes C = A - infinitesimal, rounded towards -Infinity. |
| `arg3` | `@decContext` | is the context |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberNextMinus ( decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape [`decNumberNextMinus`](../number.lm2#L5315):**

```lm2
number\decimal\decnumber\decNumberNextMinus(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [decNumber.c:1656](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1656)

Source: [decNumber.h:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-157) · [LMX adapter: number.lm2:5254](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5254) · [decNumber.c:1650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1650) · [decNumber.c:1651](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1651) · [decNumber.c:1652](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1652)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_c1ee9b1ddce4b60e"></a>
## `decNumberNextPlus`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | is C, the result. C may be A. This computes C = A + infinitesimal, rounded towards +Infinity. |
| `arg2` | `const: @decNumber` | is A. This computes C = A + infinitesimal, rounded towards +Infinity. |
| `arg3` | `@decContext` | is the context |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberNextPlus ( decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape [`decNumberNextPlus`](../number.lm2#L5323):**

```lm2
number\decimal\decnumber\decNumberNextPlus(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [decNumber.c:1692](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1692)

Source: [decNumber.h:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-158) · [LMX adapter: number.lm2:5254](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5254) · [decNumber.c:1686](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1686) · [decNumber.c:1687](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1687) · [decNumber.c:1688](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1688)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_1ba5712361e6082b"></a>
## `decNumberNextToward`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | is C, the result. C may be A or B.. This computes C = A +/- infinitesimal, rounded towards +/-Infinity in the direction of B, as per 754-1985 nextafter modified during revision but dropped from 754-2008. |
| `arg2` | `const: @decNumber` | is A. This computes C = A +/- infinitesimal, rounded towards +/-Infinity in the direction of B, as per 754-1985 nextafter modified during revision but dropped from 754-2008. |
| `arg3` | `const: @decNumber` | is B. This computes C = A +/- infinitesimal, rounded towards +/-Infinity in the direction of B, as per 754-1985 nextafter modified during revision but dropped from 754-2008. |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberNextToward ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape [`decNumberNextToward`](../number.lm2#L5141):**

```lm2
number\decimal\decnumber\decNumberNextToward(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [decNumber.c:1732](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1732)

Source: [decNumber.h:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-159) · [LMX adapter: number.lm2:5014](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5014) · [decNumber.c:1725](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1725) · [decNumber.c:1726](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1726) · [decNumber.c:1727](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1727) · [decNumber.c:1728](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1728)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_54acd2e1c82beea8"></a>
## `decNumberNormalize`

Previously known as Normalize

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | Destination decimal object receiving the rhs rounded to context and stripped of trailing coefficient zeros. † |
| `arg2` | `const: @decNumber` | Source decimal value for this exponent/normalization operation. † |
| `arg3` | `@decContext` | Arithmetic context supplying rounding/format limits and receiving decimal condition flags from this operation. † |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberNormalize ( decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape [`decNumberNormalize`](../number.lm2#L5333):**

```lm2
number\decimal\decnumber\decNumberNormalize(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [decNumber.c:2302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-2302)

Source: [decNumber.c:2301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-2301) · [decNumber.h:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-131) · [LMX adapter: number.lm2:5254](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5254) · [decNumber.c:2302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-2302) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:5254](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5254)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_2bfb4210f117dca8"></a>
## `decNumberOr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | is C, the result. C may be A and/or B (e.g., X=X\|X). This computes C = A \| B. |
| `arg2` | `const: @decNumber` | is A. This computes C = A \| B. |
| `arg3` | `const: @decNumber` | is B. This computes C = A \| B. |
| `arg4` | `@decContext` | is the context (used for result length and error report) |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberOr ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape [`decNumberOr`](../number.lm2#L5149):**

```lm2
number\decimal\decnumber\decNumberOr(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [decNumber.c:1800](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1800)

Source: [decNumber.h:132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-132) · [LMX adapter: number.lm2:5014](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5014) · [decNumber.c:1790](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1790) · [decNumber.c:1791](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1791) · [decNumber.c:1792](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1792) · [decNumber.c:1793](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1793)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_9f7849a6b5e5aafa"></a>
## `decNumberPlus`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | is C, the result. C may be A. This computes C = 0 + A. |
| `arg2` | `const: @decNumber` | is A. This computes C = 0 + A. |
| `arg3` | `@decContext` | is the context |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberPlus ( decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape [`decNumberPlus`](../number.lm2#L5340):**

```lm2
number\decimal\decnumber\decNumberPlus(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [decNumber.c:1870](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1870)

Source: [decNumber.h:133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-133) · [LMX adapter: number.lm2:5254](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5254) · [decNumber.c:1859](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1859) · [decNumber.c:1860](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1860) · [decNumber.c:1861](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1861)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_22b499bf6aa46b1b"></a>
## `decNumberPower`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | is C, the result. C may be A and/or B (e.g., X=X**X). This computes C = A ** B. |
| `arg2` | `const: @decNumber` | is A. This computes C = A ** B. |
| `arg3` | `const: @decNumber` | is B. This computes C = A ** B. |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberPower ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape [`decNumberPower`](../number.lm2#L5157):**

```lm2
number\decimal\decnumber\decNumberPower(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [decNumber.c:1937](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1937)

Source: [decNumber.h:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-134) · [LMX adapter: number.lm2:5014](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5014) · [decNumber.c:1916](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1916) · [decNumber.c:1917](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1917) · [decNumber.c:1918](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1918) · [decNumber.c:1919](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-1919)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Exponentiation](https://en.wikipedia.org/wiki/Exponentiation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_2cbc4fecf54d0ce8"></a>
## `decNumberQuantize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | is C, the result. C may be A or B. This computes C = op(A, B), where op adjusts the coefficient of C (by rounding or shifting) such that the exponent (-scale) of C has exponent of B. The numerical value of C will equal A, except for the effects of any rounding that occurred. |
| `arg2` | `const: @decNumber` | is A, the number to adjust. This computes C = op(A, B), where op adjusts the coefficient of C (by rounding or shifting) such that the exponent (-scale) of C has exponent of B. The numerical value of C will equal A, except for the effects of any rounding that occurred. |
| `arg3` | `const: @decNumber` | is B, the number with exponent to match. This computes C = op(A, B), where op adjusts the coefficient of C (by rounding or shifting) such that the exponent (-scale) of C has exponent of B. The numerical value of C will equal A, except for the effects of any rounding that occurred. |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberQuantize ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape [`decNumberQuantize`](../number.lm2#L5171):**

```lm2
number\decimal\decnumber\decNumberQuantize(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [decNumber.c:2282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-2282)

Source: [decNumber.h:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-135) · [LMX adapter: number.lm2:5014](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5014) · [decNumber.c:2272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-2272) · [decNumber.c:2273](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-2273) · [decNumber.c:2274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-2274) · [decNumber.c:2275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-2275)

**Further reading:** [DevDocs: Numeric conversions (related C reference)](https://devdocs.io/c/language/conversion) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_15cb34d884e11f88"></a>
## `decNumberReduce`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | Destination decimal object receiving the rhs rounded to context and stripped of trailing coefficient zeros. † |
| `arg2` | `const: @decNumber` | Source decimal value for this exponent/normalization operation. † |
| `arg3` | `@decContext` | Arithmetic context supplying rounding/format limits and receiving decimal condition flags from this operation. † |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberReduce ( decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape [`decNumberReduce`](../number.lm2#L5349):**

```lm2
number\decimal\decnumber\decNumberReduce(input_arg1 input_arg2 input_arg3)
```

<a id="worked-capi_15cb34d884e11f88"></a>
**LMX example · `decNumberReduce`**

Save the address returned by `decNumberReduce` and check it before accessing the data.

```lm2
@number\decimal\decnumber\decNumber: address := number\decimal\decnumber\decNumberReduce(inputDecNumber1 inputDecNumber2 inputDecContext3)
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

**C implementation:** [decNumber.c:2307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-2307)

Source: [decNumber.h:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-136) · [LMX adapter: number.lm2:5254](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5254) · [decNumber.c:2307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-2307) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:5254](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5254)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_3a84f88b7919600b"></a>
## `decNumberRemainder`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | is C, the result. C may be A and/or B (e.g., X=X%X). This computes C = A % B. |
| `arg2` | `const: @decNumber` | is A. This computes C = A % B. |
| `arg3` | `const: @decNumber` | is B. This computes C = A % B. |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberRemainder ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape [`decNumberRemainder`](../number.lm2#L5179):**

```lm2
number\decimal\decnumber\decNumberRemainder(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [decNumber.c:2391](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-2391)

Source: [decNumber.h:137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-137) · [LMX adapter: number.lm2:5014](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5014) · [decNumber.c:2384](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-2384) · [decNumber.c:2385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-2385) · [decNumber.c:2386](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-2386) · [decNumber.c:2387](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-2387)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_e94fca15ee372726"></a>
## `decNumberRemainderNear`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | is C, the result. C may be A and/or B (e.g., X=X%X). This computes C = A % B, where % is the IEEE remainder operator. |
| `arg2` | `const: @decNumber` | is A. This computes C = A % B, where % is the IEEE remainder operator. |
| `arg3` | `const: @decNumber` | is B. This computes C = A % B, where % is the IEEE remainder operator. |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberRemainderNear ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape [`decNumberRemainderNear`](../number.lm2#L5188):**

```lm2
number\decimal\decnumber\decNumberRemainderNear(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [decNumber.c:2414](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-2414)

Source: [decNumber.h:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-138) · [LMX adapter: number.lm2:5014](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5014) · [decNumber.c:2407](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-2407) · [decNumber.c:2408](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-2408) · [decNumber.c:2409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-2409) · [decNumber.c:2410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-2410)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_676b03d3dc53c651"></a>
## `decNumberRescale`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | is C, the result. C may be A or B. This computes C = op(A, B), where op adjusts the coefficient of C (by rounding or shifting) such that the exponent (-scale) of C has the value B. The numerical value of C will equal A, except for the effects of any rounding that occurred. |
| `arg2` | `const: @decNumber` | is A, the number to adjust. This computes C = op(A, B), where op adjusts the coefficient of C (by rounding or shifting) such that the exponent (-scale) of C has the value B. The numerical value of C will equal A, except for the effects of any rounding that occurred. |
| `arg3` | `const: @decNumber` | is B, the requested exponent. This computes C = op(A, B), where op adjusts the coefficient of C (by rounding or shifting) such that the exponent (-scale) of C has the value B. The numerical value of C will equal A, except for the effects of any rounding that occurred. |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberRescale ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape [`decNumberRescale`](../number.lm2#L5202):**

```lm2
number\decimal\decnumber\decNumberRescale(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [decNumber.c:2371](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-2371)

Source: [decNumber.h:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-139) · [LMX adapter: number.lm2:5014](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5014) · [decNumber.c:2361](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-2361) · [decNumber.c:2362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-2362) · [decNumber.c:2363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-2363) · [decNumber.c:2364](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-2364)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_cc5de99d11fa0720"></a>
## `decNumberRotate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | is C, the result. C may be A and/or B (e.g., X=XrotX). This computes C = A rot B (in base ten and rotating set->digits digits). |
| `arg2` | `const: @decNumber` | is A. This computes C = A rot B (in base ten and rotating set->digits digits). |
| `arg3` | `const: @decNumber` | is B, the number of digits to rotate (-ve to right). This computes C = A rot B (in base ten and rotating set->digits digits). |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberRotate ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape [`decNumberRotate`](../number.lm2#L5212):**

```lm2
number\decimal\decnumber\decNumberRotate(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [decNumber.c:2450](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-2450)

Source: [decNumber.h:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-140) · [LMX adapter: number.lm2:5014](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5014) · [decNumber.c:2431](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-2431) · [decNumber.c:2432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-2432) · [decNumber.c:2433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-2433) · [decNumber.c:2434](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-2434)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_e19b2e669755bdc0"></a>
## `decNumberSameQuantum`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | is the result number, which will contain either 0 or 1 |
| `arg2` | `const: @decNumber` | is a number to test |
| `arg3` | `const: @decNumber` | is the second (usually a pattern) |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberSameQuantum ( decNumber * , const decNumber * , const decNumber * )
```

**Native result:** `decNumber *`.

**Call shape [`decNumberSameQuantum`](../number.lm2#L4990):**

```lm2
number\decimal\decnumber\decNumberSameQuantum(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [decNumber.c:2571](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-2571)

Source: [decNumber.h:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-141) · [LMX adapter: number.lm2:4974](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4974) · [decNumber.c:2565](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-2565) · [decNumber.c:2566](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-2566) · [decNumber.c:2567](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-2567)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_3243e96508d10282"></a>
## `decNumberScaleB`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | is C, the result. C may be A or B. This computes C = A x 10**B where B is an integer (q=0) with maximum magnitude 2*(emax+digits). |
| `arg2` | `const: @decNumber` | is A, the number to adjust. This computes C = A x 10**B where B is an integer (q=0) with maximum magnitude 2*(emax+digits). |
| `arg3` | `const: @decNumber` | is B, the requested power of ten to use. This computes C = A x 10**B where B is an integer (q=0) with maximum magnitude 2*(emax+digits). |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberScaleB ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape [`decNumberScaleB`](../number.lm2#L5223):**

```lm2
number\decimal\decnumber\decNumberScaleB(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [decNumber.c:2606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-2606)

Source: [decNumber.h:142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-142) · [LMX adapter: number.lm2:5014](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5014) · [decNumber.c:2597](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-2597) · [decNumber.c:2598](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-2598) · [decNumber.c:2599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-2599) · [decNumber.c:2600](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-2600)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_7618bd67b05fd75a"></a>
## `decNumberSetBCD`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | Decimal object whose coefficient is replaced from the supplied unpacked decimal digits. † |
| `arg2` | `const: @uint8_t` | Input decimal digits, most significant first, one digit per byte. † |
| `arg3` | `uint32_t` | Number of decimal digits in the bcd input array. † |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberSetBCD ( decNumber * , const uint8_t * , uint32_t )
```

**Native result:** `decNumber *`.

**Call shape [`decNumberSetBCD`](../number.lm2#L4932):**

```lm2
number\decimal\decnumber\decNumberSetBCD(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [decNumber.c:3489](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3489)

Source: [decNumber.h:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-107) · [LMX adapter: number.lm2:4923](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4923) · [decNumber.c:3489](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3489) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:4923](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4923)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_739abe9e8a50b74a"></a>
## `decNumberShift`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | is C, the result. C may be A and/or B (e.g., X=X<<X). This computes C = A << B or C = A >> -B (in base ten). |
| `arg2` | `const: @decNumber` | is A. This computes C = A << B or C = A >> -B (in base ten). |
| `arg3` | `const: @decNumber` | is B, the number of digits to shift (-ve to right). This computes C = A << B or C = A >> -B (in base ten). |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberShift ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape [`decNumberShift`](../number.lm2#L5233):**

```lm2
number\decimal\decnumber\decNumberShift(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [decNumber.c:2672](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-2672)

Source: [decNumber.h:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-143) · [LMX adapter: number.lm2:5014](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5014) · [decNumber.c:2656](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-2656) · [decNumber.c:2657](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-2657) · [decNumber.c:2658](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-2658) · [decNumber.c:2659](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-2659)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_82e239f1c8b7471b"></a>
## `decNumberSquareRoot`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | is C, the result. C may be A. This computes C = squareroot(A). |
| `arg2` | `const: @decNumber` | is A. This computes C = squareroot(A). |
| `arg3` | `@decContext` | is the context; note that rounding mode has no effect |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberSquareRoot ( decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape [`decNumberSquareRoot`](../number.lm2#L5356):**

```lm2
number\decimal\decnumber\decNumberSquareRoot(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [decNumber.c:2801](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-2801)

Source: [decNumber.h:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-144) · [LMX adapter: number.lm2:5254](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5254) · [decNumber.c:2734](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-2734) · [decNumber.c:2735](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-2735) · [decNumber.c:2736](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-2736)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_174a33509817b343"></a>
## `decNumberSubtract`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | is C, the result. C may be A and/or B (e.g., X=X-X). This computes C = A - B. |
| `arg2` | `const: @decNumber` | is A. This computes C = A - B. |
| `arg3` | `const: @decNumber` | is B. This computes C = A - B. |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberSubtract ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape [`decNumberSubtract`](../number.lm2#L5241):**

```lm2
number\decimal\decnumber\decNumberSubtract(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [decNumber.c:3143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3143)

Source: [decNumber.h:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-145) · [LMX adapter: number.lm2:5014](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5014) · [decNumber.c:3136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3136) · [decNumber.c:3137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3137) · [decNumber.c:3138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3138) · [decNumber.c:3139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3139)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_808fa7a4ed45747b"></a>
## `decNumberToEngString`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @decNumber` | Decimal value to format as a zero-terminated decimal string. † |
| `arg2` | `@char` | Character data processed by this text operation. † |

**LMX result type:** `@char`.

```c
char * decNumberToEngString ( const decNumber * , char * )
```

**Native result:** `char *`.

**Call shape [`decNumberToEngString`](../number.lm2#L3962):**

```lm2
number\decimal\decnumber\decNumberToEngString(input_arg1 input_arg2)
```

**C implementation:** [decNumber.c:453](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-453)

Source: [decNumber.h:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-103) · [LMX adapter: number.lm2:3955](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3955) · [decNumber.c:453](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-453) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:3955](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3955)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_950d09c9247538d6"></a>
## `decNumberToInt32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @decNumber` | Decimal operand converted to the returned 32-bit integer. † |
| `arg2` | `@decContext` | Arithmetic context supplying rounding/format limits and receiving decimal condition flags from this operation. † |

**LMX result type:** `int32_t`.

```c
int32_t decNumberToInt32 ( const decNumber * , decContext * )
```

**Native result:** `int32_t`.

**Call shape [`decNumberToInt32`](../number.lm2#L4006):**

```lm2
number\decimal\decnumber\decNumberToInt32(input_arg1 input_arg2)
```

**C implementation:** [decNumber.c:369](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-369)

Source: [decNumber.h:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-105) · [LMX adapter: number.lm2:3985](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3985) · [decNumber.c:369](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-369) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:3985](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3985)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_7b2f0ce86c8ecfa2"></a>
## `decNumberToIntegralExact`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | is the result |
| `arg2` | `const: @decNumber` | is input number |
| `arg3` | `@decContext` | is the context |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberToIntegralExact ( decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape [`decNumberToIntegralExact`](../number.lm2#L5363):**

```lm2
number\decimal\decnumber\decNumberToIntegralExact(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [decNumber.c:3176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3176)

Source: [decNumber.h:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-146) · [LMX adapter: number.lm2:5254](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5254) · [decNumber.c:3159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3159) · [decNumber.c:3160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3160) · [decNumber.c:3161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3161)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_7baff53195532044"></a>
## `decNumberToIntegralValue`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | Destination decimal object for the integral rounded value. † |
| `arg2` | `const: @decNumber` | Decimal value to round to an integral decimal value. † |
| `arg3` | `@decContext` | Arithmetic context supplying rounding/format limits and receiving decimal condition flags from this operation. † |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberToIntegralValue ( decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape [`decNumberToIntegralValue`](../number.lm2#L5371):**

```lm2
number\decimal\decnumber\decNumberToIntegralValue(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [decNumber.c:3206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3206)

Source: [decNumber.h:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-147) · [LMX adapter: number.lm2:5254](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5254) · [decNumber.c:3206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3206) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:5254](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5254)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_e6d2118bf042bb2e"></a>
## `decNumberToString`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @decNumber` | Decimal value to format as a zero-terminated decimal string. † |
| `arg2` | `@char` | Character data processed by this text operation. † |

**LMX result type:** `@char`.

```c
char * decNumberToString ( const decNumber * , char * )
```

**Native result:** `char *`.

**Call shape [`decNumberToString`](../number.lm2#L3968):**

```lm2
number\decimal\decnumber\decNumberToString(input_arg1 input_arg2)
```

**C implementation:** [decNumber.c:448](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-448)

Source: [decNumber.h:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-102) · [LMX adapter: number.lm2:3955](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3955) · [decNumber.c:448](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-448) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:3955](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3955)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_b25980f4583e47c0"></a>
## `decNumberToUInt32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @decNumber` | Decimal operand converted to the returned 32-bit integer. † |
| `arg2` | `@decContext` | Arithmetic context supplying rounding/format limits and receiving decimal condition flags from this operation. † |

**LMX result type:** `uint32_t`.

```c
uint32_t decNumberToUInt32 ( const decNumber * , decContext * )
```

**Native result:** `uint32_t`.

**Call shape [`decNumberToUInt32`](../number.lm2#L4018):**

```lm2
number\decimal\decnumber\decNumberToUInt32(input_arg1 input_arg2)
```

**C implementation:** [decNumber.c:405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-405)

Source: [decNumber.h:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-104) · [LMX adapter: number.lm2:4010](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4010) · [decNumber.c:405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-405) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:4010](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4010)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_b489eb12714725c3"></a>
## `decNumberTrim`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | is the number to trim |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberTrim ( decNumber * )
```

**Native result:** `decNumber *`.

**Call shape [`decNumberTrim`](../number.lm2#L6490):**

```lm2
number\decimal\decnumber\decNumberTrim(input_arg1)
```

<a id="worked-capi_b489eb12714725c3"></a>
**LMX example · `decNumberTrim`**

Save the address returned by `decNumberTrim` and check it before accessing the data.

```lm2
@number\decimal\decnumber\decNumber: address := number\decimal\decnumber\decNumberTrim(inputDecNumber1)
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

**C implementation:** [decNumber.c:3558](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3558)

Source: [decNumber.h:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-160) · [LMX adapter: number.lm2:6485](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6485) · [decNumber.c:3551](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3551)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_3ce24317240c3f25"></a>
## `decNumberVersion`

### Arguments

No arguments.

**LMX result type:** `const: @char`.

```c
const char * decNumberVersion ( void )
```

**Native result:** `const char *`.

**Call shape [`decNumberVersion`](../number.lm2#L6119):**

```lm2
number\decimal\decnumber\decNumberVersion()
```

**C implementation:** [decNumber.c:3573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3573)

Source: [decNumber.h:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-161) · [LMX adapter: number.lm2:6109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6109)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_acf919a920a6d31c"></a>
## `decNumberXor`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | is C, the result. C may be A and/or B (e.g., X=X^X). This computes C = A ^ B. |
| `arg2` | `const: @decNumber` | is A. This computes C = A ^ B. |
| `arg3` | `const: @decNumber` | is B. This computes C = A ^ B. |
| `arg4` | `@decContext` | is the context (used for result length and error report) |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberXor ( decNumber * , const decNumber * , const decNumber * , decContext * )
```

**Native result:** `decNumber *`.

**Call shape [`decNumberXor`](../number.lm2#L5249):**

```lm2
number\decimal\decnumber\decNumberXor(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [decNumber.c:3232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3232)

Source: [decNumber.h:148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-148) · [LMX adapter: number.lm2:5014](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5014) · [decNumber.c:3222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3222) · [decNumber.c:3223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3223) · [decNumber.c:3224](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3224) · [decNumber.c:3225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3225)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_77e9bdf974669374"></a>
## `decNumberZero`

Memset is not used as it is much slower in some environments.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decNumber` | is the number to set, with space for one digit |

**LMX result type:** `@decNumber`.

```c
decNumber * decNumberZero ( decNumber * )
```

**Native result:** `decNumber *`.

**Call shape [`decNumberZero`](../number.lm2#L6496):**

```lm2
number\decimal\decnumber\decNumberZero(input_arg1)
```

<a id="worked-capi_77e9bdf974669374"></a>
**LMX example · `decNumberZero`**

Save the address returned by `decNumberZero` and check it before accessing the data.

```lm2
@number\decimal\decnumber\decNumber: address := number\decimal\decnumber\decNumberZero(inputDecNumber1)
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

**C implementation:** [decNumber.c:3586](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3586)

Source: [decNumber.c:3585](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3585) · [decNumber.h:162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.h&lang=en#line-162) · [LMX adapter: number.lm2:6485](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6485) · [decNumber.c:3580](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumber.c&lang=en#line-3580)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_695c0b8d0368871a"></a>
## `decPackedFromNumber`

Conversions

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@uint8_t` | Destination packed-decimal byte array, right aligned, with a trailing sign nibble. † |
| `arg2` | `int32_t` | Length of the packed-decimal bcd array in bytes. † |
| `arg3` | `@int32_t` | Output scale, equal to the negated decimal exponent of dn. † |
| `arg4` | `const: @decNumber` | Source decimal value encoded as packed decimal digits and a sign nibble. † |

**LMX result type:** `@uint8_t`.

```c
uint8_t * decPackedFromNumber ( uint8_t * , int32_t , int32_t * , const decNumber * )
```

**Native result:** `uint8_t *`.

**Call shape [`decPackedFromNumber`](../number.lm2#L6105):**

```lm2
number\decimal\decnumber\decPackedFromNumber(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [decPacked.c:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecPacked.c&lang=en#line-59)

Source: [decPacked.h:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecPacked.h&lang=en#line-46) · [LMX adapter: number.lm2:6093](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6093) · [decPacked.h:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecPacked.h&lang=en#line-47) · [LMX adapter: number.lm2:6093](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6093) · [decPacked.c:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecPacked.c&lang=en#line-59) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:6093](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6093)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_f60686a060749105"></a>
## `decPackedToNumber`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @uint8_t` | Input packed-decimal bytes containing two digits per byte except for the final sign nibble. † |
| `arg2` | `int32_t` | Length of the packed-decimal bcd array in bytes. † |
| `arg3` | `const: @int32_t` | Input scale; its negation becomes the decimal exponent. † |
| `arg4` | `@decNumber` | Destination decimal object decoded from the packed bytes and scale. † |

**LMX result type:** `@decNumber`.

```c
decNumber * decPackedToNumber ( const uint8_t * , int32_t , const int32_t * , decNumber * )
```

**Native result:** `decNumber *`.

**Call shape [`decPackedToNumber`](../number.lm2#L3809):**

```lm2
number\decimal\decnumber\decPackedToNumber(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [decPacked.c:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecPacked.c&lang=en#line-147)

Source: [decPacked.h:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecPacked.h&lang=en#line-49) · [LMX adapter: number.lm2:3797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3797) · [decPacked.c:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecPacked.c&lang=en#line-147) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:3797](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3797)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_5262ae8b8c671a1c"></a>
## `decQuadAbs`

Computational (result is a decQuad)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decQuad` | gets the canonicalized df with sign 0 |
| `arg2` | `const: @decQuad` | is the decFloat to abs |
| `arg3` | `@decContext` | is the context |

**LMX result type:** `@decQuad`.

```c
extern decQuad * decQuadAbs ( decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Call shape [`decQuadAbs`](../number.lm2#L5746):**

```lm2
number\decimal\decnumber\decQuadAbs(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [decBasic.c:1069 (decFloatAbs)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1069)

Source: [decQuad.h:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-104) · [LMX adapter: number.lm2:5736](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5736) · [decQuad.h:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-105) · [LMX adapter: number.lm2:5736](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5736) · [decBasic.c:1058](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1058) · [decQuad.c:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=en#line-61) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:5736](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5736) · [decBasic.c:1059](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1059) · [decBasic.c:1060](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1060)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_379eb11a7e629a62"></a>
## `decQuadAdd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decQuad` | Destination decimal object receiving the rounded sum of dfl and dfr. † |
| `arg2` | `const: @decQuad` | Left (dfl) or right (dfr) decimal addend. † |
| `arg3` | `const: @decQuad` | Left (dfl) or right (dfr) decimal addend. † |
| `arg4` | `@decContext` | Arithmetic context supplying rounding/format limits and receiving decimal condition flags from this operation. † |

**LMX result type:** `@decQuad`.

```c
extern decQuad * decQuadAdd ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Call shape [`decQuadAdd`](../number.lm2#L5567):**

```lm2
number\decimal\decnumber\decQuadAdd(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [decBasic.c:1102 (decFloatAdd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1102)

Source: [decQuad.h:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-106) · [LMX adapter: number.lm2:5555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5555) · [decBasic.c:1102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1102) · [decQuad.c:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=en#line-64) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:5555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5555)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_fa5d03c11c12a315"></a>
## `decQuadAnd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decQuad` | gets the result of ANDing dfl and dfr |
| `arg2` | `const: @decQuad` | is the first decFloat (lhs) |
| `arg3` | `const: @decQuad` | is the second decFloat (rhs) |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decQuad`.

```c
extern decQuad * decQuadAnd ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Call shape [`decQuadAnd`](../number.lm2#L5575):**

```lm2
number\decimal\decnumber\decQuadAnd(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [decBasic.c:1582 (decFloatAnd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1582)

Source: [decQuad.h:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-107) · [LMX adapter: number.lm2:5555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5555) · [decBasic.c:1573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1573) · [decQuad.c:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=en#line-65) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:5555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5555) · [decBasic.c:1574](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1574) · [decBasic.c:1575](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1575) · [decBasic.c:1576](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1576)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_15e59e89f85bcd92"></a>
## `decQuadCanonical`

Copies

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decQuad` | gets the canonicalized df |
| `arg2` | `const: @decQuad` | is the decFloat to copy and make canonical |

**LMX result type:** `@decQuad`.

```c
extern decQuad * decQuadCanonical ( decQuad * , const decQuad * )
```

**Native result:** `decQuad *`.

**Call shape [`decQuadCanonical`](../number.lm2#L5486):**

```lm2
number\decimal\decnumber\decQuadCanonical(input_arg1 input_arg2)
```

<a id="worked-capi_15e59e89f85bcd92"></a>
**LMX example · `decQuadCanonical`**

Save the address returned by `decQuadCanonical` and check it before accessing the data.

```lm2
@number\decimal\decnumber\decQuad: address := number\decimal\decnumber\decQuadCanonical(inputDecQuad1 inputDecQuad2)
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

**C implementation:** [decBasic.c:1611 (decFloatCanonical)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1611)

Source: [decQuad.h:142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-142) · [LMX adapter: number.lm2:5478](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5478) · [decQuad.h:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-143) · [LMX adapter: number.lm2:5478](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5478) · [decBasic.c:1605](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1605) · [decQuad.c:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=en#line-99) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:5478](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5478) · [decBasic.c:1606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1606)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_7c6b18ee2f4851bf"></a>
## `decQuadClass`

Non-computational

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @decQuad` | is the decFloat to test |

**LMX result type:** `enum_decClass`.

```c
extern enum decClass decQuadClass ( const decQuad * )
```

**Native result:** `enum decClass`.

**Call shape [`decQuadClass`](../number.lm2#L6295):**

```lm2
number\decimal\decnumber\decQuadClass(input_arg1)
```

<a id="worked-capi_7c6b18ee2f4851bf"></a>
**LMX example · `decQuadClass`**

Collect the inputs of `decQuadClass` in one method description.

```lm2
ReadDecQuadClass:
    const: @number\decimal\decnumber\decQuad: inputDecQuad1
    return: number\decimal\decnumber\enum_decClass
    run:
        return: number\decimal\decnumber\decQuadClass(inputDecQuad1)
```

Calling `run` yields a `enum_decClass` value that another method of the same input type can receive.

**C implementation:** [decBasic.c:1621 (decFloatClass)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1621)

Source: [decQuad.h:149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-149) · [LMX adapter: number.lm2:6289](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6289) · [decQuad.h:150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-150) · [LMX adapter: number.lm2:6289](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6289) · [decBasic.c:1618](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1618) · [decQuad.c:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=en#line-106) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:6289](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6289)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_922396eebd770d02"></a>
## `decQuadClassString`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @decQuad` | is the decFloat to test |

**LMX result type:** `const: @char`.

```c
extern const char * decQuadClassString ( const decQuad * )
```

**Native result:** `const char *`.

**Call shape [`decQuadClassString`](../number.lm2#L6285):**

```lm2
number\decimal\decnumber\decQuadClassString(input_arg1)
```

**C implementation:** [decBasic.c:1653 (decFloatClassString)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1653)

Source: [decQuad.h:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-151) · [LMX adapter: number.lm2:6280](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6280) · [decBasic.c:1650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1650) · [decQuad.c:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=en#line-109) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:6280](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6280)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_bfa83fae26e60a31"></a>
## `decQuadCompare`

Comparisons

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decQuad` | gets the result of comparing dfl and dfr |
| `arg2` | `const: @decQuad` | is the first decFloat (lhs) |
| `arg3` | `const: @decQuad` | is the second decFloat (rhs) |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decQuad`.

```c
extern decQuad * decQuadCompare ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Call shape [`decQuadCompare`](../number.lm2#L5584):**

```lm2
number\decimal\decnumber\decQuadCompare(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [decBasic.c:1677 (decFloatCompare)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1677)

Source: [decQuad.h:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-136) · [LMX adapter: number.lm2:5555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5555) · [decQuad.h:137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-137) · [LMX adapter: number.lm2:5555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5555) · [decBasic.c:1671](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1671) · [decQuad.c:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=en#line-93) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:5555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5555) · [decBasic.c:1672](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1672) · [decBasic.c:1673](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1673) · [decBasic.c:1674](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1674)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_6a6707d8706aa3ac"></a>
## `decQuadCompareSignal`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decQuad` | gets the result of comparing dfl and dfr |
| `arg2` | `const: @decQuad` | is the first decFloat (lhs) |
| `arg3` | `const: @decQuad` | is the second decFloat (rhs) |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decQuad`.

```c
extern decQuad * decQuadCompareSignal ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Call shape [`decQuadCompareSignal`](../number.lm2#L5592):**

```lm2
number\decimal\decnumber\decQuadCompareSignal(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [decBasic.c:1701 (decFloatCompareSignal)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1701)

Source: [decQuad.h:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-138) · [LMX adapter: number.lm2:5555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5555) · [decBasic.c:1695](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1695) · [decQuad.c:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=en#line-96) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:5555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5555) · [decBasic.c:1696](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1696) · [decBasic.c:1697](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1697) · [decBasic.c:1698](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1698)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_53fcd9b15eaddb46"></a>
## `decQuadCompareTotal`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decQuad` | gets the result of comparing dfl and dfr |
| `arg2` | `const: @decQuad` | is the first decFloat (lhs) |
| `arg3` | `const: @decQuad` | is the second decFloat (rhs) |

**LMX result type:** `@decQuad`.

```c
extern decQuad * decQuadCompareTotal ( decQuad * , const decQuad * , const decQuad * )
```

**Native result:** `decQuad *`.

**Call shape [`decQuadCompareTotal`](../number.lm2#L5518):**

```lm2
number\decimal\decnumber\decQuadCompareTotal(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [decBasic.c:1727 (decFloatCompareTotal)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1727)

Source: [decQuad.h:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-139) · [LMX adapter: number.lm2:5509](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5509) · [decBasic.c:1722](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1722) · [decQuad.c:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=en#line-97) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:5509](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5509) · [decBasic.c:1723](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1723) · [decBasic.c:1724](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1724)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_5171d1b1856921dc"></a>
## `decQuadCompareTotalMag`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decQuad` | gets the result of comparing abs(dfl) and abs(dfr) |
| `arg2` | `const: @decQuad` | is the first decFloat (lhs) |
| `arg3` | `const: @decQuad` | is the second decFloat (rhs) |

**LMX result type:** `@decQuad`.

```c
extern decQuad * decQuadCompareTotalMag ( decQuad * , const decQuad * , const decQuad * )
```

**Native result:** `decQuad *`.

**Call shape [`decQuadCompareTotalMag`](../number.lm2#L5525):**

```lm2
number\decimal\decnumber\decQuadCompareTotalMag(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [decBasic.c:1793 (decFloatCompareTotalMag)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1793)

Source: [decQuad.h:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-140) · [LMX adapter: number.lm2:5509](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5509) · [decBasic.c:1788](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1788) · [decQuad.c:98](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=en#line-98) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:5509](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5509) · [decBasic.c:1789](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1789) · [decBasic.c:1790](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1790)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_311a1f9e2d2060e7"></a>
## `decQuadCopy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decQuad` | gets the copy of dfl |
| `arg2` | `const: @decQuad` | is the decFloat to copy |

**LMX result type:** `@decQuad`.

```c
extern decQuad * decQuadCopy ( decQuad * , const decQuad * )
```

**Native result:** `decQuad *`.

**Call shape [`decQuadCopy`](../number.lm2#L5492):**

```lm2
number\decimal\decnumber\decQuadCopy(input_arg1 input_arg2)
```

**C implementation:** [decBasic.c:1817 (decFloatCopy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1817)

Source: [decQuad.h:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-144) · [LMX adapter: number.lm2:5478](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5478) · [decBasic.c:1811](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1811) · [decQuad.c:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=en#line-102) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:5478](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5478) · [decBasic.c:1812](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1812)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_43990465891fc55e"></a>
## `decQuadCopyAbs`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decQuad` | gets the copy of dfl with sign bit 0 |
| `arg2` | `const: @decQuad` | is the decFloat to copy |

**LMX result type:** `@decQuad`.

```c
extern decQuad * decQuadCopyAbs ( decQuad * , const decQuad * )
```

**Native result:** `decQuad *`.

**Call shape [`decQuadCopyAbs`](../number.lm2#L5498):**

```lm2
number\decimal\decnumber\decQuadCopyAbs(input_arg1 input_arg2)
```

**C implementation:** [decBasic.c:1831 (decFloatCopyAbs)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1831)

Source: [decQuad.h:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-145) · [LMX adapter: number.lm2:5478](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5478) · [decBasic.c:1825](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1825) · [decQuad.c:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=en#line-103) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:5478](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5478) · [decBasic.c:1826](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1826)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_c4d90fb21ebffe82"></a>
## `decQuadCopyNegate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decQuad` | gets the copy of dfl with sign bit inverted |
| `arg2` | `const: @decQuad` | is the decFloat to copy |

**LMX result type:** `@decQuad`.

```c
extern decQuad * decQuadCopyNegate ( decQuad * , const decQuad * )
```

**Native result:** `decQuad *`.

**Call shape [`decQuadCopyNegate`](../number.lm2#L5504):**

```lm2
number\decimal\decnumber\decQuadCopyNegate(input_arg1 input_arg2)
```

**C implementation:** [decBasic.c:1846 (decFloatCopyNegate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1846)

Source: [decQuad.h:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-146) · [LMX adapter: number.lm2:5478](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5478) · [decBasic.c:1840](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1840) · [decQuad.c:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=en#line-104) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:5478](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5478) · [decBasic.c:1841](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1841)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_15f94310d8d06b44"></a>
## `decQuadCopySign`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decQuad` | gets the result of copying dfl with the sign of dfr |
| `arg2` | `const: @decQuad` | is the first decFloat (lhs) |
| `arg3` | `const: @decQuad` | is the second decFloat (rhs) |

**LMX result type:** `@decQuad`.

```c
extern decQuad * decQuadCopySign ( decQuad * , const decQuad * , const decQuad * )
```

**Native result:** `decQuad *`.

**Call shape [`decQuadCopySign`](../number.lm2#L5532):**

```lm2
number\decimal\decnumber\decQuadCopySign(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [decBasic.c:1862 (decFloatCopySign)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1862)

Source: [decQuad.h:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-147) · [LMX adapter: number.lm2:5509](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5509) · [decBasic.c:1855](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1855) · [decQuad.c:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=en#line-105) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:5509](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5509) · [decBasic.c:1856](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1856) · [decBasic.c:1857](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1857)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_1614b84cbfc18272"></a>
## `decQuadDigits`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @decQuad` | Decimal value whose coefficient digit count is returned. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t decQuadDigits ( const decQuad * )
```

**Native result:** `uint32_t`.

**Call shape [`decQuadDigits`](../number.lm2#L6313):**

```lm2
number\decimal\decnumber\decQuadDigits(input_arg1)
```

**C implementation:** [decBasic.c:1891 (decFloatDigits)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1891)

Source: [decQuad.h:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-152) · [LMX adapter: number.lm2:6308](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6308) · [decBasic.c:1891](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1891)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_16bd22f7721edda2"></a>
## `decQuadDivide`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decQuad` | gets the result of dividing dfl by dfr: |
| `arg2` | `const: @decQuad` | is the first decFloat (lhs) |
| `arg3` | `const: @decQuad` | is the second decFloat (rhs) |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decQuad`.

```c
extern decQuad * decQuadDivide ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Call shape [`decQuadDivide`](../number.lm2#L5600):**

```lm2
number\decimal\decnumber\decQuadDivide(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [decBasic.c:1963 (decFloatDivide)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1963)

Source: [decQuad.h:108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-108) · [LMX adapter: number.lm2:5555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5555) · [decBasic.c:1955](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1955) · [decQuad.c:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=en#line-66) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:5555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5555) · [decBasic.c:1956](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1956) · [decBasic.c:1957](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1957) · [decBasic.c:1958](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1958)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_dd0e1c78b59106cb"></a>
## `decQuadDivideInteger`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decQuad` | gets the result of dividing dfl by dfr: |
| `arg2` | `const: @decQuad` | is the first decFloat (lhs) |
| `arg3` | `const: @decQuad` | is the second decFloat (rhs) |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decQuad`.

```c
extern decQuad * decQuadDivideInteger ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Call shape [`decQuadDivideInteger`](../number.lm2#L5608):**

```lm2
number\decimal\decnumber\decQuadDivideInteger(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [decBasic.c:1979 (decFloatDivideInteger)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1979)

Source: [decQuad.h:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-109) · [LMX adapter: number.lm2:5555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5555) · [decBasic.c:1972](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1972) · [decQuad.c:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=en#line-67) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:5555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5555) · [decBasic.c:1973](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1973) · [decBasic.c:1974](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1974) · [decBasic.c:1975](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1975)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_c15c8f260089248b"></a>
## `decQuadFMA`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decQuad` | gets the result of (dfl*dfr)+dff with a single rounding |
| `arg2` | `const: @decQuad` | is the first decFloat (lhs) |
| `arg3` | `const: @decQuad` | is the second decFloat (rhs) |
| `arg4` | `const: @decQuad` | is the final decFloat (fhs) |
| `arg5` | `@decContext` | is the context |

**LMX result type:** `@decQuad`.

```c
extern decQuad * decQuadFMA ( decQuad * , const decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Call shape [`decQuadFMA`](../number.lm2#L5550):**

```lm2
number\decimal\decnumber\decQuadFMA(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
```

**C implementation:** [decBasic.c:1996 (decFloatFMA)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1996)

Source: [decQuad.h:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-110) · [LMX adapter: number.lm2:5537](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5537) · [decBasic.c:1988](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1988) · [decQuad.c:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=en#line-68) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:5537](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5537) · [decBasic.c:1989](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1989) · [decBasic.c:1990](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1990) · [decBasic.c:1991](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1991) · [decBasic.c:1992](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-1992)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_72816b36f55f256d"></a>
## `decQuadFromBCD`

Utilities and conversions, extractors, etc.)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decQuad` | is the target decFloat |
| `arg2` | `int32_t` | is the in-range unbiased exponent, q, or a special value in the form returned by decFloatGetExponent |
| `arg3` | `const: @uint8_t` | holds DECPMAX digits to set the coefficient from, one digit in each byte (BCD8 encoding); the first (MSD) is ignored if df is a NaN; all are ignored if df is infinite. All bytes must be in 0-9; results are undefined otherwise. |
| `arg4` | `int32_t` | is DECFLOAT_Sign to set the sign bit, 0 otherwise |

**LMX result type:** `@decQuad`.

```c
extern decQuad * decQuadFromBCD ( decQuad * , int32_t , const uint8_t * , int32_t )
```

**Native result:** `decQuad *`.

**Call shape [`decQuadFromBCD`](../number.lm2#L5473):**

```lm2
number\decimal\decnumber\decQuadFromBCD(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [decCommon.c:577 (decFloatFromBCD)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-577)

Source: [decQuad.h:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-82) · [LMX adapter: number.lm2:5458](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5458) · [decQuad.h:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-83) · [LMX adapter: number.lm2:5458](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5458) · [decCommon.c:565](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-565) · [decQuad.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=en#line-37) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:5458](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5458) · [decCommon.c:566](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-566) · [decCommon.c:568](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-568) · [decCommon.c:572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-572)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_d384c570acc8ebe3"></a>
## `decQuadFromInt32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decQuad` | Destination decimal object receiving the supplied native integer exactly. † |
| `arg2` | `int32_t` | Signed or unsigned 32-bit integer to convert to a decimal value. † |

**LMX result type:** `@decQuad`.

```c
extern decQuad * decQuadFromInt32 ( decQuad * , int32_t )
```

**Native result:** `decQuad *`.

**Call shape [`decQuadFromInt32`](../number.lm2#L5425):**

```lm2
number\decimal\decnumber\decQuadFromInt32(input_arg1 input_arg2)
```

**C implementation:** [decBasic.c:2274 (decFloatFromInt32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2274)

Source: [decQuad.h:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-84) · [LMX adapter: number.lm2:5418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5418) · [decBasic.c:2274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2274) · [decQuad.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=en#line-40) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:5418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5418)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_dc732c1322a4da4c"></a>
## `decQuadFromPacked`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decQuad` | is the target decFloat |
| `arg2` | `int32_t` | is the in-range unbiased exponent, q, or a special value in the form returned by decFloatGetExponent |
| `arg3` | `const: @uint8_t` | holds DECPMAX packed decimal digits plus a sign nibble (all 6 codes are OK); the first (MSD) is ignored if df is a NaN and all except sign are ignored if df is infinite. For DOUBLE and QUAD the first (pad) nibble is also ignored in all cases. All coefficient nibbles must be in 0-9 and sign in A-F; results are undefined otherwise. |

**LMX result type:** `@decQuad`.

```c
extern decQuad * decQuadFromPacked ( decQuad * , int32_t , const uint8_t * )
```

**Native result:** `decQuad *`.

**Call shape [`decQuadFromPacked`](../number.lm2#L5443):**

```lm2
number\decimal\decnumber\decQuadFromPacked(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [decCommon.c:664 (decFloatFromPacked)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-664)

Source: [decQuad.h:85](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-85) · [LMX adapter: number.lm2:5430](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5430) · [decCommon.c:651](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-651) · [decQuad.c:41](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=en#line-41) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:5430](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5430) · [decCommon.c:652](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-652) · [decCommon.c:654](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-654)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_49daef7eacc123c6"></a>
## `decQuadFromPackedChecked`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decQuad` | is the target decFloat |
| `arg2` | `int32_t` | is the in-range unbiased exponent, q, or a special value in the form returned by decFloatGetExponent |
| `arg3` | `const: @uint8_t` | holds DECPMAX packed decimal digits plus a sign nibble (all 6 codes are OK); the first (MSD) must be 0 if df is a NaN and all digits must be 0 if df is infinite. For DOUBLE and QUAD the first (pad) nibble must be 0. All coefficient nibbles must be in 0-9 and sign in A-F. |

**LMX result type:** `@decQuad`.

```c
extern decQuad * decQuadFromPackedChecked ( decQuad * , int32_t , const uint8_t * )
```

**Native result:** `decQuad *`.

**Call shape [`decQuadFromPackedChecked`](../number.lm2#L5453):**

```lm2
number\decimal\decnumber\decQuadFromPackedChecked(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [decCommon.c:708 (decFloatFromPackedChecked)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-708)

Source: [decQuad.h:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-86) · [LMX adapter: number.lm2:5430](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5430) · [decCommon.c:693](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-693) · [decQuad.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=en#line-42) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:5430](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5430) · [decCommon.c:694](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-694) · [decCommon.c:696](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-696)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_05207857cfaa479e"></a>
## `decQuadFromString`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decQuad` | is the decFloat format number which gets the result of the conversion |
| `arg2` | `const: @char` | is the character string which should contain a valid number (which may be a special value), \0-terminated If there are too many significant digits in the coefficient it will be rounded. |
| `arg3` | `@decContext` | is the context |

**LMX result type:** `@decQuad`.

```c
extern decQuad * decQuadFromString ( decQuad * , const char * , decContext * )
```

**Native result:** `decQuad *`.

**Call shape [`decQuadFromString`](../number.lm2#L5398):**

```lm2
number\decimal\decnumber\decQuadFromString(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [decCommon.c:776 (decFloatFromString)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-776)

Source: [decQuad.h:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-87) · [LMX adapter: number.lm2:5388](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5388) · [decCommon.c:757](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-757) · [decQuad.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=en#line-43) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:5388](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5388) · [decCommon.c:759](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-759) · [decCommon.c:763](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-763)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_a1c7d2bb66cd75c5"></a>
## `decQuadFromUInt32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decQuad` | Destination decimal object receiving the supplied native integer exactly. † |
| `arg2` | `uint32_t` | Signed or unsigned 32-bit integer to convert to a decimal value. † |

**LMX result type:** `@decQuad`.

```c
extern decQuad * decQuadFromUInt32 ( decQuad * , uint32_t )
```

**Native result:** `decQuad *`.

**Call shape [`decQuadFromUInt32`](../number.lm2#L5847):**

```lm2
number\decimal\decnumber\decQuadFromUInt32(input_arg1 input_arg2)
```

**C implementation:** [decBasic.c:2309 (decFloatFromUInt32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2309)

Source: [decQuad.h:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-88) · [LMX adapter: number.lm2:5840](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5840) · [decBasic.c:2309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2309) · [decQuad.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=en#line-44) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:5840](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5840)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_6832a3cedc6ae7c0"></a>
## `decQuadGetCoefficient`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @decQuad` | is the decFloat from which to extract the coefficient |
| `arg2` | `@uint8_t` | is where DECPMAX bytes will be written, one BCD digit in each byte (BCD8 encoding); if df is a NaN the first byte will be zero, and if it is infinite they will all be zero |

**LMX result type:** `int32_t`.

```c
extern int32_t decQuadGetCoefficient ( const decQuad * , uint8_t * )
```

**Native result:** `int32_t`.

**Call shape [`decQuadGetCoefficient`](../number.lm2#L4147):**

```lm2
number\decimal\decnumber\decQuadGetCoefficient(input_arg1 input_arg2)
```

**C implementation:** [decCommon.c:1058 (decFloatGetCoefficient)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1058)

Source: [decQuad.h:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-89) · [LMX adapter: number.lm2:4139](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4139) · [decCommon.c:1047](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1047) · [decQuad.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=en#line-46) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:4139](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4139) · [decCommon.c:1048](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1048)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_3d485108e85aacfe"></a>
## `decQuadGetExponent`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @decQuad` | is the decFloat from which to extract the exponent |

**LMX result type:** `int32_t`.

```c
extern int32_t decQuadGetExponent ( const decQuad * )
```

**Native result:** `int32_t`.

**Call shape [`decQuadGetExponent`](../number.lm2#L6304):**

```lm2
number\decimal\decnumber\decQuadGetExponent(input_arg1)
```

**C implementation:** [decCommon.c:1078 (decFloatGetExponent)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1078)

Source: [decQuad.h:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-90) · [LMX adapter: number.lm2:6299](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6299) · [decCommon.c:1070](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1070) · [decQuad.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=en#line-47) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:6299](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6299)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_a57cd15b133a59f5"></a>
## `decQuadInvert`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decQuad` | gets the result of INVERTing df |
| `arg2` | `const: @decQuad` | is the decFloat to invert |
| `arg3` | `@decContext` | is the context |

**LMX result type:** `@decQuad`.

```c
extern decQuad * decQuadInvert ( decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Call shape [`decQuadInvert`](../number.lm2#L5753):**

```lm2
number\decimal\decnumber\decQuadInvert(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [decBasic.c:2339 (decFloatInvert)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2339)

Source: [decQuad.h:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-111) · [LMX adapter: number.lm2:5736](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5736) · [decBasic.c:2331](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2331) · [decQuad.c:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=en#line-69) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:5736](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5736) · [decBasic.c:2332](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2332) · [decBasic.c:2333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2333)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_19c15d4329b203dc"></a>
## `decQuadIsCanonical`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @decQuad` | Decimal operand tested for canonical encoding. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t decQuadIsCanonical ( const decQuad * )
```

**Native result:** `uint32_t`.

**Call shape [`decQuadIsCanonical`](../number.lm2#L6318):**

```lm2
number\decimal\decnumber\decQuadIsCanonical(input_arg1)
```

**C implementation:** [decBasic.c:2367 (decFloatIsCanonical)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2367)

Source: [decQuad.h:153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-153) · [LMX adapter: number.lm2:6308](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6308) · [decBasic.c:2367](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2367) · [decQuad.c:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=en#line-111) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:6308](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6308)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_9b6a6db9be4c643b"></a>
## `decQuadIsFinite`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @decQuad` | Decimal operand tested for finiteness. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t decQuadIsFinite ( const decQuad * )
```

**Native result:** `uint32_t`.

**Call shape [`decQuadIsFinite`](../number.lm2#L6323):**

```lm2
number\decimal\decnumber\decQuadIsFinite(input_arg1)
```

**C implementation:** [decBasic.c:2409 (decFloatIsFinite)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2409)

Source: [decQuad.h:154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-154) · [LMX adapter: number.lm2:6308](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6308) · [decBasic.c:2409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2409) · [decQuad.c:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=en#line-112) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:6308](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6308)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_374ed0348890e16a"></a>
## `decQuadIsInfinite`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @decQuad` | Decimal operand tested for infinity. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t decQuadIsInfinite ( const decQuad * )
```

**Native result:** `uint32_t`.

**Call shape [`decQuadIsInfinite`](../number.lm2#L6328):**

```lm2
number\decimal\decnumber\decQuadIsInfinite(input_arg1)
```

**C implementation:** [decBasic.c:2412 (decFloatIsInfinite)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2412)

Source: [decQuad.h:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-157) · [LMX adapter: number.lm2:6308](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6308) · [decBasic.c:2412](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2412) · [decQuad.c:113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=en#line-113) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:6308](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6308)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_2b75e21bd76bca36"></a>
## `decQuadIsInteger`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @decQuad` | Decimal operand tested for integral numerical value. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t decQuadIsInteger ( const decQuad * )
```

**Native result:** `uint32_t`.

**Call shape [`decQuadIsInteger`](../number.lm2#L6333):**

```lm2
number\decimal\decnumber\decQuadIsInteger(input_arg1)
```

**C implementation:** [decBasic.c:2415 (decFloatIsInteger)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2415)

Source: [decQuad.h:155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-155) · [LMX adapter: number.lm2:6308](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6308) · [decBasic.c:2415](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2415) · [decQuad.c:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=en#line-114) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:6308](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6308)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_9aa9d19ac65da2bd"></a>
## `decQuadIsLogical`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @decQuad` | Decimal operand tested for nonnegative exponent-zero value containing only coefficient digits 0 and 1. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t decQuadIsLogical ( const decQuad * )
```

**Native result:** `uint32_t`.

**Call shape [`decQuadIsLogical`](../number.lm2#L6339):**

```lm2
number\decimal\decnumber\decQuadIsLogical(input_arg1)
```

**C implementation:** [decBasic.c:2418 (decFloatIsLogical)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2418)

Source: [decQuad.h:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-156) · [LMX adapter: number.lm2:6308](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6308) · [decBasic.c:2418](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2418) · [decQuad.c:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=en#line-115) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:6308](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6308)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_0a5680cbcf8b3601"></a>
## `decQuadIsNaN`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @decQuad` | Decimal operand tested for NaN classification. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t decQuadIsNaN ( const decQuad * )
```

**Native result:** `uint32_t`.

**Call shape [`decQuadIsNaN`](../number.lm2#L6344):**

```lm2
number\decimal\decnumber\decQuadIsNaN(input_arg1)
```

**C implementation:** [decBasic.c:2421 (decFloatIsNaN)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2421)

Source: [decQuad.h:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-158) · [LMX adapter: number.lm2:6308](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6308) · [decBasic.c:2421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2421) · [decQuad.c:116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=en#line-116) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:6308](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6308)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_c0cd1e990ad4996c"></a>
## `decQuadIsNegative`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @decQuad` | Decimal operand tested for negative numerical sign. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t decQuadIsNegative ( const decQuad * )
```

**Native result:** `uint32_t`.

**Call shape [`decQuadIsNegative`](../number.lm2#L6349):**

```lm2
number\decimal\decnumber\decQuadIsNegative(input_arg1)
```

**C implementation:** [decBasic.c:2424 (decFloatIsNegative)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2424)

Source: [decQuad.h:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-159) · [LMX adapter: number.lm2:6308](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6308) · [decBasic.c:2424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2424) · [decQuad.c:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=en#line-117) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:6308](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6308)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_545ff471fdaa6145"></a>
## `decQuadIsNormal`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @decQuad` | Decimal operand tested for normal finite classification. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t decQuadIsNormal ( const decQuad * )
```

**Native result:** `uint32_t`.

**Call shape [`decQuadIsNormal`](../number.lm2#L6354):**

```lm2
number\decimal\decnumber\decQuadIsNormal(input_arg1)
```

**C implementation:** [decBasic.c:2427 (decFloatIsNormal)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2427)

Source: [decQuad.h:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-160) · [LMX adapter: number.lm2:6308](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6308) · [decBasic.c:2427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2427) · [decQuad.c:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=en#line-118) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:6308](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6308)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_e619483da43eae93"></a>
## `decQuadIsPositive`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @decQuad` | Decimal operand tested for positive numerical sign. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t decQuadIsPositive ( const decQuad * )
```

**Native result:** `uint32_t`.

**Call shape [`decQuadIsPositive`](../number.lm2#L6359):**

```lm2
number\decimal\decnumber\decQuadIsPositive(input_arg1)
```

**C implementation:** [decBasic.c:2436 (decFloatIsPositive)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2436)

Source: [decQuad.h:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-161) · [LMX adapter: number.lm2:6308](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6308) · [decBasic.c:2436](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2436) · [decQuad.c:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=en#line-119) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:6308](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6308)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_7f62b4e285bd603f"></a>
## `decQuadIsSignaling`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @decQuad` | Decimal operand tested for signaling NaN classification. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t decQuadIsSignaling ( const decQuad * )
```

**Native result:** `uint32_t`.

**Call shape [`decQuadIsSignaling`](../number.lm2#L6364):**

```lm2
number\decimal\decnumber\decQuadIsSignaling(input_arg1)
```

**C implementation:** [decBasic.c:2439 (decFloatIsSignaling)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2439)

Source: [decQuad.h:162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-162) · [LMX adapter: number.lm2:6308](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6308) · [decBasic.c:2439](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2439) · [decQuad.c:120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=en#line-120) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:6308](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6308)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_b2e8103fca5dfb4a"></a>
## `decQuadIsSignalling`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @decQuad` | Decimal operand tested for signaling NaN classification. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t decQuadIsSignalling ( const decQuad * )
```

**Native result:** `uint32_t`.

**Call shape [`decQuadIsSignalling`](../number.lm2#L6369):**

```lm2
number\decimal\decnumber\decQuadIsSignalling(input_arg1)
```

**C implementation:** [decBasic.c:2442 (decFloatIsSignalling)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2442)

Source: [decQuad.h:163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-163) · [LMX adapter: number.lm2:6308](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6308) · [decBasic.c:2442](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2442) · [decQuad.c:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=en#line-121) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:6308](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6308)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_478e792455e47f00"></a>
## `decQuadIsSigned`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @decQuad` | Decimal operand tested for set sign bit, including signed zero or NaN. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t decQuadIsSigned ( const decQuad * )
```

**Native result:** `uint32_t`.

**Call shape [`decQuadIsSigned`](../number.lm2#L6374):**

```lm2
number\decimal\decnumber\decQuadIsSigned(input_arg1)
```

**C implementation:** [decBasic.c:2445 (decFloatIsSigned)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2445)

Source: [decQuad.h:164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-164) · [LMX adapter: number.lm2:6308](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6308) · [decBasic.c:2445](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2445) · [decQuad.c:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=en#line-122) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:6308](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6308)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_46b4d449801064a2"></a>
## `decQuadIsSubnormal`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @decQuad` | Decimal operand tested for subnormal classification. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t decQuadIsSubnormal ( const decQuad * )
```

**Native result:** `uint32_t`.

**Call shape [`decQuadIsSubnormal`](../number.lm2#L6379):**

```lm2
number\decimal\decnumber\decQuadIsSubnormal(input_arg1)
```

**C implementation:** [decBasic.c:2448 (decFloatIsSubnormal)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2448)

Source: [decQuad.h:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-165) · [LMX adapter: number.lm2:6308](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6308) · [decBasic.c:2448](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2448) · [decQuad.c:123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=en#line-123) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:6308](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6308)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_482b7ae5b6eb98b4"></a>
## `decQuadIsZero`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @decQuad` | Decimal operand tested for zero numerical value. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t decQuadIsZero ( const decQuad * )
```

**Native result:** `uint32_t`.

**Call shape [`decQuadIsZero`](../number.lm2#L6384):**

```lm2
number\decimal\decnumber\decQuadIsZero(input_arg1)
```

**C implementation:** [decBasic.c:2456 (decFloatIsZero)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2456)

Source: [decQuad.h:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-166) · [LMX adapter: number.lm2:6308](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6308) · [decBasic.c:2456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2456) · [decQuad.c:124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=en#line-124) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:6308](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6308)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_3fcdfeb0e19a5415"></a>
## `decQuadLogB`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decQuad` | gets the adjusted exponent as an integer, or a NaN etc. |
| `arg2` | `const: @decQuad` | is the decFloat to be examined |
| `arg3` | `@decContext` | is the context |

**LMX result type:** `@decQuad`.

```c
extern decQuad * decQuadLogB ( decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Call shape [`decQuadLogB`](../number.lm2#L5760):**

```lm2
number\decimal\decnumber\decQuadLogB(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [decBasic.c:2475 (decFloatLogB)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2475)

Source: [decQuad.h:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-112) · [LMX adapter: number.lm2:5736](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5736) · [decBasic.c:2463](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2463) · [decQuad.c:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=en#line-70) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:5736](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5736) · [decBasic.c:2464](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2464) · [decBasic.c:2465](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2465)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_d9f1bf633cf763ce"></a>
## `decQuadMax`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decQuad` | gets the chosen decFloat |
| `arg2` | `const: @decQuad` | is the first decFloat (lhs) |
| `arg3` | `const: @decQuad` | is the second decFloat (rhs) |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decQuad`.

```c
extern decQuad * decQuadMax ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Call shape [`decQuadMax`](../number.lm2#L5616):**

```lm2
number\decimal\decnumber\decQuadMax(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [decBasic.c:2519 (decFloatMax)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2519)

Source: [decQuad.h:113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-113) · [LMX adapter: number.lm2:5555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5555) · [decBasic.c:2511](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2511) · [decQuad.c:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=en#line-71) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:5555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5555) · [decBasic.c:2512](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2512) · [decBasic.c:2513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2513) · [decBasic.c:2514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2514)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_f87f10d2dd7114db"></a>
## `decQuadMaxMag`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decQuad` | gets the chosen decFloat |
| `arg2` | `const: @decQuad` | is the first decFloat (lhs) |
| `arg3` | `const: @decQuad` | is the second decFloat (rhs) |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decQuad`.

```c
extern decQuad * decQuadMaxMag ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Call shape [`decQuadMaxMag`](../number.lm2#L5624):**

```lm2
number\decimal\decnumber\decQuadMaxMag(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [decBasic.c:2552 (decFloatMaxMag)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2552)

Source: [decQuad.h:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-114) · [LMX adapter: number.lm2:5555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5555) · [decBasic.c:2543](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2543) · [decQuad.c:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=en#line-72) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:5555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5555) · [decBasic.c:2544](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2544) · [decBasic.c:2545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2545) · [decBasic.c:2546](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2546)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_06fe49c682046e35"></a>
## `decQuadMin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decQuad` | gets the chosen decFloat |
| `arg2` | `const: @decQuad` | is the first decFloat (lhs) |
| `arg3` | `const: @decQuad` | is the second decFloat (rhs) |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decQuad`.

```c
extern decQuad * decQuadMin ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Call shape [`decQuadMin`](../number.lm2#L5632):**

```lm2
number\decimal\decnumber\decQuadMin(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [decBasic.c:2578 (decFloatMin)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2578)

Source: [decQuad.h:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-115) · [LMX adapter: number.lm2:5555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5555) · [decBasic.c:2570](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2570) · [decQuad.c:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=en#line-73) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:5555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5555) · [decBasic.c:2571](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2571) · [decBasic.c:2572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2572) · [decBasic.c:2573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2573)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_4da224abc3359f56"></a>
## `decQuadMinMag`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decQuad` | gets the chosen decFloat |
| `arg2` | `const: @decQuad` | is the first decFloat (lhs) |
| `arg3` | `const: @decQuad` | is the second decFloat (rhs) |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decQuad`.

```c
extern decQuad * decQuadMinMag ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Call shape [`decQuadMinMag`](../number.lm2#L5640):**

```lm2
number\decimal\decnumber\decQuadMinMag(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [decBasic.c:2611 (decFloatMinMag)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2611)

Source: [decQuad.h:116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-116) · [LMX adapter: number.lm2:5555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5555) · [decBasic.c:2602](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2602) · [decQuad.c:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=en#line-74) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:5555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5555) · [decBasic.c:2603](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2603) · [decBasic.c:2604](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2604) · [decBasic.c:2605](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2605)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_18fe58ef3ee48548"></a>
## `decQuadMinus`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decQuad` | gets the canonicalized 0-df |
| `arg2` | `const: @decQuad` | is the decFloat to minus |
| `arg3` | `@decContext` | is the context |

**LMX result type:** `@decQuad`.

```c
extern decQuad * decQuadMinus ( decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Call shape [`decQuadMinus`](../number.lm2#L5767):**

```lm2
number\decimal\decnumber\decQuadMinus(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [decBasic.c:2640 (decFloatMinus)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2640)

Source: [decQuad.h:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-117) · [LMX adapter: number.lm2:5736](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5736) · [decBasic.c:2629](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2629) · [decQuad.c:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=en#line-75) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:5736](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5736) · [decBasic.c:2630](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2630) · [decBasic.c:2631](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2631)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_ff474e1d2976eccc"></a>
## `decQuadMultiply`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decQuad` | gets the result of multiplying dfl and dfr: |
| `arg2` | `const: @decQuad` | is the first decFloat (lhs) |
| `arg3` | `const: @decQuad` | is the second decFloat (rhs) |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decQuad`.

```c
extern decQuad * decQuadMultiply ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Call shape [`decQuadMultiply`](../number.lm2#L5648):**

```lm2
number\decimal\decnumber\decQuadMultiply(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [decBasic.c:2659 (decFloatMultiply)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2659)

Source: [decQuad.h:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-118) · [LMX adapter: number.lm2:5555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5555) · [decBasic.c:2652](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2652) · [decQuad.c:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=en#line-76) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:5555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5555) · [decBasic.c:2653](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2653) · [decBasic.c:2654](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2654) · [decBasic.c:2655](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2655)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_a7f79c395216d5bf"></a>
## `decQuadNextMinus`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decQuad` | gets the next lesser decFloat |
| `arg2` | `const: @decQuad` | is the decFloat to start with |
| `arg3` | `@decContext` | is the context |

**LMX result type:** `@decQuad`.

```c
extern decQuad * decQuadNextMinus ( decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Call shape [`decQuadNextMinus`](../number.lm2#L5774):**

```lm2
number\decimal\decnumber\decQuadNextMinus(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [decBasic.c:2692 (decFloatNextMinus)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2692)

Source: [decQuad.h:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-119) · [LMX adapter: number.lm2:5736](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5736) · [decBasic.c:2684](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2684) · [decQuad.c:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=en#line-77) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:5736](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5736) · [decBasic.c:2685](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2685) · [decBasic.c:2686](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2686)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_4187075ba1cd819e"></a>
## `decQuadNextPlus`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decQuad` | gets the next larger decFloat |
| `arg2` | `const: @decQuad` | is the decFloat to start with |
| `arg3` | `@decContext` | is the context |

**LMX result type:** `@decQuad`.

```c
extern decQuad * decQuadNextPlus ( decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Call shape [`decQuadNextPlus`](../number.lm2#L5781):**

```lm2
number\decimal\decnumber\decQuadNextPlus(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [decBasic.c:2735 (decFloatNextPlus)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2735)

Source: [decQuad.h:120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-120) · [LMX adapter: number.lm2:5736](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5736) · [decBasic.c:2727](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2727) · [decQuad.c:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=en#line-78) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:5736](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5736) · [decBasic.c:2728](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2728) · [decBasic.c:2729](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2729)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_6b2ff677e0805733"></a>
## `decQuadNextToward`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decQuad` | gets the next decFloat |
| `arg2` | `const: @decQuad` | is the decFloat to start with |
| `arg3` | `const: @decQuad` | is the decFloat to move toward |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decQuad`.

```c
extern decQuad * decQuadNextToward ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Call shape [`decQuadNextToward`](../number.lm2#L5656):**

```lm2
number\decimal\decnumber\decQuadNextToward(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [decBasic.c:2781 (decFloatNextToward)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2781)

Source: [decQuad.h:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-121) · [LMX adapter: number.lm2:5555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5555) · [decBasic.c:2771](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2771) · [decQuad.c:79](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=en#line-79) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:5555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5555) · [decBasic.c:2772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2772) · [decBasic.c:2773](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2773) · [decBasic.c:2774](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2774)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_6c0bc4e5740f232e"></a>
## `decQuadOr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decQuad` | gets the result of ORing dfl and dfr |
| `arg2` | `const: @decQuad` | is the first decFloat (lhs) |
| `arg3` | `const: @decQuad` | is the second decFloat (rhs) |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decQuad`.

```c
extern decQuad * decQuadOr ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Call shape [`decQuadOr`](../number.lm2#L5664):**

```lm2
number\decimal\decnumber\decQuadOr(input_arg1 input_arg2 input_arg3 input_arg4)
```

<a id="worked-capi_6c0bc4e5740f232e"></a>
**LMX example · `decQuadOr`**

Save the address returned by `decQuadOr` and check it before accessing the data.

```lm2
@number\decimal\decnumber\decQuad: address := number\decimal\decnumber\decQuadOr(inputDecQuad1 inputDecQuad2 inputDecQuad3 inputDecContext4)
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

**C implementation:** [decBasic.c:2845 (decFloatOr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2845)

Source: [decQuad.h:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-122) · [LMX adapter: number.lm2:5555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5555) · [decBasic.c:2836](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2836) · [decQuad.c:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=en#line-80) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:5555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5555) · [decBasic.c:2837](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2837) · [decBasic.c:2838](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2838) · [decBasic.c:2839](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2839)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_11128a84c094657f"></a>
## `decQuadPlus`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decQuad` | gets the canonicalized 0+df |
| `arg2` | `const: @decQuad` | is the decFloat to plus |
| `arg3` | `@decContext` | is the context |

**LMX result type:** `@decQuad`.

```c
extern decQuad * decQuadPlus ( decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Call shape [`decQuadPlus`](../number.lm2#L5788):**

```lm2
number\decimal\decnumber\decQuadPlus(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [decBasic.c:2879 (decFloatPlus)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2879)

Source: [decQuad.h:123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-123) · [LMX adapter: number.lm2:5736](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5736) · [decBasic.c:2868](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2868) · [decQuad.c:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=en#line-81) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:5736](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5736) · [decBasic.c:2869](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2869) · [decBasic.c:2870](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2870)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_a844711870e55c8d"></a>
## `decQuadQuantize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decQuad` | gets the result of quantizing dfl to match dfr |
| `arg2` | `const: @decQuad` | is the first decFloat (lhs) |
| `arg3` | `const: @decQuad` | is the second decFloat (rhs), which sets the exponent |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decQuad`.

```c
extern decQuad * decQuadQuantize ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Call shape [`decQuadQuantize`](../number.lm2#L5672):**

```lm2
number\decimal\decnumber\decQuadQuantize(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [decBasic.c:2899 (decFloatQuantize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2899)

Source: [decQuad.h:124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-124) · [LMX adapter: number.lm2:5555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5555) · [decBasic.c:2890](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2890) · [decQuad.c:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=en#line-82) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:5555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5555) · [decBasic.c:2891](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2891) · [decBasic.c:2892](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2892) · [decBasic.c:2893](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-2893)

**Further reading:** [DevDocs: Numeric conversions (related C reference)](https://devdocs.io/c/language/conversion) · [Wikipedia: Rounding](https://en.wikipedia.org/wiki/Rounding) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_588137a24a5c4945"></a>
## `decQuadRadix`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @decQuad` | is any decFloat of this format |

**LMX result type:** `uint32_t`.

```c
extern uint32_t decQuadRadix ( const decQuad * )
```

**Native result:** `uint32_t`.

**Call shape [`decQuadRadix`](../number.lm2#L6389):**

```lm2
number\decimal\decnumber\decQuadRadix(input_arg1)
```

**C implementation:** [decCommon.c:1142 (decFloatRadix)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1142)

Source: [decQuad.h:167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-167) · [LMX adapter: number.lm2:6308](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6308) · [decCommon.c:1140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1140) · [decQuad.c:125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=en#line-125) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:6308](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6308)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_78bfe599f8e24bd5"></a>
## `decQuadReduce`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decQuad` | gets the reduced decFloat |
| `arg2` | `const: @decQuad` | is the source decFloat |
| `arg3` | `@decContext` | is the context |

**LMX result type:** `@decQuad`.

```c
extern decQuad * decQuadReduce ( decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Call shape [`decQuadReduce`](../number.lm2#L5795):**

```lm2
number\decimal\decnumber\decQuadReduce(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [decBasic.c:3189 (decFloatReduce)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3189)

Source: [decQuad.h:125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-125) · [LMX adapter: number.lm2:5736](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5736) · [decBasic.c:3179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3179) · [decQuad.c:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=en#line-83) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:5736](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5736) · [decBasic.c:3180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3180) · [decBasic.c:3181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3181)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_41aed78c9356a4bf"></a>
## `decQuadRemainder`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decQuad` | gets the remainder of dividing dfl by dfr: |
| `arg2` | `const: @decQuad` | is the first decFloat (lhs) |
| `arg3` | `const: @decQuad` | is the second decFloat (rhs) |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decQuad`.

```c
extern decQuad * decQuadRemainder ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Call shape [`decQuadRemainder`](../number.lm2#L5680):**

```lm2
number\decimal\decnumber\decQuadRemainder(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [decBasic.c:3226 (decFloatRemainder)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3226)

Source: [decQuad.h:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-126) · [LMX adapter: number.lm2:5555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5555) · [decBasic.c:3219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3219) · [decQuad.c:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=en#line-84) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:5555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5555) · [decBasic.c:3220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3220) · [decBasic.c:3221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3221) · [decBasic.c:3222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3222)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_38902307f5ef3adf"></a>
## `decQuadRemainderNear`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decQuad` | gets the remainder of dividing dfl by dfr: |
| `arg2` | `const: @decQuad` | is the first decFloat (lhs) |
| `arg3` | `const: @decQuad` | is the second decFloat (rhs) |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decQuad`.

```c
extern decQuad * decQuadRemainderNear ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Call shape [`decQuadRemainderNear`](../number.lm2#L5688):**

```lm2
number\decimal\decnumber\decQuadRemainderNear(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [decBasic.c:3243 (decFloatRemainderNear)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3243)

Source: [decQuad.h:127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-127) · [LMX adapter: number.lm2:5555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5555) · [decBasic.c:3235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3235) · [decQuad.c:85](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=en#line-85) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:5555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5555) · [decBasic.c:3236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3236) · [decBasic.c:3237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3237) · [decBasic.c:3238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3238)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_37b0235df8bc1f0f"></a>
## `decQuadRotate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decQuad` | Destination receiving the decimal value with its coefficient rotated. † |
| `arg2` | `const: @decQuad` | Decimal value whose coefficient digits are rotated; its sign and exponent are preserved. † |
| `arg3` | `const: @decQuad` | Integer decimal digit count: positive rotates left and negative rotates right. † |
| `arg4` | `@decContext` | Arithmetic context supplying rounding/format limits and receiving decimal condition flags from this operation. † |

**LMX result type:** `@decQuad`.

```c
extern decQuad * decQuadRotate ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Call shape [`decQuadRotate`](../number.lm2#L5698):**

```lm2
number\decimal\decnumber\decQuadRotate(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [decBasic.c:3268 (decFloatRotate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3268)

Source: [decQuad.h:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-128) · [LMX adapter: number.lm2:5555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5555) · [decBasic.c:3268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3268) · [decQuad.c:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=en#line-86) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:5555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5555)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_7cb9e2645af1a6b7"></a>
## `decQuadSameQuantum`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @decQuad` | is the first decFloat (lhs) |
| `arg2` | `const: @decQuad` | is the second decFloat (rhs) |

**LMX result type:** `uint32_t`.

```c
extern uint32_t decQuadSameQuantum ( const decQuad * , const decQuad * )
```

**Native result:** `uint32_t`.

**Call shape [`decQuadSameQuantum`](../number.lm2#L6276):**

```lm2
number\decimal\decnumber\decQuadSameQuantum(input_arg1 input_arg2)
```

**C implementation:** [decBasic.c:3328 (decFloatSameQuantum)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3328)

Source: [decQuad.h:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-168) · [LMX adapter: number.lm2:6269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6269) · [decBasic.c:3322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3322) · [decQuad.c:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=en#line-126) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:6269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6269) · [decBasic.c:3323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3323)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_acf6f8a4e3440f72"></a>
## `decQuadScaleB`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decQuad` | Destination decimal object receiving dfl times ten to the power dfr. † |
| `arg2` | `const: @decQuad` | Decimal value multiplied by a power of ten. † |
| `arg3` | `const: @decQuad` | Integer decimal exponent of the power of ten multiplying dfl. † |
| `arg4` | `@decContext` | Arithmetic context supplying rounding/format limits and receiving decimal condition flags from this operation. † |

**LMX result type:** `@decQuad`.

```c
extern decQuad * decQuadScaleB ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Call shape [`decQuadScaleB`](../number.lm2#L5707):**

```lm2
number\decimal\decnumber\decQuadScaleB(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [decBasic.c:3353 (decFloatScaleB)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3353)

Source: [decQuad.h:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-129) · [LMX adapter: number.lm2:5555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5555) · [decBasic.c:3353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3353) · [decQuad.c:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=en#line-87) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:5555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5555)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_e873aac6e620efdd"></a>
## `decQuadSetCoefficient`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decQuad` | is the target decFloat (and source of exponent/special value) |
| `arg2` | `const: @uint8_t` | holds DECPMAX digits to set the coefficient from, one digit in each byte (BCD8 encoding); the first (MSD) is ignored if df is a NaN; all are ignored if df is infinite. |
| `arg3` | `int32_t` | is DECFLOAT_Sign to set the sign bit, 0 otherwise |

**LMX result type:** `@decQuad`.

```c
extern decQuad * decQuadSetCoefficient ( decQuad * , const uint8_t * , int32_t )
```

**Native result:** `decQuad *`.

**Call shape [`decQuadSetCoefficient`](../number.lm2#L5413):**

```lm2
number\decimal\decnumber\decQuadSetCoefficient(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [decCommon.c:1095 (decFloatSetCoefficient)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1095)

Source: [decQuad.h:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-91) · [LMX adapter: number.lm2:5403](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5403) · [decCommon.c:1086](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1086) · [decQuad.c:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=en#line-48) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:5403](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5403) · [decCommon.c:1087](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1087) · [decCommon.c:1090](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1090)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_4d4ee9961f2b3304"></a>
## `decQuadSetExponent`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decQuad` | is the target decFloat (and source of coefficient/payload) |
| `arg2` | `@decContext` | is the context for reporting status |
| `arg3` | `int32_t` | is the unbiased exponent, q, or a special value in the form returned by decFloatGetExponent |

**LMX result type:** `@decQuad`.

```c
extern decQuad * decQuadSetExponent ( decQuad * , decContext * , int32_t )
```

**Native result:** `decQuad *`.

**Call shape [`decQuadSetExponent`](../number.lm2#L5835):**

```lm2
number\decimal\decnumber\decQuadSetExponent(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [decCommon.c:1123 (decFloatSetExponent)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1123)

Source: [decQuad.h:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-92) · [LMX adapter: number.lm2:5826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5826) · [decCommon.c:1115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1115) · [decQuad.c:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=en#line-49) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:5826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5826) · [decCommon.c:1116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1116) · [decCommon.c:1117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1117)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_ae02991fab6799dc"></a>
## `decQuadShift`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decQuad` | gets the result of shifting dfl |
| `arg2` | `const: @decQuad` | is the source decFloat to shift |
| `arg3` | `const: @decQuad` | is the count of digits to shift, an integer (with q=0) |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decQuad`.

```c
extern decQuad * decQuadShift ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Call shape [`decQuadShift`](../number.lm2#L5715):**

```lm2
number\decimal\decnumber\decQuadShift(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [decBasic.c:3398 (decFloatShift)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3398)

Source: [decQuad.h:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-130) · [LMX adapter: number.lm2:5555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5555) · [decBasic.c:3383](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3383) · [decQuad.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=en#line-88) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:5555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5555) · [decBasic.c:3384](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3384) · [decBasic.c:3385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3385) · [decBasic.c:3386](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3386)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_33473a4a5ecaf158"></a>
## `decQuadShow`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @decQuad` | is the decFloat to show |
| `arg2` | `const: @char` | is a tag string displayed with the number |

```c
extern void decQuadShow ( const decQuad * , const char * )
```

**Native result:** `void`.

**Call shape [`decQuadShow`](../number.lm2#L4041):**

```lm2
number\decimal\decnumber\decQuadShow(input_arg1 input_arg2)
```

**C implementation:** [decCommon.c:1156 (decFloatShow)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1156)

Source: [decQuad.h:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-93) · [LMX adapter: number.lm2:4035](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4035) · [decCommon.c:1151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1151) · [decQuad.c:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=en#line-50) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:4035](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4035) · [decCommon.c:1152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1152)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_8ce9940bce1ae040"></a>
## `decQuadSubtract`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decQuad` | gets the result of subtracting dfr from dfl: |
| `arg2` | `const: @decQuad` | is the first decFloat (lhs) |
| `arg3` | `const: @decQuad` | is the second decFloat (rhs) |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decQuad`.

```c
extern decQuad * decQuadSubtract ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Call shape [`decQuadSubtract`](../number.lm2#L5723):**

```lm2
number\decimal\decnumber\decQuadSubtract(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [decBasic.c:3457 (decFloatSubtract)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3457)

Source: [decQuad.h:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-131) · [LMX adapter: number.lm2:5555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5555) · [decBasic.c:3450](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3450) · [decQuad.c:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=en#line-89) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:5555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5555) · [decBasic.c:3451](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3451) · [decBasic.c:3452](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3452) · [decBasic.c:3453](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3453)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal](https://en.wikipedia.org/wiki/Decimal) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_d4aabec026564d22"></a>
## `decQuadToBCD`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @decQuad` | is the source decFloat |
| `arg2` | `@int32_t` | will be set to the unbiased exponent, q, or to a special value in the form returned by decFloatGetExponent |
| `arg3` | `@uint8_t` | is where DECPMAX bytes will be written, one BCD digit in each byte (BCD8 encoding); if df is a NaN the first byte will be zero, and if it is infinite they will all be zero |

**LMX result type:** `int32_t`.

```c
extern int32_t decQuadToBCD ( const decQuad * , int32_t * , uint8_t * )
```

**Native result:** `int32_t`.

**Call shape [`decQuadToBCD`](../number.lm2#L4124):**

```lm2
number\decimal\decnumber\decQuadToBCD(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [decCommon.c:1191 (decFloatToBCD)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1191)

Source: [decQuad.h:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-94) · [LMX adapter: number.lm2:4113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4113) · [decCommon.c:1180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1180) · [decQuad.c:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=en#line-51) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:4113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4113) · [decCommon.c:1181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1181) · [decCommon.c:1183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1183)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_37dde2db560afc79"></a>
## `decQuadToEngString`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @decQuad` | is the decFloat format number to convert |
| `arg2` | `@char` | is the string where the result will be laid out |

**LMX result type:** `@char`.

```c
extern char * decQuadToEngString ( const decQuad * , char * )
```

**Native result:** `char *`.

**Call shape [`decQuadToEngString`](../number.lm2#L4053):**

```lm2
number\decimal\decnumber\decQuadToEngString(input_arg1 input_arg2)
```

**C implementation:** [decCommon.c:1221 (decFloatToEngString)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1221)

Source: [decQuad.h:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-95) · [LMX adapter: number.lm2:4046](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4046) · [decCommon.c:1212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1212) · [decQuad.c:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=en#line-52) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:4046](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4046) · [decCommon.c:1213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1213)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_7b5dc7f8c8dc8a87"></a>
## `decQuadToInt32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @decQuad` | Decimal operand converted to the returned 32-bit integer. † |
| `arg2` | `@decContext` | Arithmetic context supplying rounding/format limits and receiving decimal condition flags from this operation. † |
| `arg3` | `enum_rounding` | Rounding mode used for this conversion, supplied explicitly rather than taken from the context. † |

**LMX result type:** `int32_t`.

```c
extern int32_t decQuadToInt32 ( const decQuad * , decContext * , enum rounding )
```

**Native result:** `int32_t`.

**Call shape [`decQuadToInt32`](../number.lm2#L4075):**

```lm2
number\decimal\decnumber\decQuadToInt32(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [decBasic.c:3488 (decFloatToInt32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3488)

Source: [decQuad.h:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-96) · [LMX adapter: number.lm2:4064](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4064) · [decBasic.c:3488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3488) · [decQuad.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=en#line-53) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:4064](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4064)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_ac8274b712698ae7"></a>
## `decQuadToInt32Exact`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @decQuad` | Decimal operand converted to the returned 32-bit integer. † |
| `arg2` | `@decContext` | Arithmetic context supplying rounding/format limits and receiving decimal condition flags from this operation. † |
| `arg3` | `enum_rounding` | Rounding mode used for this conversion, supplied explicitly rather than taken from the context. † |

**LMX result type:** `int32_t`.

```c
extern int32_t decQuadToInt32Exact ( const decQuad * , decContext * , enum rounding )
```

**Native result:** `int32_t`.

**Call shape [`decQuadToInt32Exact`](../number.lm2#L4084):**

```lm2
number\decimal\decnumber\decQuadToInt32Exact(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [decBasic.c:3492 (decFloatToInt32Exact)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3492)

Source: [decQuad.h:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-97) · [LMX adapter: number.lm2:4064](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4064) · [decBasic.c:3492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3492) · [decQuad.c:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=en#line-54) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:4064](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4064)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_bba5e66210bf5b1c"></a>
## `decQuadToIntegralExact`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decQuad` | Destination decimal object for the integral rounded value. † |
| `arg2` | `const: @decQuad` | Decimal value to round to an integral decimal value. † |
| `arg3` | `@decContext` | Arithmetic context supplying rounding/format limits and receiving decimal condition flags from this operation. † |

**LMX result type:** `@decQuad`.

```c
extern decQuad * decQuadToIntegralExact ( decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Call shape [`decQuadToIntegralExact`](../number.lm2#L5803):**

```lm2
number\decimal\decnumber\decQuadToIntegralExact(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [decBasic.c:3512 (decFloatToIntegralExact)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3512)

Source: [decQuad.h:133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-133) · [LMX adapter: number.lm2:5736](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5736) · [decBasic.c:3512](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3512) · [decQuad.c:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=en#line-91) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:5736](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5736)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_7a3af058ae375a9d"></a>
## `decQuadToIntegralValue`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decQuad` | Destination decimal object for the integral rounded value. † |
| `arg2` | `const: @decQuad` | Decimal value to round to an integral decimal value. † |
| `arg3` | `@decContext` | Arithmetic context supplying rounding/format limits and receiving decimal condition flags from this operation. † |
| `arg4` | `enum_rounding` | Rounding mode used for this conversion, supplied explicitly rather than taken from the context. † |

**LMX result type:** `@decQuad`.

```c
extern decQuad * decQuadToIntegralValue ( decQuad * , const decQuad * , decContext * , enum rounding )
```

**Native result:** `decQuad *`.

**Call shape [`decQuadToIntegralValue`](../number.lm2#L5821):**

```lm2
number\decimal\decnumber\decQuadToIntegralValue(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [decBasic.c:3508 (decFloatToIntegralValue)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3508)

Source: [decQuad.h:132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-132) · [LMX adapter: number.lm2:5808](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5808) · [decBasic.c:3508](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3508) · [decQuad.c:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=en#line-90) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:5808](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5808)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_575d78feb4daf59f"></a>
## `decQuadToPacked`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @decQuad` | is the source decFloat |
| `arg2` | `@int32_t` | will be set to the unbiased exponent, q, or to a special value in the form returned by decFloatGetExponent |
| `arg3` | `@uint8_t` | is where DECPMAX nibbles will be written with the sign as final nibble (0x0c for +, 0x0d for -); a NaN has a first nibble of zero, and an infinity is all zeros. decDouble and decQuad have a additional leading zero nibble, leading to result lengths of 4, 9, and 18 bytes. |

**LMX result type:** `int32_t`.

```c
extern int32_t decQuadToPacked ( const decQuad * , int32_t * , uint8_t * )
```

**Native result:** `int32_t`.

**Call shape [`decQuadToPacked`](../number.lm2#L4134):**

```lm2
number\decimal\decnumber\decQuadToPacked(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [decCommon.c:1456 (decFloatToPacked)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1456)

Source: [decQuad.h:98](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-98) · [LMX adapter: number.lm2:4113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4113) · [decCommon.c:1443](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1443) · [decQuad.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=en#line-55) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:4113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4113) · [decCommon.c:1444](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1444) · [decCommon.c:1446](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1446)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_418ecba25574ac32"></a>
## `decQuadToString`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @decQuad` | is the decFloat format number to convert |
| `arg2` | `@char` | is the string where the result will be laid out |

**LMX result type:** `@char`.

```c
extern char * decQuadToString ( const decQuad * , char * )
```

**Native result:** `char *`.

**Call shape [`decQuadToString`](../number.lm2#L4059):**

```lm2
number\decimal\decnumber\decQuadToString(input_arg1 input_arg2)
```

**C implementation:** [decCommon.c:1500 (decFloatToString)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1500)

Source: [decQuad.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-99) · [LMX adapter: number.lm2:4046](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4046) · [decCommon.c:1491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1491) · [decQuad.c:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=en#line-56) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:4046](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4046) · [decCommon.c:1492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1492)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_82b8da62336bfa72"></a>
## `decQuadToUInt32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @decQuad` | Decimal operand converted to the returned 32-bit integer. † |
| `arg2` | `@decContext` | Arithmetic context supplying rounding/format limits and receiving decimal condition flags from this operation. † |
| `arg3` | `enum_rounding` | Rounding mode used for this conversion, supplied explicitly rather than taken from the context. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t decQuadToUInt32 ( const decQuad * , decContext * , enum rounding )
```

**Native result:** `uint32_t`.

**Call shape [`decQuadToUInt32`](../number.lm2#L4099):**

```lm2
number\decimal\decnumber\decQuadToUInt32(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [decBasic.c:3480 (decFloatToUInt32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3480)

Source: [decQuad.h:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-100) · [LMX adapter: number.lm2:4088](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4088) · [decBasic.c:3480](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3480) · [decQuad.c:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=en#line-57) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:4088](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4088)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_b7a12e2de3a5afd1"></a>
## `decQuadToUInt32Exact`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @decQuad` | Decimal operand converted to the returned 32-bit integer. † |
| `arg2` | `@decContext` | Arithmetic context supplying rounding/format limits and receiving decimal condition flags from this operation. † |
| `arg3` | `enum_rounding` | Rounding mode used for this conversion, supplied explicitly rather than taken from the context. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t decQuadToUInt32Exact ( const decQuad * , decContext * , enum rounding )
```

**Native result:** `uint32_t`.

**Call shape [`decQuadToUInt32Exact`](../number.lm2#L4108):**

```lm2
number\decimal\decnumber\decQuadToUInt32Exact(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [decBasic.c:3484 (decFloatToUInt32Exact)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3484)

Source: [decQuad.h:101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-101) · [LMX adapter: number.lm2:4088](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4088) · [decBasic.c:3484](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3484) · [decQuad.c:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=en#line-58) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:4088](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4088)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_711a0c6df7239916"></a>
## `decQuadVersion`

### Arguments

No arguments.

**LMX result type:** `const: @char`.

```c
extern const char * decQuadVersion ( void )
```

**Native result:** `const char *`.

**Call shape [`decQuadVersion`](../number.lm2#L6124):**

```lm2
number\decimal\decnumber\decQuadVersion()
```

<a id="worked-capi_711a0c6df7239916"></a>
**LMX example · `decQuadVersion`**

Save the address returned by `decQuadVersion` and check it before accessing the data.

```lm2
const: @char: address := number\decimal\decnumber\decQuadVersion()
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

**C implementation:** [decCommon.c:1748 (decFloatVersion)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1748)

Source: [decQuad.h:169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-169) · [LMX adapter: number.lm2:6109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6109)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_461056df52e78387"></a>
## `decQuadXor`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decQuad` | gets the result of XORing dfl and dfr |
| `arg2` | `const: @decQuad` | is the first decFloat (lhs) |
| `arg3` | `const: @decQuad` | is the second decFloat (rhs) |
| `arg4` | `@decContext` | is the context |

**LMX result type:** `@decQuad`.

```c
extern decQuad * decQuadXor ( decQuad * , const decQuad * , const decQuad * , decContext * )
```

**Native result:** `decQuad *`.

**Call shape [`decQuadXor`](../number.lm2#L5731):**

```lm2
number\decimal\decnumber\decQuadXor(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [decBasic.c:3528 (decFloatXor)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3528)

Source: [decQuad.h:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-134) · [LMX adapter: number.lm2:5555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5555) · [decBasic.c:3519](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3519) · [decQuad.c:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=en#line-92) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:5555](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5555) · [decBasic.c:3520](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3520) · [decBasic.c:3521](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3521) · [decBasic.c:3522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecBasic.c&lang=en#line-3522)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_eff61ca56b0e4818"></a>
## `decQuadZero`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decQuad` | is the decFloat format number to integer +0 (q=0, c=+0) |

**LMX result type:** `@decQuad`.

```c
extern decQuad * decQuadZero ( decQuad * )
```

**Native result:** `decQuad *`.

**Call shape [`decQuadZero`](../number.lm2#L6506):**

```lm2
number\decimal\decnumber\decQuadZero(input_arg1)
```

<a id="worked-capi_eff61ca56b0e4818"></a>
**LMX example · `decQuadZero`**

Save the address returned by `decQuadZero` and check it before accessing the data.

```lm2
@number\decimal\decnumber\decQuad: address := number\decimal\decnumber\decQuadZero(inputDecQuad1)
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

**C implementation:** [decCommon.c:1760 (decFloatZero)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1760)

Source: [decQuad.h:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.h&lang=en#line-102) · [LMX adapter: number.lm2:6501](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6501) · [decCommon.c:1755](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1755) · [decQuad.c:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecQuad.c&lang=en#line-60) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:6501](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6501)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_39c38906bbbe35dd"></a>
## `decShowNum`

Private generic (utility) routine

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @bcdnum` | is the bcdnum to display |
| `arg2` | `const: @char` | is a string to label the display |

```c
extern void decShowNum ( const bcdnum * , const char * )
```

**Native result:** `void`.

**Call shape [`decShowNum`](../number.lm2#L3821):**

```lm2
number\decimal\decnumber\decShowNum(input_arg1 input_arg2)
```

**C implementation:** [decCommon.c:1784](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1784)

Source: [decNumberLocal.h:352](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-352) · [LMX adapter: number.lm2:3814](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3814) · [decNumberLocal.h:354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-354) · [LMX adapter: number.lm2:3814](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-3814) · [decCommon.c:1781](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1781) · [decCommon.c:1782](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1782)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_cf976dca26a472ef"></a>
## `decSingleFromBCD`

Utilities (binary argument(s) or result, extractors, etc.)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decSingle` | is the target decFloat |
| `arg2` | `int32_t` | is the in-range unbiased exponent, q, or a special value in the form returned by decFloatGetExponent |
| `arg3` | `const: @uint8_t` | holds DECPMAX digits to set the coefficient from, one digit in each byte (BCD8 encoding); the first (MSD) is ignored if df is a NaN; all are ignored if df is infinite. All bytes must be in 0-9; results are undefined otherwise. |
| `arg4` | `int32_t` | is DECFLOAT_Sign to set the sign bit, 0 otherwise |

**LMX result type:** `@decSingle`.

```c
extern decSingle * decSingleFromBCD ( decSingle * , int32_t , const uint8_t * , int32_t )
```

**Native result:** `decSingle *`.

**Call shape [`decSingleFromBCD`](../number.lm2#L5925):**

```lm2
number\decimal\decnumber\decSingleFromBCD(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [decCommon.c:577 (decFloatFromBCD)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-577)

Source: [decSingle.h:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=en#line-56) · [LMX adapter: number.lm2:5910](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5910) · [decSingle.h:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=en#line-57) · [LMX adapter: number.lm2:5910](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5910) · [decCommon.c:565](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-565) · [decSingle.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.c&lang=en#line-45) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:5910](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5910) · [decCommon.c:566](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-566) · [decCommon.c:568](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-568) · [decCommon.c:572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-572)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_2bcdf1cfccd7c656"></a>
## `decSingleFromPacked`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decSingle` | is the target decFloat |
| `arg2` | `int32_t` | is the in-range unbiased exponent, q, or a special value in the form returned by decFloatGetExponent |
| `arg3` | `const: @uint8_t` | holds DECPMAX packed decimal digits plus a sign nibble (all 6 codes are OK); the first (MSD) is ignored if df is a NaN and all except sign are ignored if df is infinite. For DOUBLE and QUAD the first (pad) nibble is also ignored in all cases. All coefficient nibbles must be in 0-9 and sign in A-F; results are undefined otherwise. |

**LMX result type:** `@decSingle`.

```c
extern decSingle * decSingleFromPacked ( decSingle * , int32_t , const uint8_t * )
```

**Native result:** `decSingle *`.

**Call shape [`decSingleFromPacked`](../number.lm2#L5895):**

```lm2
number\decimal\decnumber\decSingleFromPacked(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [decCommon.c:664 (decFloatFromPacked)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-664)

Source: [decSingle.h:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=en#line-58) · [LMX adapter: number.lm2:5882](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5882) · [decCommon.c:651](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-651) · [decSingle.c:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.c&lang=en#line-48) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:5882](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5882) · [decCommon.c:652](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-652) · [decCommon.c:654](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-654)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_602b65b8b50cf3a9"></a>
## `decSingleFromPackedChecked`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decSingle` | is the target decFloat |
| `arg2` | `int32_t` | is the in-range unbiased exponent, q, or a special value in the form returned by decFloatGetExponent |
| `arg3` | `const: @uint8_t` | holds DECPMAX packed decimal digits plus a sign nibble (all 6 codes are OK); the first (MSD) must be 0 if df is a NaN and all digits must be 0 if df is infinite. For DOUBLE and QUAD the first (pad) nibble must be 0. All coefficient nibbles must be in 0-9 and sign in A-F. |

**LMX result type:** `@decSingle`.

```c
extern decSingle * decSingleFromPackedChecked ( decSingle * , int32_t , const uint8_t * )
```

**Native result:** `decSingle *`.

**Call shape [`decSingleFromPackedChecked`](../number.lm2#L5905):**

```lm2
number\decimal\decnumber\decSingleFromPackedChecked(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [decCommon.c:708 (decFloatFromPackedChecked)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-708)

Source: [decSingle.h:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=en#line-59) · [LMX adapter: number.lm2:5882](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5882) · [decCommon.c:693](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-693) · [decSingle.c:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.c&lang=en#line-49) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:5882](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5882) · [decCommon.c:694](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-694) · [decCommon.c:696](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-696)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_ad0fd95341f5dd91"></a>
## `decSingleFromString`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decSingle` | is the decFloat format number which gets the result of the conversion |
| `arg2` | `const: @char` | is the character string which should contain a valid number (which may be a special value), \0-terminated If there are too many significant digits in the coefficient it will be rounded. |
| `arg3` | `@decContext` | is the context |

**LMX result type:** `@decSingle`.

```c
extern decSingle * decSingleFromString ( decSingle * , const char * , decContext * )
```

**Native result:** `decSingle *`.

**Call shape [`decSingleFromString`](../number.lm2#L5862):**

```lm2
number\decimal\decnumber\decSingleFromString(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [decCommon.c:776 (decFloatFromString)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-776)

Source: [decSingle.h:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=en#line-60) · [LMX adapter: number.lm2:5852](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5852) · [decCommon.c:757](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-757) · [decSingle.c:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.c&lang=en#line-50) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:5852](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5852) · [decCommon.c:759](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-759) · [decCommon.c:763](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-763)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_03a60060eb3b26b2"></a>
## `decSingleFromWider`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decSingle` | is the decFloat format number which gets the result of the conversion |
| `arg2` | `const: @decDouble` | is the decFloatWider format number which will be narrowed |
| `arg3` | `@decContext` | is the context |

**LMX result type:** `@decSingle`.

```c
extern decSingle * decSingleFromWider ( decSingle * , const decDouble * , decContext * )
```

**Native result:** `decSingle *`.

**Call shape [`decSingleFromWider`](../number.lm2#L5939):**

```lm2
number\decimal\decnumber\decSingleFromWider(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [decCommon.c:1018 (decFloatFromWider)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1018)

Source: [decSingle.h:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=en#line-61) · [LMX adapter: number.lm2:5930](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5930) · [decCommon.c:1007](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1007) · [decSingle.c:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.c&lang=en#line-51) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:5930](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5930) · [decCommon.c:1009](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1009) · [decCommon.c:1010](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1010)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_f93ff981eb41c900"></a>
## `decSingleGetCoefficient`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @decSingle` | is the decFloat from which to extract the coefficient |
| `arg2` | `@uint8_t` | is where DECPMAX bytes will be written, one BCD digit in each byte (BCD8 encoding); if df is a NaN the first byte will be zero, and if it is infinite they will all be zero |

**LMX result type:** `int32_t`.

```c
extern int32_t decSingleGetCoefficient ( const decSingle * , uint8_t * )
```

**Native result:** `int32_t`.

**Call shape [`decSingleGetCoefficient`](../number.lm2#L4227):**

```lm2
number\decimal\decnumber\decSingleGetCoefficient(input_arg1 input_arg2)
```

**C implementation:** [decCommon.c:1058 (decFloatGetCoefficient)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1058)

Source: [decSingle.h:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=en#line-62) · [LMX adapter: number.lm2:4219](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4219) · [decCommon.c:1047](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1047) · [decSingle.c:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.c&lang=en#line-52) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:4219](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4219) · [decCommon.c:1048](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1048)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_8520f675cf5f8b55"></a>
## `decSingleGetExponent`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @decSingle` | is the decFloat from which to extract the exponent |

**LMX result type:** `int32_t`.

```c
extern int32_t decSingleGetExponent ( const decSingle * )
```

**Native result:** `int32_t`.

**Call shape [`decSingleGetExponent`](../number.lm2#L6399):**

```lm2
number\decimal\decnumber\decSingleGetExponent(input_arg1)
```

**C implementation:** [decCommon.c:1078 (decFloatGetExponent)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1078)

Source: [decSingle.h:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=en#line-63) · [LMX adapter: number.lm2:6394](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6394) · [decCommon.c:1070](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1070) · [decSingle.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.c&lang=en#line-53) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:6394](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6394)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_795af580c465a8b8"></a>
## `decSingleRadix`

Non-computational

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @decSingle` | is any decFloat of this format |

**LMX result type:** `uint32_t`.

```c
extern uint32_t decSingleRadix ( const decSingle * )
```

**Native result:** `uint32_t`.

**Call shape [`decSingleRadix`](../number.lm2#L6409):**

```lm2
number\decimal\decnumber\decSingleRadix(input_arg1)
```

**C implementation:** [decCommon.c:1142 (decFloatRadix)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1142)

Source: [decSingle.h:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=en#line-76) · [LMX adapter: number.lm2:6403](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6403) · [decSingle.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=en#line-77) · [LMX adapter: number.lm2:6403](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6403) · [decCommon.c:1140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1140) · [decSingle.c:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.c&lang=en#line-63) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:6403](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6403)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_bc20bf1a11dcc32e"></a>
## `decSingleSetCoefficient`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decSingle` | is the target decFloat (and source of exponent/special value) |
| `arg2` | `const: @uint8_t` | holds DECPMAX digits to set the coefficient from, one digit in each byte (BCD8 encoding); the first (MSD) is ignored if df is a NaN; all are ignored if df is infinite. |
| `arg3` | `int32_t` | is DECFLOAT_Sign to set the sign bit, 0 otherwise |

**LMX result type:** `@decSingle`.

```c
extern decSingle * decSingleSetCoefficient ( decSingle * , const uint8_t * , int32_t )
```

**Native result:** `decSingle *`.

**Call shape [`decSingleSetCoefficient`](../number.lm2#L5877):**

```lm2
number\decimal\decnumber\decSingleSetCoefficient(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [decCommon.c:1095 (decFloatSetCoefficient)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1095)

Source: [decSingle.h:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=en#line-64) · [LMX adapter: number.lm2:5867](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5867) · [decCommon.c:1086](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1086) · [decSingle.c:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.c&lang=en#line-54) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:5867](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5867) · [decCommon.c:1087](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1087) · [decCommon.c:1090](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1090)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_19b6ab2c1f7a875d"></a>
## `decSingleSetExponent`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decSingle` | is the target decFloat (and source of coefficient/payload) |
| `arg2` | `@decContext` | is the context for reporting status |
| `arg3` | `int32_t` | is the unbiased exponent, q, or a special value in the form returned by decFloatGetExponent |

**LMX result type:** `@decSingle`.

```c
extern decSingle * decSingleSetExponent ( decSingle * , decContext * , int32_t )
```

**Native result:** `decSingle *`.

**Call shape [`decSingleSetExponent`](../number.lm2#L5953):**

```lm2
number\decimal\decnumber\decSingleSetExponent(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [decCommon.c:1123 (decFloatSetExponent)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1123)

Source: [decSingle.h:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=en#line-65) · [LMX adapter: number.lm2:5944](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5944) · [decCommon.c:1115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1115) · [decSingle.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.c&lang=en#line-55) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:5944](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5944) · [decCommon.c:1116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1116) · [decCommon.c:1117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1117)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_0eb08595f8565dbe"></a>
## `decSingleShow`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @decSingle` | is the decFloat to show |
| `arg2` | `const: @char` | is a tag string displayed with the number |

```c
extern void decSingleShow ( const decSingle * , const char * )
```

**Native result:** `void`.

**Call shape [`decSingleShow`](../number.lm2#L4158):**

```lm2
number\decimal\decnumber\decSingleShow(input_arg1 input_arg2)
```

**C implementation:** [decCommon.c:1156 (decFloatShow)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1156)

Source: [decSingle.h:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=en#line-66) · [LMX adapter: number.lm2:4152](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4152) · [decCommon.c:1151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1151) · [decSingle.c:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.c&lang=en#line-56) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:4152](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4152) · [decCommon.c:1152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1152)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_0113dadab6370ce3"></a>
## `decSingleToBCD`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @decSingle` | is the source decFloat |
| `arg2` | `@int32_t` | will be set to the unbiased exponent, q, or to a special value in the form returned by decFloatGetExponent |
| `arg3` | `@uint8_t` | is where DECPMAX bytes will be written, one BCD digit in each byte (BCD8 encoding); if df is a NaN the first byte will be zero, and if it is infinite they will all be zero |

**LMX result type:** `int32_t`.

```c
extern int32_t decSingleToBCD ( const decSingle * , int32_t * , uint8_t * )
```

**Native result:** `int32_t`.

**Call shape [`decSingleToBCD`](../number.lm2#L4204):**

```lm2
number\decimal\decnumber\decSingleToBCD(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [decCommon.c:1191 (decFloatToBCD)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1191)

Source: [decSingle.h:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=en#line-67) · [LMX adapter: number.lm2:4193](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4193) · [decCommon.c:1180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1180) · [decSingle.c:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.c&lang=en#line-57) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:4193](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4193) · [decCommon.c:1181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1181) · [decCommon.c:1183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1183)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_9559c02dfa211e84"></a>
## `decSingleToEngString`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @decSingle` | is the decFloat format number to convert |
| `arg2` | `@char` | is the string where the result will be laid out |

**LMX result type:** `@char`.

```c
extern char * decSingleToEngString ( const decSingle * , char * )
```

**Native result:** `char *`.

**Call shape [`decSingleToEngString`](../number.lm2#L4170):**

```lm2
number\decimal\decnumber\decSingleToEngString(input_arg1 input_arg2)
```

**C implementation:** [decCommon.c:1221 (decFloatToEngString)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1221)

Source: [decSingle.h:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=en#line-68) · [LMX adapter: number.lm2:4163](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4163) · [decCommon.c:1212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1212) · [decSingle.c:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.c&lang=en#line-58) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:4163](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4163) · [decCommon.c:1213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1213)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_079be26c5df97cb1"></a>
## `decSingleToPacked`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @decSingle` | is the source decFloat |
| `arg2` | `@int32_t` | will be set to the unbiased exponent, q, or to a special value in the form returned by decFloatGetExponent |
| `arg3` | `@uint8_t` | is where DECPMAX nibbles will be written with the sign as final nibble (0x0c for +, 0x0d for -); a NaN has a first nibble of zero, and an infinity is all zeros. decDouble and decQuad have a additional leading zero nibble, leading to result lengths of 4, 9, and 18 bytes. |

**LMX result type:** `int32_t`.

```c
extern int32_t decSingleToPacked ( const decSingle * , int32_t * , uint8_t * )
```

**Native result:** `int32_t`.

**Call shape [`decSingleToPacked`](../number.lm2#L4214):**

```lm2
number\decimal\decnumber\decSingleToPacked(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [decCommon.c:1456 (decFloatToPacked)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1456)

Source: [decSingle.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=en#line-69) · [LMX adapter: number.lm2:4193](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4193) · [decCommon.c:1443](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1443) · [decSingle.c:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.c&lang=en#line-59) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:4193](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4193) · [decCommon.c:1444](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1444) · [decCommon.c:1446](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1446)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_2263f3ddd7255a59"></a>
## `decSingleToString`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @decSingle` | is the decFloat format number to convert |
| `arg2` | `@char` | is the string where the result will be laid out |

**LMX result type:** `@char`.

```c
extern char * decSingleToString ( const decSingle * , char * )
```

**Native result:** `char *`.

**Call shape [`decSingleToString`](../number.lm2#L4176):**

```lm2
number\decimal\decnumber\decSingleToString(input_arg1 input_arg2)
```

**C implementation:** [decCommon.c:1500 (decFloatToString)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1500)

Source: [decSingle.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=en#line-70) · [LMX adapter: number.lm2:4163](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4163) · [decCommon.c:1491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1491) · [decSingle.c:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.c&lang=en#line-60) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:4163](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4163) · [decCommon.c:1492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1492)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_a112334e94791ebc"></a>
## `decSingleToWider`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @decSingle` | is the decFloat format number which gets the result of the conversion |
| `arg2` | `@decDouble` | is the decFloatWider format number which will be narrowed |

**LMX result type:** `@decDouble`.

```c
extern decDouble * decSingleToWider ( const decSingle * , decDouble * )
```

**Native result:** `decDouble *`.

**Call shape [`decSingleToWider`](../number.lm2#L4188):**

```lm2
number\decimal\decnumber\decSingleToWider(input_arg1 input_arg2)
```

**C implementation:** [decCommon.c:1714 (decFloatToWider)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1714)

Source: [decSingle.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=en#line-71) · [LMX adapter: number.lm2:4181](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4181) · [decCommon.c:1703](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1703) · [decSingle.c:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.c&lang=en#line-61) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:4181](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4181) · [decCommon.c:1705](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1705)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_d3220ab9fa421e28"></a>
## `decSingleVersion`

### Arguments

No arguments.

**LMX result type:** `const: @char`.

```c
extern const char * decSingleVersion ( void )
```

**Native result:** `const char *`.

**Call shape [`decSingleVersion`](../number.lm2#L6129):**

```lm2
number\decimal\decnumber\decSingleVersion()
```

<a id="worked-capi_d3220ab9fa421e28"></a>
**LMX example · `decSingleVersion`**

Save the address returned by `decSingleVersion` and check it before accessing the data.

```lm2
const: @char: address := number\decimal\decnumber\decSingleVersion()
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

**C implementation:** [decCommon.c:1748 (decFloatVersion)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1748)

Source: [decSingle.h:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=en#line-78) · [LMX adapter: number.lm2:6109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6109)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_db5a651b988da88e"></a>
## `decSingleZero`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decSingle` | is the decFloat format number to integer +0 (q=0, c=+0) |

**LMX result type:** `@decSingle`.

```c
extern decSingle * decSingleZero ( decSingle * )
```

**Native result:** `decSingle *`.

**Call shape [`decSingleZero`](../number.lm2#L6516):**

```lm2
number\decimal\decnumber\decSingleZero(input_arg1)
```

<a id="worked-capi_db5a651b988da88e"></a>
**LMX example · `decSingleZero`**

Save the address returned by `decSingleZero` and check it before accessing the data.

```lm2
@number\decimal\decnumber\decSingle: address := number\decimal\decnumber\decSingleZero(inputDecSingle1)
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

**C implementation:** [decCommon.c:1760 (decFloatZero)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1760)

Source: [decSingle.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.h&lang=en#line-72) · [LMX adapter: number.lm2:6511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6511) · [decCommon.c:1755](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecCommon.c&lang=en#line-1755) · [decSingle.c:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecSingle.c&lang=en#line-62) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:6511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6511)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_9b334bb507d58e49"></a>
## `decimal128Canonical`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decimal128` | is the target (may be the same decimal128) |
| `arg2` | `const: @decimal128` | is the source decimal128 |

**LMX result type:** `@decimal128`.

```c
decimal128 * decimal128Canonical ( decimal128 * , const decimal128 * )
```

**Native result:** `decimal128 *`.

**Call shape [`decimal128Canonical`](../number.lm2#L5998):**

```lm2
number\decimal\decnumber\decimal128Canonical(input_arg1 input_arg2)
```

**C implementation:** [decimal128.c:490](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.c&lang=en#line-490)

Source: [decimal128.h:79](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.h&lang=en#line-79) · [LMX adapter: number.lm2:5991](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5991) · [decimal128.c:486](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.c&lang=en#line-486) · [decimal128.c:485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.c&lang=en#line-485)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_95431fe9de508da7"></a>
## `decimal128FromNumber`

decNumber conversions

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decimal128` | Destination object receiving the IEEE decimal interchange encoding of the converted number. † |
| `arg2` | `const: @decNumber` | is the source number (assumed valid) |
| `arg3` | `@decContext` | is the context, used only for reporting errors |

**LMX result type:** `@decimal128`.

```c
decimal128 * decimal128FromNumber ( decimal128 * , const decNumber * , decContext * )
```

**Native result:** `decimal128 *`.

**Call shape [`decimal128FromNumber`](../number.lm2#L5986):**

```lm2
number\decimal\decnumber\decimal128FromNumber(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [decimal128.c:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.c&lang=en#line-74)

Source: [decimal128.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.h&lang=en#line-72) · [LMX adapter: number.lm2:5975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5975) · [decimal128.h:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.h&lang=en#line-73) · [LMX adapter: number.lm2:5975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5975) · [decimal128.c:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.c&lang=en#line-74) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:5975](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5975) · [decimal128.c:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.c&lang=en#line-61) · [decimal128.c:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.c&lang=en#line-62)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_c38a5d3b10539a7b"></a>
## `decimal128FromString`

String conversions

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decimal128` | Destination object receiving the IEEE decimal interchange encoding of the converted number. † |
| `arg2` | `const: @char` | Character data processed by this text operation. † |
| `arg3` | `@decContext` | Arithmetic context supplying rounding/format limits and receiving decimal condition flags from this operation. † |

**LMX result type:** `@decimal128`.

```c
decimal128 * decimal128FromString ( decimal128 * , const char * , decContext * )
```

**Native result:** `decimal128 *`.

**Call shape [`decimal128FromString`](../number.lm2#L5970):**

```lm2
number\decimal\decnumber\decimal128FromString(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [decimal128.c:451](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.c&lang=en#line-451)

Source: [decimal128.h:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.h&lang=en#line-67) · [LMX adapter: number.lm2:5958](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5958) · [decimal128.h:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.h&lang=en#line-68) · [LMX adapter: number.lm2:5958](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5958) · [decimal128.c:451](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.c&lang=en#line-451) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:5958](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-5958)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_adc44cfb9b739ddd"></a>
## `decimal128IsCanonical`

Format-dependent utilities

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @decimal128` | is the source decimal128 |

**LMX result type:** `uint32_t`.

```c
uint32_t decimal128IsCanonical ( const decimal128 * )
```

**Native result:** `uint32_t`.

**Call shape [`decimal128IsCanonical`](../number.lm2#L6420):**

```lm2
number\decimal\decnumber\decimal128IsCanonical(input_arg1)
```

**C implementation:** [decimal128.c:473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.c&lang=en#line-473)

Source: [decimal128.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.h&lang=en#line-77) · [LMX adapter: number.lm2:6414](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6414) · [decimal128.h:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.h&lang=en#line-78) · [LMX adapter: number.lm2:6414](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6414) · [decimal128.c:469](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.c&lang=en#line-469)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_b9586f949d78839a"></a>
## `decimal128ToEngString`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @decimal128` | Decimal value to format as a zero-terminated decimal string. † |
| `arg2` | `@char` | Character data processed by this text operation. † |

**LMX result type:** `@char`.

```c
char * decimal128ToEngString ( const decimal128 * , char * )
```

**Native result:** `char *`.

**Call shape [`decimal128ToEngString`](../number.lm2#L4239):**

```lm2
number\decimal\decnumber\decimal128ToEngString(input_arg1 input_arg2)
```

**C implementation:** [decimal128.c:269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.c&lang=en#line-269)

Source: [decimal128.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.h&lang=en#line-70) · [LMX adapter: number.lm2:4232](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4232) · [decimal128.c:269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.c&lang=en#line-269) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:4232](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4232)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_91a0d1217b142049"></a>
## `decimal128ToNumber`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @decimal128` | is the source decimal128 |
| `arg2` | `@decNumber` | is the target number, with appropriate space No error is possible. |

**LMX result type:** `@decNumber`.

```c
decNumber * decimal128ToNumber ( const decimal128 * , decNumber * )
```

**Native result:** `decNumber *`.

**Call shape [`decimal128ToNumber`](../number.lm2#L4257):**

```lm2
number\decimal\decnumber\decimal128ToNumber(input_arg1 input_arg2)
```

<a id="worked-capi_91a0d1217b142049"></a>
**LMX example · `decimal128ToNumber`**

Save the address returned by `decimal128ToNumber` and check it before accessing the data.

```lm2
@number\decimal\decnumber\decNumber: address := number\decimal\decnumber\decimal128ToNumber(inputDecimal1281 inputDecNumber2)
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

**C implementation:** [decimal128.c:189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.c&lang=en#line-189)

Source: [decimal128.h:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.h&lang=en#line-75) · [LMX adapter: number.lm2:4250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4250) · [decimal128.c:185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.c&lang=en#line-185) · [decimal128.c:186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.c&lang=en#line-186)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_e2f2e264928b8e15"></a>
## `decimal128ToString`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @decimal128` | Decimal value to format as a zero-terminated decimal string. † |
| `arg2` | `@char` | Character data processed by this text operation. † |

**LMX result type:** `@char`.

```c
char * decimal128ToString ( const decimal128 * , char * )
```

**Native result:** `char *`.

**Call shape [`decimal128ToString`](../number.lm2#L4245):**

```lm2
number\decimal\decnumber\decimal128ToString(input_arg1 input_arg2)
```

**C implementation:** [decimal128.c:276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.c&lang=en#line-276)

Source: [decimal128.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.h&lang=en#line-69) · [LMX adapter: number.lm2:4232](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4232) · [decimal128.c:276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal128.c&lang=en#line-276) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:4232](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4232)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_541414a139afa667"></a>
## `decimal32Canonical`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decimal32` | is the target (may be the same decimal32) |
| `arg2` | `const: @decimal32` | is the source decimal32 |

**LMX result type:** `@decimal32`.

```c
decimal32 * decimal32Canonical ( decimal32 * , const decimal32 * )
```

**Native result:** `decimal32 *`.

**Call shape [`decimal32Canonical`](../number.lm2#L6043):**

```lm2
number\decimal\decnumber\decimal32Canonical(input_arg1 input_arg2)
```

<a id="worked-capi_541414a139afa667"></a>
**LMX example · `decimal32Canonical`**

Save the address returned by `decimal32Canonical` and check it before accessing the data.

```lm2
@number\decimal\decnumber\decimal32: address := number\decimal\decnumber\decimal32Canonical(inputDecimal321 inputDecimal322)
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

**C implementation:** [decimal32.c:417](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.c&lang=en#line-417)

Source: [decimal32.h:79](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.h&lang=en#line-79) · [LMX adapter: number.lm2:6036](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6036) · [decimal32.c:413](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.c&lang=en#line-413) · [decimal32.c:412](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.c&lang=en#line-412)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_0efa4c72367f9cdb"></a>
## `decimal32FromNumber`

decNumber conversions

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decimal32` | Destination object receiving the IEEE decimal interchange encoding of the converted number. † |
| `arg2` | `const: @decNumber` | is the source number (assumed valid) |
| `arg3` | `@decContext` | is the context, used only for reporting errors |

**LMX result type:** `@decimal32`.

```c
decimal32 * decimal32FromNumber ( decimal32 * , const decNumber * , decContext * )
```

**Native result:** `decimal32 *`.

**Call shape [`decimal32FromNumber`](../number.lm2#L6031):**

```lm2
number\decimal\decnumber\decimal32FromNumber(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [decimal32.c:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.c&lang=en#line-74)

Source: [decimal32.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.h&lang=en#line-72) · [LMX adapter: number.lm2:6020](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6020) · [decimal32.h:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.h&lang=en#line-73) · [LMX adapter: number.lm2:6020](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6020) · [decimal32.c:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.c&lang=en#line-74) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:6020](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6020) · [decimal32.c:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.c&lang=en#line-61) · [decimal32.c:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.c&lang=en#line-62)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_d5a7e94343a976f3"></a>
## `decimal32FromString`

String conversions

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decimal32` | Destination object receiving the IEEE decimal interchange encoding of the converted number. † |
| `arg2` | `const: @char` | Character data processed by this text operation. † |
| `arg3` | `@decContext` | Arithmetic context supplying rounding/format limits and receiving decimal condition flags from this operation. † |

**LMX result type:** `@decimal32`.

```c
decimal32 * decimal32FromString ( decimal32 * , const char * , decContext * )
```

**Native result:** `decimal32 *`.

**Call shape [`decimal32FromString`](../number.lm2#L6015):**

```lm2
number\decimal\decnumber\decimal32FromString(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [decimal32.c:378](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.c&lang=en#line-378)

Source: [decimal32.h:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.h&lang=en#line-67) · [LMX adapter: number.lm2:6003](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6003) · [decimal32.h:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.h&lang=en#line-68) · [LMX adapter: number.lm2:6003](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6003) · [decimal32.c:378](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.c&lang=en#line-378) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:6003](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6003)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_6a5b88abb3794986"></a>
## `decimal32IsCanonical`

Format-dependent utilities

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @decimal32` | is the source decimal32 |

**LMX result type:** `uint32_t`.

```c
uint32_t decimal32IsCanonical ( const decimal32 * )
```

**Native result:** `uint32_t`.

**Call shape [`decimal32IsCanonical`](../number.lm2#L6431):**

```lm2
number\decimal\decnumber\decimal32IsCanonical(input_arg1)
```

<a id="worked-capi_6a5b88abb3794986"></a>
**LMX example · `decimal32IsCanonical`**

Record the answer from `decimal32IsCanonical` and count true results.

```lm2
int: matches := 0
uint32_t: flag := number\decimal\decnumber\decimal32IsCanonical(inputDecimal321)
if: flag
    matches += 1
```

After this call the count is 1 for true and 0 for false.

**C implementation:** [decimal32.c:400](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.c&lang=en#line-400)

Source: [decimal32.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.h&lang=en#line-77) · [LMX adapter: number.lm2:6425](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6425) · [decimal32.h:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.h&lang=en#line-78) · [LMX adapter: number.lm2:6425](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6425) · [decimal32.c:396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.c&lang=en#line-396)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_1a14a53fe85953cb"></a>
## `decimal32ToEngString`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @decimal32` | Decimal value to format as a zero-terminated decimal string. † |
| `arg2` | `@char` | Character data processed by this text operation. † |

**LMX result type:** `@char`.

```c
char * decimal32ToEngString ( const decimal32 * , char * )
```

**Native result:** `char *`.

**Call shape [`decimal32ToEngString`](../number.lm2#L4269):**

```lm2
number\decimal\decnumber\decimal32ToEngString(input_arg1 input_arg2)
```

**C implementation:** [decimal32.c:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.c&lang=en#line-240)

Source: [decimal32.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.h&lang=en#line-70) · [LMX adapter: number.lm2:4262](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4262) · [decimal32.c:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.c&lang=en#line-240) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:4262](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4262)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_8efa091a8ee2e453"></a>
## `decimal32ToNumber`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @decimal32` | is the source decimal32 |
| `arg2` | `@decNumber` | is the target number, with appropriate space No error is possible. |

**LMX result type:** `@decNumber`.

```c
decNumber * decimal32ToNumber ( const decimal32 * , decNumber * )
```

**Native result:** `decNumber *`.

**Call shape [`decimal32ToNumber`](../number.lm2#L4287):**

```lm2
number\decimal\decnumber\decimal32ToNumber(input_arg1 input_arg2)
```

<a id="worked-capi_8efa091a8ee2e453"></a>
**LMX example · `decimal32ToNumber`**

Save the address returned by `decimal32ToNumber` and check it before accessing the data.

```lm2
@number\decimal\decnumber\decNumber: address := number\decimal\decnumber\decimal32ToNumber(inputDecimal321 inputDecNumber2)
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

**C implementation:** [decimal32.c:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.c&lang=en#line-179)

Source: [decimal32.h:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.h&lang=en#line-75) · [LMX adapter: number.lm2:4280](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4280) · [decimal32.c:175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.c&lang=en#line-175) · [decimal32.c:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.c&lang=en#line-176)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_c2831c7d932e9b11"></a>
## `decimal32ToString`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @decimal32` | Decimal value to format as a zero-terminated decimal string. † |
| `arg2` | `@char` | Character data processed by this text operation. † |

**LMX result type:** `@char`.

```c
char * decimal32ToString ( const decimal32 * , char * )
```

**Native result:** `char *`.

**Call shape [`decimal32ToString`](../number.lm2#L4275):**

```lm2
number\decimal\decnumber\decimal32ToString(input_arg1 input_arg2)
```

**C implementation:** [decimal32.c:247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.c&lang=en#line-247)

Source: [decimal32.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.h&lang=en#line-69) · [LMX adapter: number.lm2:4262](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4262) · [decimal32.c:247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal32.c&lang=en#line-247) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:4262](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4262)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_f744584c0028e24c"></a>
## `decimal64Canonical`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decimal64` | is the target (may be the same decimal64) |
| `arg2` | `const: @decimal64` | is the source decimal64 |

**LMX result type:** `@decimal64`.

```c
decimal64 * decimal64Canonical ( decimal64 * , const decimal64 * )
```

**Native result:** `decimal64 *`.

**Call shape [`decimal64Canonical`](../number.lm2#L6088):**

```lm2
number\decimal\decnumber\decimal64Canonical(input_arg1 input_arg2)
```

**C implementation:** [decimal64.c:479](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.c&lang=en#line-479)

Source: [decimal64.h:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.h&lang=en#line-81) · [LMX adapter: number.lm2:6081](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6081) · [decimal64.c:475](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.c&lang=en#line-475) · [decimal64.c:474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.c&lang=en#line-474)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_4aafd1953b532f3b"></a>
## `decimal64FromNumber`

decNumber conversions

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decimal64` | Destination object receiving the IEEE decimal interchange encoding of the converted number. † |
| `arg2` | `const: @decNumber` | is the source number (assumed valid) |
| `arg3` | `@decContext` | is the context, used only for reporting errors |

**LMX result type:** `@decimal64`.

```c
decimal64 * decimal64FromNumber ( decimal64 * , const decNumber * , decContext * )
```

**Native result:** `decimal64 *`.

**Call shape [`decimal64FromNumber`](../number.lm2#L6076):**

```lm2
number\decimal\decnumber\decimal64FromNumber(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [decimal64.c:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.c&lang=en#line-80)

Source: [decimal64.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.h&lang=en#line-74) · [LMX adapter: number.lm2:6065](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6065) · [decimal64.h:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.h&lang=en#line-75) · [LMX adapter: number.lm2:6065](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6065) · [decimal64.c:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.c&lang=en#line-80) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:6065](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6065) · [decimal64.c:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.c&lang=en#line-67) · [decimal64.c:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.c&lang=en#line-68)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_9dbe4699655c028c"></a>
## `decimal64FromString`

String conversions

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@decimal64` | Destination object receiving the IEEE decimal interchange encoding of the converted number. † |
| `arg2` | `const: @char` | Character data processed by this text operation. † |
| `arg3` | `@decContext` | Arithmetic context supplying rounding/format limits and receiving decimal condition flags from this operation. † |

**LMX result type:** `@decimal64`.

```c
decimal64 * decimal64FromString ( decimal64 * , const char * , decContext * )
```

**Native result:** `decimal64 *`.

**Call shape [`decimal64FromString`](../number.lm2#L6060):**

```lm2
number\decimal\decnumber\decimal64FromString(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [decimal64.c:439](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.c&lang=en#line-439)

Source: [decimal64.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.h&lang=en#line-69) · [LMX adapter: number.lm2:6048](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6048) · [decimal64.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.h&lang=en#line-70) · [LMX adapter: number.lm2:6048](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6048) · [decimal64.c:439](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.c&lang=en#line-439) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:6048](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6048)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_9c772766a00cc46f"></a>
## `decimal64IsCanonical`

Format-dependent utilities

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @decimal64` | is the source decimal64 |

**LMX result type:** `uint32_t`.

```c
uint32_t decimal64IsCanonical ( const decimal64 * )
```

**Native result:** `uint32_t`.

**Call shape [`decimal64IsCanonical`](../number.lm2#L6442):**

```lm2
number\decimal\decnumber\decimal64IsCanonical(input_arg1)
```

**C implementation:** [decimal64.c:462](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.c&lang=en#line-462)

Source: [decimal64.h:79](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.h&lang=en#line-79) · [LMX adapter: number.lm2:6436](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6436) · [decimal64.h:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.h&lang=en#line-80) · [LMX adapter: number.lm2:6436](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-6436) · [decimal64.c:458](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.c&lang=en#line-458)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_bcceacd8f4e689f9"></a>
## `decimal64ToEngString`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @decimal64` | Decimal value to format as a zero-terminated decimal string. † |
| `arg2` | `@char` | Character data processed by this text operation. † |

**LMX result type:** `@char`.

```c
char * decimal64ToEngString ( const decimal64 * , char * )
```

**Native result:** `char *`.

**Call shape [`decimal64ToEngString`](../number.lm2#L4299):**

```lm2
number\decimal\decnumber\decimal64ToEngString(input_arg1 input_arg2)
```

**C implementation:** [decimal64.c:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.c&lang=en#line-285)

Source: [decimal64.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.h&lang=en#line-72) · [LMX adapter: number.lm2:4292](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4292) · [decimal64.c:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.c&lang=en#line-285) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:4292](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4292)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_2a15a16da9f5038a"></a>
## `decimal64ToNumber`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @decimal64` | is the source decimal64 |
| `arg2` | `@decNumber` | is the target number, with appropriate space No error is possible. |

**LMX result type:** `@decNumber`.

```c
decNumber * decimal64ToNumber ( const decimal64 * , decNumber * )
```

**Native result:** `decNumber *`.

**Call shape [`decimal64ToNumber`](../number.lm2#L4317):**

```lm2
number\decimal\decnumber\decimal64ToNumber(input_arg1 input_arg2)
```

<a id="worked-capi_2a15a16da9f5038a"></a>
**LMX example · `decimal64ToNumber`**

Save the address returned by `decimal64ToNumber` and check it before accessing the data.

```lm2
@number\decimal\decnumber\decNumber: address := number\decimal\decnumber\decimal64ToNumber(inputDecimal641 inputDecNumber2)
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

**C implementation:** [decimal64.c:206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.c&lang=en#line-206)

Source: [decimal64.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.h&lang=en#line-77) · [LMX adapter: number.lm2:4310](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4310) · [decimal64.c:202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.c&lang=en#line-202) · [decimal64.c:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.c&lang=en#line-203)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)


<a id="method-capi_f18520962ce3fbbc"></a>
## `decimal64ToString`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @decimal64` | Decimal value to format as a zero-terminated decimal string. † |
| `arg2` | `@char` | Character data processed by this text operation. † |

**LMX result type:** `@char`.

```c
char * decimal64ToString ( const decimal64 * , char * )
```

**Native result:** `char *`.

**Call shape [`decimal64ToString`](../number.lm2#L4305):**

```lm2
number\decimal\decnumber\decimal64ToString(input_arg1 input_arg2)
```

**C implementation:** [decimal64.c:292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.c&lang=en#line-292)

Source: [decimal64.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.h&lang=en#line-71) · [LMX adapter: number.lm2:4292](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4292) · [decimal64.c:292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2Fdecimal64.c&lang=en#line-292) · [decNumberLocal.h:1](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fdecnumber%2FdecNumberLocal.h&lang=en#line-1) · [LMX adapter: number.lm2:4292](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnumber.lm2&lang=en#line-4292)

**Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Scientific notation](https://en.wikipedia.org/wiki/Scientific_notation) · [Wikipedia: Decimal floating point](https://en.wikipedia.org/wiki/Decimal_floating_point) · [Author's source: decnumber](https://speleotrove.com/decimal/decnumber.html)
