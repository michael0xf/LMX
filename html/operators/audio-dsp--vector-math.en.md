# Vector and matrix calculations

Vector and matrix calculations — the liquid-dsp library.

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio\dsp`.

A dot product reduces a pair of vectors to one value; vector arithmetic retains a set of elements; matrix multiplication sums products over the shared dimension. The selected family specifies dimensions and real or complex types.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| liquid-dsp | [Help](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lm2) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L4616) | Streaming filters, modulation, resampling and signal-processing primitives. |

<a id="adapter-examples"></a>
## Adapter examples in LMX

### Native matrix multiplication template

This uses liquid-dsp's `matrixf_mul`. The caller prepares three native `float` buffers and keeps them alive until the call returns.

| Arguments | Meaning |
| --- | --- |
| `x` | Input matrix with `rows × inner` elements. |
| `y` | Input matrix with `inner × columns` elements. |
| `z` | Separate writable storage for `rows × columns` result elements. |
| `rows`, `inner`, `columns` | Matrix dimensions in elements; the call uses the same shared dimension for both inputs. |

```lm2
MatrixProduct:
    @float: x
    @float: y
    @float: z
    unsigned: rows
    unsigned: inner
    unsigned: columns
    return: int
    run:
        return: audio\dsp\liquid_dsp\matrixf_mul(_x := x, _rx := rows, _cx := inner, _y := y, _ry := inner, _cy := columns, _z := z, _rz := rows, _cz := columns)
```

The template forwards pointers and dimensions directly into the adapter DATA and returns its native `int`; it does not allocate these buffers. Execution status: `NOT_RUN`.

[`audio\dsp\liquid_dsp\matrixf_mul`](../../docs/core_catalog/bindings/audio.lm2#L21330) · [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_87521c170ed40a54).

<a id="purpose-vector-math"></a>
## Vector and matrix calculations


<a id="family-dsp-dotprod"></a>
### Dot products

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_v`, `_x`, `_n` | Two input vectors of length `_n`; a `dotprod` object retains coefficients `_v` and applies them to `_x`. |
| `_y` | Destination for the single real or complex dot-product result. |
| `_select` | Selects the dot-product implementation. |

- [`audio\dsp\dotprod_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6203)

  Copy object including all internal objects and state

  **Call shape [`dotprod_cccf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6203):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_cccf_copy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dotprod.proto.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod.proto.c&lang=en#line-216)

  Source: [liquid.h:1378](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1378) · [liquid.h:1409](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1409)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_16df1114383b8a79).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: dotprod_cccf_copy](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1409)

- [`audio\dsp\dotprod_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L22360)

  Create vector dot product object

  **Call shape [`dotprod_cccf_create`](../../docs/core_catalog/bindings/audio.lm2#L22360):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_cccf_create(input__v input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dotprod.proto.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod.proto.c&lang=en#line-178)

  Source: [liquid.h:1345](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1345) · [liquid.h:1409](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1409)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1840aa0da0d828df).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: dotprod_cccf_create](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1409)

- [`audio\dsp\dotprod_cccf_create_rev`](../../docs/core_catalog/bindings/audio.lm2#L22367)

  Create vector dot product object with time-reversed coefficients

  **Call shape [`dotprod_cccf_create_rev`](../../docs/core_catalog/bindings/audio.lm2#L22367):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_cccf_create_rev(input__v input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dotprod.proto.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod.proto.c&lang=en#line-185)

  Source: [liquid.h:1351](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1351) · [liquid.h:1409](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1409)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4b5e517f46d0f72e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: dotprod_cccf_create_rev](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1409)

- [`audio\dsp\dotprod_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6213)

  Destroy dotprod object, freeing all internal memory

  **Call shape [`dotprod_cccf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6213):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_cccf_destroy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dotprod.proto.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod.proto.c&lang=en#line-253)

  Source: [liquid.h:1381](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1381) · [liquid.h:1409](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1409)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b6e015e7c706ab4b).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: dotprod_cccf_destroy](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1409)

- [`audio\dsp\dotprod_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L12057)

  Execute dot product on an input array

  **Call shape [`dotprod_cccf_execute`](../../docs/core_catalog/bindings/audio.lm2#L12057):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_cccf_execute(input__q input__x input__y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dotprod.proto.c:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod.proto.c&lang=en#line-313)

  Source: [liquid.h:1396](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1396) · [liquid.h:1409](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1409)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8361ba040c1555a4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: dotprod_cccf_execute](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1409)

- [`audio\dsp\dotprod_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L6219)

  Print dotprod object internals to standard output

  **Call shape [`dotprod_cccf_print`](../../docs/core_catalog/bindings/audio.lm2#L6219):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_cccf_print(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dotprod.proto.c:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod.proto.c&lang=en#line-269)

  Source: [liquid.h:1384](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1384) · [liquid.h:1409](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1409)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_eb5999d1b628cdac).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: dotprod_cccf_print](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1409)

- [`audio\dsp\dotprod_cccf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L12073)

  Re-create dot product object of potentially a different length with different coefficients. If the length of the dot product object does not change, no memory reallocation is invoked.

  **Call shape [`dotprod_cccf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L12073):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_cccf_recreate(input__q input__v input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dotprod.proto.c:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod.proto.c&lang=en#line-195)

  Source: [liquid.h:1357](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1357) · [liquid.h:1409](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1409)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9eb97515cfbed8f0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: dotprod_cccf_recreate](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1409)

- [`audio\dsp\dotprod_cccf_recreate_rev`](../../docs/core_catalog/bindings/audio.lm2#L12083)

  Re-create dot product object of potentially a different length with different coefficients. If the length of the dot product object does not change, no memory reallocation is invoked. Filter coefficients are stored in reverse order.

  **Call shape [`dotprod_cccf_recreate_rev`](../../docs/core_catalog/bindings/audio.lm2#L12083):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_cccf_recreate_rev(input__q input__v input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dotprod.proto.c:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod.proto.c&lang=en#line-207)

  Source: [liquid.h:1367](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1367) · [liquid.h:1409](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1409)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_33073f3205bfebe1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: dotprod_cccf_recreate_rev](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1409)

- [`audio\dsp\dotprod_cccf_run`](../../docs/core_catalog/bindings/audio.lm2#L22222)

  Run dot product without creating object. This is less efficient than creating the object as it is an unoptimized portable implementation that doesn't take advantage of processor extensions. It is meant to provide a baseline for performance comparison and a convenient way to invoke a dot product operation when fast operation is not necessary.

  **Call shape [`dotprod_cccf_run`](../../docs/core_catalog/bindings/audio.lm2#L22222):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_cccf_run(input__v input__x input__n input__y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dotprod.proto.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod.proto.c&lang=en#line-67)

  Source: [liquid.h:1318](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1318) · [liquid.h:1409](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1409)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_979b227a12150fa8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: dotprod_cccf_run](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1409)

- [`audio\dsp\dotprod_cccf_run4`](../../docs/core_catalog/bindings/audio.lm2#L22232)

  This provides the same unoptimized operation as the 'run()' method above, but with the loop unrolled by a factor of 4. It is marginally faster than 'run()' without unrolling the loop.

  **Call shape [`dotprod_cccf_run4`](../../docs/core_catalog/bindings/audio.lm2#L22232):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_cccf_run4(input__v input__x input__n input__y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dotprod.proto.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod.proto.c&lang=en#line-89)

  Source: [liquid.h:1333](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1333) · [liquid.h:1409](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1409)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_40a580315d5c6e74).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: dotprod_cccf_run4](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1409)

- [`audio\dsp\dotprod_cccf_runtime_select`](../../docs/core_catalog/bindings/audio.lm2#L12042)

  Select runtime execution method. This is set automatically during object creation; however pulling this to a public method allows the user to override automatic selection and simplifies internal testing.

  **Call shape [`dotprod_cccf_runtime_select`](../../docs/core_catalog/bindings/audio.lm2#L12042):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_cccf_runtime_select(input__q input__select)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dotprod.proto.c:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod.proto.c&lang=en#line-276)

  Source: [liquid.h:1387](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1387) · [liquid.h:1409](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1409)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b616cdacc792dcba).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: dotprod_cccf_runtime_select](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1409)

- [`audio\dsp\dotprod_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6240)

  Copy object including all internal objects and state

  **Call shape [`dotprod_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6240):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_crcf_copy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dotprod.proto.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod.proto.c&lang=en#line-216)

  Source: [liquid.h:1378](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1378) · [liquid.h:1414](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1414)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0032745630d27d54).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: dotprod_crcf_copy](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1414)

- [`audio\dsp\dotprod_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L20571)

  Create vector dot product object

  **Call shape [`dotprod_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L20571):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_crcf_create(input__v input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dotprod_crcf.av.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_crcf.av.c&lang=en#line-131)

  Source: [liquid.h:1345](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1345) · [liquid.h:1414](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1414)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ef6d869a62afc307).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: dotprod_crcf_create](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1414)

- [`audio\dsp\dotprod_crcf_create_rev`](../../docs/core_catalog/bindings/audio.lm2#L20578)

  Create vector dot product object with time-reversed coefficients

  **Call shape [`dotprod_crcf_create_rev`](../../docs/core_catalog/bindings/audio.lm2#L20578):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_crcf_create_rev(input__v input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dotprod_crcf.av.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_crcf.av.c&lang=en#line-137)

  Source: [liquid.h:1351](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1351) · [liquid.h:1414](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1414)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f0b5ef877b6b0997).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: dotprod_crcf_create_rev](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1414)

- [`audio\dsp\dotprod_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6250)

  Destroy dotprod object, freeing all internal memory

  **Call shape [`dotprod_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6250):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_crcf_destroy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dotprod_crcf.av.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_crcf.av.c&lang=en#line-164)

  Source: [dotprod_crcf.av.c:163](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/dotprod/src/dotprod_crcf.av.c#L163) · [liquid.h:1381](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1381)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4e8e6bc4b05a633b).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: dotprod_crcf_destroy](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1414)

- [`audio\dsp\dotprod_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L12138)

  Execute dot product on an input array

  **Call shape [`dotprod_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L12138):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_crcf_execute(input__q input__x input__y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dotprod_crcf.av.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_crcf.av.c&lang=en#line-187)

  Source: [liquid.h:1396](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1396) · [liquid.h:1414](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1414)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f8e2fee70fa7e729).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: dotprod_crcf_execute](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1414)

- [`audio\dsp\dotprod_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L6256)

  Print dotprod object internals to standard output

  **Call shape [`dotprod_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L6256):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_crcf_print(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dotprod_crcf.av.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_crcf.av.c&lang=en#line-177)

  Source: [dotprod_crcf.av.c:176](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/dotprod/src/dotprod_crcf.av.c#L176) · [liquid.h:1384](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1384)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9233f959dd955eaf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: dotprod_crcf_print](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1414)

- [`audio\dsp\dotprod_crcf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L12113)

  Re-create dot product object of potentially a different length with different coefficients. If the length of the dot product object does not change, no memory reallocation is invoked.

  **Call shape [`dotprod_crcf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L12113):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_crcf_recreate(input__q input__v input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dotprod_crcf.av.c:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_crcf.av.c&lang=en#line-144)

  Source: [dotprod_crcf.av.c:143](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/dotprod/src/dotprod_crcf.av.c#L143) · [liquid.h:1357](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1357)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3f8915aa98a9e6c6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: dotprod_crcf_recreate](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1414)

- [`audio\dsp\dotprod_crcf_recreate_rev`](../../docs/core_catalog/bindings/audio.lm2#L12123)

  Re-create dot product object of potentially a different length with different coefficients. If the length of the dot product object does not change, no memory reallocation is invoked. Filter coefficients are stored in reverse order.

  **Call shape [`dotprod_crcf_recreate_rev`](../../docs/core_catalog/bindings/audio.lm2#L12123):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_crcf_recreate_rev(input__q input__v input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dotprod_crcf.av.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_crcf.av.c&lang=en#line-154)

  Source: [dotprod_crcf.av.c:153](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/dotprod/src/dotprod_crcf.av.c#L153) · [liquid.h:1367](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1367)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9d97e342ae911170).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: dotprod_crcf_recreate_rev](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1414)

- [`audio\dsp\dotprod_crcf_run`](../../docs/core_catalog/bindings/audio.lm2#L20464)

  Run dot product without creating object. This is less efficient than creating the object as it is an unoptimized portable implementation that doesn't take advantage of processor extensions. It is meant to provide a baseline for performance comparison and a convenient way to invoke a dot product operation when fast operation is not necessary.

  **Call shape [`dotprod_crcf_run`](../../docs/core_catalog/bindings/audio.lm2#L20464):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_crcf_run(input__v input__x input__n input__y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dotprod_crcf.av.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_crcf.av.c&lang=en#line-41)

  Source: [liquid.h:1318](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1318) · [liquid.h:1414](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1414)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1e960950f551d829).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: dotprod_crcf_run](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1414)

- [`audio\dsp\dotprod_crcf_run4`](../../docs/core_catalog/bindings/audio.lm2#L20474)

  This provides the same unoptimized operation as the 'run()' method above, but with the loop unrolled by a factor of 4. It is marginally faster than 'run()' without unrolling the loop.

  **Call shape [`dotprod_crcf_run4`](../../docs/core_catalog/bindings/audio.lm2#L20474):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_crcf_run4(input__v input__x input__n input__y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dotprod_crcf.av.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_crcf.av.c&lang=en#line-59)

  Source: [liquid.h:1333](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1333) · [liquid.h:1414](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1414)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2ef32b98218276df).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: dotprod_crcf_run4](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1414)

- [`audio\dsp\dotprod_crcf_runtime_select`](../../docs/core_catalog/bindings/audio.lm2#L12097)

  Select runtime execution method. This is set automatically during object creation; however pulling this to a public method allows the user to override automatic selection and simplifies internal testing.

  **Call shape [`dotprod_crcf_runtime_select`](../../docs/core_catalog/bindings/audio.lm2#L12097):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_crcf_runtime_select(input__q input__select)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dotprod.proto.c:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod.proto.c&lang=en#line-276)

  Source: [liquid.h:1387](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1387) · [liquid.h:1414](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1414)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_eba4b0b00f45d77b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Cyclic redundancy check](https://en.wikipedia.org/wiki/Cyclic_redundancy_check) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: dotprod_crcf_runtime_select](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1414)

- [`audio\dsp\dotprod_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6277)

  Copy object including all internal objects and state

  **Call shape [`dotprod_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L6277):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_rrrf_copy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dotprod.proto.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod.proto.c&lang=en#line-216)

  Source: [liquid.h:1378](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1378) · [liquid.h:1404](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1404)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9e4e75e441f82f02).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: dotprod_rrrf_copy](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1404)

- [`audio\dsp\dotprod_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L20590)

  Create vector dot product object

  **Call shape [`dotprod_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L20590):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_rrrf_create(input__v input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dotprod_rrrf.av.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_rrrf.av.c&lang=en#line-126)

  Source: [liquid.h:1345](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1345) · [liquid.h:1404](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1404)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d295cb8a00e0ea5a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: dotprod_rrrf_create](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1404)

- [`audio\dsp\dotprod_rrrf_create_rev`](../../docs/core_catalog/bindings/audio.lm2#L20597)

  Create vector dot product object with time-reversed coefficients

  **Call shape [`dotprod_rrrf_create_rev`](../../docs/core_catalog/bindings/audio.lm2#L20597):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_rrrf_create_rev(input__v input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dotprod_rrrf.av.c:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_rrrf.av.c&lang=en#line-132)

  Source: [liquid.h:1351](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1351) · [liquid.h:1404](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1404)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e705c36ff6dbbef6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: dotprod_rrrf_create_rev](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1404)

- [`audio\dsp\dotprod_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6287)

  Destroy dotprod object, freeing all internal memory

  **Call shape [`dotprod_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L6287):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_rrrf_destroy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dotprod_rrrf.av.c:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_rrrf.av.c&lang=en#line-159)

  Source: [dotprod_rrrf.av.c:158](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/dotprod/src/dotprod_rrrf.av.c#L158) · [liquid.h:1381](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1381)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9bff66a4df54e604).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: dotprod_rrrf_destroy](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1404)

- [`audio\dsp\dotprod_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L12167)

  Execute dot product on an input array

  **Call shape [`dotprod_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L12167):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_rrrf_execute(input__q input__x input__y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dotprod_rrrf.av.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_rrrf.av.c&lang=en#line-182)

  Source: [dotprod_rrrf.av.c:181](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/dotprod/src/dotprod_rrrf.av.c#L181) · [liquid.h:1396](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1396)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_87056c5558d16768).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: dotprod_rrrf_execute](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1404)

- [`audio\dsp\dotprod_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L6293)

  Print dotprod object internals to standard output

  **Call shape [`dotprod_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L6293):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_rrrf_print(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dotprod_rrrf.av.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_rrrf.av.c&lang=en#line-172)

  Source: [dotprod_rrrf.av.c:171](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/dotprod/src/dotprod_rrrf.av.c#L171) · [liquid.h:1384](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1384)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f28f782731669b4d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: dotprod_rrrf_print](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1404)

- [`audio\dsp\dotprod_rrrf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L12183)

  Re-create dot product object of potentially a different length with different coefficients. If the length of the dot product object does not change, no memory reallocation is invoked.

  **Call shape [`dotprod_rrrf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L12183):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_rrrf_recreate(input__q input__v input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dotprod_rrrf.av.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_rrrf.av.c&lang=en#line-139)

  Source: [dotprod_rrrf.av.c:138](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/dotprod/src/dotprod_rrrf.av.c#L138) · [liquid.h:1357](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1357)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6859450607f3560e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: dotprod_rrrf_recreate](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1404)

- [`audio\dsp\dotprod_rrrf_recreate_rev`](../../docs/core_catalog/bindings/audio.lm2#L12193)

  Re-create dot product object of potentially a different length with different coefficients. If the length of the dot product object does not change, no memory reallocation is invoked. Filter coefficients are stored in reverse order.

  **Call shape [`dotprod_rrrf_recreate_rev`](../../docs/core_catalog/bindings/audio.lm2#L12193):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_rrrf_recreate_rev(input__q input__v input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dotprod_rrrf.av.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_rrrf.av.c&lang=en#line-149)

  Source: [dotprod_rrrf.av.c:148](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/dotprod/src/dotprod_rrrf.av.c#L148) · [liquid.h:1367](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1367)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a5c9352b7995f355).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: dotprod_rrrf_recreate_rev](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1404)

- [`audio\dsp\dotprod_rrrf_run`](../../docs/core_catalog/bindings/audio.lm2#L20376)

  Run dot product without creating object. This is less efficient than creating the object as it is an unoptimized portable implementation that doesn't take advantage of processor extensions. It is meant to provide a baseline for performance comparison and a convenient way to invoke a dot product operation when fast operation is not necessary.

  **Call shape [`dotprod_rrrf_run`](../../docs/core_catalog/bindings/audio.lm2#L20376):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_rrrf_run(input__v input__x input__n input__y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dotprod_rrrf.av.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_rrrf.av.c&lang=en#line-41)

  Source: [dotprod_rrrf.av.c:34](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/dotprod/src/dotprod_rrrf.av.c#L34) · [liquid.h:1318](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1318)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_17e2ef6d4be10e1c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: dotprod_rrrf_run](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1404)

- [`audio\dsp\dotprod_rrrf_run4`](../../docs/core_catalog/bindings/audio.lm2#L20386)

  This provides the same unoptimized operation as the 'run()' method above, but with the loop unrolled by a factor of 4. It is marginally faster than 'run()' without unrolling the loop.

  **Call shape [`dotprod_rrrf_run4`](../../docs/core_catalog/bindings/audio.lm2#L20386):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_rrrf_run4(input__v input__x input__n input__y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dotprod_rrrf.av.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod_rrrf.av.c&lang=en#line-59)

  Source: [dotprod_rrrf.av.c:54](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/dotprod/src/dotprod_rrrf.av.c#L54) · [liquid.h:1333](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1333)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9ff2a63206b27bc4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: dotprod_rrrf_run4](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1404)

- [`audio\dsp\dotprod_rrrf_runtime_select`](../../docs/core_catalog/bindings/audio.lm2#L12152)

  Select runtime execution method. This is set automatically during object creation; however pulling this to a public method allows the user to override automatic selection and simplifies internal testing.

  **Call shape [`dotprod_rrrf_runtime_select`](../../docs/core_catalog/bindings/audio.lm2#L12152):**

  ```lm2
  audio\dsp\liquid_dsp\dotprod_rrrf_runtime_select(input__q input__select)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [dotprod.proto.c:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fdotprod.proto.c&lang=en#line-276)

  Source: [liquid.h:1387](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1387) · [liquid.h:1404](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1404)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_78d09da735df6c4f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: dotprod_rrrf_runtime_select](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1404)

- [`audio\dsp\liquid_bdotprod`](../../docs/core_catalog/bindings/audio.lm2#L33466)

  compute binary dot-product between two integers

  **Call shape [`liquid_bdotprod`](../../docs/core_catalog/bindings/audio.lm2#L33466):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_bdotprod(input__x input__y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [byte_utilities.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbyte_utilities.c&lang=en#line-102)

  Source: [byte_utilities.c:101](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/utility/src/byte_utilities.c#L101) · [liquid.h:10894](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10894)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_09a6e609b2a7237b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_bdotprod](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10895)

- [`audio\dsp\liquid_bdotprod_uint16`](../../docs/core_catalog/bindings/audio.lm2#L33505)

  compute binary dot products on 16-bit words

  **Call shape [`liquid_bdotprod_uint16`](../../docs/core_catalog/bindings/audio.lm2#L33505):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_bdotprod_uint16(input__x input__y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [byte_utilities.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbyte_utilities.c&lang=en#line-115)

  Source: [byte_utilities.c:114](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/utility/src/byte_utilities.c#L114) · [liquid.h:10901](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10901)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_18630e5c9d395cf2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_bdotprod_uint16](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10902)

- [`audio\dsp\liquid_bdotprod_uint32`](../../docs/core_catalog/bindings/audio.lm2#L33534)

  compute binary dot products on 32-bit words

  **Call shape [`liquid_bdotprod_uint32`](../../docs/core_catalog/bindings/audio.lm2#L33534):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_bdotprod_uint32(input__x input__y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [byte_utilities.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbyte_utilities.c&lang=en#line-121)

  Source: [byte_utilities.c:120](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/utility/src/byte_utilities.c#L120) · [liquid.h:10904](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10904)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e52df5fd3a811ba8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_bdotprod_uint32](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10905)

- [`audio\dsp\liquid_bdotprod_uint8`](../../docs/core_catalog/bindings/audio.lm2#L33563)

  compute binary dot products on 8-bit words

  **Call shape [`liquid_bdotprod_uint8`](../../docs/core_catalog/bindings/audio.lm2#L33563):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_bdotprod_uint8(input__x input__y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [byte_utilities.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Fbyte_utilities.c&lang=en#line-109)

  Source: [byte_utilities.c:108](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/utility/src/byte_utilities.c#L108) · [liquid.h:10898](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10898)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_865ac4845101a6c2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_bdotprod_uint8](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L10899)

- [`audio\dsp\liquid_sumsqcf`](../../docs/core_catalog/bindings/audio.lm2#L22378)

  **Call shape [`liquid_sumsqcf`](../../docs/core_catalog/bindings/audio.lm2#L22378):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_sumsqcf(input__v input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [sumsq.avx.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fsumsq.avx.c&lang=en#line-150) · [sumsq.avx512f.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fsumsq.avx512f.c&lang=en#line-137) · [sumsq.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fsumsq.c&lang=en#line-65) · [sumsq.sse.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fsumsq.sse.c&lang=en#line-165)

  Source: [liquid.h:1426](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1426)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_87b9825e8babf609).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_sumsqcf](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1426)

- [`audio\dsp\liquid_sumsqf`](../../docs/core_catalog/bindings/audio.lm2#L20609)

  sum squared methods

  **Call shape [`liquid_sumsqf`](../../docs/core_catalog/bindings/audio.lm2#L20609):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_sumsqf(input__v input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [sumsq.avx.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fsumsq.avx.c&lang=en#line-137) · [sumsq.avx512f.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fsumsq.avx512f.c&lang=en#line-124) · [sumsq.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fsumsq.c&lang=en#line-36) · [sumsq.sse.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fdotprod%2Fsrc%2Fsumsq.sse.c&lang=en#line-152)

  Source: [liquid.h:1419](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1419) · [liquid.h:1423](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1423)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a66b900dca35d11c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_sumsqf](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1423)

<a id="family-dsp-vector"></a>
### Vector operations

| Arguments | Meaning and use |
| --- | --- |
| `_x`, `_y`, `_n` | Input vector and the selected operation’s second input/output; `_n` specifies component count. |
| `_z` | Output vector for binary operations with a separate destination. |
| `_c`, `_a`, `_b` | Scalar multiplier, offset or bounds. |
| `_theta` | Complex-sample rotation angle in radians. |

- [`audio\dsp\liquid_compare_float`](../../docs/core_catalog/bindings/audio.lm2#L5853)

  compare two values (e.g. qsort), single-precision float

  **Call shape [`liquid_compare_float`](../../docs/core_catalog/bindings/audio.lm2#L5853):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_compare_float(input__a input__b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [utility.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Futility%2Fsrc%2Futility.c&lang=en#line-70)

  Source: [utility.c:69](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/utility/src/utility.c#L69) · [liquid.h:11005](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11005)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9121422902cac25e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_compare_float](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11006)

- [`audio\dsp\liquid_vectorcf_abs`](../../docs/core_catalog/bindings/audio.lm2#L22589)

  Compute absolute value of each element: y[i] = |x[i]|

  **Call shape [`liquid_vectorcf_abs`](../../docs/core_catalog/bindings/audio.lm2#L22589):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_vectorcf_abs(input__x input__n input__y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vector_trig.proto.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fvector%2Fsrc%2Fvector_trig.proto.c&lang=en#line-111)

  Source: [liquid.h:11069](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11069) · [liquid.h:11093](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11093)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bd5653cc988c683b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_vectorcf_abs](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11093)

- [`audio\dsp\liquid_vectorcf_add`](../../docs/core_catalog/bindings/audio.lm2#L22263)

  Add each element pointwise: z[i] = x[i] + y[i]

  **Call shape [`liquid_vectorcf_add`](../../docs/core_catalog/bindings/audio.lm2#L22263):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_vectorcf_add(input__x input__y input__n input__z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vector_add.proto.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fvector%2Fsrc%2Fvector_add.proto.c&lang=en#line-36)

  Source: [liquid.h:11035](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11035) · [liquid.h:11093](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11093)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8b6341e8910f27c1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_vectorcf_add](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11093)

- [`audio\dsp\liquid_vectorcf_addscalar`](../../docs/core_catalog/bindings/audio.lm2#L22553)

  Add scalar to each element: y[i] = x[i] + c

  **Call shape [`liquid_vectorcf_addscalar`](../../docs/core_catalog/bindings/audio.lm2#L22553):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_vectorcf_addscalar(input__x input__n input__c input__y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vector_add.proto.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fvector%2Fsrc%2Fvector_add.proto.c&lang=en#line-63)

  Source: [liquid.h:11041](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11041) · [liquid.h:11093](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11093)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_781d34dbc0d3cb06).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_vectorcf_addscalar](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11093)

- [`audio\dsp\liquid_vectorcf_carg`](../../docs/core_catalog/bindings/audio.lm2#L22576)

  Compute angle of each element: theta[i] = arg{ x[i] }

  **Call shape [`liquid_vectorcf_carg`](../../docs/core_catalog/bindings/audio.lm2#L22576):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_vectorcf_carg(input__x input__n input__theta)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vector_trig.proto.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fvector%2Fsrc%2Fvector_trig.proto.c&lang=en#line-74)

  Source: [liquid.h:11064](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11064) · [liquid.h:11093](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11093)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_94d4002bc95c88d1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_vectorcf_carg](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11093)

- [`audio\dsp\liquid_vectorcf_cexpj`](../../docs/core_catalog/bindings/audio.lm2#L21000)

  Compute complex phase rotation: x[i] = exp{j theta[i]}

  **Call shape [`liquid_vectorcf_cexpj`](../../docs/core_catalog/bindings/audio.lm2#L21000):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_vectorcf_cexpj(input__theta input__n input__x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vector_trig.proto.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fvector%2Fsrc%2Fvector_trig.proto.c&lang=en#line-37)

  Source: [liquid.h:11059](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11059) · [liquid.h:11093](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11093)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_49ac8f4b1ab95aaf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_vectorcf_cexpj](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11093)

- [`audio\dsp\liquid_vectorcf_init`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b0bb096e16acb95b)

  Initialize vector with scalar: x[i] = c (scalar)

  **Call form `liquid_vectorcf_init`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [liquid.h:11030](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11030) · [liquid.h:11093](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11093)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b0bb096e16acb95b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_vectorcf_init](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11093)

- [`audio\dsp\liquid_vectorcf_mul`](../../docs/core_catalog/bindings/audio.lm2#L22272)

  Multiply each element pointwise: z[i] = x[i] * y[i]

  **Call shape [`liquid_vectorcf_mul`](../../docs/core_catalog/bindings/audio.lm2#L22272):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_vectorcf_mul(input__x input__y input__n input__z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vectorcf_mul.neon.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fvector%2Fsrc%2Fvectorcf_mul.neon.c&lang=en#line-37)

  Source: [liquid.h:11047](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11047) · [liquid.h:11093](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11093)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ed74104fefa79e68).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_vectorcf_mul](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11093)

- [`audio\dsp\liquid_vectorcf_mulscalar`](../../docs/core_catalog/bindings/audio.lm2#L22562)

  Multiply each element with scalar: y[i] = x[i] * c

  **Call shape [`liquid_vectorcf_mulscalar`](../../docs/core_catalog/bindings/audio.lm2#L22562):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_vectorcf_mulscalar(input__x input__n input__c input__y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vectorcf_mul.neon.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fvector%2Fsrc%2Fvectorcf_mul.neon.c&lang=en#line-86)

  Source: [liquid.h:11053](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11053) · [liquid.h:11093](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11093)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5a3570462ca467e6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_vectorcf_mulscalar](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11093)

- [`audio\dsp\liquid_vectorcf_norm`](../../docs/core_catalog/bindings/audio.lm2#L22390)

  Compute l-2 norm: sqrt{ sum{ |x|^2 } }

  **Call shape [`liquid_vectorcf_norm`](../../docs/core_catalog/bindings/audio.lm2#L22390):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_vectorcf_norm(input__x input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vector_norm.proto.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fvector%2Fsrc%2Fvector_norm.proto.c&lang=en#line-35)

  Source: [liquid.h:11078](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11078) · [liquid.h:11093](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11093)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d1cf4ca3c91befaf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_vectorcf_norm](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11093)

- [`audio\dsp\liquid_vectorcf_normalize`](../../docs/core_catalog/bindings/audio.lm2#L22662)

  Scale vector elements by l-2 norm: y[i] = x[i]/norm(x)

  **Call shape [`liquid_vectorcf_normalize`](../../docs/core_catalog/bindings/audio.lm2#L22662):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_vectorcf_normalize(input__x input__n input__y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vector_norm.proto.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fvector%2Fsrc%2Fvector_norm.proto.c&lang=en#line-68)

  Source: [liquid.h:11087](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11087) · [liquid.h:11093](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11093)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_de4128be233ea05d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_vectorcf_normalize](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11093)

- [`audio\dsp\liquid_vectorcf_pnorm`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0e38ab058af05a89)

  Compute l-p norm: { sum{ |x|^p } }^(1/p)

  **Call form `liquid_vectorcf_pnorm`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [liquid.h:11082](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11082) · [liquid.h:11093](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11093)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0e38ab058af05a89).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_vectorcf_pnorm](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11093)

- [`audio\dsp\liquid_vectorcf_sumsq`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4a4efd7a166ac5e4)

  Compute sum of squares: sum{ |x|^2 }

  **Call form `liquid_vectorcf_sumsq`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [liquid.h:11074](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11074) · [liquid.h:11093](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11093)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4a4efd7a166ac5e4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_vectorcf_sumsq](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11093)

- [`audio\dsp\liquid_vectorf_abs`](../../docs/core_catalog/bindings/audio.lm2#L20821)

  Compute absolute value of each element: y[i] = |x[i]|

  **Call shape [`liquid_vectorf_abs`](../../docs/core_catalog/bindings/audio.lm2#L20821):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_vectorf_abs(input__x input__n input__y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vector_trig.proto.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fvector%2Fsrc%2Fvector_trig.proto.c&lang=en#line-111)

  Source: [liquid.h:11069](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11069) · [liquid.h:11092](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11092)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ebeec61c07fb2ebf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_vectorf_abs](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11092)

- [`audio\dsp\liquid_vectorf_add`](../../docs/core_catalog/bindings/audio.lm2#L20417)

  Add each element pointwise: z[i] = x[i] + y[i]

  **Call shape [`liquid_vectorf_add`](../../docs/core_catalog/bindings/audio.lm2#L20417):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_vectorf_add(input__x input__y input__n input__z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vector_add.proto.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fvector%2Fsrc%2Fvector_add.proto.c&lang=en#line-36)

  Source: [liquid.h:11035](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11035) · [liquid.h:11092](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11092)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_48270a75d9ad3854).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_vectorf_add](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11092)

- [`audio\dsp\liquid_vectorf_addscalar`](../../docs/core_catalog/bindings/audio.lm2#L20678)

  Add scalar to each element: y[i] = x[i] + c

  **Call shape [`liquid_vectorf_addscalar`](../../docs/core_catalog/bindings/audio.lm2#L20678):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_vectorf_addscalar(input__x input__n input__c input__y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vector_add.proto.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fvector%2Fsrc%2Fvector_add.proto.c&lang=en#line-63)

  Source: [liquid.h:11041](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11041) · [liquid.h:11092](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11092)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5a72f24db67ad1bb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_vectorf_addscalar](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11092)

- [`audio\dsp\liquid_vectorf_carg`](../../docs/core_catalog/bindings/audio.lm2#L20794)

  Compute angle of each element: theta[i] = arg{ x[i] }

  **Call shape [`liquid_vectorf_carg`](../../docs/core_catalog/bindings/audio.lm2#L20794):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_vectorf_carg(input__x input__n input__theta)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vector_trig.proto.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fvector%2Fsrc%2Fvector_trig.proto.c&lang=en#line-74)

  Source: [liquid.h:11064](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11064) · [liquid.h:11092](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11092)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fcc577c7b14c1103).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_vectorf_carg](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11092)

- [`audio\dsp\liquid_vectorf_cexpj`](../../docs/core_catalog/bindings/audio.lm2#L20781)

  Compute complex phase rotation: x[i] = exp{j theta[i]}

  **Call shape [`liquid_vectorf_cexpj`](../../docs/core_catalog/bindings/audio.lm2#L20781):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_vectorf_cexpj(input__theta input__n input__x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vector_trig.proto.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fvector%2Fsrc%2Fvector_trig.proto.c&lang=en#line-37)

  Source: [liquid.h:11059](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11059) · [liquid.h:11092](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11092)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_33fafbad0159dd81).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_vectorf_cexpj](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11092)

- [`audio\dsp\liquid_vectorf_init`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a8644c103975aab8)

  Initialize vector with scalar: x[i] = c (scalar)

  **Call form `liquid_vectorf_init`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [liquid.h:11030](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11030) · [liquid.h:11092](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11092)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a8644c103975aab8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_vectorf_init](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11092)

- [`audio\dsp\liquid_vectorf_mul`](../../docs/core_catalog/bindings/audio.lm2#L20426)

  Multiply each element pointwise: z[i] = x[i] * y[i]

  **Call shape [`liquid_vectorf_mul`](../../docs/core_catalog/bindings/audio.lm2#L20426):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_vectorf_mul(input__x input__y input__n input__z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vectorf_mul.avx.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fvector%2Fsrc%2Fvectorf_mul.avx.c&lang=en#line-30)

  Source: [vectorf_mul.avx.c:23](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/vector/src/vectorf_mul.avx.c#L23) · [liquid.h:11047](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11047)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a3ea0357c334a08d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_vectorf_mul](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11092)

- [`audio\dsp\liquid_vectorf_mulscalar`](../../docs/core_catalog/bindings/audio.lm2#L20687)

  Multiply each element with scalar: y[i] = x[i] * c

  **Call shape [`liquid_vectorf_mulscalar`](../../docs/core_catalog/bindings/audio.lm2#L20687):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_vectorf_mulscalar(input__x input__n input__c input__y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vectorf_mul.avx.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fvector%2Fsrc%2Fvectorf_mul.avx.c&lang=en#line-63)

  Source: [vectorf_mul.avx.c:62](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/vector/src/vectorf_mul.avx.c#L62) · [liquid.h:11053](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11053)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5dfa8bdf4f503c6f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_vectorf_mulscalar](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11092)

- [`audio\dsp\liquid_vectorf_norm`](../../docs/core_catalog/bindings/audio.lm2#L20621)

  Compute l-2 norm: sqrt{ sum{ |x|^2 } }

  **Call shape [`liquid_vectorf_norm`](../../docs/core_catalog/bindings/audio.lm2#L20621):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_vectorf_norm(input__x input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vector_norm.proto.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fvector%2Fsrc%2Fvector_norm.proto.c&lang=en#line-35)

  Source: [liquid.h:11078](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11078) · [liquid.h:11092](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11092)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4678e89c9d02f646).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_vectorf_norm](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11092)

- [`audio\dsp\liquid_vectorf_normalize`](../../docs/core_catalog/bindings/audio.lm2#L20829)

  Scale vector elements by l-2 norm: y[i] = x[i]/norm(x)

  **Call shape [`liquid_vectorf_normalize`](../../docs/core_catalog/bindings/audio.lm2#L20829):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_vectorf_normalize(input__x input__n input__y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vector_norm.proto.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fvector%2Fsrc%2Fvector_norm.proto.c&lang=en#line-68)

  Source: [liquid.h:11087](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11087) · [liquid.h:11092](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11092)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0e61095eec668d64).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_vectorf_normalize](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11092)

- [`audio\dsp\liquid_vectorf_pnorm`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7ef07890663f7be8)

  Compute l-p norm: { sum{ |x|^p } }^(1/p)

  **Call form `liquid_vectorf_pnorm`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [liquid.h:11082](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11082) · [liquid.h:11092](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11092)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7ef07890663f7be8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_vectorf_pnorm](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11092)

- [`audio\dsp\liquid_vectorf_sumsq`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_97972fa471d7d59d)

  Compute sum of squares: sum{ |x|^2 }

  **Call form `liquid_vectorf_sumsq`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [liquid.h:11074](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11074) · [liquid.h:11092](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11092)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_97972fa471d7d59d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_vectorf_sumsq](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L11092)

<a id="family-audio-log"></a>
### Diagnostics

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_level`, `_file`, `_line`, `_format`, `_ap` | Level, source position, format and prepared message argument list. |

- [`audio\dsp\liquid_vlog`](../../docs/core_catalog/bindings/audio.lm2#L17728)

  append a log message to the logger with variable arguments

  **Call shape [`liquid_vlog`](../../docs/core_catalog/bindings/audio.lm2#L17728):**

  ```lm2
  audio\dsp\liquid_dsp\liquid_vlog(input__q input__level input__file input__line input__format input__ap)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [logging.c:635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-635) · [logging.c:780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fcore%2Fsrc%2Flogging.c&lang=en#line-780)

  Source: [logging.c:779](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/core/src/logging.c#L779) · [liquid.h:507](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L507)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7816f04ef38903c7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: liquid_vlog](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L514)

<a id="family-dsp-matrix-real"></a>
### Dense real matrices

| Arguments | Meaning and use |
| --- | --- |
| `_x`, `_y`, `_z` | Operand matrices and destination `_z`; `trans`, `hermitian` and `inv` transform `_x` in place. |
| `_r`, `_c`, `_rx`, `_cx`, `_ry`, `_cy`, `_rz`, `_cz` | Row × column dimensions. Matrix multiplication requires `_cx = _ry` and produces `_rx × _cy`; `pmul` multiplies equal-shaped matrices elementwise. |
| `_A`, `_b`, `_n`, `_opts` | Coefficients of an order-`_n` square system, right-hand side and solver options. |
| `_l`, `_u`, `_p` | Output lower/upper triangular factors and decomposition permutation. |

- [`audio\dsp\matrix_add`](../../docs/core_catalog/bindings/audio.lm2#L19640)

  Perform point-wise addition between two matrices \(\vec{X}\) and \(\vec{Y}\), saving the result in the output matrix \(\vec{Z}\). That is, \(\vec{Z}_{i,j}=\vec{X}_{i,j}+\vec{Y}_{i,j} \), \( \forall_{i \in r} \) and \( \forall_{j \in c} \)

  **Call shape [`matrix_add`](../../docs/core_catalog/bindings/audio.lm2#L19640):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_add(input__x input__y input__z input__r input__c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.math.proto.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-37)

  Source: [liquid.h:8250](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8250) · [liquid.h:8578](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8578)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_54464142d746be0b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrix_add](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8578)

- [`audio\dsp\matrix_aug`](../../docs/core_catalog/bindings/audio.lm2#L20124)

  Augment two matrices \(\vec{X}\) and \(\vec{Y}\), storing the result in \(\vec{Z}\) NOTE: _rz = _rx = _ry, _rx = _ry, and _cz = _cx + _cy

  **Call shape [`matrix_aug`](../../docs/core_catalog/bindings/audio.lm2#L20124):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_aug(input__x input__rx input__cx input__y input__ry input__cy input__z input__rz input__cz)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.math.proto.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-135)

  Source: [liquid.h:8406](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8406) · [liquid.h:8578](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8578)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7d686bf44992b7d6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrix_aug](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8578)

- [`audio\dsp\matrix_cgsolve`](../../docs/core_catalog/bindings/audio.lm2#L19839)

  Solve linear system of equations using conjugate gradient method.

  **Call shape [`matrix_cgsolve`](../../docs/core_catalog/bindings/audio.lm2#L19839):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_cgsolve(input__A input__n input__b input__x input__opts)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.cgsolve.proto.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.cgsolve.proto.c&lang=en#line-45)

  Source: [liquid.h:8496](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8496) · [liquid.h:8578](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8578)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cee4b1914f291825).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrix_cgsolve](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8578)

- [`audio\dsp\matrix_chol`](../../docs/core_catalog/bindings/audio.lm2#L19790)

  Compute Cholesky decomposition of a symmetric/Hermitian positive-definite matrix as \( \vec{A} = \vec{L}\vec{L}^T \)

  **Call shape [`matrix_chol`](../../docs/core_catalog/bindings/audio.lm2#L19790):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_chol(input__a input__n input__l)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.chol.proto.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.chol.proto.c&lang=en#line-37)

  Source: [liquid.h:8562](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8562) · [liquid.h:8578](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8578)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b25736fd29780de7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrix_chol](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8578)

- [`audio\dsp\matrix_det`](../../docs/core_catalog/bindings/audio.lm2#L19900)

  Compute the determinant of a square matrix \(\vec{X}\)

  **Call shape [`matrix_det`](../../docs/core_catalog/bindings/audio.lm2#L19900):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_det(input__x input__r input__c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.math.proto.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-189)

  Source: [liquid.h:8337](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8337) · [liquid.h:8578](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8578)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_275e59b6d458e644).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrix_det](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8578)

- [`audio\dsp\matrix_div`](../../docs/core_catalog/bindings/audio.lm2#L19619)

  Solve \(\vec{X} = \vec{Y} \vec{Z}\) for \(\vec{Z}\) for square matrices of size \(n\)

  **Call shape [`matrix_div`](../../docs/core_catalog/bindings/audio.lm2#L19619):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_div(input__x input__y input__z input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.math.proto.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-156)

  Source: [liquid.h:8326](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8326) · [liquid.h:8578](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8578)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_77c553f7b090b5b3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrix_div](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8578)

- [`audio\dsp\matrix_eye`](../../docs/core_catalog/bindings/audio.lm2#L19759)

  Generate the identity square matrix of size \(n\)

  **Call shape [`matrix_eye`](../../docs/core_catalog/bindings/audio.lm2#L19759):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_eye(input__x input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.base.proto.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.base.proto.c&lang=en#line-47)

  Source: [liquid.h:8430](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8430) · [liquid.h:8578](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8578)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_83a9d221ea2e64ab).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrix_eye](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8578)

- [`audio\dsp\matrix_gjelim`](../../docs/core_catalog/bindings/audio.lm2#L19914)

  Perform Gauss-Jordan elimination on matrix \(\vec{X}\)

  **Call shape [`matrix_gjelim`](../../docs/core_catalog/bindings/audio.lm2#L19914):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_gjelim(input__x input__r input__c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.inv.proto.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.inv.proto.c&lang=en#line-79)

  Source: [liquid.h:8452](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8452) · [liquid.h:8578](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8578)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0d49e4b65a8a5891).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrix_gjelim](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8578)

- [`audio\dsp\matrix_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L19979)

  Perform orthonormalization using the Gram-Schmidt algorithm

  **Call shape [`matrix_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L19979):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_gramschmidt(input__A input__r input__c input__v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.gramschmidt.proto.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.gramschmidt.proto.c&lang=en#line-55)

  Source: [liquid.h:8536](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8536) · [liquid.h:8578](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8578)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e110ba7761635e8c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrix_gramschmidt](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8578)

- [`audio\dsp\matrix_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L19922)

  Compute the in-place Hermitian transpose of the matrix \(\vec{X}\)

  **Call shape [`matrix_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L19922):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_hermitian(input__x input__r input__c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.math.proto.c:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-231)

  Source: [liquid.h:8353](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8353) · [liquid.h:8578](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8578)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6ba7f0c2c5023831).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrix_hermitian](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8578)

- [`audio\dsp\matrix_hermitian_mul`](../../docs/core_catalog/bindings/audio.lm2#L19995)

  Compute \(\vec{X}^H\vec{X}\) on a \(m \times n\) matrix. The result is a \(n \times n\) matrix.

  **Call shape [`matrix_hermitian_mul`](../../docs/core_catalog/bindings/audio.lm2#L19995):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_hermitian_mul(input__x input__m input__n input__xHx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.math.proto.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-349)

  Source: [liquid.h:8394](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8394) · [liquid.h:8578](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8578)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f09900be6d119dfc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrix_hermitian_mul](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8578)

- [`audio\dsp\matrix_inv`](../../docs/core_catalog/bindings/audio.lm2#L19930)

  Compute the inverse of a square matrix \(\vec{X}\)

  **Call shape [`matrix_inv`](../../docs/core_catalog/bindings/audio.lm2#L19930):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_inv(input__x input__r input__c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.inv.proto.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.inv.proto.c&lang=en#line-29)

  Source: [liquid.h:8422](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8422) · [liquid.h:8578](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8578)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f4b4e2baf0467e1b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrix_inv](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8578)

- [`audio\dsp\matrix_linsolve`](../../docs/core_catalog/bindings/audio.lm2#L19849)

  Solve linear system of \(n\) equations: \(\vec{A}\vec{x} = \vec{b}\)

  **Call shape [`matrix_linsolve`](../../docs/core_catalog/bindings/audio.lm2#L19849):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_linsolve(input__A input__n input__b input__x input__opts)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.linsolve.proto.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.linsolve.proto.c&lang=en#line-37)

  Source: [liquid.h:8484](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8484) · [liquid.h:8578](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8578)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6e7b679af76fcbe8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrix_linsolve](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8578)

- [`audio\dsp\matrix_ludecomp_crout`](../../docs/core_catalog/bindings/audio.lm2#L20085)

  Perform L/U/P decomposition using Crout's method

  **Call shape [`matrix_ludecomp_crout`](../../docs/core_catalog/bindings/audio.lm2#L20085):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_ludecomp_crout(input__x input__rx input__cx input__l input__u input__p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.ludecomp.proto.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.ludecomp.proto.c&lang=en#line-30)

  Source: [liquid.h:8508](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8508) · [liquid.h:8578](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8578)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_40f3cf52a5e1fbd3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrix_ludecomp_crout](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8578)

- [`audio\dsp\matrix_ludecomp_doolittle`](../../docs/core_catalog/bindings/audio.lm2#L20096)

  Perform L/U/P decomposition, Doolittle's method

  **Call shape [`matrix_ludecomp_doolittle`](../../docs/core_catalog/bindings/audio.lm2#L20096):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_ludecomp_doolittle(input__x input__rx input__cx input__l input__u input__p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.ludecomp.proto.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.ludecomp.proto.c&lang=en#line-85)

  Source: [liquid.h:8522](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8522) · [liquid.h:8578](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8578)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f892a67023096289).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrix_ludecomp_doolittle](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8578)

- [`audio\dsp\matrix_mul`](../../docs/core_catalog/bindings/audio.lm2#L20139)

  Multiply two matrices \(\vec{X}\) and \(\vec{Y}\), storing the result in \(\vec{Z}\). NOTE: _rz = _rx, _cz = _cy, and _cx = _ry

  **Call shape [`matrix_mul`](../../docs/core_catalog/bindings/audio.lm2#L20139):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_mul(input__x input__rx input__cx input__y input__ry input__cy input__z input__rz input__cz)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.math.proto.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-105)

  Source: [liquid.h:8310](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8310) · [liquid.h:8578](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8578)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f7da86d9a23845db).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrix_mul](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8578)

- [`audio\dsp\matrix_mul_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L20027)

  Compute \(\vec{X}\vec{X}^H\) on a \(m \times n\) matrix. The result is a \(m \times m\) matrix.

  **Call shape [`matrix_mul_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L20027):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_mul_hermitian(input__x input__m input__n input__xxH)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.math.proto.c:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-316)

  Source: [liquid.h:8383](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8383) · [liquid.h:8578](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8578)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5ae939da9a9bada6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrix_mul_hermitian](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8578)

- [`audio\dsp\matrix_mul_transpose`](../../docs/core_catalog/bindings/audio.lm2#L20043)

  Compute \(\vec{X}\vec{X}^T\) on a \(m \times n\) matrix. The result is a \(m \times m\) matrix.

  **Call shape [`matrix_mul_transpose`](../../docs/core_catalog/bindings/audio.lm2#L20043):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_mul_transpose(input__x input__m input__n input__xxT)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.math.proto.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-248)

  Source: [liquid.h:8361](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8361) · [liquid.h:8578](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8578)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ffec1aca72e6e39e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrix_mul_transpose](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8578)

- [`audio\dsp\matrix_ones`](../../docs/core_catalog/bindings/audio.lm2#L19938)

  Generate the all-ones matrix of size \(n\)

  **Call shape [`matrix_ones`](../../docs/core_catalog/bindings/audio.lm2#L19938):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_ones(input__x input__r input__c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.base.proto.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.base.proto.c&lang=en#line-59)

  Source: [liquid.h:8436](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8436) · [liquid.h:8578](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8578)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3b82b7fbbed7fe41).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrix_ones](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8578)

- [`audio\dsp\matrix_pdiv`](../../docs/core_catalog/bindings/audio.lm2#L19652)

  Perform point-wise division between two matrices \(\vec{X}\) and \(\vec{Y}\), saving the result in the output matrix \(\vec{Z}\) That is, \(\vec{Z}_{i,j}=\vec{X}_{i,j}/\vec{Y}_{i,j} \), \( \forall_{i \in r} \) and \( \forall_{j \in c} \)

  **Call shape [`matrix_pdiv`](../../docs/core_catalog/bindings/audio.lm2#L19652):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_pdiv(input__x input__y input__z input__r input__c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.math.proto.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-91)

  Source: [liquid.h:8295](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8295) · [liquid.h:8578](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8578)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9303a2a0bd25df00).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrix_pdiv](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8578)

- [`audio\dsp\matrix_pivot`](../../docs/core_catalog/bindings/audio.lm2#L20158)

  Pivot on element \(\vec{X}_{i,j}\)

  **Call shape [`matrix_pivot`](../../docs/core_catalog/bindings/audio.lm2#L20158):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_pivot(input__x input__r input__c input__i input__j)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.inv.proto.c:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.inv.proto.c&lang=en#line-125)

  Source: [liquid.h:8460](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8460) · [liquid.h:8578](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8578)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fedd017d9e428bec).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrix_pivot](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8578)

- [`audio\dsp\matrix_pmul`](../../docs/core_catalog/bindings/audio.lm2#L19664)

  Perform point-wise multiplication between two matrices \(\vec{X}\) and \(\vec{Y}\), saving the result in the output matrix \(\vec{Z}\) That is, \(\vec{Z}_{i,j}=\vec{X}_{i,j} \vec{Y}_{i,j} \), \( \forall_{i \in r} \) and \( \forall_{j \in c} \)

  **Call shape [`matrix_pmul`](../../docs/core_catalog/bindings/audio.lm2#L19664):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_pmul(input__x input__y input__z input__r input__c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.math.proto.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-73)

  Source: [liquid.h:8280](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8280) · [liquid.h:8578](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8578)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_372cdcc67fb59b91).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrix_pmul](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8578)

- [`audio\dsp\matrix_print`](../../docs/core_catalog/bindings/audio.lm2#L19946)

  Print array as matrix to stdout

  **Call shape [`matrix_print`](../../docs/core_catalog/bindings/audio.lm2#L19946):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_print(input__x input__r input__c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.base.proto.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.base.proto.c&lang=en#line-31)

  Source: [liquid.h:8242](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8242) · [liquid.h:8578](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8578)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_456525146de2a45a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrix_print](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8578)

- [`audio\dsp\matrix_qrdecomp_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L20064)

  Perform Q/R decomposition using the Gram-Schmidt algorithm such that \( \vec{A} = \vec{Q} \vec{R} \) and \( \vec{Q}^T \vec{Q} = \vec{I}_n \) and \(\vec{R\}\) is a diagonal \(m \times m\) matrix NOTE: all matrices are square

  **Call shape [`matrix_qrdecomp_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L20064):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_qrdecomp_gramschmidt(input__a input__m input__n input__q input__r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.qrdecomp.proto.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.qrdecomp.proto.c&lang=en#line-33)

  Source: [liquid.h:8546](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8546) · [liquid.h:8578](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8578)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f66d44f000861fa8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrix_qrdecomp_gramschmidt](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8578)

- [`audio\dsp\matrix_sub`](../../docs/core_catalog/bindings/audio.lm2#L19676)

  Perform point-wise subtraction between two matrices \(\vec{X}\) and \(\vec{Y}\), saving the result in the output matrix \(\vec{Z}\) That is, \(\vec{Z}_{i,j}=\vec{X}_{i,j}-\vec{Y}_{i,j} \), \( \forall_{i \in r} \) and \( \forall_{j \in c} \)

  **Call shape [`matrix_sub`](../../docs/core_catalog/bindings/audio.lm2#L19676):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_sub(input__x input__y input__z input__r input__c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.math.proto.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-55)

  Source: [liquid.h:8265](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8265) · [liquid.h:8578](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8578)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ee78711518f7084a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrix_sub](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8578)

- [`audio\dsp\matrix_swaprows`](../../docs/core_catalog/bindings/audio.lm2#L20176)

  Swap rows _r1 and _r2 of matrix \(\vec{X}\)

  **Call shape [`matrix_swaprows`](../../docs/core_catalog/bindings/audio.lm2#L20176):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_swaprows(input__x input__r input__c input__r1 input__r2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.inv.proto.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.inv.proto.c&lang=en#line-153)

  Source: [liquid.h:8472](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8472) · [liquid.h:8578](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8578)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_893e6947463f6256).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrix_swaprows](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8578)

- [`audio\dsp\matrix_trans`](../../docs/core_catalog/bindings/audio.lm2#L19954)

  Compute the in-place transpose of the matrix \(\vec{X}\)

  **Call shape [`matrix_trans`](../../docs/core_catalog/bindings/audio.lm2#L19954):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_trans(input__x input__r input__c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.math.proto.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-216)

  Source: [liquid.h:8345](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8345) · [liquid.h:8578](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8578)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5a467724517213f7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrix_trans](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8578)

- [`audio\dsp\matrix_transpose_mul`](../../docs/core_catalog/bindings/audio.lm2#L20011)

  Compute \(\vec{X}^T\vec{X}\) on a \(m \times n\) matrix. The result is a \(n \times n\) matrix.

  **Call shape [`matrix_transpose_mul`](../../docs/core_catalog/bindings/audio.lm2#L20011):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_transpose_mul(input__x input__m input__n input__xTx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.math.proto.c:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-282)

  Source: [liquid.h:8372](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8372) · [liquid.h:8578](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8578)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_be8756c1f5f64743).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrix_transpose_mul](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8578)

- [`audio\dsp\matrix_zeros`](../../docs/core_catalog/bindings/audio.lm2#L19962)

  Generate the all-zeros matrix of size \(n\)

  **Call shape [`matrix_zeros`](../../docs/core_catalog/bindings/audio.lm2#L19962):**

  ```lm2
  audio\dsp\liquid_dsp\matrix_zeros(input__x input__r input__c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.base.proto.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.base.proto.c&lang=en#line-70)

  Source: [liquid.h:8444](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8444) · [liquid.h:8578](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8578)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d1fcf848f8f1174d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrix_zeros](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8578)

- [`audio\dsp\matrixc_add`](../../docs/core_catalog/bindings/audio.lm2#L21407)

  Perform point-wise addition between two matrices \(\vec{X}\) and \(\vec{Y}\), saving the result in the output matrix \(\vec{Z}\). That is, \(\vec{Z}_{i,j}=\vec{X}_{i,j}+\vec{Y}_{i,j} \), \( \forall_{i \in r} \) and \( \forall_{j \in c} \)

  **Call shape [`matrixc_add`](../../docs/core_catalog/bindings/audio.lm2#L21407):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_add(input__x input__y input__z input__r input__c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.math.proto.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-37)

  Source: [liquid.h:8250](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8250) · [liquid.h:8581](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8581)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8270dab30131d625).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrixc_add](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8581)

- [`audio\dsp\matrixc_aug`](../../docs/core_catalog/bindings/audio.lm2#L21854)

  Augment two matrices \(\vec{X}\) and \(\vec{Y}\), storing the result in \(\vec{Z}\) NOTE: _rz = _rx = _ry, _rx = _ry, and _cz = _cx + _cy

  **Call shape [`matrixc_aug`](../../docs/core_catalog/bindings/audio.lm2#L21854):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_aug(input__x input__rx input__cx input__y input__ry input__cy input__z input__rz input__cz)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.math.proto.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-135)

  Source: [liquid.h:8406](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8406) · [liquid.h:8581](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8581)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ae79ab88286b53f2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrixc_aug](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8581)

- [`audio\dsp\matrixc_cgsolve`](../../docs/core_catalog/bindings/audio.lm2#L21637)

  Solve linear system of equations using conjugate gradient method.

  **Call shape [`matrixc_cgsolve`](../../docs/core_catalog/bindings/audio.lm2#L21637):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_cgsolve(input__A input__n input__b input__x input__opts)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.cgsolve.proto.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.cgsolve.proto.c&lang=en#line-45)

  Source: [liquid.h:8496](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8496) · [liquid.h:8581](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8581)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1facc4a600332ddb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrixc_cgsolve](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8581)

- [`audio\dsp\matrixc_chol`](../../docs/core_catalog/bindings/audio.lm2#L21574)

  Compute Cholesky decomposition of a symmetric/Hermitian positive-definite matrix as \( \vec{A} = \vec{L}\vec{L}^T \)

  **Call shape [`matrixc_chol`](../../docs/core_catalog/bindings/audio.lm2#L21574):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_chol(input__a input__n input__l)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.chol.proto.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.chol.proto.c&lang=en#line-37)

  Source: [liquid.h:8562](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8562) · [liquid.h:8581](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8581)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_af6e525a65c118dc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrixc_chol](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8581)

- [`audio\dsp\matrixc_det`](../../docs/core_catalog/bindings/audio.lm2#L21745)

  Compute the determinant of a square matrix \(\vec{X}\)

  **Call shape [`matrixc_det`](../../docs/core_catalog/bindings/audio.lm2#L21745):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_det(input__x input__r input__c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.math.proto.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-189)

  Source: [liquid.h:8337](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8337) · [liquid.h:8581](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8581)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_dab45e2cb5c36bc8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrixc_det](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8581)

- [`audio\dsp\matrixc_div`](../../docs/core_catalog/bindings/audio.lm2#L21460)

  Solve \(\vec{X} = \vec{Y} \vec{Z}\) for \(\vec{Z}\) for square matrices of size \(n\)

  **Call shape [`matrixc_div`](../../docs/core_catalog/bindings/audio.lm2#L21460):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_div(input__x input__y input__z input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.math.proto.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-156)

  Source: [liquid.h:8326](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8326) · [liquid.h:8581](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8581)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f4087956fb5a971f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrixc_div](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8581)

- [`audio\dsp\matrixc_eye`](../../docs/core_catalog/bindings/audio.lm2#L21543)

  Generate the identity square matrix of size \(n\)

  **Call shape [`matrixc_eye`](../../docs/core_catalog/bindings/audio.lm2#L21543):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_eye(input__x input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.base.proto.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.base.proto.c&lang=en#line-47)

  Source: [liquid.h:8430](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8430) · [liquid.h:8581](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8581)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7cd63aa22e6d1d68).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrixc_eye](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8581)

- [`audio\dsp\matrixc_gjelim`](../../docs/core_catalog/bindings/audio.lm2#L21683)

  Perform Gauss-Jordan elimination on matrix \(\vec{X}\)

  **Call shape [`matrixc_gjelim`](../../docs/core_catalog/bindings/audio.lm2#L21683):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_gjelim(input__x input__r input__c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.inv.proto.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.inv.proto.c&lang=en#line-79)

  Source: [liquid.h:8452](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8452) · [liquid.h:8581](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8581)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_474603aeeb9be99e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrixc_gjelim](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8581)

- [`audio\dsp\matrixc_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L21762)

  Perform orthonormalization using the Gram-Schmidt algorithm

  **Call shape [`matrixc_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L21762):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_gramschmidt(input__A input__r input__c input__v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.gramschmidt.proto.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.gramschmidt.proto.c&lang=en#line-55)

  Source: [liquid.h:8536](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8536) · [liquid.h:8581](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8581)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_424e5a062f7b1320).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrixc_gramschmidt](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8581)

- [`audio\dsp\matrixc_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L21691)

  Compute the in-place Hermitian transpose of the matrix \(\vec{X}\)

  **Call shape [`matrixc_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L21691):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_hermitian(input__x input__r input__c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.math.proto.c:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-231)

  Source: [liquid.h:8353](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8353) · [liquid.h:8581](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8581)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_83f1b9dc71e6c2b8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrixc_hermitian](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8581)

- [`audio\dsp\matrixc_hermitian_mul`](../../docs/core_catalog/bindings/audio.lm2#L21778)

  Compute \(\vec{X}^H\vec{X}\) on a \(m \times n\) matrix. The result is a \(n \times n\) matrix.

  **Call shape [`matrixc_hermitian_mul`](../../docs/core_catalog/bindings/audio.lm2#L21778):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_hermitian_mul(input__x input__m input__n input__xHx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.math.proto.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-349)

  Source: [liquid.h:8394](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8394) · [liquid.h:8581](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8581)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_93bb39d6ceba58a6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrixc_hermitian_mul](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8581)

- [`audio\dsp\matrixc_inv`](../../docs/core_catalog/bindings/audio.lm2#L21699)

  Compute the inverse of a square matrix \(\vec{X}\)

  **Call shape [`matrixc_inv`](../../docs/core_catalog/bindings/audio.lm2#L21699):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_inv(input__x input__r input__c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.inv.proto.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.inv.proto.c&lang=en#line-29)

  Source: [liquid.h:8422](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8422) · [liquid.h:8581](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8581)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_55953d0dadbe7c13).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrixc_inv](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8581)

- [`audio\dsp\matrixc_linsolve`](../../docs/core_catalog/bindings/audio.lm2#L21647)

  Solve linear system of \(n\) equations: \(\vec{A}\vec{x} = \vec{b}\)

  **Call shape [`matrixc_linsolve`](../../docs/core_catalog/bindings/audio.lm2#L21647):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_linsolve(input__A input__n input__b input__x input__opts)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.linsolve.proto.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.linsolve.proto.c&lang=en#line-37)

  Source: [liquid.h:8484](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8484) · [liquid.h:8581](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8581)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c1351b8ce2e39422).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrixc_linsolve](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8581)

- [`audio\dsp\matrixc_ludecomp_crout`](../../docs/core_catalog/bindings/audio.lm2#L21911)

  Perform L/U/P decomposition using Crout's method

  **Call shape [`matrixc_ludecomp_crout`](../../docs/core_catalog/bindings/audio.lm2#L21911):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_ludecomp_crout(input__x input__rx input__cx input__l input__u input__p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.ludecomp.proto.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.ludecomp.proto.c&lang=en#line-30)

  Source: [liquid.h:8508](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8508) · [liquid.h:8581](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8581)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0b4ce95a194257b8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrixc_ludecomp_crout](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8581)

- [`audio\dsp\matrixc_ludecomp_doolittle`](../../docs/core_catalog/bindings/audio.lm2#L21922)

  Perform L/U/P decomposition, Doolittle's method

  **Call shape [`matrixc_ludecomp_doolittle`](../../docs/core_catalog/bindings/audio.lm2#L21922):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_ludecomp_doolittle(input__x input__rx input__cx input__l input__u input__p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.ludecomp.proto.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.ludecomp.proto.c&lang=en#line-85)

  Source: [liquid.h:8522](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8522) · [liquid.h:8581](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8581)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f31c1a8b1dc3284c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrixc_ludecomp_doolittle](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8581)

- [`audio\dsp\matrixc_mul`](../../docs/core_catalog/bindings/audio.lm2#L21869)

  Multiply two matrices \(\vec{X}\) and \(\vec{Y}\), storing the result in \(\vec{Z}\). NOTE: _rz = _rx, _cz = _cy, and _cx = _ry

  **Call shape [`matrixc_mul`](../../docs/core_catalog/bindings/audio.lm2#L21869):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_mul(input__x input__rx input__cx input__y input__ry input__cy input__z input__rz input__cz)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.math.proto.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-105)

  Source: [liquid.h:8310](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8310) · [liquid.h:8581](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8581)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_67d2368662684c08).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrixc_mul](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8581)

- [`audio\dsp\matrixc_mul_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L21810)

  Compute \(\vec{X}\vec{X}^H\) on a \(m \times n\) matrix. The result is a \(m \times m\) matrix.

  **Call shape [`matrixc_mul_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L21810):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_mul_hermitian(input__x input__m input__n input__xxH)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.math.proto.c:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-316)

  Source: [liquid.h:8383](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8383) · [liquid.h:8581](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8581)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e0787d116d6e2627).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrixc_mul_hermitian](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8581)

- [`audio\dsp\matrixc_mul_transpose`](../../docs/core_catalog/bindings/audio.lm2#L21826)

  Compute \(\vec{X}\vec{X}^T\) on a \(m \times n\) matrix. The result is a \(m \times m\) matrix.

  **Call shape [`matrixc_mul_transpose`](../../docs/core_catalog/bindings/audio.lm2#L21826):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_mul_transpose(input__x input__m input__n input__xxT)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.math.proto.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-248)

  Source: [liquid.h:8361](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8361) · [liquid.h:8581](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8581)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a1414a4be3666664).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrixc_mul_transpose](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8581)

- [`audio\dsp\matrixc_ones`](../../docs/core_catalog/bindings/audio.lm2#L21707)

  Generate the all-ones matrix of size \(n\)

  **Call shape [`matrixc_ones`](../../docs/core_catalog/bindings/audio.lm2#L21707):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_ones(input__x input__r input__c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.base.proto.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.base.proto.c&lang=en#line-59)

  Source: [liquid.h:8436](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8436) · [liquid.h:8581](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8581)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c44fc2c07111a00f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrixc_ones](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8581)

- [`audio\dsp\matrixc_pdiv`](../../docs/core_catalog/bindings/audio.lm2#L21419)

  Perform point-wise division between two matrices \(\vec{X}\) and \(\vec{Y}\), saving the result in the output matrix \(\vec{Z}\) That is, \(\vec{Z}_{i,j}=\vec{X}_{i,j}/\vec{Y}_{i,j} \), \( \forall_{i \in r} \) and \( \forall_{j \in c} \)

  **Call shape [`matrixc_pdiv`](../../docs/core_catalog/bindings/audio.lm2#L21419):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_pdiv(input__x input__y input__z input__r input__c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.math.proto.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-91)

  Source: [liquid.h:8295](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8295) · [liquid.h:8581](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8581)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ae9144f525a37f44).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrixc_pdiv](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8581)

- [`audio\dsp\matrixc_pivot`](../../docs/core_catalog/bindings/audio.lm2#L21941)

  Pivot on element \(\vec{X}_{i,j}\)

  **Call shape [`matrixc_pivot`](../../docs/core_catalog/bindings/audio.lm2#L21941):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_pivot(input__x input__r input__c input__i input__j)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.inv.proto.c:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.inv.proto.c&lang=en#line-125)

  Source: [liquid.h:8460](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8460) · [liquid.h:8581](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8581)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3271e53fa21c7d70).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrixc_pivot](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8581)

- [`audio\dsp\matrixc_pmul`](../../docs/core_catalog/bindings/audio.lm2#L21431)

  Perform point-wise multiplication between two matrices \(\vec{X}\) and \(\vec{Y}\), saving the result in the output matrix \(\vec{Z}\) That is, \(\vec{Z}_{i,j}=\vec{X}_{i,j} \vec{Y}_{i,j} \), \( \forall_{i \in r} \) and \( \forall_{j \in c} \)

  **Call shape [`matrixc_pmul`](../../docs/core_catalog/bindings/audio.lm2#L21431):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_pmul(input__x input__y input__z input__r input__c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.math.proto.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-73)

  Source: [liquid.h:8280](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8280) · [liquid.h:8581](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8581)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_714ba7c1d778672a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrixc_pmul](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8581)

- [`audio\dsp\matrixc_print`](../../docs/core_catalog/bindings/audio.lm2#L21715)

  Print array as matrix to stdout

  **Call shape [`matrixc_print`](../../docs/core_catalog/bindings/audio.lm2#L21715):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_print(input__x input__r input__c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.base.proto.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.base.proto.c&lang=en#line-31)

  Source: [liquid.h:8242](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8242) · [liquid.h:8581](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8581)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_74030588e78fb5a5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrixc_print](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8581)

- [`audio\dsp\matrixc_qrdecomp_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L21890)

  Perform Q/R decomposition using the Gram-Schmidt algorithm such that \( \vec{A} = \vec{Q} \vec{R} \) and \( \vec{Q}^T \vec{Q} = \vec{I}_n \) and \(\vec{R\}\) is a diagonal \(m \times m\) matrix NOTE: all matrices are square

  **Call shape [`matrixc_qrdecomp_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L21890):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_qrdecomp_gramschmidt(input__a input__m input__n input__q input__r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.qrdecomp.proto.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.qrdecomp.proto.c&lang=en#line-33)

  Source: [liquid.h:8546](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8546) · [liquid.h:8581](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8581)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4f85826402a8461a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrixc_qrdecomp_gramschmidt](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8581)

- [`audio\dsp\matrixc_sub`](../../docs/core_catalog/bindings/audio.lm2#L21443)

  Perform point-wise subtraction between two matrices \(\vec{X}\) and \(\vec{Y}\), saving the result in the output matrix \(\vec{Z}\) That is, \(\vec{Z}_{i,j}=\vec{X}_{i,j}-\vec{Y}_{i,j} \), \( \forall_{i \in r} \) and \( \forall_{j \in c} \)

  **Call shape [`matrixc_sub`](../../docs/core_catalog/bindings/audio.lm2#L21443):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_sub(input__x input__y input__z input__r input__c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.math.proto.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-55)

  Source: [liquid.h:8265](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8265) · [liquid.h:8581](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8581)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_225ac6c4f8f00655).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrixc_sub](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8581)

- [`audio\dsp\matrixc_swaprows`](../../docs/core_catalog/bindings/audio.lm2#L21959)

  Swap rows _r1 and _r2 of matrix \(\vec{X}\)

  **Call shape [`matrixc_swaprows`](../../docs/core_catalog/bindings/audio.lm2#L21959):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_swaprows(input__x input__r input__c input__r1 input__r2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.inv.proto.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.inv.proto.c&lang=en#line-153)

  Source: [liquid.h:8472](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8472) · [liquid.h:8581](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8581)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9c5c6ccaecb10701).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrixc_swaprows](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8581)

- [`audio\dsp\matrixc_trans`](../../docs/core_catalog/bindings/audio.lm2#L21723)

  Compute the in-place transpose of the matrix \(\vec{X}\)

  **Call shape [`matrixc_trans`](../../docs/core_catalog/bindings/audio.lm2#L21723):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_trans(input__x input__r input__c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.math.proto.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-216)

  Source: [liquid.h:8345](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8345) · [liquid.h:8581](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8581)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c698c194561361db).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrixc_trans](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8581)

- [`audio\dsp\matrixc_transpose_mul`](../../docs/core_catalog/bindings/audio.lm2#L21794)

  Compute \(\vec{X}^T\vec{X}\) on a \(m \times n\) matrix. The result is a \(n \times n\) matrix.

  **Call shape [`matrixc_transpose_mul`](../../docs/core_catalog/bindings/audio.lm2#L21794):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_transpose_mul(input__x input__m input__n input__xTx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.math.proto.c:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-282)

  Source: [liquid.h:8372](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8372) · [liquid.h:8581](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8581)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_57d6965e56c78b3d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrixc_transpose_mul](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8581)

- [`audio\dsp\matrixc_zeros`](../../docs/core_catalog/bindings/audio.lm2#L21731)

  Generate the all-zeros matrix of size \(n\)

  **Call shape [`matrixc_zeros`](../../docs/core_catalog/bindings/audio.lm2#L21731):**

  ```lm2
  audio\dsp\liquid_dsp\matrixc_zeros(input__x input__r input__c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.base.proto.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.base.proto.c&lang=en#line-70)

  Source: [liquid.h:8444](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8444) · [liquid.h:8581](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8581)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ffe3ed2062a8e7ad).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrixc_zeros](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8581)

- [`audio\dsp\matrixf_add`](../../docs/core_catalog/bindings/audio.lm2#L20244)

  Perform point-wise addition between two matrices \(\vec{X}\) and \(\vec{Y}\), saving the result in the output matrix \(\vec{Z}\). That is, \(\vec{Z}_{i,j}=\vec{X}_{i,j}+\vec{Y}_{i,j} \), \( \forall_{i \in r} \) and \( \forall_{j \in c} \)

  **Call shape [`matrixf_add`](../../docs/core_catalog/bindings/audio.lm2#L20244):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_add(input__x input__y input__z input__r input__c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.math.proto.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-37)

  Source: [liquid.h:8250](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8250) · [liquid.h:8577](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8577)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0ac2d74b0dcc123b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrixf_add](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8577)

- [`audio\dsp\matrixf_aug`](../../docs/core_catalog/bindings/audio.lm2#L21315)

  Augment two matrices \(\vec{X}\) and \(\vec{Y}\), storing the result in \(\vec{Z}\) NOTE: _rz = _rx = _ry, _rx = _ry, and _cz = _cx + _cy

  **Call shape [`matrixf_aug`](../../docs/core_catalog/bindings/audio.lm2#L21315):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_aug(input__x input__rx input__cx input__y input__ry input__cy input__z input__rz input__cz)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.math.proto.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-135)

  Source: [liquid.h:8406](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8406) · [liquid.h:8577](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8577)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_faebb9dba3ac5ba4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrixf_aug](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8577)

- [`audio\dsp\matrixf_cgsolve`](../../docs/core_catalog/bindings/audio.lm2#L20864)

  Solve linear system of equations using conjugate gradient method.

  **Call shape [`matrixf_cgsolve`](../../docs/core_catalog/bindings/audio.lm2#L20864):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_cgsolve(input__A input__n input__b input__x input__opts)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.cgsolve.proto.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.cgsolve.proto.c&lang=en#line-45)

  Source: [liquid.h:8496](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8496) · [liquid.h:8577](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8577)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b2cb4660495fa62c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrixf_cgsolve](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8577)

- [`audio\dsp\matrixf_chol`](../../docs/core_catalog/bindings/audio.lm2#L20752)

  Compute Cholesky decomposition of a symmetric/Hermitian positive-definite matrix as \( \vec{A} = \vec{L}\vec{L}^T \)

  **Call shape [`matrixf_chol`](../../docs/core_catalog/bindings/audio.lm2#L20752):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_chol(input__a input__n input__l)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.chol.proto.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.chol.proto.c&lang=en#line-37)

  Source: [liquid.h:8562](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8562) · [liquid.h:8577](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8577)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_161f9ed06a5a5dc2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrixf_chol](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8577)

- [`audio\dsp\matrixf_det`](../../docs/core_catalog/bindings/audio.lm2#L21057)

  Compute the determinant of a square matrix \(\vec{X}\)

  **Call shape [`matrixf_det`](../../docs/core_catalog/bindings/audio.lm2#L21057):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_det(input__x input__r input__c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.math.proto.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-189)

  Source: [liquid.h:8337](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8337) · [liquid.h:8577](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8577)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a19c979deb90f7fb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrixf_det](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8577)

- [`audio\dsp\matrixf_div`](../../docs/core_catalog/bindings/audio.lm2#L20223)

  Solve \(\vec{X} = \vec{Y} \vec{Z}\) for \(\vec{Z}\) for square matrices of size \(n\)

  **Call shape [`matrixf_div`](../../docs/core_catalog/bindings/audio.lm2#L20223):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_div(input__x input__y input__z input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.math.proto.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-156)

  Source: [liquid.h:8326](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8326) · [liquid.h:8577](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8577)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_37a11dd1133c2953).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrixf_div](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8577)

- [`audio\dsp\matrixf_eye`](../../docs/core_catalog/bindings/audio.lm2#L20633)

  Generate the identity square matrix of size \(n\)

  **Call shape [`matrixf_eye`](../../docs/core_catalog/bindings/audio.lm2#L20633):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_eye(input__x input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.base.proto.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.base.proto.c&lang=en#line-47)

  Source: [liquid.h:8430](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8430) · [liquid.h:8577](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8577)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8bee327f37a5bc6e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrixf_eye](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8577)

- [`audio\dsp\matrixf_gjelim`](../../docs/core_catalog/bindings/audio.lm2#L21071)

  Perform Gauss-Jordan elimination on matrix \(\vec{X}\)

  **Call shape [`matrixf_gjelim`](../../docs/core_catalog/bindings/audio.lm2#L21071):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_gjelim(input__x input__r input__c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.inv.proto.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.inv.proto.c&lang=en#line-79)

  Source: [liquid.h:8452](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8452) · [liquid.h:8577](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8577)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_010b11ef36d54aa6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrixf_gjelim](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8577)

- [`audio\dsp\matrixf_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L21136)

  Perform orthonormalization using the Gram-Schmidt algorithm

  **Call shape [`matrixf_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L21136):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_gramschmidt(input__A input__r input__c input__v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.gramschmidt.proto.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.gramschmidt.proto.c&lang=en#line-55)

  Source: [liquid.h:8536](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8536) · [liquid.h:8577](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8577)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cb1ae5451a6c93ad).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrixf_gramschmidt](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8577)

- [`audio\dsp\matrixf_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L21079)

  Compute the in-place Hermitian transpose of the matrix \(\vec{X}\)

  **Call shape [`matrixf_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L21079):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_hermitian(input__x input__r input__c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.math.proto.c:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-231)

  Source: [liquid.h:8353](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8353) · [liquid.h:8577](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8577)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_112a18910136784b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrixf_hermitian](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8577)

- [`audio\dsp\matrixf_hermitian_mul`](../../docs/core_catalog/bindings/audio.lm2#L21152)

  Compute \(\vec{X}^H\vec{X}\) on a \(m \times n\) matrix. The result is a \(n \times n\) matrix.

  **Call shape [`matrixf_hermitian_mul`](../../docs/core_catalog/bindings/audio.lm2#L21152):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_hermitian_mul(input__x input__m input__n input__xHx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.math.proto.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-349)

  Source: [liquid.h:8394](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8394) · [liquid.h:8577](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8577)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b884ae9613635a05).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrixf_hermitian_mul](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8577)

- [`audio\dsp\matrixf_inv`](../../docs/core_catalog/bindings/audio.lm2#L21087)

  Compute the inverse of a square matrix \(\vec{X}\)

  **Call shape [`matrixf_inv`](../../docs/core_catalog/bindings/audio.lm2#L21087):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_inv(input__x input__r input__c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.inv.proto.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.inv.proto.c&lang=en#line-29)

  Source: [liquid.h:8422](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8422) · [liquid.h:8577](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8577)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4ade29b8d2f82910).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrixf_inv](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8577)

- [`audio\dsp\matrixf_linsolve`](../../docs/core_catalog/bindings/audio.lm2#L20874)

  Solve linear system of \(n\) equations: \(\vec{A}\vec{x} = \vec{b}\)

  **Call shape [`matrixf_linsolve`](../../docs/core_catalog/bindings/audio.lm2#L20874):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_linsolve(input__A input__n input__b input__x input__opts)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.linsolve.proto.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.linsolve.proto.c&lang=en#line-37)

  Source: [liquid.h:8484](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8484) · [liquid.h:8577](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8577)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c104110be70d6fe6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrixf_linsolve](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8577)

- [`audio\dsp\matrixf_ludecomp_crout`](../../docs/core_catalog/bindings/audio.lm2#L21276)

  Perform L/U/P decomposition using Crout's method

  **Call shape [`matrixf_ludecomp_crout`](../../docs/core_catalog/bindings/audio.lm2#L21276):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_ludecomp_crout(input__x input__rx input__cx input__l input__u input__p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.ludecomp.proto.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.ludecomp.proto.c&lang=en#line-30)

  Source: [liquid.h:8508](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8508) · [liquid.h:8577](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8577)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_603a45281c305d22).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrixf_ludecomp_crout](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8577)

- [`audio\dsp\matrixf_ludecomp_doolittle`](../../docs/core_catalog/bindings/audio.lm2#L21287)

  Perform L/U/P decomposition, Doolittle's method

  **Call shape [`matrixf_ludecomp_doolittle`](../../docs/core_catalog/bindings/audio.lm2#L21287):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_ludecomp_doolittle(input__x input__rx input__cx input__l input__u input__p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.ludecomp.proto.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.ludecomp.proto.c&lang=en#line-85)

  Source: [liquid.h:8522](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8522) · [liquid.h:8577](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8577)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_64a8c78ebfcd1e99).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrixf_ludecomp_doolittle](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8577)

- [`audio\dsp\matrixf_mul`](../../docs/core_catalog/bindings/audio.lm2#L21330)

  Multiply two matrices \(\vec{X}\) and \(\vec{Y}\), storing the result in \(\vec{Z}\). NOTE: _rz = _rx, _cz = _cy, and _cx = _ry

  **Call shape [`matrixf_mul`](../../docs/core_catalog/bindings/audio.lm2#L21330):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_mul(input__x input__rx input__cx input__y input__ry input__cy input__z input__rz input__cz)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.math.proto.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-105)

  Source: [liquid.h:8310](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8310) · [liquid.h:8577](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8577)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_87521c170ed40a54).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrixf_mul](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8577)

- [`audio\dsp\matrixf_mul_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L21184)

  Compute \(\vec{X}\vec{X}^H\) on a \(m \times n\) matrix. The result is a \(m \times m\) matrix.

  **Call shape [`matrixf_mul_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L21184):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_mul_hermitian(input__x input__m input__n input__xxH)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.math.proto.c:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-316)

  Source: [liquid.h:8383](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8383) · [liquid.h:8577](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8577)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_617222a9ff42f4af).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrixf_mul_hermitian](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8577)

- [`audio\dsp\matrixf_mul_transpose`](../../docs/core_catalog/bindings/audio.lm2#L21200)

  Compute \(\vec{X}\vec{X}^T\) on a \(m \times n\) matrix. The result is a \(m \times m\) matrix.

  **Call shape [`matrixf_mul_transpose`](../../docs/core_catalog/bindings/audio.lm2#L21200):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_mul_transpose(input__x input__m input__n input__xxT)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.math.proto.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-248)

  Source: [liquid.h:8361](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8361) · [liquid.h:8577](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8577)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4b1728a238459221).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrixf_mul_transpose](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8577)

- [`audio\dsp\matrixf_ones`](../../docs/core_catalog/bindings/audio.lm2#L21095)

  Generate the all-ones matrix of size \(n\)

  **Call shape [`matrixf_ones`](../../docs/core_catalog/bindings/audio.lm2#L21095):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_ones(input__x input__r input__c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.base.proto.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.base.proto.c&lang=en#line-59)

  Source: [liquid.h:8436](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8436) · [liquid.h:8577](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8577)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f45ab0a56e206cc1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrixf_ones](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8577)

- [`audio\dsp\matrixf_pdiv`](../../docs/core_catalog/bindings/audio.lm2#L20256)

  Perform point-wise division between two matrices \(\vec{X}\) and \(\vec{Y}\), saving the result in the output matrix \(\vec{Z}\) That is, \(\vec{Z}_{i,j}=\vec{X}_{i,j}/\vec{Y}_{i,j} \), \( \forall_{i \in r} \) and \( \forall_{j \in c} \)

  **Call shape [`matrixf_pdiv`](../../docs/core_catalog/bindings/audio.lm2#L20256):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_pdiv(input__x input__y input__z input__r input__c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.math.proto.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-91)

  Source: [liquid.h:8295](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8295) · [liquid.h:8577](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8577)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4da8c59793c4bc37).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrixf_pdiv](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8577)

- [`audio\dsp\matrixf_pivot`](../../docs/core_catalog/bindings/audio.lm2#L21349)

  Pivot on element \(\vec{X}_{i,j}\)

  **Call shape [`matrixf_pivot`](../../docs/core_catalog/bindings/audio.lm2#L21349):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_pivot(input__x input__r input__c input__i input__j)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.inv.proto.c:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.inv.proto.c&lang=en#line-125)

  Source: [liquid.h:8460](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8460) · [liquid.h:8577](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8577)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4b4dbf5084ae2dbc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrixf_pivot](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8577)

- [`audio\dsp\matrixf_pmul`](../../docs/core_catalog/bindings/audio.lm2#L20268)

  Perform point-wise multiplication between two matrices \(\vec{X}\) and \(\vec{Y}\), saving the result in the output matrix \(\vec{Z}\) That is, \(\vec{Z}_{i,j}=\vec{X}_{i,j} \vec{Y}_{i,j} \), \( \forall_{i \in r} \) and \( \forall_{j \in c} \)

  **Call shape [`matrixf_pmul`](../../docs/core_catalog/bindings/audio.lm2#L20268):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_pmul(input__x input__y input__z input__r input__c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.math.proto.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-73)

  Source: [liquid.h:8280](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8280) · [liquid.h:8577](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8577)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_04ad95e0ce082cd5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrixf_pmul](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8577)

- [`audio\dsp\matrixf_print`](../../docs/core_catalog/bindings/audio.lm2#L21103)

  Print array as matrix to stdout

  **Call shape [`matrixf_print`](../../docs/core_catalog/bindings/audio.lm2#L21103):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_print(input__x input__r input__c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.base.proto.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.base.proto.c&lang=en#line-31)

  Source: [liquid.h:8242](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8242) · [liquid.h:8577](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8577)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1fb5f6b05255f0fe).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrixf_print](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8577)

- [`audio\dsp\matrixf_qrdecomp_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L21221)

  Perform Q/R decomposition using the Gram-Schmidt algorithm such that \( \vec{A} = \vec{Q} \vec{R} \) and \( \vec{Q}^T \vec{Q} = \vec{I}_n \) and \(\vec{R\}\) is a diagonal \(m \times m\) matrix NOTE: all matrices are square

  **Call shape [`matrixf_qrdecomp_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L21221):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_qrdecomp_gramschmidt(input__a input__m input__n input__q input__r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.qrdecomp.proto.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.qrdecomp.proto.c&lang=en#line-33)

  Source: [liquid.h:8546](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8546) · [liquid.h:8577](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8577)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2b4789db6bcda72a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrixf_qrdecomp_gramschmidt](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8577)

- [`audio\dsp\matrixf_sub`](../../docs/core_catalog/bindings/audio.lm2#L20280)

  Perform point-wise subtraction between two matrices \(\vec{X}\) and \(\vec{Y}\), saving the result in the output matrix \(\vec{Z}\) That is, \(\vec{Z}_{i,j}=\vec{X}_{i,j}-\vec{Y}_{i,j} \), \( \forall_{i \in r} \) and \( \forall_{j \in c} \)

  **Call shape [`matrixf_sub`](../../docs/core_catalog/bindings/audio.lm2#L20280):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_sub(input__x input__y input__z input__r input__c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.math.proto.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-55)

  Source: [liquid.h:8265](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8265) · [liquid.h:8577](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8577)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5d78966d4c41bec8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrixf_sub](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8577)

- [`audio\dsp\matrixf_swaprows`](../../docs/core_catalog/bindings/audio.lm2#L21367)

  Swap rows _r1 and _r2 of matrix \(\vec{X}\)

  **Call shape [`matrixf_swaprows`](../../docs/core_catalog/bindings/audio.lm2#L21367):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_swaprows(input__x input__r input__c input__r1 input__r2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.inv.proto.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.inv.proto.c&lang=en#line-153)

  Source: [liquid.h:8472](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8472) · [liquid.h:8577](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8577)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_03a24f038e1182a9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrixf_swaprows](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8577)

- [`audio\dsp\matrixf_trans`](../../docs/core_catalog/bindings/audio.lm2#L21111)

  Compute the in-place transpose of the matrix \(\vec{X}\)

  **Call shape [`matrixf_trans`](../../docs/core_catalog/bindings/audio.lm2#L21111):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_trans(input__x input__r input__c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.math.proto.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-216)

  Source: [liquid.h:8345](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8345) · [liquid.h:8577](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8577)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_81b40cd27a01b698).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrixf_trans](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8577)

- [`audio\dsp\matrixf_transpose_mul`](../../docs/core_catalog/bindings/audio.lm2#L21168)

  Compute \(\vec{X}^T\vec{X}\) on a \(m \times n\) matrix. The result is a \(n \times n\) matrix.

  **Call shape [`matrixf_transpose_mul`](../../docs/core_catalog/bindings/audio.lm2#L21168):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_transpose_mul(input__x input__m input__n input__xTx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.math.proto.c:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-282)

  Source: [liquid.h:8372](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8372) · [liquid.h:8577](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8577)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7680d6edef7e79f7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrixf_transpose_mul](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8577)

- [`audio\dsp\matrixf_zeros`](../../docs/core_catalog/bindings/audio.lm2#L21119)

  Generate the all-zeros matrix of size \(n\)

  **Call shape [`matrixf_zeros`](../../docs/core_catalog/bindings/audio.lm2#L21119):**

  ```lm2
  audio\dsp\liquid_dsp\matrixf_zeros(input__x input__r input__c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.base.proto.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.base.proto.c&lang=en#line-70)

  Source: [liquid.h:8444](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8444) · [liquid.h:8577](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8577)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7f39e0c555a55828).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrixf_zeros](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8577)

<a id="family-dsp-matrix-complex"></a>
### Dense complex matrices

| Arguments | Meaning and use |
| --- | --- |
| `_x`, `_y`, `_z` | Operand matrices and destination `_z`; `trans`, `hermitian` and `inv` transform `_x` in place. |
| `_r`, `_c`, `_rx`, `_cx`, `_ry`, `_cy`, `_rz`, `_cz` | Row × column dimensions. Matrix multiplication requires `_cx = _ry` and produces `_rx × _cy`; `pmul` multiplies equal-shaped matrices elementwise. |
| `_A`, `_b`, `_n`, `_opts` | Coefficients of an order-`_n` square system, right-hand side and solver options. |
| `_l`, `_u`, `_p` | Output lower/upper triangular factors and decomposition permutation. |

- [`audio\dsp\matrixcf_add`](../../docs/core_catalog/bindings/audio.lm2#L22010)

  Perform point-wise addition between two matrices \(\vec{X}\) and \(\vec{Y}\), saving the result in the output matrix \(\vec{Z}\). That is, \(\vec{Z}_{i,j}=\vec{X}_{i,j}+\vec{Y}_{i,j} \), \( \forall_{i \in r} \) and \( \forall_{j \in c} \)

  **Call shape [`matrixcf_add`](../../docs/core_catalog/bindings/audio.lm2#L22010):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_add(input__x input__y input__z input__r input__c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.math.proto.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-37)

  Source: [liquid.h:8250](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8250) · [liquid.h:8580](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8580)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1199e78b589a246d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrixcf_add](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8580)

- [`audio\dsp\matrixcf_aug`](../../docs/core_catalog/bindings/audio.lm2#L23035)

  Augment two matrices \(\vec{X}\) and \(\vec{Y}\), storing the result in \(\vec{Z}\) NOTE: _rz = _rx = _ry, _rx = _ry, and _cz = _cx + _cy

  **Call shape [`matrixcf_aug`](../../docs/core_catalog/bindings/audio.lm2#L23035):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_aug(input__x input__rx input__cx input__y input__ry input__cy input__z input__rz input__cz)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.math.proto.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-135)

  Source: [liquid.h:8406](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8406) · [liquid.h:8580](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8580)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_344705fa8146be57).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrixcf_aug](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8580)

- [`audio\dsp\matrixcf_cgsolve`](../../docs/core_catalog/bindings/audio.lm2#L22681)

  Solve linear system of equations using conjugate gradient method.

  **Call shape [`matrixcf_cgsolve`](../../docs/core_catalog/bindings/audio.lm2#L22681):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_cgsolve(input__A input__n input__b input__x input__opts)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.cgsolve.proto.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.cgsolve.proto.c&lang=en#line-45)

  Source: [liquid.h:8496](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8496) · [liquid.h:8580](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8580)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_48f337d506b2d836).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrixcf_cgsolve](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8580)

- [`audio\dsp\matrixcf_chol`](../../docs/core_catalog/bindings/audio.lm2#L22605)

  Compute Cholesky decomposition of a symmetric/Hermitian positive-definite matrix as \( \vec{A} = \vec{L}\vec{L}^T \)

  **Call shape [`matrixcf_chol`](../../docs/core_catalog/bindings/audio.lm2#L22605):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_chol(input__a input__n input__l)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.chol.proto.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.chol.proto.c&lang=en#line-37)

  Source: [liquid.h:8562](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8562) · [liquid.h:8580](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8580)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4d98902c7b94b546).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrixcf_chol](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8580)

- [`audio\dsp\matrixcf_det`](../../docs/core_catalog/bindings/audio.lm2#L22873)

  Compute the determinant of a square matrix \(\vec{X}\)

  **Call shape [`matrixcf_det`](../../docs/core_catalog/bindings/audio.lm2#L22873):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_det(input__x input__r input__c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.math.proto.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-189)

  Source: [liquid.h:8337](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8337) · [liquid.h:8580](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8580)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_48612305da25cd1b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrixcf_det](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8580)

- [`audio\dsp\matrixcf_div`](../../docs/core_catalog/bindings/audio.lm2#L22063)

  Solve \(\vec{X} = \vec{Y} \vec{Z}\) for \(\vec{Z}\) for square matrices of size \(n\)

  **Call shape [`matrixcf_div`](../../docs/core_catalog/bindings/audio.lm2#L22063):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_div(input__x input__y input__z input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.math.proto.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-156)

  Source: [liquid.h:8326](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8326) · [liquid.h:8580](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8580)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c5f6a6a0e5ec27ae).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrixcf_div](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8580)

- [`audio\dsp\matrixcf_eye`](../../docs/core_catalog/bindings/audio.lm2#L22409)

  Generate the identity square matrix of size \(n\)

  **Call shape [`matrixcf_eye`](../../docs/core_catalog/bindings/audio.lm2#L22409):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_eye(input__x input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.base.proto.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.base.proto.c&lang=en#line-47)

  Source: [liquid.h:8430](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8430) · [liquid.h:8580](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8580)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bd014f0618f5aa3c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrixcf_eye](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8580)

- [`audio\dsp\matrixcf_gjelim`](../../docs/core_catalog/bindings/audio.lm2#L22811)

  Perform Gauss-Jordan elimination on matrix \(\vec{X}\)

  **Call shape [`matrixcf_gjelim`](../../docs/core_catalog/bindings/audio.lm2#L22811):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_gjelim(input__x input__r input__c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.inv.proto.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.inv.proto.c&lang=en#line-79)

  Source: [liquid.h:8452](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8452) · [liquid.h:8580](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8580)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_be75e8908ae65210).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrixcf_gjelim](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8580)

- [`audio\dsp\matrixcf_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L22890)

  Perform orthonormalization using the Gram-Schmidt algorithm

  **Call shape [`matrixcf_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L22890):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_gramschmidt(input__A input__r input__c input__v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.gramschmidt.proto.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.gramschmidt.proto.c&lang=en#line-55)

  Source: [liquid.h:8536](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8536) · [liquid.h:8580](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8580)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8b24dfdda1a86bc8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrixcf_gramschmidt](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8580)

- [`audio\dsp\matrixcf_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L22819)

  Compute the in-place Hermitian transpose of the matrix \(\vec{X}\)

  **Call shape [`matrixcf_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L22819):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_hermitian(input__x input__r input__c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.math.proto.c:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-231)

  Source: [liquid.h:8353](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8353) · [liquid.h:8580](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8580)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d8dd7fe3c46e2d91).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrixcf_hermitian](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8580)

- [`audio\dsp\matrixcf_hermitian_mul`](../../docs/core_catalog/bindings/audio.lm2#L22906)

  Compute \(\vec{X}^H\vec{X}\) on a \(m \times n\) matrix. The result is a \(n \times n\) matrix.

  **Call shape [`matrixcf_hermitian_mul`](../../docs/core_catalog/bindings/audio.lm2#L22906):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_hermitian_mul(input__x input__m input__n input__xHx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.math.proto.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-349)

  Source: [liquid.h:8394](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8394) · [liquid.h:8580](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8580)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5c570e7fe646f459).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrixcf_hermitian_mul](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8580)

- [`audio\dsp\matrixcf_inv`](../../docs/core_catalog/bindings/audio.lm2#L22827)

  Compute the inverse of a square matrix \(\vec{X}\)

  **Call shape [`matrixcf_inv`](../../docs/core_catalog/bindings/audio.lm2#L22827):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_inv(input__x input__r input__c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.inv.proto.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.inv.proto.c&lang=en#line-29)

  Source: [liquid.h:8422](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8422) · [liquid.h:8580](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8580)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_99134ada36a24ae0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrixcf_inv](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8580)

- [`audio\dsp\matrixcf_linsolve`](../../docs/core_catalog/bindings/audio.lm2#L22691)

  Solve linear system of \(n\) equations: \(\vec{A}\vec{x} = \vec{b}\)

  **Call shape [`matrixcf_linsolve`](../../docs/core_catalog/bindings/audio.lm2#L22691):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_linsolve(input__A input__n input__b input__x input__opts)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.linsolve.proto.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.linsolve.proto.c&lang=en#line-37)

  Source: [liquid.h:8484](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8484) · [liquid.h:8580](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8580)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_37f0b004b0488dc1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrixcf_linsolve](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8580)

- [`audio\dsp\matrixcf_ludecomp_crout`](../../docs/core_catalog/bindings/audio.lm2#L22996)

  Perform L/U/P decomposition using Crout's method

  **Call shape [`matrixcf_ludecomp_crout`](../../docs/core_catalog/bindings/audio.lm2#L22996):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_ludecomp_crout(input__x input__rx input__cx input__l input__u input__p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.ludecomp.proto.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.ludecomp.proto.c&lang=en#line-30)

  Source: [liquid.h:8508](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8508) · [liquid.h:8580](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8580)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2f110efaed94e8a5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrixcf_ludecomp_crout](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8580)

- [`audio\dsp\matrixcf_ludecomp_doolittle`](../../docs/core_catalog/bindings/audio.lm2#L23007)

  Perform L/U/P decomposition, Doolittle's method

  **Call shape [`matrixcf_ludecomp_doolittle`](../../docs/core_catalog/bindings/audio.lm2#L23007):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_ludecomp_doolittle(input__x input__rx input__cx input__l input__u input__p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.ludecomp.proto.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.ludecomp.proto.c&lang=en#line-85)

  Source: [liquid.h:8522](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8522) · [liquid.h:8580](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8580)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f62811ee96a05f14).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrixcf_ludecomp_doolittle](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8580)

- [`audio\dsp\matrixcf_mul`](../../docs/core_catalog/bindings/audio.lm2#L23050)

  Multiply two matrices \(\vec{X}\) and \(\vec{Y}\), storing the result in \(\vec{Z}\). NOTE: _rz = _rx, _cz = _cy, and _cx = _ry

  **Call shape [`matrixcf_mul`](../../docs/core_catalog/bindings/audio.lm2#L23050):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_mul(input__x input__rx input__cx input__y input__ry input__cy input__z input__rz input__cz)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.math.proto.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-105)

  Source: [liquid.h:8310](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8310) · [liquid.h:8580](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8580)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_edcdcde08c9ff7da).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrixcf_mul](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8580)

- [`audio\dsp\matrixcf_mul_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L22938)

  Compute \(\vec{X}\vec{X}^H\) on a \(m \times n\) matrix. The result is a \(m \times m\) matrix.

  **Call shape [`matrixcf_mul_hermitian`](../../docs/core_catalog/bindings/audio.lm2#L22938):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_mul_hermitian(input__x input__m input__n input__xxH)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.math.proto.c:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-316)

  Source: [liquid.h:8383](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8383) · [liquid.h:8580](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8580)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c95c0465f3731922).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrixcf_mul_hermitian](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8580)

- [`audio\dsp\matrixcf_mul_transpose`](../../docs/core_catalog/bindings/audio.lm2#L22954)

  Compute \(\vec{X}\vec{X}^T\) on a \(m \times n\) matrix. The result is a \(m \times m\) matrix.

  **Call shape [`matrixcf_mul_transpose`](../../docs/core_catalog/bindings/audio.lm2#L22954):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_mul_transpose(input__x input__m input__n input__xxT)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.math.proto.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-248)

  Source: [liquid.h:8361](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8361) · [liquid.h:8580](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8580)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_63aec61ead08fb3a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrixcf_mul_transpose](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8580)

- [`audio\dsp\matrixcf_ones`](../../docs/core_catalog/bindings/audio.lm2#L22835)

  Generate the all-ones matrix of size \(n\)

  **Call shape [`matrixcf_ones`](../../docs/core_catalog/bindings/audio.lm2#L22835):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_ones(input__x input__r input__c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.base.proto.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.base.proto.c&lang=en#line-59)

  Source: [liquid.h:8436](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8436) · [liquid.h:8580](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8580)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ec45c1b49c5ce163).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrixcf_ones](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8580)

- [`audio\dsp\matrixcf_pdiv`](../../docs/core_catalog/bindings/audio.lm2#L22022)

  Perform point-wise division between two matrices \(\vec{X}\) and \(\vec{Y}\), saving the result in the output matrix \(\vec{Z}\) That is, \(\vec{Z}_{i,j}=\vec{X}_{i,j}/\vec{Y}_{i,j} \), \( \forall_{i \in r} \) and \( \forall_{j \in c} \)

  **Call shape [`matrixcf_pdiv`](../../docs/core_catalog/bindings/audio.lm2#L22022):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_pdiv(input__x input__y input__z input__r input__c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.math.proto.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-91)

  Source: [liquid.h:8295](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8295) · [liquid.h:8580](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8580)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_631b3cdbae9dbe3b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrixcf_pdiv](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8580)

- [`audio\dsp\matrixcf_pivot`](../../docs/core_catalog/bindings/audio.lm2#L23069)

  Pivot on element \(\vec{X}_{i,j}\)

  **Call shape [`matrixcf_pivot`](../../docs/core_catalog/bindings/audio.lm2#L23069):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_pivot(input__x input__r input__c input__i input__j)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.inv.proto.c:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.inv.proto.c&lang=en#line-125)

  Source: [liquid.h:8460](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8460) · [liquid.h:8580](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8580)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a53148b2c6fbf85d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrixcf_pivot](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8580)

- [`audio\dsp\matrixcf_pmul`](../../docs/core_catalog/bindings/audio.lm2#L22034)

  Perform point-wise multiplication between two matrices \(\vec{X}\) and \(\vec{Y}\), saving the result in the output matrix \(\vec{Z}\) That is, \(\vec{Z}_{i,j}=\vec{X}_{i,j} \vec{Y}_{i,j} \), \( \forall_{i \in r} \) and \( \forall_{j \in c} \)

  **Call shape [`matrixcf_pmul`](../../docs/core_catalog/bindings/audio.lm2#L22034):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_pmul(input__x input__y input__z input__r input__c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.math.proto.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-73)

  Source: [liquid.h:8280](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8280) · [liquid.h:8580](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8580)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f8161fb55ae580d2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrixcf_pmul](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8580)

- [`audio\dsp\matrixcf_print`](../../docs/core_catalog/bindings/audio.lm2#L22843)

  Print array as matrix to stdout

  **Call shape [`matrixcf_print`](../../docs/core_catalog/bindings/audio.lm2#L22843):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_print(input__x input__r input__c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.base.proto.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.base.proto.c&lang=en#line-31)

  Source: [liquid.h:8242](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8242) · [liquid.h:8580](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8580)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6095a1968d7cf7f9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrixcf_print](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8580)

- [`audio\dsp\matrixcf_qrdecomp_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L22975)

  Perform Q/R decomposition using the Gram-Schmidt algorithm such that \( \vec{A} = \vec{Q} \vec{R} \) and \( \vec{Q}^T \vec{Q} = \vec{I}_n \) and \(\vec{R\}\) is a diagonal \(m \times m\) matrix NOTE: all matrices are square

  **Call shape [`matrixcf_qrdecomp_gramschmidt`](../../docs/core_catalog/bindings/audio.lm2#L22975):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_qrdecomp_gramschmidt(input__a input__m input__n input__q input__r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.qrdecomp.proto.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.qrdecomp.proto.c&lang=en#line-33)

  Source: [liquid.h:8546](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8546) · [liquid.h:8580](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8580)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3d3c14d7615305f8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrixcf_qrdecomp_gramschmidt](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8580)

- [`audio\dsp\matrixcf_sub`](../../docs/core_catalog/bindings/audio.lm2#L22046)

  Perform point-wise subtraction between two matrices \(\vec{X}\) and \(\vec{Y}\), saving the result in the output matrix \(\vec{Z}\) That is, \(\vec{Z}_{i,j}=\vec{X}_{i,j}-\vec{Y}_{i,j} \), \( \forall_{i \in r} \) and \( \forall_{j \in c} \)

  **Call shape [`matrixcf_sub`](../../docs/core_catalog/bindings/audio.lm2#L22046):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_sub(input__x input__y input__z input__r input__c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.math.proto.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-55)

  Source: [liquid.h:8265](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8265) · [liquid.h:8580](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8580)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_82481dbcbbf53fed).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrixcf_sub](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8580)

- [`audio\dsp\matrixcf_swaprows`](../../docs/core_catalog/bindings/audio.lm2#L23087)

  Swap rows _r1 and _r2 of matrix \(\vec{X}\)

  **Call shape [`matrixcf_swaprows`](../../docs/core_catalog/bindings/audio.lm2#L23087):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_swaprows(input__x input__r input__c input__r1 input__r2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.inv.proto.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.inv.proto.c&lang=en#line-153)

  Source: [liquid.h:8472](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8472) · [liquid.h:8580](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8580)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_285a09891566887a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrixcf_swaprows](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8580)

- [`audio\dsp\matrixcf_trans`](../../docs/core_catalog/bindings/audio.lm2#L22851)

  Compute the in-place transpose of the matrix \(\vec{X}\)

  **Call shape [`matrixcf_trans`](../../docs/core_catalog/bindings/audio.lm2#L22851):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_trans(input__x input__r input__c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.math.proto.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-216)

  Source: [liquid.h:8345](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8345) · [liquid.h:8580](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8580)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e7fb3578f2bf1f43).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrixcf_trans](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8580)

- [`audio\dsp\matrixcf_transpose_mul`](../../docs/core_catalog/bindings/audio.lm2#L22922)

  Compute \(\vec{X}^T\vec{X}\) on a \(m \times n\) matrix. The result is a \(n \times n\) matrix.

  **Call shape [`matrixcf_transpose_mul`](../../docs/core_catalog/bindings/audio.lm2#L22922):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_transpose_mul(input__x input__m input__n input__xTx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.math.proto.c:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.math.proto.c&lang=en#line-282)

  Source: [liquid.h:8372](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8372) · [liquid.h:8580](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8580)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_72fb0d8a790e98cd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrixcf_transpose_mul](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8580)

- [`audio\dsp\matrixcf_zeros`](../../docs/core_catalog/bindings/audio.lm2#L22859)

  Generate the all-zeros matrix of size \(n\)

  **Call shape [`matrixcf_zeros`](../../docs/core_catalog/bindings/audio.lm2#L22859):**

  ```lm2
  audio\dsp\liquid_dsp\matrixcf_zeros(input__x input__r input__c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [matrix.base.proto.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fmatrix.base.proto.c&lang=en#line-70)

  Source: [liquid.h:8444](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8444) · [liquid.h:8580](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8580)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_50fd403890c9778d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: matrixcf_zeros](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8580)

<a id="family-dsp-polynomial"></a>
### Polynomials

| Arguments | Meaning and use |
| --- | --- |
| `_p`, `_poly`, `_k` | Coefficients in ascending powers; `_k` is their count and degree is `_k−1`. Fitting writes the result here. |
| `_x`, `_y`, `_n`, `_x0` | For fit/interpolation, `_n` points and values; `_x0` is the evaluation point. For `val`, `_x` is one argument value. |
| `_w`, `_roots` | Barycentric weights or output array of `_k−1` roots. |
| `_a`, `_b`, `_c`, `_order_a`, `_order_b` | Polynomial factors with specified orders and the result coefficient array. |

- [`audio\dsp\poly_findroots`](../../docs/core_catalog/bindings/audio.lm2#L19885)

  Find the complex roots of a polynomial. _p : polynomial coefficients, [size: _n x 1] _k : polynomial length

  **Call shape [`poly_findroots`](../../docs/core_catalog/bindings/audio.lm2#L19885):**

  ```lm2
  audio\dsp\liquid_dsp\poly_findroots(input__poly input__n input__roots)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [poly.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.c&lang=en#line-51)

  Source: [liquid.h:8114](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8114) · [liquid.h:8156](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8156)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2f576b3ea87632e0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: poly_findroots](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8156)

- [`audio\dsp\poly_findroots_bairstow`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_809342120ac699ce)

  Find the complex roots of the polynomial using Bairstow's method.

  **Call form `poly_findroots_bairstow`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [liquid.h:8131](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8131) · [liquid.h:8156](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8156)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_809342120ac699ce).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: poly_findroots_bairstow](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8156)

- [`audio\dsp\poly_fit`](../../docs/core_catalog/bindings/audio.lm2#L19746)

  Perform least-squares polynomial fit on data set

  **Call shape [`poly_fit`](../../docs/core_catalog/bindings/audio.lm2#L19746):**

  ```lm2
  audio\dsp\liquid_dsp\poly_fit(input__x input__y input__n input__p input__k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [poly.common.proto.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.common.proto.c&lang=en#line-46)

  Source: [liquid.h:8011](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8011) · [liquid.h:8156](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8156)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fd5b1d45060f4a21).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: poly_fit](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8156)

- [`audio\dsp\poly_fit_lagrange`](../../docs/core_catalog/bindings/audio.lm2#L19727)

  Perform Lagrange polynomial exact fit on data set

  **Call shape [`poly_fit_lagrange`](../../docs/core_catalog/bindings/audio.lm2#L19727):**

  ```lm2
  audio\dsp\liquid_dsp\poly_fit_lagrange(input__x input__y input__n input__p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [poly.lagrange.proto.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.lagrange.proto.c&lang=en#line-31)

  Source: [liquid.h:8023](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8023) · [liquid.h:8156](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8156)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_036f868b93a35203).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: poly_fit_lagrange](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8156)

- [`audio\dsp\poly_fit_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L19820)

  Compute Lagrange polynomial fit in the barycentric form.

  **Call shape [`poly_fit_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L19820):**

  ```lm2
  audio\dsp\liquid_dsp\poly_fit_lagrange_barycentric(input__x input__n input__w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [poly.lagrange.proto.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.lagrange.proto.c&lang=en#line-104)

  Source: [liquid.h:8044](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8044) · [liquid.h:8156](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8156)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1650ad6935fb1bf0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: poly_fit_lagrange_barycentric](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8156)

- [`audio\dsp\poly_mul`](../../docs/core_catalog/bindings/audio.lm2#L19870)

  Expand the multiplication of two polynomials \( (a[0] + a[1]x + a[2]x^2 + ...) (b[0] + b[1]x + b[2]x^2 + ...) \) as \( c[0] + c[1]x + c[2]x^2 + ... + c[n]x^n \) where order(c) = order(a) + order(b) + 1 and therefore length(c) = length(a) + length(b) - 1

  **Call shape [`poly_mul`](../../docs/core_catalog/bindings/audio.lm2#L19870):**

  ```lm2
  audio\dsp\liquid_dsp\poly_mul(input__a input__order_a input__b input__order_b input__c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [poly.expand.proto.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.expand.proto.c&lang=en#line-227)

  Source: [liquid.h:8139](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8139) · [liquid.h:8156](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8156)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ac1fed1f493bb0fc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: poly_mul](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8156)

- [`audio\dsp\poly_val`](../../docs/core_catalog/bindings/audio.lm2#L19774)

  Evaluate polynomial _p at value _x

  **Call shape [`poly_val`](../../docs/core_catalog/bindings/audio.lm2#L19774):**

  ```lm2
  audio\dsp\liquid_dsp\poly_val(input__p input__k input__x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [poly.common.proto.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.common.proto.c&lang=en#line-34)

  Source: [liquid.h:8003](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8003) · [liquid.h:8156](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8156)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_43017aeaa47925be).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: poly_val](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8156)

- [`audio\dsp\poly_val_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L19602)

  Perform Lagrange polynomial interpolation using the barycentric form of the weights.

  **Call shape [`poly_val_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L19602):**

  ```lm2
  audio\dsp\liquid_dsp\poly_val_lagrange_barycentric(input__x input__y input__w input__x0 input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [poly.lagrange.proto.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.lagrange.proto.c&lang=en#line-129)

  Source: [liquid.h:8052](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8052) · [liquid.h:8156](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8156)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ff0ae96918722192).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: poly_val_lagrange_barycentric](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8156)

- [`audio\dsp\polyc_findroots`](../../docs/core_catalog/bindings/audio.lm2#L21588)

  Find the complex roots of a polynomial. _p : polynomial coefficients, [size: _n x 1] _k : polynomial length

  **Call shape [`polyc_findroots`](../../docs/core_catalog/bindings/audio.lm2#L21588):**

  ```lm2
  audio\dsp\liquid_dsp\polyc_findroots(input__poly input__n input__roots)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [polyc.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpolyc.c&lang=en#line-51)

  Source: [liquid.h:8114](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8114) · [liquid.h:8164](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8164)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0f239ea60204cfff).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: polyc_findroots](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8164)

- [`audio\dsp\polyc_findroots_bairstow`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9dc111f7a461d871)

  Find the complex roots of the polynomial using Bairstow's method.

  **Call form `polyc_findroots_bairstow`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [liquid.h:8131](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8131) · [liquid.h:8164](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8164)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9dc111f7a461d871).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: polyc_findroots_bairstow](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8164)

- [`audio\dsp\polyc_fit`](../../docs/core_catalog/bindings/audio.lm2#L21496)

  Perform least-squares polynomial fit on data set

  **Call shape [`polyc_fit`](../../docs/core_catalog/bindings/audio.lm2#L21496):**

  ```lm2
  audio\dsp\liquid_dsp\polyc_fit(input__x input__y input__n input__p input__k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [poly.common.proto.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.common.proto.c&lang=en#line-46)

  Source: [liquid.h:8011](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8011) · [liquid.h:8164](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8164)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d885bda9c32de807).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: polyc_fit](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8164)

- [`audio\dsp\polyc_fit_lagrange`](../../docs/core_catalog/bindings/audio.lm2#L21530)

  Perform Lagrange polynomial exact fit on data set

  **Call shape [`polyc_fit_lagrange`](../../docs/core_catalog/bindings/audio.lm2#L21530):**

  ```lm2
  audio\dsp\liquid_dsp\polyc_fit_lagrange(input__x input__y input__n input__p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [poly.lagrange.proto.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.lagrange.proto.c&lang=en#line-31)

  Source: [liquid.h:8023](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8023) · [liquid.h:8164](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8164)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_37030a40ee66ec68).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: polyc_fit_lagrange](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8164)

- [`audio\dsp\polyc_fit_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L21618)

  Compute Lagrange polynomial fit in the barycentric form.

  **Call shape [`polyc_fit_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L21618):**

  ```lm2
  audio\dsp\liquid_dsp\polyc_fit_lagrange_barycentric(input__x input__n input__w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [poly.lagrange.proto.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.lagrange.proto.c&lang=en#line-104)

  Source: [liquid.h:8044](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8044) · [liquid.h:8164](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8164)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0ae61c8b1fd9b617).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: polyc_fit_lagrange_barycentric](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8164)

- [`audio\dsp\polyc_mul`](../../docs/core_catalog/bindings/audio.lm2#L21668)

  Expand the multiplication of two polynomials \( (a[0] + a[1]x + a[2]x^2 + ...) (b[0] + b[1]x + b[2]x^2 + ...) \) as \( c[0] + c[1]x + c[2]x^2 + ... + c[n]x^n \) where order(c) = order(a) + order(b) + 1 and therefore length(c) = length(a) + length(b) - 1

  **Call shape [`polyc_mul`](../../docs/core_catalog/bindings/audio.lm2#L21668):**

  ```lm2
  audio\dsp\liquid_dsp\polyc_mul(input__a input__order_a input__b input__order_b input__c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [poly.expand.proto.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.expand.proto.c&lang=en#line-227)

  Source: [liquid.h:8139](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8139) · [liquid.h:8164](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8164)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_59e6d02b775be6b9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: polyc_mul](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8164)

- [`audio\dsp\polyc_val`](../../docs/core_catalog/bindings/audio.lm2#L21558)

  Evaluate polynomial _p at value _x

  **Call shape [`polyc_val`](../../docs/core_catalog/bindings/audio.lm2#L21558):**

  ```lm2
  audio\dsp\liquid_dsp\polyc_val(input__p input__k input__x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [poly.common.proto.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.common.proto.c&lang=en#line-34)

  Source: [liquid.h:8003](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8003) · [liquid.h:8164](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8164)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_10cd2ea244a3f13d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: polyc_val](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8164)

- [`audio\dsp\polyc_val_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L21386)

  Perform Lagrange polynomial interpolation using the barycentric form of the weights.

  **Call shape [`polyc_val_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L21386):**

  ```lm2
  audio\dsp\liquid_dsp\polyc_val_lagrange_barycentric(input__x input__y input__w input__x0 input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [poly.lagrange.proto.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.lagrange.proto.c&lang=en#line-129)

  Source: [liquid.h:8052](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8052) · [liquid.h:8164](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8164)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d3b9eee1387ed3a3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: polyc_val_lagrange_barycentric](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8164)

- [`audio\dsp\polycf_findroots`](../../docs/core_catalog/bindings/audio.lm2#L22619)

  Find the complex roots of a polynomial. _p : polynomial coefficients, [size: _n x 1] _k : polynomial length

  **Call shape [`polycf_findroots`](../../docs/core_catalog/bindings/audio.lm2#L22619):**

  ```lm2
  audio\dsp\liquid_dsp\polycf_findroots(input__poly input__n input__roots)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [polycf.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpolycf.c&lang=en#line-51)

  Source: [liquid.h:8114](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8114) · [liquid.h:8168](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8168)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2ccf30ed172ca587).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: polycf_findroots](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8168)

- [`audio\dsp\polycf_findroots_bairstow`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_117a5fcd194c62d6)

  Find the complex roots of the polynomial using Bairstow's method.

  **Call form `polycf_findroots_bairstow`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [liquid.h:8131](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8131) · [liquid.h:8168](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8168)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_117a5fcd194c62d6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: polycf_findroots_bairstow](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8168)

- [`audio\dsp\polycf_fit`](../../docs/core_catalog/bindings/audio.lm2#L22186)

  Perform least-squares polynomial fit on data set

  **Call shape [`polycf_fit`](../../docs/core_catalog/bindings/audio.lm2#L22186):**

  ```lm2
  audio\dsp\liquid_dsp\polycf_fit(input__x input__y input__n input__p input__k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [poly.common.proto.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.common.proto.c&lang=en#line-46)

  Source: [liquid.h:8011](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8011) · [liquid.h:8168](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8168)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8d9223843401eeb1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: polycf_fit](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8168)

- [`audio\dsp\polycf_fit_lagrange`](../../docs/core_catalog/bindings/audio.lm2#L22248)

  Perform Lagrange polynomial exact fit on data set

  **Call shape [`polycf_fit_lagrange`](../../docs/core_catalog/bindings/audio.lm2#L22248):**

  ```lm2
  audio\dsp\liquid_dsp\polycf_fit_lagrange(input__x input__y input__n input__p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [poly.lagrange.proto.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.lagrange.proto.c&lang=en#line-31)

  Source: [liquid.h:8023](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8023) · [liquid.h:8168](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8168)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_9f1c4cf1e7a0cc04).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: polycf_fit_lagrange](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8168)

- [`audio\dsp\polycf_fit_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L22649)

  Compute Lagrange polynomial fit in the barycentric form.

  **Call shape [`polycf_fit_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L22649):**

  ```lm2
  audio\dsp\liquid_dsp\polycf_fit_lagrange_barycentric(input__x input__n input__w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [poly.lagrange.proto.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.lagrange.proto.c&lang=en#line-104)

  Source: [liquid.h:8044](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8044) · [liquid.h:8168](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8168)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b9444b83676434cc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: polycf_fit_lagrange_barycentric](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8168)

- [`audio\dsp\polycf_mul`](../../docs/core_catalog/bindings/audio.lm2#L22782)

  Expand the multiplication of two polynomials \( (a[0] + a[1]x + a[2]x^2 + ...) (b[0] + b[1]x + b[2]x^2 + ...) \) as \( c[0] + c[1]x + c[2]x^2 + ... + c[n]x^n \) where order(c) = order(a) + order(b) + 1 and therefore length(c) = length(a) + length(b) - 1

  **Call shape [`polycf_mul`](../../docs/core_catalog/bindings/audio.lm2#L22782):**

  ```lm2
  audio\dsp\liquid_dsp\polycf_mul(input__a input__order_a input__b input__order_b input__c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [poly.expand.proto.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.expand.proto.c&lang=en#line-227)

  Source: [liquid.h:8139](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8139) · [liquid.h:8168](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8168)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cabf675dd9b10c5b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: polycf_mul](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8168)

- [`audio\dsp\polycf_val`](../../docs/core_catalog/bindings/audio.lm2#L22537)

  Evaluate polynomial _p at value _x

  **Call shape [`polycf_val`](../../docs/core_catalog/bindings/audio.lm2#L22537):**

  ```lm2
  audio\dsp\liquid_dsp\polycf_val(input__p input__k input__x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [poly.common.proto.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.common.proto.c&lang=en#line-34)

  Source: [liquid.h:8003](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8003) · [liquid.h:8168](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8168)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a7d2644cf478e213).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: polycf_val](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8168)

- [`audio\dsp\polycf_val_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L21989)

  Perform Lagrange polynomial interpolation using the barycentric form of the weights.

  **Call shape [`polycf_val_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L21989):**

  ```lm2
  audio\dsp\liquid_dsp\polycf_val_lagrange_barycentric(input__x input__y input__w input__x0 input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [poly.lagrange.proto.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.lagrange.proto.c&lang=en#line-129)

  Source: [liquid.h:8052](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8052) · [liquid.h:8168](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8168)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1837eb1b7c4a8a16).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: polycf_val_lagrange_barycentric](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8168)

- [`audio\dsp\polyf_findroots`](../../docs/core_catalog/bindings/audio.lm2#L20987)

  Find the complex roots of a polynomial. _p : polynomial coefficients, [size: _n x 1] _k : polynomial length

  **Call shape [`polyf_findroots`](../../docs/core_catalog/bindings/audio.lm2#L20987):**

  ```lm2
  audio\dsp\liquid_dsp\polyf_findroots(input__poly input__n input__roots)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [polyf.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpolyf.c&lang=en#line-51)

  Source: [liquid.h:8114](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8114) · [liquid.h:8160](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8160)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7d4e935a3d8c9142).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: polyf_findroots](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8160)

- [`audio\dsp\polyf_findroots_bairstow`](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1fa607c128c66e8e)

  Find the complex roots of the polynomial using Bairstow's method.

  **Call form `polyf_findroots_bairstow`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [liquid.h:8131](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8131) · [liquid.h:8160](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8160)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1fa607c128c66e8e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: polyf_findroots_bairstow](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8160)

- [`audio\dsp\polyf_fit`](../../docs/core_catalog/bindings/audio.lm2#L20445)

  Perform least-squares polynomial fit on data set

  **Call shape [`polyf_fit`](../../docs/core_catalog/bindings/audio.lm2#L20445):**

  ```lm2
  audio\dsp\liquid_dsp\polyf_fit(input__x input__y input__n input__p input__k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [poly.common.proto.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.common.proto.c&lang=en#line-46)

  Source: [liquid.h:8011](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8011) · [liquid.h:8160](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8160)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e8e11cb4effe24f2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: polyf_fit](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8160)

- [`audio\dsp\polyf_fit_lagrange`](../../docs/core_catalog/bindings/audio.lm2#L20402)

  Perform Lagrange polynomial exact fit on data set

  **Call shape [`polyf_fit_lagrange`](../../docs/core_catalog/bindings/audio.lm2#L20402):**

  ```lm2
  audio\dsp\liquid_dsp\polyf_fit_lagrange(input__x input__y input__n input__p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [poly.lagrange.proto.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.lagrange.proto.c&lang=en#line-31)

  Source: [liquid.h:8023](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8023) · [liquid.h:8160](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8160)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_923019241c376bac).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: polyf_fit_lagrange](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8160)

- [`audio\dsp\polyf_fit_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L20808)

  Compute Lagrange polynomial fit in the barycentric form.

  **Call shape [`polyf_fit_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L20808):**

  ```lm2
  audio\dsp\liquid_dsp\polyf_fit_lagrange_barycentric(input__x input__n input__w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [poly.lagrange.proto.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.lagrange.proto.c&lang=en#line-104)

  Source: [liquid.h:8044](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8044) · [liquid.h:8160](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8160)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fd502b9c925a006c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: polyf_fit_lagrange_barycentric](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8160)

- [`audio\dsp\polyf_mul`](../../docs/core_catalog/bindings/audio.lm2#L20972)

  Expand the multiplication of two polynomials \( (a[0] + a[1]x + a[2]x^2 + ...) (b[0] + b[1]x + b[2]x^2 + ...) \) as \( c[0] + c[1]x + c[2]x^2 + ... + c[n]x^n \) where order(c) = order(a) + order(b) + 1 and therefore length(c) = length(a) + length(b) - 1

  **Call shape [`polyf_mul`](../../docs/core_catalog/bindings/audio.lm2#L20972):**

  ```lm2
  audio\dsp\liquid_dsp\polyf_mul(input__a input__order_a input__b input__order_b input__c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [poly.expand.proto.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.expand.proto.c&lang=en#line-227)

  Source: [liquid.h:8139](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8139) · [liquid.h:8160](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8160)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7d4d77a5214ed0fc).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: polyf_mul](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8160)

- [`audio\dsp\polyf_val`](../../docs/core_catalog/bindings/audio.lm2#L20662)

  Evaluate polynomial _p at value _x

  **Call shape [`polyf_val`](../../docs/core_catalog/bindings/audio.lm2#L20662):**

  ```lm2
  audio\dsp\liquid_dsp\polyf_val(input__p input__k input__x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [poly.common.proto.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.common.proto.c&lang=en#line-34)

  Source: [liquid.h:8003](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8003) · [liquid.h:8160](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8160)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e9dcec2ee6af086c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: polyf_val](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8160)

- [`audio\dsp\polyf_val_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L20206)

  Perform Lagrange polynomial interpolation using the barycentric form of the weights.

  **Call shape [`polyf_val_lagrange_barycentric`](../../docs/core_catalog/bindings/audio.lm2#L20206):**

  ```lm2
  audio\dsp\liquid_dsp\polyf_val_lagrange_barycentric(input__x input__y input__w input__x0 input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [poly.lagrange.proto.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmath%2Fsrc%2Fpoly.lagrange.proto.c&lang=en#line-129)

  Source: [liquid.h:8052](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8052) · [liquid.h:8160](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8160)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ff5ec97ec5ee673a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: polyf_val_lagrange_barycentric](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8160)

<a id="family-dsp-smatrix"></a>
### Sparse matrices

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_m`, `_n`, `_mx`, `_nx`, `_my`, `_ny` | Row/column counts; in element access, `_m`, `_n` specify row and column indices. |
| `_v` | Value to store in a sparse-matrix element. |
| `_x`, `_y`, `_z`, `_A` | Selected operation’s matrices/vectors: `_z` is the binary matrix-operation result, `_y` the matrix–vector product output. |

- [`audio\dsp\smatrixb_clear`](../../docs/core_catalog/bindings/audio.lm2#L31156)

  Zero all elements and retain allocated memory

  **Call shape [`smatrixb_clear`](../../docs/core_catalog/bindings/audio.lm2#L31156):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixb_clear(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [smatrix.proto.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-257)

  Source: [liquid.h:8628](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8628) · [liquid.h:8699](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8699)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e7c5a778653cc24c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: smatrixb_clear](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8699)

- [`audio\dsp\smatrixb_create`](../../docs/core_catalog/bindings/audio.lm2#L32879)

  Create \(M \times N\) sparse matrix, initialized with zeros

  **Call shape [`smatrixb_create`](../../docs/core_catalog/bindings/audio.lm2#L32879):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixb_create(input__m input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [smatrix.proto.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-70)

  Source: [liquid.h:8597](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8597) · [liquid.h:8699](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8699)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0182e72f5048510c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: smatrixb_create](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8699)

- [`audio\dsp\smatrixb_create_array`](../../docs/core_catalog/bindings/audio.lm2#L23333)

  Create \(M \times N\) sparse matrix, initialized on array

  **Call shape [`smatrixb_create_array`](../../docs/core_catalog/bindings/audio.lm2#L23333):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixb_create_array(input__x input__m input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [smatrix.proto.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-115)

  Source: [liquid.h:8603](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8603) · [liquid.h:8699](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8699)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b3c588ae3cb6d786).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: smatrixb_create_array](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8699)

- [`audio\dsp\smatrixb_delete`](../../docs/core_catalog/bindings/audio.lm2#L24466)

  Delete an element at index, freeing memory

  **Call shape [`smatrixb_delete`](../../docs/core_catalog/bindings/audio.lm2#L24466):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixb_delete(input__q input__m input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [smatrix.proto.c:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-364)

  Source: [liquid.h:8652](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8652) · [liquid.h:8699](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8699)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a7daf54773f282a7).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: smatrixb_delete](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8699)

- [`audio\dsp\smatrixb_destroy`](../../docs/core_catalog/bindings/audio.lm2#L31162)

  Destroy object, freeing all internal memory

  **Call shape [`smatrixb_destroy`](../../docs/core_catalog/bindings/audio.lm2#L31162):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixb_destroy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [smatrix.proto.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-137)

  Source: [liquid.h:8611](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8611) · [liquid.h:8699](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8699)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ab26e166cb604331).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: smatrixb_destroy](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8699)

- [`audio\dsp\smatrixb_eye`](../../docs/core_catalog/bindings/audio.lm2#L31169)

  Initialize to identity matrix; set all diagonal elements to 1, all others to 0. This is done with both square and non-square matrices.

  **Call shape [`smatrixb_eye`](../../docs/core_catalog/bindings/audio.lm2#L31169):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixb_eye(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [smatrix.proto.c:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-463)

  Source: [liquid.h:8679](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8679) · [liquid.h:8699](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8699)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4b12f6bc836f4773).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: smatrixb_eye](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8699)

- [`audio\dsp\smatrixb_get`](../../docs/core_catalog/bindings/audio.lm2#L24488)

  Get the value from matrix at specified row and column

  **Call shape [`smatrixb_get`](../../docs/core_catalog/bindings/audio.lm2#L24488):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixb_get(input__q input__m input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [smatrix.proto.c:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-444)

  Source: [liquid.h:8671](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8671) · [liquid.h:8699](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8699)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_82124228f6ad1c45).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: smatrixb_get](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8699)

- [`audio\dsp\smatrixb_insert`](../../docs/core_catalog/bindings/audio.lm2#L24505)

  Insert an element at index, allocating memory as necessary

  **Call shape [`smatrixb_insert`](../../docs/core_catalog/bindings/audio.lm2#L24505):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixb_insert(input__q input__m input__n input__v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [smatrix.proto.c:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-311)

  Source: [liquid.h:8642](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8642) · [liquid.h:8699](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8699)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_510fd53c524602a4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: smatrixb_insert](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8699)

- [`audio\dsp\smatrixb_isset`](../../docs/core_catalog/bindings/audio.lm2#L24474)

  Determine if value has been set (allocated memory)

  **Call shape [`smatrixb_isset`](../../docs/core_catalog/bindings/audio.lm2#L24474):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixb_isset(input__q input__m input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [smatrix.proto.c:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-292)

  Source: [liquid.h:8634](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8634) · [liquid.h:8699](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8699)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ba5a95e1b2e6b514).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: smatrixb_isset](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8699)

- [`audio\dsp\smatrixb_mul`](../../docs/core_catalog/bindings/audio.lm2#L31201)

  Multiply two sparse matrices, \( \vec{Z} = \vec{X} \vec{Y} \)

  **Call shape [`smatrixb_mul`](../../docs/core_catalog/bindings/audio.lm2#L31201):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixb_mul(input__x input__y input__z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [smatrix.proto.c:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-477)

  Source: [liquid.h:8683](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8683) · [liquid.h:8699](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8699)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e319bc16af95a957).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: smatrixb_mul](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8699)

- [`audio\dsp\smatrixb_mulf`](../../docs/core_catalog/bindings/audio.lm2#L24421)

  smatrix cross methods

  **Call shape [`smatrixb_mulf`](../../docs/core_catalog/bindings/audio.lm2#L24421):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixb_mulf(input__A input__x input__mx input__nx input__y input__my input__ny)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [smatrixb.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrixb.c&lang=en#line-59)

  Source: [smatrixb.c:51](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/matrix/src/smatrixb.c#L51) · [liquid.h:8703](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8703)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e83531e0e63cdff3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: smatrixb_mulf](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8711)

- [`audio\dsp\smatrixb_print`](../../docs/core_catalog/bindings/audio.lm2#L31175)

  Print sparse matrix in compact form to stdout

  **Call shape [`smatrixb_print`](../../docs/core_catalog/bindings/audio.lm2#L31175):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixb_print(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [smatrix.proto.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-164)

  Source: [liquid.h:8614](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8614) · [liquid.h:8699](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8699)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_bb6bcc2ab788476a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: smatrixb_print](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8699)

- [`audio\dsp\smatrixb_reset`](../../docs/core_catalog/bindings/audio.lm2#L31187)

  Zero all elements and clear memory

  **Call shape [`smatrixb_reset`](../../docs/core_catalog/bindings/audio.lm2#L31187):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixb_reset(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [smatrix.proto.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-279)

  Source: [liquid.h:8631](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8631) · [liquid.h:8699](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8699)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e426dfb98f9d626d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: smatrixb_reset](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8699)

- [`audio\dsp\smatrixb_set`](../../docs/core_catalog/bindings/audio.lm2#L24514)

  Set the value in matrix at specified row and column, allocating memory if needed

  **Call shape [`smatrixb_set`](../../docs/core_catalog/bindings/audio.lm2#L24514):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixb_set(input__q input__m input__n input__v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [smatrix.proto.c:414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-414)

  Source: [liquid.h:8660](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8660) · [liquid.h:8699](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8699)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_80f1fb90bff5e4e6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: smatrixb_set](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8699)

- [`audio\dsp\smatrixb_size`](../../docs/core_catalog/bindings/audio.lm2#L24451)

  Get size of sparse matrix (number of rows and columns)

  **Call shape [`smatrixb_size`](../../docs/core_catalog/bindings/audio.lm2#L24451):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixb_size(input__q input__m input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [smatrix.proto.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-247)

  Source: [liquid.h:8620](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8620) · [liquid.h:8699](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8699)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a2a8b7d1bfef5641).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: smatrixb_size](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8699)

- [`audio\dsp\smatrixb_vmul`](../../docs/core_catalog/bindings/audio.lm2#L24436)

  Multiply sparse matrix by vector

  **Call shape [`smatrixb_vmul`](../../docs/core_catalog/bindings/audio.lm2#L24436):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixb_vmul(input__q input__x input__y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [smatrix.proto.c:551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-551)

  Source: [liquid.h:8691](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8691) · [liquid.h:8699](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8699)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ca61a76027ce187a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: smatrixb_vmul](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8699)

- [`audio\dsp\smatrixb_vmulf`](../../docs/core_catalog/bindings/audio.lm2#L24398)

  multiply sparse binary matrix by floating-point vector

  **Call shape [`smatrixb_vmulf`](../../docs/core_catalog/bindings/audio.lm2#L24398):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixb_vmulf(input__q input__x input__y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [smatrixb.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrixb.c&lang=en#line-96)

  Source: [smatrixb.c:92](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/src/matrix/src/smatrixb.c#L92) · [liquid.h:8719](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8719)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_753999ae9ac5ecaf).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: smatrixb_vmulf](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8723)

- [`audio\dsp\smatrixf_clear`](../../docs/core_catalog/bindings/audio.lm2#L31222)

  Zero all elements and retain allocated memory

  **Call shape [`smatrixf_clear`](../../docs/core_catalog/bindings/audio.lm2#L31222):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixf_clear(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [smatrix.proto.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-257)

  Source: [liquid.h:8628](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8628) · [liquid.h:8700](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8700)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_dcb1cc4f78a4782c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: smatrixf_clear](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8700)

- [`audio\dsp\smatrixf_create`](../../docs/core_catalog/bindings/audio.lm2#L32891)

  Create \(M \times N\) sparse matrix, initialized with zeros

  **Call shape [`smatrixf_create`](../../docs/core_catalog/bindings/audio.lm2#L32891):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixf_create(input__m input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [smatrix.proto.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-70)

  Source: [liquid.h:8597](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8597) · [liquid.h:8700](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8700)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f0761970ee4e2413).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: smatrixf_create](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8700)

- [`audio\dsp\smatrixf_create_array`](../../docs/core_catalog/bindings/audio.lm2#L21043)

  Create \(M \times N\) sparse matrix, initialized on array

  **Call shape [`smatrixf_create_array`](../../docs/core_catalog/bindings/audio.lm2#L21043):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixf_create_array(input__x input__m input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [smatrix.proto.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-115)

  Source: [liquid.h:8603](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8603) · [liquid.h:8700](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8700)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e16a7d29b2a01ee4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: smatrixf_create_array](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8700)

- [`audio\dsp\smatrixf_delete`](../../docs/core_catalog/bindings/audio.lm2#L24573)

  Delete an element at index, freeing memory

  **Call shape [`smatrixf_delete`](../../docs/core_catalog/bindings/audio.lm2#L24573):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixf_delete(input__q input__m input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [smatrix.proto.c:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-364)

  Source: [liquid.h:8652](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8652) · [liquid.h:8700](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8700)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6c5ecd1e6d156e0b).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: smatrixf_delete](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8700)

- [`audio\dsp\smatrixf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L31228)

  Destroy object, freeing all internal memory

  **Call shape [`smatrixf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L31228):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixf_destroy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [smatrix.proto.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-137)

  Source: [liquid.h:8611](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8611) · [liquid.h:8700](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8700)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_86ad3355cc3c36e6).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: smatrixf_destroy](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8700)

- [`audio\dsp\smatrixf_eye`](../../docs/core_catalog/bindings/audio.lm2#L31235)

  Initialize to identity matrix; set all diagonal elements to 1, all others to 0. This is done with both square and non-square matrices.

  **Call shape [`smatrixf_eye`](../../docs/core_catalog/bindings/audio.lm2#L31235):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixf_eye(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [smatrix.proto.c:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-463)

  Source: [liquid.h:8679](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8679) · [liquid.h:8700](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8700)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_644190645869b92f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: smatrixf_eye](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8700)

- [`audio\dsp\smatrixf_get`](../../docs/core_catalog/bindings/audio.lm2#L24559)

  Get the value from matrix at specified row and column

  **Call shape [`smatrixf_get`](../../docs/core_catalog/bindings/audio.lm2#L24559):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixf_get(input__q input__m input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [smatrix.proto.c:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-444)

  Source: [liquid.h:8671](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8671) · [liquid.h:8700](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8700)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a4ef8b11d5030aca).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: smatrixf_get](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8700)

- [`audio\dsp\smatrixf_insert`](../../docs/core_catalog/bindings/audio.lm2#L24598)

  Insert an element at index, allocating memory as necessary

  **Call shape [`smatrixf_insert`](../../docs/core_catalog/bindings/audio.lm2#L24598):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixf_insert(input__q input__m input__n input__v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [smatrix.proto.c:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-311)

  Source: [liquid.h:8642](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8642) · [liquid.h:8700](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8700)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cff0817c1690102e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: smatrixf_insert](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8700)

- [`audio\dsp\smatrixf_isset`](../../docs/core_catalog/bindings/audio.lm2#L24581)

  Determine if value has been set (allocated memory)

  **Call shape [`smatrixf_isset`](../../docs/core_catalog/bindings/audio.lm2#L24581):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixf_isset(input__q input__m input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [smatrix.proto.c:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-292)

  Source: [liquid.h:8634](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8634) · [liquid.h:8700](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8700)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_da91c52dcc479ff2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: smatrixf_isset](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8700)

- [`audio\dsp\smatrixf_mul`](../../docs/core_catalog/bindings/audio.lm2#L31267)

  Multiply two sparse matrices, \( \vec{Z} = \vec{X} \vec{Y} \)

  **Call shape [`smatrixf_mul`](../../docs/core_catalog/bindings/audio.lm2#L31267):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixf_mul(input__x input__y input__z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [smatrix.proto.c:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-477)

  Source: [liquid.h:8683](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8683) · [liquid.h:8700](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8700)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5beb434ac33243f9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: smatrixf_mul](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8700)

- [`audio\dsp\smatrixf_print`](../../docs/core_catalog/bindings/audio.lm2#L31241)

  Print sparse matrix in compact form to stdout

  **Call shape [`smatrixf_print`](../../docs/core_catalog/bindings/audio.lm2#L31241):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixf_print(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [smatrix.proto.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-164)

  Source: [liquid.h:8614](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8614) · [liquid.h:8700](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8700)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6eb3f640b5efda54).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: smatrixf_print](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8700)

- [`audio\dsp\smatrixf_reset`](../../docs/core_catalog/bindings/audio.lm2#L31253)

  Zero all elements and clear memory

  **Call shape [`smatrixf_reset`](../../docs/core_catalog/bindings/audio.lm2#L31253):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixf_reset(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [smatrix.proto.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-279)

  Source: [liquid.h:8631](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8631) · [liquid.h:8700](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8700)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_eb0a4772bd381253).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: smatrixf_reset](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8700)

- [`audio\dsp\smatrixf_set`](../../docs/core_catalog/bindings/audio.lm2#L24607)

  Set the value in matrix at specified row and column, allocating memory if needed

  **Call shape [`smatrixf_set`](../../docs/core_catalog/bindings/audio.lm2#L24607):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixf_set(input__q input__m input__n input__v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [smatrix.proto.c:414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-414)

  Source: [liquid.h:8660](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8660) · [liquid.h:8700](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8700)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3251d28d68f9f2a6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: smatrixf_set](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8700)

- [`audio\dsp\smatrixf_size`](../../docs/core_catalog/bindings/audio.lm2#L24544)

  Get size of sparse matrix (number of rows and columns)

  **Call shape [`smatrixf_size`](../../docs/core_catalog/bindings/audio.lm2#L24544):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixf_size(input__q input__m input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [smatrix.proto.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-247)

  Source: [liquid.h:8620](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8620) · [liquid.h:8700](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8700)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_59834059c01a684d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: smatrixf_size](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8700)

- [`audio\dsp\smatrixf_vmul`](../../docs/core_catalog/bindings/audio.lm2#L24529)

  Multiply sparse matrix by vector

  **Call shape [`smatrixf_vmul`](../../docs/core_catalog/bindings/audio.lm2#L24529):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixf_vmul(input__q input__x input__y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [smatrix.proto.c:551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-551)

  Source: [liquid.h:8691](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8691) · [liquid.h:8700](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8700)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4e5f89fc45fc3e7f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: smatrixf_vmul](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8700)

- [`audio\dsp\smatrixi_clear`](../../docs/core_catalog/bindings/audio.lm2#L31288)

  Zero all elements and retain allocated memory

  **Call shape [`smatrixi_clear`](../../docs/core_catalog/bindings/audio.lm2#L31288):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixi_clear(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [smatrix.proto.c:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-257)

  Source: [liquid.h:8628](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8628) · [liquid.h:8701](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8701)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e69ba1d94ab516d7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: smatrixi_clear](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8701)

- [`audio\dsp\smatrixi_create`](../../docs/core_catalog/bindings/audio.lm2#L32903)

  Create \(M \times N\) sparse matrix, initialized with zeros

  **Call shape [`smatrixi_create`](../../docs/core_catalog/bindings/audio.lm2#L32903):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixi_create(input__m input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [smatrix.proto.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-70)

  Source: [liquid.h:8597](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8597) · [liquid.h:8701](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8701)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fd0cd7c49521cf0e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: smatrixi_create](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8701)

- [`audio\dsp\smatrixi_create_array`](../../docs/core_catalog/bindings/audio.lm2#L23102)

  Create \(M \times N\) sparse matrix, initialized on array

  **Call shape [`smatrixi_create_array`](../../docs/core_catalog/bindings/audio.lm2#L23102):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixi_create_array(input__x input__m input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [smatrix.proto.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-115)

  Source: [liquid.h:8603](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8603) · [liquid.h:8701](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8701)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3ca74b94f7684e58).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: smatrixi_create_array](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8701)

- [`audio\dsp\smatrixi_delete`](../../docs/core_catalog/bindings/audio.lm2#L24652)

  Delete an element at index, freeing memory

  **Call shape [`smatrixi_delete`](../../docs/core_catalog/bindings/audio.lm2#L24652):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixi_delete(input__q input__m input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [smatrix.proto.c:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-364)

  Source: [liquid.h:8652](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8652) · [liquid.h:8701](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8701)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6b3d96e2feae023c).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: smatrixi_delete](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8701)

- [`audio\dsp\smatrixi_destroy`](../../docs/core_catalog/bindings/audio.lm2#L31294)

  Destroy object, freeing all internal memory

  **Call shape [`smatrixi_destroy`](../../docs/core_catalog/bindings/audio.lm2#L31294):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixi_destroy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [smatrix.proto.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-137)

  Source: [liquid.h:8611](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8611) · [liquid.h:8701](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8701)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7d67baeb7ff6b684).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: smatrixi_destroy](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8701)

- [`audio\dsp\smatrixi_eye`](../../docs/core_catalog/bindings/audio.lm2#L31301)

  Initialize to identity matrix; set all diagonal elements to 1, all others to 0. This is done with both square and non-square matrices.

  **Call shape [`smatrixi_eye`](../../docs/core_catalog/bindings/audio.lm2#L31301):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixi_eye(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [smatrix.proto.c:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-463)

  Source: [liquid.h:8679](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8679) · [liquid.h:8701](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8701)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_4082ed9d59270220).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: smatrixi_eye](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8701)

- [`audio\dsp\smatrixi_get`](../../docs/core_catalog/bindings/audio.lm2#L24674)

  Get the value from matrix at specified row and column

  **Call shape [`smatrixi_get`](../../docs/core_catalog/bindings/audio.lm2#L24674):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixi_get(input__q input__m input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [smatrix.proto.c:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-444)

  Source: [liquid.h:8671](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8671) · [liquid.h:8701](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8701)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_99ceefbb75ec262c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: smatrixi_get](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8701)

- [`audio\dsp\smatrixi_insert`](../../docs/core_catalog/bindings/audio.lm2#L24691)

  Insert an element at index, allocating memory as necessary

  **Call shape [`smatrixi_insert`](../../docs/core_catalog/bindings/audio.lm2#L24691):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixi_insert(input__q input__m input__n input__v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [smatrix.proto.c:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-311)

  Source: [liquid.h:8642](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8642) · [liquid.h:8701](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8701)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_30f725042406ed90).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: smatrixi_insert](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8701)

- [`audio\dsp\smatrixi_isset`](../../docs/core_catalog/bindings/audio.lm2#L24660)

  Determine if value has been set (allocated memory)

  **Call shape [`smatrixi_isset`](../../docs/core_catalog/bindings/audio.lm2#L24660):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixi_isset(input__q input__m input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [smatrix.proto.c:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-292)

  Source: [liquid.h:8634](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8634) · [liquid.h:8701](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8701)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_12334db9bca0662f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: smatrixi_isset](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8701)

- [`audio\dsp\smatrixi_mul`](../../docs/core_catalog/bindings/audio.lm2#L31333)

  Multiply two sparse matrices, \( \vec{Z} = \vec{X} \vec{Y} \)

  **Call shape [`smatrixi_mul`](../../docs/core_catalog/bindings/audio.lm2#L31333):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixi_mul(input__x input__y input__z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [smatrix.proto.c:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-477)

  Source: [liquid.h:8683](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8683) · [liquid.h:8701](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8701)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3e742b0a9a313458).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: smatrixi_mul](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8701)

- [`audio\dsp\smatrixi_print`](../../docs/core_catalog/bindings/audio.lm2#L31307)

  Print sparse matrix in compact form to stdout

  **Call shape [`smatrixi_print`](../../docs/core_catalog/bindings/audio.lm2#L31307):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixi_print(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [smatrix.proto.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-164)

  Source: [liquid.h:8614](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8614) · [liquid.h:8701](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8701)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ad96efa4344e1347).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: smatrixi_print](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8701)

- [`audio\dsp\smatrixi_reset`](../../docs/core_catalog/bindings/audio.lm2#L31319)

  Zero all elements and clear memory

  **Call shape [`smatrixi_reset`](../../docs/core_catalog/bindings/audio.lm2#L31319):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixi_reset(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [smatrix.proto.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-279)

  Source: [liquid.h:8631](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8631) · [liquid.h:8701](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8701)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2d152273abea0dc6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: smatrixi_reset](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8701)

- [`audio\dsp\smatrixi_set`](../../docs/core_catalog/bindings/audio.lm2#L24700)

  Set the value in matrix at specified row and column, allocating memory if needed

  **Call shape [`smatrixi_set`](../../docs/core_catalog/bindings/audio.lm2#L24700):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixi_set(input__q input__m input__n input__v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [smatrix.proto.c:414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-414)

  Source: [liquid.h:8660](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8660) · [liquid.h:8701](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8701)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_54814f358358cd53).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: smatrixi_set](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8701)

- [`audio\dsp\smatrixi_size`](../../docs/core_catalog/bindings/audio.lm2#L24637)

  Get size of sparse matrix (number of rows and columns)

  **Call shape [`smatrixi_size`](../../docs/core_catalog/bindings/audio.lm2#L24637):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixi_size(input__q input__m input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [smatrix.proto.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-247)

  Source: [liquid.h:8620](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8620) · [liquid.h:8701](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8701)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a9a939ce779f6445).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: smatrixi_size](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8701)

- [`audio\dsp\smatrixi_vmul`](../../docs/core_catalog/bindings/audio.lm2#L24622)

  Multiply sparse matrix by vector

  **Call shape [`smatrixi_vmul`](../../docs/core_catalog/bindings/audio.lm2#L24622):**

  ```lm2
  audio\dsp\liquid_dsp\smatrixi_vmul(input__q input__x input__y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [smatrix.proto.c:551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fliquid_dsp%2Fsrc%2Fmatrix%2Fsrc%2Fsmatrix.proto.c&lang=en#line-551)

  Source: [liquid.h:8691](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8691) · [liquid.h:8701](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8701)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_536fbb851b9804ae).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Digital signal processing](https://en.wikipedia.org/wiki/Digital_signal_processing) · [Repository: liquid_dsp: smatrixi_vmul](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L8701)

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)
