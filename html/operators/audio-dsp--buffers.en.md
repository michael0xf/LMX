# Buffers and delays

Buffers and delays — the liquid-dsp library.

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio\dsp`.

A circular buffer separates stream writes from reads. A sliding window retains recent samples, while a delay line returns them at a specified offset. Object size determines the available history.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| liquid-dsp | [Help](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lm2) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L3835) | Streaming filters, modulation, resampling and signal-processing primitives. |

<a id="purpose-buffers"></a>
## Buffers and delays


<a id="family-dsp-cbuffer"></a>
### Circular buffers

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_max_size`, `_max_read` | Ring capacity and maximum contiguous read length in elements. |
| `_v`, `_n` | Data and element count: write copies them into the ring, read returns a pointer to available elements. |
| `_num_requested`, `_num_read` | Requested element count and actual available output count. |

- [`audio\dsp\cbuffercf_copy`](../../docs/core_catalog/bindings/audio.lm2#L4515)

  Copy object including all internal objects and state

  **Call shape [`cbuffercf_copy`](../../docs/core_catalog/bindings/audio.lm2#L4515):**

  ```lm2
  audio\dsp\liquid_dsp\cbuffercf_copy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:913](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L913) · [liquid.h:984](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L984)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2a6e282033f8c7a1).

- [`audio\dsp\cbuffercf_create`](../../docs/core_catalog/bindings/audio.lm2#L30296)

  Create circular buffer object of a particular maximum storage length

  **Call shape [`cbuffercf_create`](../../docs/core_catalog/bindings/audio.lm2#L30296):**

  ```lm2
  audio\dsp\liquid_dsp\cbuffercf_create(input__max_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:901](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L901) · [liquid.h:984](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L984)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8255bf0861e2800a).

- [`audio\dsp\cbuffercf_create_max`](../../docs/core_catalog/bindings/audio.lm2#L30273)

  Create circular buffer object of a particular maximum storage size and specify the maximum number of elements that can be read at any any given time

  **Call shape [`cbuffercf_create_max`](../../docs/core_catalog/bindings/audio.lm2#L30273):**

  ```lm2
  audio\dsp\liquid_dsp\cbuffercf_create_max(input__max_size input__max_read)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:905](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L905) · [liquid.h:984](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L984)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2b11b1844a8d2030).

- [`audio\dsp\cbuffercf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L4525)

  Destroy cbuffer object, freeing all internal memory

  **Call shape [`cbuffercf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L4525):**

  ```lm2
  audio\dsp\liquid_dsp\cbuffercf_destroy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:916](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L916) · [liquid.h:984](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L984)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_628a8035a81beefe).

- [`audio\dsp\cbuffercf_is_empty`](../../docs/core_catalog/bindings/audio.lm2#L4531)

  Return flag indicating if the buffer is empty or not

  **Call shape [`cbuffercf_is_empty`](../../docs/core_catalog/bindings/audio.lm2#L4531):**

  ```lm2
  audio\dsp\liquid_dsp\cbuffercf_is_empty(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:937](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L937) · [liquid.h:984](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L984)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d0204d5777fb3a45).

- [`audio\dsp\cbuffercf_is_full`](../../docs/core_catalog/bindings/audio.lm2#L4537)

  Return flag indicating if the buffer is full or not

  **Call shape [`cbuffercf_is_full`](../../docs/core_catalog/bindings/audio.lm2#L4537):**

  ```lm2
  audio\dsp\liquid_dsp\cbuffercf_is_full(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:940](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L940) · [liquid.h:984](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L984)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e4e8920738c82012).

- [`audio\dsp\cbuffercf_max_read`](../../docs/core_catalog/bindings/audio.lm2#L4559)

  Get the maximum number of elements you may read at once

  **Call shape [`cbuffercf_max_read`](../../docs/core_catalog/bindings/audio.lm2#L4559):**

  ```lm2
  audio\dsp\liquid_dsp\cbuffercf_max_read(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:931](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L931) · [liquid.h:984](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L984)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1f90305b1aab4716).

- [`audio\dsp\cbuffercf_max_size`](../../docs/core_catalog/bindings/audio.lm2#L4565)

  Get the maximum number of elements the buffer can hold

  **Call shape [`cbuffercf_max_size`](../../docs/core_catalog/bindings/audio.lm2#L4565):**

  ```lm2
  audio\dsp\liquid_dsp\cbuffercf_max_size(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:928](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L928) · [liquid.h:984](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L984)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a67cb9047bf79447).

- [`audio\dsp\cbuffercf_pop`](../../docs/core_catalog/bindings/audio.lm2#L12843)

  Remove and return a single element from the buffer by setting the value of the output sample pointed to by _v

  **Call shape [`cbuffercf_pop`](../../docs/core_catalog/bindings/audio.lm2#L12843):**

  ```lm2
  audio\dsp\liquid_dsp\cbuffercf_pop(input__q input__v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:957](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L957) · [liquid.h:984](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L984)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d77e0cd99c35de6e).

- [`audio\dsp\cbuffercf_print`](../../docs/core_catalog/bindings/audio.lm2#L4543)

  Print cbuffer object properties to stdout

  **Call shape [`cbuffercf_print`](../../docs/core_catalog/bindings/audio.lm2#L4543):**

  ```lm2
  audio\dsp\liquid_dsp\cbuffercf_print(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:919](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L919) · [liquid.h:984](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L984)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_02bbb342ee0afb76).

- [`audio\dsp\cbuffercf_push`](../../docs/core_catalog/bindings/audio.lm2#L12830)

  Write a single sample into the buffer

  **Call shape [`cbuffercf_push`](../../docs/core_catalog/bindings/audio.lm2#L12830):**

  ```lm2
  audio\dsp\liquid_dsp\cbuffercf_push(input__q input__v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:943](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L943) · [liquid.h:984](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L984)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_db2a08d8b75b9abf).

- [`audio\dsp\cbuffercf_read`](../../docs/core_catalog/bindings/audio.lm2#L12889)

  Read buffer contents by returning a pointer to the linearized array; note that the returned pointer is only valid until another operation is performed on the circular buffer object

  **Call shape [`cbuffercf_read`](../../docs/core_catalog/bindings/audio.lm2#L12889):**

  ```lm2
  audio\dsp\liquid_dsp\cbuffercf_read(input__q input__num_requested input__v input__num_read)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:964](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L964) · [liquid.h:984](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L984)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_188dad38f27b212f).

- [`audio\dsp\cbuffercf_release`](../../docs/core_catalog/bindings/audio.lm2#L12871)

  Release _n samples from the buffer

  **Call shape [`cbuffercf_release`](../../docs/core_catalog/bindings/audio.lm2#L12871):**

  ```lm2
  audio\dsp\liquid_dsp\cbuffercf_release(input__q input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:976](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L976) · [liquid.h:984](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L984)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6eec88032bbb1e13).

- [`audio\dsp\cbuffercf_reset`](../../docs/core_catalog/bindings/audio.lm2#L4549)

  Clear internal buffer

  **Call shape [`cbuffercf_reset`](../../docs/core_catalog/bindings/audio.lm2#L4549):**

  ```lm2
  audio\dsp\liquid_dsp\cbuffercf_reset(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:922](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L922) · [liquid.h:984](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L984)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_dcd280480883817f).

- [`audio\dsp\cbuffercf_size`](../../docs/core_catalog/bindings/audio.lm2#L4571)

  Get the number of elements currently in the buffer

  **Call shape [`cbuffercf_size`](../../docs/core_catalog/bindings/audio.lm2#L4571):**

  ```lm2
  audio\dsp\liquid_dsp\cbuffercf_size(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:925](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L925) · [liquid.h:984](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L984)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d3d401664772f1f1).

- [`audio\dsp\cbuffercf_space_available`](../../docs/core_catalog/bindings/audio.lm2#L4577)

  Get the number of available slots (max_size - size)

  **Call shape [`cbuffercf_space_available`](../../docs/core_catalog/bindings/audio.lm2#L4577):**

  ```lm2
  audio\dsp\liquid_dsp\cbuffercf_space_available(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:934](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L934) · [liquid.h:984](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L984)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_379f59a12c49c07f).

- [`audio\dsp\cbuffercf_write`](../../docs/core_catalog/bindings/audio.lm2#L12858)

  Write a block of samples to the buffer

  **Call shape [`cbuffercf_write`](../../docs/core_catalog/bindings/audio.lm2#L12858):**

  ```lm2
  audio\dsp\liquid_dsp\cbuffercf_write(input__q input__v input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:949](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L949) · [liquid.h:984](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L984)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cedeb821ab3a0f84).

- [`audio\dsp\cbufferf_copy`](../../docs/core_catalog/bindings/audio.lm2#L4588)

  Copy object including all internal objects and state

  **Call shape [`cbufferf_copy`](../../docs/core_catalog/bindings/audio.lm2#L4588):**

  ```lm2
  audio\dsp\liquid_dsp\cbufferf_copy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:913](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L913) · [liquid.h:983](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L983)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_90800434b2b57cd5).

- [`audio\dsp\cbufferf_create`](../../docs/core_catalog/bindings/audio.lm2#L30306)

  Create circular buffer object of a particular maximum storage length

  **Call shape [`cbufferf_create`](../../docs/core_catalog/bindings/audio.lm2#L30306):**

  ```lm2
  audio\dsp\liquid_dsp\cbufferf_create(input__max_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:901](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L901) · [liquid.h:983](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L983)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_da09f298810cda04).

- [`audio\dsp\cbufferf_create_max`](../../docs/core_catalog/bindings/audio.lm2#L30286)

  Create circular buffer object of a particular maximum storage size and specify the maximum number of elements that can be read at any any given time

  **Call shape [`cbufferf_create_max`](../../docs/core_catalog/bindings/audio.lm2#L30286):**

  ```lm2
  audio\dsp\liquid_dsp\cbufferf_create_max(input__max_size input__max_read)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:905](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L905) · [liquid.h:983](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L983)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fecbbde441e6261e).

- [`audio\dsp\cbufferf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L4598)

  Destroy cbuffer object, freeing all internal memory

  **Call shape [`cbufferf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L4598):**

  ```lm2
  audio\dsp\liquid_dsp\cbufferf_destroy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:916](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L916) · [liquid.h:983](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L983)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b3fbbe64a1b778b3).

- [`audio\dsp\cbufferf_is_empty`](../../docs/core_catalog/bindings/audio.lm2#L4604)

  Return flag indicating if the buffer is empty or not

  **Call shape [`cbufferf_is_empty`](../../docs/core_catalog/bindings/audio.lm2#L4604):**

  ```lm2
  audio\dsp\liquid_dsp\cbufferf_is_empty(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:937](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L937) · [liquid.h:983](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L983)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f6298fe374db60c0).

- [`audio\dsp\cbufferf_is_full`](../../docs/core_catalog/bindings/audio.lm2#L4610)

  Return flag indicating if the buffer is full or not

  **Call shape [`cbufferf_is_full`](../../docs/core_catalog/bindings/audio.lm2#L4610):**

  ```lm2
  audio\dsp\liquid_dsp\cbufferf_is_full(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:940](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L940) · [liquid.h:983](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L983)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_3610c56140dfc24e).

- [`audio\dsp\cbufferf_max_read`](../../docs/core_catalog/bindings/audio.lm2#L4632)

  Get the maximum number of elements you may read at once

  **Call shape [`cbufferf_max_read`](../../docs/core_catalog/bindings/audio.lm2#L4632):**

  ```lm2
  audio\dsp\liquid_dsp\cbufferf_max_read(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:931](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L931) · [liquid.h:983](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L983)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_120c67f94a4437c6).

- [`audio\dsp\cbufferf_max_size`](../../docs/core_catalog/bindings/audio.lm2#L4638)

  Get the maximum number of elements the buffer can hold

  **Call shape [`cbufferf_max_size`](../../docs/core_catalog/bindings/audio.lm2#L4638):**

  ```lm2
  audio\dsp\liquid_dsp\cbufferf_max_size(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:928](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L928) · [liquid.h:983](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L983)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ad107cc97fcffc2a).

- [`audio\dsp\cbufferf_pop`](../../docs/core_catalog/bindings/audio.lm2#L12915)

  Remove and return a single element from the buffer by setting the value of the output sample pointed to by _v

  **Call shape [`cbufferf_pop`](../../docs/core_catalog/bindings/audio.lm2#L12915):**

  ```lm2
  audio\dsp\liquid_dsp\cbufferf_pop(input__q input__v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:957](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L957) · [liquid.h:983](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L983)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a5299eb97983cc30).

- [`audio\dsp\cbufferf_print`](../../docs/core_catalog/bindings/audio.lm2#L4616)

  Print cbuffer object properties to stdout

  **Call shape [`cbufferf_print`](../../docs/core_catalog/bindings/audio.lm2#L4616):**

  ```lm2
  audio\dsp\liquid_dsp\cbufferf_print(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:919](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L919) · [liquid.h:983](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L983)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8516436bc05db3fa).

- [`audio\dsp\cbufferf_push`](../../docs/core_catalog/bindings/audio.lm2#L12902)

  Write a single sample into the buffer

  **Call shape [`cbufferf_push`](../../docs/core_catalog/bindings/audio.lm2#L12902):**

  ```lm2
  audio\dsp\liquid_dsp\cbufferf_push(input__q input__v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:943](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L943) · [liquid.h:983](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L983)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a3879c0752d35272).

- [`audio\dsp\cbufferf_read`](../../docs/core_catalog/bindings/audio.lm2#L12961)

  Read buffer contents by returning a pointer to the linearized array; note that the returned pointer is only valid until another operation is performed on the circular buffer object

  **Call shape [`cbufferf_read`](../../docs/core_catalog/bindings/audio.lm2#L12961):**

  ```lm2
  audio\dsp\liquid_dsp\cbufferf_read(input__q input__num_requested input__v input__num_read)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:964](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L964) · [liquid.h:983](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L983)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_12e696a17d98cc49).

- [`audio\dsp\cbufferf_release`](../../docs/core_catalog/bindings/audio.lm2#L12943)

  Release _n samples from the buffer

  **Call shape [`cbufferf_release`](../../docs/core_catalog/bindings/audio.lm2#L12943):**

  ```lm2
  audio\dsp\liquid_dsp\cbufferf_release(input__q input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:976](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L976) · [liquid.h:983](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L983)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a239bbd9c2e33e2a).

- [`audio\dsp\cbufferf_reset`](../../docs/core_catalog/bindings/audio.lm2#L4622)

  Clear internal buffer

  **Call shape [`cbufferf_reset`](../../docs/core_catalog/bindings/audio.lm2#L4622):**

  ```lm2
  audio\dsp\liquid_dsp\cbufferf_reset(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:922](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L922) · [liquid.h:983](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L983)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6ddd878fd940f3cb).

- [`audio\dsp\cbufferf_size`](../../docs/core_catalog/bindings/audio.lm2#L4644)

  Get the number of elements currently in the buffer

  **Call shape [`cbufferf_size`](../../docs/core_catalog/bindings/audio.lm2#L4644):**

  ```lm2
  audio\dsp\liquid_dsp\cbufferf_size(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:925](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L925) · [liquid.h:983](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L983)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a17d209e9a48d225).

- [`audio\dsp\cbufferf_space_available`](../../docs/core_catalog/bindings/audio.lm2#L4650)

  Get the number of available slots (max_size - size)

  **Call shape [`cbufferf_space_available`](../../docs/core_catalog/bindings/audio.lm2#L4650):**

  ```lm2
  audio\dsp\liquid_dsp\cbufferf_space_available(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:934](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L934) · [liquid.h:983](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L983)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_ff4bda4d279bdfd9).

- [`audio\dsp\cbufferf_write`](../../docs/core_catalog/bindings/audio.lm2#L12930)

  Write a block of samples to the buffer

  **Call shape [`cbufferf_write`](../../docs/core_catalog/bindings/audio.lm2#L12930):**

  ```lm2
  audio\dsp\liquid_dsp\cbufferf_write(input__q input__v input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:949](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L949) · [liquid.h:983](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L983)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_7ced643a251dc0cb).

<a id="family-dsp-fdelay"></a>
### Fractional delay

| Arguments | Meaning and use |
| --- | --- |
| `_q`, `_q_orig` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_x`, `_y`, `_n` | Input `_x` and output `_y` samples; block forms process `_n` elements. |
| `_nmax`, `_delay`, `_delta` | Maximum delay, selected delay and delay adjustment in samples. |
| `_m`, `_npfb` | Filter semi-length and number of phases used for fractional delay. |

- [`audio\dsp\fdelay_crcf_adjust_delay`](../../docs/core_catalog/bindings/audio.lm2#L14308)

  Adjust the absolute delay in object (number of samples) by _delta, ignoring nominal filter delay

  **Call shape [`fdelay_crcf_adjust_delay`](../../docs/core_catalog/bindings/audio.lm2#L14308):**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_crcf_adjust_delay(input__q input__delta)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3526](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3526) · [liquid.h:3576](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3576)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5ac5b598a81cbfed).

- [`audio\dsp\fdelay_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L5502)

  Copy a delay object including all internal objects and state

  **Call shape [`fdelay_crcf_copy`](../../docs/core_catalog/bindings/audio.lm2#L5502):**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_crcf_copy(input__q_orig)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3505](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3505) · [liquid.h:3576](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3576)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_fab8391c2151bc4d).

- [`audio\dsp\fdelay_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L30537)

  Create a delay object with a maximum offset and filter specification

  **Call shape [`fdelay_crcf_create`](../../docs/core_catalog/bindings/audio.lm2#L30537):**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_crcf_create(input__nmax input__m input__npfb)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3492](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3492) · [liquid.h:3576](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3576)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f51c24385c68574b).

- [`audio\dsp\fdelay_crcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L30561)

  Create a delay object with a maximum offset and default filter parameters (_m = 8, _npfb = 64)

  **Call shape [`fdelay_crcf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L30561):**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_crcf_create_default(input__nmax)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3500](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3500) · [liquid.h:3576](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3576)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c8a6acf20e95ca0f).

- [`audio\dsp\fdelay_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5522)

  Destroy delay object and free all internal memory

  **Call shape [`fdelay_crcf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5522):**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_crcf_destroy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3508](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3508) · [liquid.h:3576](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3576)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f102d26f05bf7e5e).

- [`audio\dsp\fdelay_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L14321)

  Execute vector dot product on the filter's internal buffer and coefficients

  **Call shape [`fdelay_crcf_execute`](../../docs/core_catalog/bindings/audio.lm2#L14321):**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_crcf_execute(input__q input__y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3553](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3553) · [liquid.h:3576](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3576)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_486487877a80f9ff).

- [`audio\dsp\fdelay_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L14354)

  Execute the filter on a block of input samples; in-place operation is permitted (_x and _y may point to the same place in memory)

  **Call shape [`fdelay_crcf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L14354):**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_crcf_execute_block(input__q input__x input__n input__y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3560](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3560) · [liquid.h:3576](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3576)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f951f40d1964f98f).

- [`audio\dsp\fdelay_crcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L5512)

  Get current delay from object (number of samples), ignoring nominal filter delay

  **Call shape [`fdelay_crcf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L5512):**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_crcf_get_delay(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3517](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3517) · [liquid.h:3576](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3576)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f03f1bca5ec48ec5).

- [`audio\dsp\fdelay_crcf_get_m`](../../docs/core_catalog/bindings/audio.lm2#L5544)

  Get nominal filter delay (number of samples)

  **Call shape [`fdelay_crcf_get_m`](../../docs/core_catalog/bindings/audio.lm2#L5544):**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_crcf_get_m(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3533](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3533) · [liquid.h:3576](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3576)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d75c3b8ef9f52252).

- [`audio\dsp\fdelay_crcf_get_nmax`](../../docs/core_catalog/bindings/audio.lm2#L5550)

  Get maximum delay allowable by object (number of samples)

  **Call shape [`fdelay_crcf_get_nmax`](../../docs/core_catalog/bindings/audio.lm2#L5550):**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_crcf_get_nmax(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3530](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3530) · [liquid.h:3576](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3576)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_17b2035bf7e3eba8).

- [`audio\dsp\fdelay_crcf_get_npfb`](../../docs/core_catalog/bindings/audio.lm2#L5556)

  Get number of filters in the polyphase filterbank

  **Call shape [`fdelay_crcf_get_npfb`](../../docs/core_catalog/bindings/audio.lm2#L5556):**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_crcf_get_npfb(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3536](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3536) · [liquid.h:3576](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3576)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d1466dbacfaa85e2).

- [`audio\dsp\fdelay_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L5528)

  Print delay object internals

  **Call shape [`fdelay_crcf_print`](../../docs/core_catalog/bindings/audio.lm2#L5528):**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_crcf_print(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3514](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3514) · [liquid.h:3576](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3576)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b8408300a7dd4c1e).

- [`audio\dsp\fdelay_crcf_push`](../../docs/core_catalog/bindings/audio.lm2#L14283)

  Push sample into filter object's internal buffer

  **Call shape [`fdelay_crcf_push`](../../docs/core_catalog/bindings/audio.lm2#L14283):**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_crcf_push(input__q input__x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3539](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3539) · [liquid.h:3576](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3576)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c63465deb3518544).

- [`audio\dsp\fdelay_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L5534)

  Reset delay object internals

  **Call shape [`fdelay_crcf_reset`](../../docs/core_catalog/bindings/audio.lm2#L5534):**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_crcf_reset(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3511](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3511) · [liquid.h:3576](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3576)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_93bcc30acd3f7630).

- [`audio\dsp\fdelay_crcf_set_delay`](../../docs/core_catalog/bindings/audio.lm2#L14296)

  Set the absolute delay in object (number of samples), ignoring nominal filter delay.

  **Call shape [`fdelay_crcf_set_delay`](../../docs/core_catalog/bindings/audio.lm2#L14296):**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_crcf_set_delay(input__q input__delay)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3521](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3521) · [liquid.h:3576](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3576)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d835e6015a1e17db).

- [`audio\dsp\fdelay_crcf_write`](../../docs/core_catalog/bindings/audio.lm2#L14336)

  Write a block of samples into filter object's internal buffer

  **Call shape [`fdelay_crcf_write`](../../docs/core_catalog/bindings/audio.lm2#L14336):**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_crcf_write(input__q input__x input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3545](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3545) · [liquid.h:3576](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3576)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_def0fe862d65d56f).

- [`audio\dsp\fdelay_rrrf_adjust_delay`](../../docs/core_catalog/bindings/audio.lm2#L14379)

  Adjust the absolute delay in object (number of samples) by _delta, ignoring nominal filter delay

  **Call shape [`fdelay_rrrf_adjust_delay`](../../docs/core_catalog/bindings/audio.lm2#L14379):**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_rrrf_adjust_delay(input__q input__delta)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3526](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3526) · [liquid.h:3571](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3571)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_906e61a0e3127316).

- [`audio\dsp\fdelay_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L5567)

  Copy a delay object including all internal objects and state

  **Call shape [`fdelay_rrrf_copy`](../../docs/core_catalog/bindings/audio.lm2#L5567):**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_rrrf_copy(input__q_orig)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3505](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3505) · [liquid.h:3571](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3571)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1e4f8f5f55d1e8df).

- [`audio\dsp\fdelay_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L30551)

  Create a delay object with a maximum offset and filter specification

  **Call shape [`fdelay_rrrf_create`](../../docs/core_catalog/bindings/audio.lm2#L30551):**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_rrrf_create(input__nmax input__m input__npfb)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3492](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3492) · [liquid.h:3571](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3571)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_38cd6e91c0003ceb).

- [`audio\dsp\fdelay_rrrf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L30571)

  Create a delay object with a maximum offset and default filter parameters (_m = 8, _npfb = 64)

  **Call shape [`fdelay_rrrf_create_default`](../../docs/core_catalog/bindings/audio.lm2#L30571):**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_rrrf_create_default(input__nmax)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3500](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3500) · [liquid.h:3571](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3571)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f0ead471d42df2a3).

- [`audio\dsp\fdelay_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5587)

  Destroy delay object and free all internal memory

  **Call shape [`fdelay_rrrf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L5587):**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_rrrf_destroy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3508](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3508) · [liquid.h:3571](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3571)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_dd4b689030d9c3a3).

- [`audio\dsp\fdelay_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L14404)

  Execute vector dot product on the filter's internal buffer and coefficients

  **Call shape [`fdelay_rrrf_execute`](../../docs/core_catalog/bindings/audio.lm2#L14404):**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_rrrf_execute(input__q input__y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3553](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3553) · [liquid.h:3571](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3571)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_67baa26218bf9e7b).

- [`audio\dsp\fdelay_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L14437)

  Execute the filter on a block of input samples; in-place operation is permitted (_x and _y may point to the same place in memory)

  **Call shape [`fdelay_rrrf_execute_block`](../../docs/core_catalog/bindings/audio.lm2#L14437):**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_rrrf_execute_block(input__q input__x input__n input__y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3560](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3560) · [liquid.h:3571](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3571)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_1f02c330f3d9b44c).

- [`audio\dsp\fdelay_rrrf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L5577)

  Get current delay from object (number of samples), ignoring nominal filter delay

  **Call shape [`fdelay_rrrf_get_delay`](../../docs/core_catalog/bindings/audio.lm2#L5577):**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_rrrf_get_delay(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3517](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3517) · [liquid.h:3571](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3571)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_dfbd77acb62a6490).

- [`audio\dsp\fdelay_rrrf_get_m`](../../docs/core_catalog/bindings/audio.lm2#L5609)

  Get nominal filter delay (number of samples)

  **Call shape [`fdelay_rrrf_get_m`](../../docs/core_catalog/bindings/audio.lm2#L5609):**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_rrrf_get_m(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3533](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3533) · [liquid.h:3571](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3571)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0a1600dbb7f89d14).

- [`audio\dsp\fdelay_rrrf_get_nmax`](../../docs/core_catalog/bindings/audio.lm2#L5615)

  Get maximum delay allowable by object (number of samples)

  **Call shape [`fdelay_rrrf_get_nmax`](../../docs/core_catalog/bindings/audio.lm2#L5615):**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_rrrf_get_nmax(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3530](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3530) · [liquid.h:3571](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3571)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f5d3a19400269ecc).

- [`audio\dsp\fdelay_rrrf_get_npfb`](../../docs/core_catalog/bindings/audio.lm2#L5621)

  Get number of filters in the polyphase filterbank

  **Call shape [`fdelay_rrrf_get_npfb`](../../docs/core_catalog/bindings/audio.lm2#L5621):**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_rrrf_get_npfb(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3536](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3536) · [liquid.h:3571](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3571)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_cb3586be56b16ba8).

- [`audio\dsp\fdelay_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L5593)

  Print delay object internals

  **Call shape [`fdelay_rrrf_print`](../../docs/core_catalog/bindings/audio.lm2#L5593):**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_rrrf_print(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3514](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3514) · [liquid.h:3571](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3571)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_75a9aecb875ebba8).

- [`audio\dsp\fdelay_rrrf_push`](../../docs/core_catalog/bindings/audio.lm2#L14391)

  Push sample into filter object's internal buffer

  **Call shape [`fdelay_rrrf_push`](../../docs/core_catalog/bindings/audio.lm2#L14391):**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_rrrf_push(input__q input__x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3539](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3539) · [liquid.h:3571](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3571)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_2dc2ed487f7690db).

- [`audio\dsp\fdelay_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L5599)

  Reset delay object internals

  **Call shape [`fdelay_rrrf_reset`](../../docs/core_catalog/bindings/audio.lm2#L5599):**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_rrrf_reset(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3511](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3511) · [liquid.h:3571](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3571)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_63900a02301f40f2).

- [`audio\dsp\fdelay_rrrf_set_delay`](../../docs/core_catalog/bindings/audio.lm2#L14367)

  Set the absolute delay in object (number of samples), ignoring nominal filter delay.

  **Call shape [`fdelay_rrrf_set_delay`](../../docs/core_catalog/bindings/audio.lm2#L14367):**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_rrrf_set_delay(input__q input__delay)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3521](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3521) · [liquid.h:3571](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3571)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_b9aa3603e2c5e677).

- [`audio\dsp\fdelay_rrrf_write`](../../docs/core_catalog/bindings/audio.lm2#L14419)

  Write a block of samples into filter object's internal buffer

  **Call shape [`fdelay_rrrf_write`](../../docs/core_catalog/bindings/audio.lm2#L14419):**

  ```lm2
  audio\dsp\liquid_dsp\fdelay_rrrf_write(input__q input__x input__n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:3545](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3545) · [liquid.h:3571](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L3571)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_019149f6a123761f).

<a id="family-dsp-wdelay"></a>
### Delay lines

| Arguments | Meaning and use |
| --- | --- |
| `_q` | Processing object with current settings and history; `copy` takes the original object, `reset` resets its state. |
| `_delay` | Delay measured in samples. |
| `_v` | Sample to append or destination for the delayed sample. |

- [`audio\dsp\wdelaycf_copy`](../../docs/core_catalog/bindings/audio.lm2#L11286)

  Copy object including all internal objects and state

  **Call shape [`wdelaycf_copy`](../../docs/core_catalog/bindings/audio.lm2#L11286):**

  ```lm2
  audio\dsp\liquid_dsp\wdelaycf_copy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:1100](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1100) · [liquid.h:1134](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1134)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f7aa33eba06c1ebc).

- [`audio\dsp\wdelaycf_create`](../../docs/core_catalog/bindings/audio.lm2#L29881)

  Create delay buffer object with a particular number of samples of delay

  **Call shape [`wdelaycf_create`](../../docs/core_catalog/bindings/audio.lm2#L29881):**

  ```lm2
  audio\dsp\liquid_dsp\wdelaycf_create(input__delay)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:1095](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1095) · [liquid.h:1134](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1134)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a1c8cf3e32738713).

- [`audio\dsp\wdelaycf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L11296)

  Destroy delay buffer object, freeing internal memory

  **Call shape [`wdelaycf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L11296):**

  ```lm2
  audio\dsp\liquid_dsp\wdelaycf_destroy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:1110](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1110) · [liquid.h:1134](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1134)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_24b9f6abbff6764d).

- [`audio\dsp\wdelaycf_print`](../../docs/core_catalog/bindings/audio.lm2#L11302)

  Print delay buffer object's state to stdout

  **Call shape [`wdelaycf_print`](../../docs/core_catalog/bindings/audio.lm2#L11302):**

  ```lm2
  audio\dsp\liquid_dsp\wdelaycf_print(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:1113](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1113) · [liquid.h:1134](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1134)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_e83d650f9bba56c9).

- [`audio\dsp\wdelaycf_push`](../../docs/core_catalog/bindings/audio.lm2#L22476)

  Push new sample into delay buffer object

  **Call shape [`wdelaycf_push`](../../docs/core_catalog/bindings/audio.lm2#L22476):**

  ```lm2
  audio\dsp\liquid_dsp\wdelaycf_push(input__q input__v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:1126](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1126) · [liquid.h:1134](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1134)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_685cc2201c76eb31).

- [`audio\dsp\wdelaycf_read`](../../docs/core_catalog/bindings/audio.lm2#L22489)

  Read delayed sample at the head of the buffer and store it to the output pointer

  **Call shape [`wdelaycf_read`](../../docs/core_catalog/bindings/audio.lm2#L22489):**

  ```lm2
  audio\dsp\liquid_dsp\wdelaycf_read(input__q input__v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:1119](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1119) · [liquid.h:1134](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1134)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_40a656aca3639013).

- [`audio\dsp\wdelaycf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L22502)

  Re-create delay buffer object, adjusting the delay size, preserving the internal state of the object

  **Call shape [`wdelaycf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L22502):**

  ```lm2
  audio\dsp\liquid_dsp\wdelaycf_recreate(input__q input__delay)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:1103](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1103) · [liquid.h:1134](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1134)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_f92b5f2df3e96359).

- [`audio\dsp\wdelaycf_reset`](../../docs/core_catalog/bindings/audio.lm2#L11308)

  Reset object's internal state

  **Call shape [`wdelaycf_reset`](../../docs/core_catalog/bindings/audio.lm2#L11308):**

  ```lm2
  audio\dsp\liquid_dsp\wdelaycf_reset(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:1116](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1116) · [liquid.h:1134](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1134)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_d5f158aa41e2e271).

- [`audio\dsp\wdelayf_copy`](../../docs/core_catalog/bindings/audio.lm2#L11319)

  Copy object including all internal objects and state

  **Call shape [`wdelayf_copy`](../../docs/core_catalog/bindings/audio.lm2#L11319):**

  ```lm2
  audio\dsp\liquid_dsp\wdelayf_copy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:1100](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1100) · [liquid.h:1133](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1133)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c22740442f4b9d11).

- [`audio\dsp\wdelayf_create`](../../docs/core_catalog/bindings/audio.lm2#L29891)

  Create delay buffer object with a particular number of samples of delay

  **Call shape [`wdelayf_create`](../../docs/core_catalog/bindings/audio.lm2#L29891):**

  ```lm2
  audio\dsp\liquid_dsp\wdelayf_create(input__delay)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:1095](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1095) · [liquid.h:1133](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1133)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_c8ed0d0658420081).

- [`audio\dsp\wdelayf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L11329)

  Destroy delay buffer object, freeing internal memory

  **Call shape [`wdelayf_destroy`](../../docs/core_catalog/bindings/audio.lm2#L11329):**

  ```lm2
  audio\dsp\liquid_dsp\wdelayf_destroy(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:1110](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1110) · [liquid.h:1133](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1133)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_6367d750c983815d).

- [`audio\dsp\wdelayf_print`](../../docs/core_catalog/bindings/audio.lm2#L11335)

  Print delay buffer object's state to stdout

  **Call shape [`wdelayf_print`](../../docs/core_catalog/bindings/audio.lm2#L11335):**

  ```lm2
  audio\dsp\liquid_dsp\wdelayf_print(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:1113](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1113) · [liquid.h:1133](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1133)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_5cdff32b94457a17).

- [`audio\dsp\wdelayf_push`](../../docs/core_catalog/bindings/audio.lm2#L22515)

  Push new sample into delay buffer object

  **Call shape [`wdelayf_push`](../../docs/core_catalog/bindings/audio.lm2#L22515):**

  ```lm2
  audio\dsp\liquid_dsp\wdelayf_push(input__q input__v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:1126](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1126) · [liquid.h:1133](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1133)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_0054c82a72042ecc).

- [`audio\dsp\wdelayf_read`](../../docs/core_catalog/bindings/audio.lm2#L22528)

  Read delayed sample at the head of the buffer and store it to the output pointer

  **Call shape [`wdelayf_read`](../../docs/core_catalog/bindings/audio.lm2#L22528):**

  ```lm2
  audio\dsp\liquid_dsp\wdelayf_read(input__q input__v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:1119](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1119) · [liquid.h:1133](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1133)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_8ba5fcd6ffc256c3).

- [`audio\dsp\wdelayf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L22541)

  Re-create delay buffer object, adjusting the delay size, preserving the internal state of the object

  **Call shape [`wdelayf_recreate`](../../docs/core_catalog/bindings/audio.lm2#L22541):**

  ```lm2
  audio\dsp\liquid_dsp\wdelayf_recreate(input__q input__delay)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:1103](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1103) · [liquid.h:1133](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1133)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_a268efebe1e21128).

- [`audio\dsp\wdelayf_reset`](../../docs/core_catalog/bindings/audio.lm2#L11341)

  Reset object's internal state

  **Call shape [`wdelayf_reset`](../../docs/core_catalog/bindings/audio.lm2#L11341):**

  ```lm2
  audio\dsp\liquid_dsp\wdelayf_reset(input__q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [liquid.h:1116](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1116) · [liquid.h:1133](https://github.com/jgaeddert/liquid-dsp/blob/10041f70cebbe3b97887e75bb41e48b73dda1b23/include/liquid.h#L1133)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#method-capi_04346e2153b38eba).

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)
