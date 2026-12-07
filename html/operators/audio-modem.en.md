# Data over audio

Data over audio — the Quiet library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio\modem`.

An audio modem carries byte frames as sound. A profile specifies modulation and coding parameters; the encoder accepts bytes and emits samples, while the decoder accepts samples and emits recovered frames. Both objects retain state between blocks.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Quiet | [Help](../../docs/core_catalog/bindings/acoustic_quiet.help.lm2) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L50257) | Encode and decode data frames as audio samples using configurable modem profiles. |

## Contents

- [Signal generation and transmission](#purpose-transmit)
- [Signal reception and decoding](#purpose-receive)
- [Frames, synchronization and errors](#purpose-framing)
- [Modem contexts and options](#purpose-configuration)

<a id="purpose-transmit"></a>
## Signal generation and transmission

Payload size and profile parameters define the frame. Supply data to the encoder, then retrieve the generated audio samples.

| Arguments | Meaning and use |
| --- | --- |
| `e`, `m`, `r`, `opt` | Encoder, modulator or ring buffer and transmission-profile settings. |
| `src`, `src_len`, `dst`, `dest_len`, `buf`, `len`, `requested_length` | Payload byte buffers and their sizes/capacities; send submits bytes to the encoder. |
| `symbols`, `symbol_len`, `samples`, `sample_len` | Modulation symbols, audio samples and their respective array sizes. |
| `sample_rate` | Audio sample rate in Hz. |
| `sec`, `nano` | Wait timeout: seconds and nanoseconds. |

- [`audio\modem\constrained_write`](../../docs/core_catalog/bindings/audio.lm2#L50984)

  **Call shape [`constrained_write`](../../docs/core_catalog/bindings/audio.lm2#L50984):**

  ```lm2
  audio\modem\quiet\constrained_write(input_src input_src_len input_dst input_dest_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [common.h:39](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/common.h#L39)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_9a2d321a9ed965e3).

- [`audio\modem\demodulator_create`](../../docs/core_catalog/bindings/audio.lm2#L50340)

  **Call shape [`demodulator_create`](../../docs/core_catalog/bindings/audio.lm2#L50340):**

  ```lm2
  audio\modem\quiet\demodulator_create(input_opt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [demodulator.h:5](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/demodulator.h#L5)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_fd889c1c40dec4e1).

- [`audio\modem\demodulator_destroy`](../../docs/core_catalog/bindings/audio.lm2#L51003)

  **Call shape [`demodulator_destroy`](../../docs/core_catalog/bindings/audio.lm2#L51003):**

  ```lm2
  audio\modem\quiet\demodulator_destroy(input_d)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [demodulator.h:9](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/demodulator.h#L9)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_3c31c1e8402d1976).

- [`audio\modem\demodulator_flush`](../../docs/core_catalog/bindings/audio.lm2#L50631)

  **Call shape [`demodulator_flush`](../../docs/core_catalog/bindings/audio.lm2#L50631):**

  ```lm2
  audio\modem\quiet\demodulator_flush(input_d input_symbols)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [demodulator.h:8](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/demodulator.h#L8)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_3c19bf963eba24b6).

- [`audio\modem\demodulator_flush_symbol_len`](../../docs/core_catalog/bindings/audio.lm2#L50330)

  **Call shape [`demodulator_flush_symbol_len`](../../docs/core_catalog/bindings/audio.lm2#L50330):**

  ```lm2
  audio\modem\quiet\demodulator_flush_symbol_len(input_d)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [demodulator.h:10](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/demodulator.h#L10)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_dacde40c894fc75f).

- [`audio\modem\demodulator_recv`](../../docs/core_catalog/bindings/audio.lm2#L50647)

  **Call shape [`demodulator_recv`](../../docs/core_catalog/bindings/audio.lm2#L50647):**

  ```lm2
  audio\modem\quiet\demodulator_recv(input_d input_samples input_sample_len input_symbols)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [demodulator.h:6](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/demodulator.h#L6)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_9eef1bfd920a1ec3).

- [`audio\modem\encoder_fillsymbols`](../../docs/core_catalog/bindings/audio.lm2#L50659)

  **Call shape [`encoder_fillsymbols`](../../docs/core_catalog/bindings/audio.lm2#L50659):**

  ```lm2
  audio\modem\quiet\encoder_fillsymbols(input_e input_requested_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [encoder.h:56](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/encoder.h#L56)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_315b95c4a19a7db9).

- [`audio\modem\encoder_is_assembled`](../../docs/core_catalog/bindings/audio.lm2#L51013)

  **Call shape [`encoder_is_assembled`](../../docs/core_catalog/bindings/audio.lm2#L51013):**

  ```lm2
  audio\modem\quiet\encoder_is_assembled(input_e)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [encoder.h:55](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/encoder.h#L55)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_c67cceae77bb1d7a).

- [`audio\modem\encoder_modem_create`](../../docs/core_catalog/bindings/audio.lm2#L50455)

  **Call shape [`encoder_modem_create`](../../docs/core_catalog/bindings/audio.lm2#L50455):**

  ```lm2
  audio\modem\quiet\encoder_modem_create(input_opt input_e)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [encoder.h:54](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/encoder.h#L54)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_4e27ed8befbe9208).

- [`audio\modem\encoder_ofdm_create`](../../docs/core_catalog/bindings/audio.lm2#L50461)

  **Call shape [`encoder_ofdm_create`](../../docs/core_catalog/bindings/audio.lm2#L50461):**

  ```lm2
  audio\modem\quiet\encoder_ofdm_create(input_opt input_e)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [encoder.h:53](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/encoder.h#L53)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_d1ba5239c587908a).

- [`audio\modem\modulator_create`](../../docs/core_catalog/bindings/audio.lm2#L50350)

  **Call shape [`modulator_create`](../../docs/core_catalog/bindings/audio.lm2#L50350):**

  ```lm2
  audio\modem\quiet\modulator_create(input_opt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [modulator.h:3](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/modulator.h#L3)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_7048fe1bb98890e1).

- [`audio\modem\modulator_destroy`](../../docs/core_catalog/bindings/audio.lm2#L51031)

  **Call shape [`modulator_destroy`](../../docs/core_catalog/bindings/audio.lm2#L51031):**

  ```lm2
  audio\modem\quiet\modulator_destroy(input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [modulator.h:14](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/modulator.h#L14)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_1ff71332100634c9).

- [`audio\modem\modulator_emit`](../../docs/core_catalog/bindings/audio.lm2#L50677)

  modulator_emit assumes that samples is large enough to store symbol_len * samples_per_symbol samples returns number of samples written to *samples

  **Call shape [`modulator_emit`](../../docs/core_catalog/bindings/audio.lm2#L50677):**

  ```lm2
  audio\modem\quiet\modulator_emit(input_m input_symbols input_symbol_len input_samples)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [modulator.c:47](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/src/modulator.c#L47) · [modulator.h:6](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/modulator.h#L6)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_45da342ff200580f).

- [`audio\modem\modulator_flush`](../../docs/core_catalog/bindings/audio.lm2#L50689)

  **Call shape [`modulator_flush`](../../docs/core_catalog/bindings/audio.lm2#L50689):**

  ```lm2
  audio\modem\quiet\modulator_flush(input_m input_samples)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [modulator.h:12](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/modulator.h#L12)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_18ca618c9d3453c1).

- [`audio\modem\modulator_flush_sample_len`](../../docs/core_catalog/bindings/audio.lm2#L51023)

  **Call shape [`modulator_flush_sample_len`](../../docs/core_catalog/bindings/audio.lm2#L51023):**

  ```lm2
  audio\modem\quiet\modulator_flush_sample_len(input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [modulator.h:11](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/modulator.h#L11)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_9c69919fed5f4ddd).

- [`audio\modem\modulator_reset`](../../docs/core_catalog/bindings/audio.lm2#L51036)

  **Call shape [`modulator_reset`](../../docs/core_catalog/bindings/audio.lm2#L51036):**

  ```lm2
  audio\modem\quiet\modulator_reset(input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [modulator.h:13](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/modulator.h#L13)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_0785965b2c132645).

- [`audio\modem\modulator_sample_len`](../../docs/core_catalog/bindings/audio.lm2#L50484)

  **Call shape [`modulator_sample_len`](../../docs/core_catalog/bindings/audio.lm2#L50484):**

  ```lm2
  audio\modem\quiet\modulator_sample_len(input_m input_symbol_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [modulator.h:4](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/modulator.h#L4)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_c31771ff710cb99b).

- [`audio\modem\modulator_symbol_len`](../../docs/core_catalog/bindings/audio.lm2#L50473)

  **Call shape [`modulator_symbol_len`](../../docs/core_catalog/bindings/audio.lm2#L50473):**

  ```lm2
  audio\modem\quiet\modulator_symbol_len(input_m input_sample_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [modulator.h:5](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/modulator.h#L5)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_22afed423bac5b92).

- [`audio\modem\quiet_encoder_clamp_frame_len`](../../docs/core_catalog/bindings/audio.lm2#L50885)

  Clamp frame length to largest possible for sample length

  **Result:** the new frame length

  **Call shape [`quiet_encoder_clamp_frame_len`](../../docs/core_catalog/bindings/audio.lm2#L50885):**

  ```lm2
  audio\modem\quiet\quiet_encoder_clamp_frame_len(input_e input_sample_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [quiet.h:822](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L822) · [quiet.h:842](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L842)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_bf1513a5b19bd7f6).

- [`audio\modem\quiet_encoder_close`](../../docs/core_catalog/bindings/audio.lm2#L51133)

  Close encoder

  **Call shape [`quiet_encoder_close`](../../docs/core_catalog/bindings/audio.lm2#L51133):**

  ```lm2
  audio\modem\quiet\quiet_encoder_close(input_e)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [quiet.h:895](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L895) · [quiet.h:905](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L905)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_04c6aa9866c0aebf).

- [`audio\modem\quiet_encoder_create`](../../docs/core_catalog/bindings/audio.lm2#L50516)

  Create encoder

  **Result:** pointer to a new encoder object, or NULL if creation failed

  **Call shape [`quiet_encoder_create`](../../docs/core_catalog/bindings/audio.lm2#L50516):**

  ```lm2
  audio\modem\quiet\quiet_encoder_create(input_opt input_sample_rate)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [quiet.h:708](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L708) · [quiet.h:720](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L720)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_0cf4aaedea334428).

- [`audio\modem\quiet_encoder_destroy`](../../docs/core_catalog/bindings/audio.lm2#L51141)

  Destroy encoder

  **Call shape [`quiet_encoder_destroy`](../../docs/core_catalog/bindings/audio.lm2#L51141):**

  ```lm2
  audio\modem\quiet\quiet_encoder_destroy(input_e)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [quiet.h:907](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L907) · [quiet.h:915](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L915)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_fd0caecb7e4273ca).

- [`audio\modem\quiet_encoder_emit`](../../docs/core_catalog/bindings/audio.lm2#L50853)

  Emit samples foo bar baz qux quuux

  **Result:** the number of samples written to samplebuf, which shall never
  exceed samplebuf_len. If the returned number of samples written is less
  than samplebuf_len, then the encoder has finished encoding the payload
  (its transmit queue is empty and all state has been flushed out). The user
  should 0-fill any remaining length if the block is to be transmitted.

  If quiet_encoder_emit returns a negative length, then it will set the
  quiet error. Most commonly, this will happen when the transmit queue
  is empty and there are no frames ready to send, but the queue is still
  open. If and only if the queue is *closed* and has been completely read,
  quiet_encoder_emit will return 0 to signal EOF.

  **Call shape [`quiet_encoder_emit`](../../docs/core_catalog/bindings/audio.lm2#L50853):**

  ```lm2
  audio\modem\quiet\quiet_encoder_emit(input_e input_samplebuf input_samplebuf_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [quiet.h:853](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L853) · [quiet.h:893](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L893)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_9cccdb2085f8c4f3).

- [`audio\modem\quiet_encoder_get_frame_len`](../../docs/core_catalog/bindings/audio.lm2#L50385)

  Retrieve encoder frame length

  **Result:** encoder's maximum frame length, e.g. the largest length that can
  be passed to quiet_encoder_send

  **Call shape [`quiet_encoder_get_frame_len`](../../docs/core_catalog/bindings/audio.lm2#L50385):**

  ```lm2
  audio\modem\quiet\quiet_encoder_get_frame_len(input_e)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [quiet.h:844](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L844) · [quiet.h:851](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L851)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_c3ffab0581b752ae).

- [`audio\modem\quiet_encoder_profile_file`](../../docs/core_catalog/bindings/audio.lm2#L50602)

  Get encoder profile from file

  **Result:** a pointer to an initialized quiet_encoder_options or NULL if
  decoding failed. must be freed by caller (with free()).

  **Call shape [`quiet_encoder_profile_file`](../../docs/core_catalog/bindings/audio.lm2#L50602):**

  ```lm2
  audio\modem\quiet\quiet_encoder_profile_file(input_f input_profilename)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [quiet.h:611](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L611) · [quiet.h:622](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L622)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_96c829dc57bc8c24).

- [`audio\modem\quiet_encoder_profile_filename`](../../docs/core_catalog/bindings/audio.lm2#L50290)

  Get encoder profile from filename

  **Result:** a pointer to an initialized quiet_encoder_options or NULL if
  decoding failed. must be freed by caller (with free()).

  **Call shape [`quiet_encoder_profile_filename`](../../docs/core_catalog/bindings/audio.lm2#L50290):**

  ```lm2
  audio\modem\quiet\quiet_encoder_profile_filename(input_fname input_profilename)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [quiet.h:625](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L625) · [quiet.h:638](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L638)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_7b5d017764978fc6).

- [`audio\modem\quiet_encoder_profile_str`](../../docs/core_catalog/bindings/audio.lm2#L50320)

  Get encoder profile from string

  **Result:** a pointer to an initialized quiet_encoder_options or NULL if
  decoding failed. must be freed by caller (with free()).

  **Call shape [`quiet_encoder_profile_str`](../../docs/core_catalog/bindings/audio.lm2#L50320):**

  ```lm2
  audio\modem\quiet\quiet_encoder_profile_str(input_input input_profilename)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [quiet.h:641](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L641) · [quiet.h:652](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L652)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_024e421095b591bb).

- [`audio\modem\quiet_encoder_sample_len`](../../docs/core_catalog/bindings/audio.lm2#L50865)

  **Call shape [`quiet_encoder_sample_len`](../../docs/core_catalog/bindings/audio.lm2#L50865):**

  ```lm2
  audio\modem\quiet\quiet_encoder_sample_len(input_e input_data_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [encoder.h:57](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/encoder.h#L57)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_0e21f3df7db26238).

- [`audio\modem\quiet_encoder_send`](../../docs/core_catalog/bindings/audio.lm2#L50804)

  Send a single frame

  **Result:** the number of bytes copied from the buffer, 0 if the queue
  is closed, or -1 if sending failed

  **Call shape [`quiet_encoder_send`](../../docs/core_catalog/bindings/audio.lm2#L50804):**

  ```lm2
  audio\modem\quiet\quiet_encoder_send(input_e input_buf input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [quiet.h:722](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L722) · [quiet.h:754](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L754)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_f89c64e4ade5c11f).

- [`audio\modem\quiet_encoder_set_blocking`](../../docs/core_catalog/bindings/audio.lm2#L50822)

  Set blocking mode of quiet_encoder_send

  **Call shape [`quiet_encoder_set_blocking`](../../docs/core_catalog/bindings/audio.lm2#L50822):**

  ```lm2
  audio\modem\quiet\quiet_encoder_set_blocking(input_e input_sec input_nano)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [quiet.h:756](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L756) · [quiet.h:774](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L774)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_d0957d499448584d).

- [`audio\modem\quiet_encoder_set_emit_blocking`](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_92bd1a36c7925ba7)

  Set blocking mode of quiet_encoder_emit

  **Call form `quiet_encoder_set_emit_blocking`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [quiet.h:788](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L788) · [quiet.h:809](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L809)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_92bd1a36c7925ba7).

- [`audio\modem\quiet_encoder_set_emit_nonblocking`](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_f012e4e3e11e5ee1)

  Set nonblocking mode of quiet_encoder_emit

  **Call form `quiet_encoder_set_emit_nonblocking`:** the retained catalogue marks this declaration as unimplemented in the pinned source/build

  Source: [quiet.h:811](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L811) · [quiet.h:820](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L820)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_f012e4e3e11e5ee1).

- [`audio\modem\quiet_encoder_set_nonblocking`](../../docs/core_catalog/bindings/audio.lm2#L51149)

  Set nonblocking mode of quiet_encoder_send

  **Call shape [`quiet_encoder_set_nonblocking`](../../docs/core_catalog/bindings/audio.lm2#L51149):**

  ```lm2
  audio\modem\quiet\quiet_encoder_set_nonblocking(input_e)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [quiet.h:776](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L776) · [quiet.h:786](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L786)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_8810d6f56293753f).

- [`audio\modem\ring_set_writer_blocking`](../../docs/core_catalog/bindings/audio.lm2#L50929)

  must be called with lock held

  **Call shape [`ring_set_writer_blocking`](../../docs/core_catalog/bindings/audio.lm2#L50929):**

  ```lm2
  audio\modem\quiet\ring_set_writer_blocking(input_r input_sec input_nano)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ring_blocking.c:116](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/src/ring_blocking.c#L116) · [ring_blocking.h:62](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring_blocking.h#L62)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_bbfd7803707643d4).

- [`audio\modem\ring_set_writer_nonblocking`](../../docs/core_catalog/bindings/audio.lm2#L51207)

  must be called with lock held

  **Call shape [`ring_set_writer_nonblocking`](../../docs/core_catalog/bindings/audio.lm2#L51207):**

  ```lm2
  audio\modem\quiet\ring_set_writer_nonblocking(input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ring_blocking.c:121](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/src/ring_blocking.c#L121) · [ring_blocking.h:64](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring_blocking.h#L64)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_9723e856999ee46c).

- [`audio\modem\ring_write`](../../docs/core_catalog/bindings/audio.lm2#L50900)

  must be called with lock held

  **Call shape [`ring_write`](../../docs/core_catalog/bindings/audio.lm2#L50900):**

  ```lm2
  audio\modem\quiet\ring_write(input_r input_buf input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ring_blocking.c:126](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/src/ring_blocking.c#L126) · [ring_blocking.h:43](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring_blocking.h#L43)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_ce916305adad7817).

- [`audio\modem\ring_write_partial`](../../docs/core_catalog/bindings/audio.lm2#L50907)

  **Call shape [`ring_write_partial`](../../docs/core_catalog/bindings/audio.lm2#L50907):**

  ```lm2
  audio\modem\quiet\ring_write_partial(input_r input_buf input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ring.h:25](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring.h#L25)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_4d3da08581ea7e5a).

- [`audio\modem\ring_write_partial_commit`](../../docs/core_catalog/bindings/audio.lm2#L51169)

  **Call shape [`ring_write_partial_commit`](../../docs/core_catalog/bindings/audio.lm2#L51169):**

  ```lm2
  audio\modem\quiet\ring_write_partial_commit(input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ring.h:26](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring.h#L26)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_399beb87027a9a63).

- [`audio\modem\ring_write_partial_init`](../../docs/core_catalog/bindings/audio.lm2#L50957)

  must be called with lock held

  **Call shape [`ring_write_partial_init`](../../docs/core_catalog/bindings/audio.lm2#L50957):**

  ```lm2
  audio\modem\quiet\ring_write_partial_init(input_r input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ring_blocking.c:192](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/src/ring_blocking.c#L192) · [ring.h:24](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring.h#L24)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_3389c9d9dc929d62).

- [`audio\modem\ring_writer_lock`](../../docs/core_catalog/bindings/audio.lm2#L51215)

  lock functions ring_atomic supports one reader and one writer simultaneously without any locking if there will be more than 1 simultaneous writers, then every writer must use ring_writer_lock/ring_writer_unlock if there will be more than 1 simultaneous readers, then every reader must use ring_reader_lock/ring_reader_unlock

  **Call shape [`ring_writer_lock`](../../docs/core_catalog/bindings/audio.lm2#L51215):**

  ```lm2
  audio\modem\quiet\ring_writer_lock(input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ring_atomic.h:46](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring_atomic.h#L46) · [ring.h:35](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring.h#L35)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_ac1e1fa6bd4b09d2).

- [`audio\modem\ring_writer_unlock`](../../docs/core_catalog/bindings/audio.lm2#L51220)

  **Call shape [`ring_writer_unlock`](../../docs/core_catalog/bindings/audio.lm2#L51220):**

  ```lm2
  audio\modem\quiet\ring_writer_unlock(input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ring.h:36](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring.h#L36)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_24c942741dff2696).

<a id="example-capi_c3ffab0581b752ae"></a>
### Call template: `audio\modem\quiet_encoder_get_frame_len`

Inspect the configured payload length of a prepared encoder.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        c.lmx_acoustic_quiet_readonly_quiet_encoder_faa4b1bb8a: e
        return: size_t
        run:
            return: audio\modem\quiet_encoder_get_frame_len(e)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `e` | A live quiet_encoder created from a valid profile with frame_len set to 64; no clamp operation has run. |

Conditions of this example:

- Prepare and own a valid encoder with frame_len = 64; use no audio device or PortAudio stream. Keep it alive until the query returns.

The check expects the native result: `64`.

[LMX example](../../docs/core_catalog/bindings/acoustic_quiet.help.lm2#L46) · [LMX test](../../docs/core_catalog/bindings/acoustic_quiet.help.lm2#L59)

Test execution status: `NOT_RUN`.

<a id="purpose-receive"></a>
## Signal reception and decoding

Feed successive portions of input audio to the same decoder. Read completed frames after enough samples have been processed.

| Arguments | Meaning and use |
| --- | --- |
| `d`, `r`, `opt` | Decoder/ring buffer and reception-profile settings. |
| `samplebuf`, `sample_len`, `sample_rate` | Input audio samples, their count and sample rate in Hz. |
| `len`, `payload`, `payload_len` | Received-byte buffer, capacity or payload length. |
| `header`, `header_valid`, `payload_valid`, `stats` | Header, validation flags and received-frame statistics. |
| `sec`, `nano` | Wait timeout in seconds and nanoseconds. |

- [`audio\modem\decoder_max_len`](../../docs/core_catalog/bindings/audio.lm2#L50994)

  **Call shape [`decoder_max_len`](../../docs/core_catalog/bindings/audio.lm2#L50994):**

  ```lm2
  audio\modem\quiet\decoder_max_len(input_d)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decoder.h:62](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/decoder.h#L62)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_ad517e877569b058).

- [`audio\modem\decoder_modem_create`](../../docs/core_catalog/bindings/audio.lm2#L50438)

  **Call shape [`decoder_modem_create`](../../docs/core_catalog/bindings/audio.lm2#L50438):**

  ```lm2
  audio\modem\quiet\decoder_modem_create(input_opt input_d)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decoder.h:61](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/decoder.h#L61)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_52fa8c626a83b4a8).

- [`audio\modem\decoder_ofdm_create`](../../docs/core_catalog/bindings/audio.lm2#L50444)

  **Call shape [`decoder_ofdm_create`](../../docs/core_catalog/bindings/audio.lm2#L50444):**

  ```lm2
  audio\modem\quiet\decoder_ofdm_create(input_opt input_d)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decoder.h:60](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/decoder.h#L60)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_b20186b8f100856a).

- [`audio\modem\decoder_on_decode`](../../docs/core_catalog/bindings/audio.lm2#L50566)

  **Call shape [`decoder_on_decode`](../../docs/core_catalog/bindings/audio.lm2#L50566):**

  ```lm2
  audio\modem\quiet\decoder_on_decode(input_header input_header_valid input_payload input_payload_len input_payload_valid input_stats input_dvoid)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [decoder.h:57](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/decoder.h#L57)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_8389ebb082ab214c).

- [`audio\modem\quiet_decoder_checksum_fails`](../../docs/core_catalog/bindings/audio.lm2#L50373)

  Return number of failed frames

  **Result:** Total number of frames received with failed checksums

  **Call shape [`quiet_decoder_checksum_fails`](../../docs/core_catalog/bindings/audio.lm2#L50373):**

  ```lm2
  audio\modem\quiet\quiet_decoder_checksum_fails(input_d)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [quiet.h:1074](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1074) · [quiet.h:1083](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1083)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_bdecd1db82e8fb92).

- [`audio\modem\quiet_decoder_close`](../../docs/core_catalog/bindings/audio.lm2#L51075)

  Close decoder

  **Call shape [`quiet_decoder_close`](../../docs/core_catalog/bindings/audio.lm2#L51075):**

  ```lm2
  audio\modem\quiet\quiet_decoder_close(input_d)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [quiet.h:1060](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1060) · [quiet.h:1072](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1072)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_fe5577b0148ecc62).

- [`audio\modem\quiet_decoder_consume`](../../docs/core_catalog/bindings/audio.lm2#L50709)

  Feed received sound samples to decoder

  **Result:** number of samples consumed, or 0 if the decoder is closed

  **Call shape [`quiet_decoder_consume`](../../docs/core_catalog/bindings/audio.lm2#L50709):**

  ```lm2
  audio\modem\quiet\quiet_decoder_consume(input_d input_samplebuf input_sample_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [quiet.h:1008](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1008) · [quiet.h:1025](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1025)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_c6f5cf553f50c19e).

- [`audio\modem\quiet_decoder_consume_stats`](../../docs/core_catalog/bindings/audio.lm2#L50779)

  Fetch stats from last call to quiet_decoder_consume

  **Result:** quiet_decoder_frame_stats which is an array of structs containing
  stats info, num_frames long

  **Call shape [`quiet_decoder_consume_stats`](../../docs/core_catalog/bindings/audio.lm2#L50779):**

  ```lm2
  audio\modem\quiet\quiet_decoder_consume_stats(input_d input_num_frames)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [quiet.h:1085](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1085) · [quiet.h:1106](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1106)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_db2a165a7edcd4a0).

- [`audio\modem\quiet_decoder_create`](../../docs/core_catalog/bindings/audio.lm2#L50500)

  Create decoder

  **Result:** pointer to new decoder object, or NULL if creation failed.

  **Call shape [`quiet_decoder_create`](../../docs/core_catalog/bindings/audio.lm2#L50500):**

  ```lm2
  audio\modem\quiet\quiet_decoder_create(input_opt input_sample_rate)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [quiet.h:924](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L924) · [quiet.h:937](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L937)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_ba4d7f20467a9a84).

- [`audio\modem\quiet_decoder_destroy`](../../docs/core_catalog/bindings/audio.lm2#L51083)

  Destroy decoder

  **Call shape [`quiet_decoder_destroy`](../../docs/core_catalog/bindings/audio.lm2#L51083):**

  ```lm2
  audio\modem\quiet\quiet_decoder_destroy(input_d)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [quiet.h:1137](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1137) · [quiet.h:1145](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1145)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_f1c752e91ae89f36).

- [`audio\modem\quiet_decoder_disable_stats`](../../docs/core_catalog/bindings/audio.lm2#L51090)

  Disable stats collection

  **Call shape [`quiet_decoder_disable_stats`](../../docs/core_catalog/bindings/audio.lm2#L51090):**

  ```lm2
  audio\modem\quiet\quiet_decoder_disable_stats(input_d)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [quiet.h:1124](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1124) · [quiet.h:1131](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1131)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_c980e43f2e54ca8b).

- [`audio\modem\quiet_decoder_enable_stats`](../../docs/core_catalog/bindings/audio.lm2#L51099)

  Enable stats collection

  **Call shape [`quiet_decoder_enable_stats`](../../docs/core_catalog/bindings/audio.lm2#L51099):**

  ```lm2
  audio\modem\quiet\quiet_decoder_enable_stats(input_d)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [quiet.h:1110](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1110) · [quiet.h:1122](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1122)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_6fab40cb7b8d23ca).

- [`audio\modem\quiet_decoder_flush`](../../docs/core_catalog/bindings/audio.lm2#L51108)

  Flush existing state through decoder

  **Call shape [`quiet_decoder_flush`](../../docs/core_catalog/bindings/audio.lm2#L51108):**

  ```lm2
  audio\modem\quiet\quiet_decoder_flush(input_d)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [quiet.h:1047](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1047) · [quiet.h:1058](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1058)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_cc7c34e4bb9b11a3).

- [`audio\modem\quiet_decoder_frame_in_progress`](../../docs/core_catalog/bindings/audio.lm2#L51053)

  Check if a frame is likely being received

  **Result:** true if a frame is likely being received

  **Call shape [`quiet_decoder_frame_in_progress`](../../docs/core_catalog/bindings/audio.lm2#L51053):**

  ```lm2
  audio\modem\quiet\quiet_decoder_frame_in_progress(input_d)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [quiet.h:1027](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1027) · [quiet.h:1045](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1045)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_e38f27c7853fe360).

- [`audio\modem\quiet_decoder_profile_file`](../../docs/core_catalog/bindings/audio.lm2#L50587)

  Get decoder profile from file

  **Result:** a pointer to an initialized quiet_decoder_options or NULL if
  decoding failed. must be freed by caller (with free()).

  **Call shape [`quiet_decoder_profile_file`](../../docs/core_catalog/bindings/audio.lm2#L50587):**

  ```lm2
  audio\modem\quiet\quiet_decoder_profile_file(input_f input_profilename)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [quiet.h:557](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L557) · [quiet.h:578](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L578)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_116906d8215329f8).

- [`audio\modem\quiet_decoder_profile_filename`](../../docs/core_catalog/bindings/audio.lm2#L50273)

  Get decoder profile from filename

  **Result:** a pointer to an initialized quiet_decoder_options or NULL if
  decoding failed. must be freed by caller (with free()).

  **Call shape [`quiet_decoder_profile_filename`](../../docs/core_catalog/bindings/audio.lm2#L50273):**

  ```lm2
  audio\modem\quiet\quiet_decoder_profile_filename(input_fname input_profilename)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [quiet.h:581](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L581) · [quiet.h:594](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L594)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_fce922f326d371fb).

- [`audio\modem\quiet_decoder_profile_str`](../../docs/core_catalog/bindings/audio.lm2#L50305)

  Get decoder profile from string

  **Result:** a pointer to an initialized quiet_decoder_options or NULL if
  decoding failed. must be freed by caller (with free()).

  **Call shape [`quiet_decoder_profile_str`](../../docs/core_catalog/bindings/audio.lm2#L50305):**

  ```lm2
  audio\modem\quiet\quiet_decoder_profile_str(input_input input_profilename)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [quiet.h:597](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L597) · [quiet.h:608](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L608)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_cb9d5f4e8999fd09).

- [`audio\modem\quiet_decoder_recv`](../../docs/core_catalog/bindings/audio.lm2#L50760)

  Try to receive a single frame

  **Result:** number of bytes written to buffer, 0 at EOF, or -1 if no frames
  available

  **Call shape [`quiet_decoder_recv`](../../docs/core_catalog/bindings/audio.lm2#L50760):**

  ```lm2
  audio\modem\quiet\quiet_decoder_recv(input_d input_data input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [quiet.h:939](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L939) · [quiet.h:974](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L974)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_25304eb5bd013e0e).

- [`audio\modem\quiet_decoder_recv_stats`](../../docs/core_catalog/bindings/audio.lm2#L51062)

  **Call shape [`quiet_decoder_recv_stats`](../../docs/core_catalog/bindings/audio.lm2#L51062):**

  ```lm2
  audio\modem\quiet\quiet_decoder_recv_stats(input_d)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [quiet.h:1108](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1108)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_209876bbc360b3d2).

- [`audio\modem\quiet_decoder_set_blocking`](../../docs/core_catalog/bindings/audio.lm2#L50727)

  Set blocking mode of quiet_decoder_recv

  **Call shape [`quiet_decoder_set_blocking`](../../docs/core_catalog/bindings/audio.lm2#L50727):**

  ```lm2
  audio\modem\quiet\quiet_decoder_set_blocking(input_d input_sec input_nano)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [quiet.h:976](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L976) · [quiet.h:994](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L994)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_a069770c8eb9942b).

- [`audio\modem\quiet_decoder_set_nonblocking`](../../docs/core_catalog/bindings/audio.lm2#L51116)

  Set nonblocking mode of quiet_decoder_recv

  **Call shape [`quiet_decoder_set_nonblocking`](../../docs/core_catalog/bindings/audio.lm2#L51116):**

  ```lm2
  audio\modem\quiet\quiet_decoder_set_nonblocking(input_d)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [quiet.h:996](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L996) · [quiet.h:1006](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1006)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_cc0dd1c4e0d9d505).

- [`audio\modem\quiet_decoder_set_stats_blocking`](../../docs/core_catalog/bindings/audio.lm2#L50734)

  **Call shape [`quiet_decoder_set_stats_blocking`](../../docs/core_catalog/bindings/audio.lm2#L50734):**

  ```lm2
  audio\modem\quiet\quiet_decoder_set_stats_blocking(input_d input_sec input_nano)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [quiet.h:1133](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1133)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_0ba3cb5deca45c8a).

- [`audio\modem\quiet_decoder_set_stats_nonblocking`](../../docs/core_catalog/bindings/audio.lm2#L51121)

  **Call shape [`quiet_decoder_set_stats_nonblocking`](../../docs/core_catalog/bindings/audio.lm2#L51121):**

  ```lm2
  audio\modem\quiet\quiet_decoder_set_stats_nonblocking(input_d)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [quiet.h:1135](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L1135)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_c7b5de3b0577df43).

- [`audio\modem\ring_advance_reader`](../../docs/core_catalog/bindings/audio.lm2#L50968)

  must be called with lock held

  **Call shape [`ring_advance_reader`](../../docs/core_catalog/bindings/audio.lm2#L50968):**

  ```lm2
  audio\modem\quiet\ring_advance_reader(input_r input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ring_blocking.c:353](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/src/ring_blocking.c#L353) · [ring_blocking.h:51](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring_blocking.h#L51)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_6a1831984dcd9879).

- [`audio\modem\ring_read`](../../docs/core_catalog/bindings/audio.lm2#L50944)

  must be called with lock held

  **Call shape [`ring_read`](../../docs/core_catalog/bindings/audio.lm2#L50944):**

  ```lm2
  audio\modem\quiet\ring_read(input_r input_dst input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ring_blocking.c:292](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/src/ring_blocking.c#L292) · [ring_blocking.h:45](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring_blocking.h#L45)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_5ad96b39223401c1).

- [`audio\modem\ring_reader_lock`](../../docs/core_catalog/bindings/audio.lm2#L51190)

  there's only one mutex here, but this api allows us to mimic atomic ring

  **Call shape [`ring_reader_lock`](../../docs/core_catalog/bindings/audio.lm2#L51190):**

  ```lm2
  audio\modem\quiet\ring_reader_lock(input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ring_blocking.h:67](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring_blocking.h#L67) · [ring.h:37](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring.h#L37)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_8ba6a8b3130faf4f).

- [`audio\modem\ring_reader_unlock`](../../docs/core_catalog/bindings/audio.lm2#L51195)

  **Call shape [`ring_reader_unlock`](../../docs/core_catalog/bindings/audio.lm2#L51195):**

  ```lm2
  audio\modem\quiet\ring_reader_unlock(input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ring.h:38](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring.h#L38)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_e2d472afd3dc9949).

- [`audio\modem\ring_set_reader_blocking`](../../docs/core_catalog/bindings/audio.lm2#L50921)

  must be called with lock held

  **Call shape [`ring_set_reader_blocking`](../../docs/core_catalog/bindings/audio.lm2#L50921):**

  ```lm2
  audio\modem\quiet\ring_set_reader_blocking(input_r input_sec input_nano)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ring_blocking.c:106](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/src/ring_blocking.c#L106) · [ring_blocking.h:58](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring_blocking.h#L58)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_c834c70651edaae6).

- [`audio\modem\ring_set_reader_nonblocking`](../../docs/core_catalog/bindings/audio.lm2#L51201)

  must be called with lock held

  **Call shape [`ring_set_reader_nonblocking`](../../docs/core_catalog/bindings/audio.lm2#L51201):**

  ```lm2
  audio\modem\quiet\ring_set_reader_nonblocking(input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ring_blocking.c:111](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/src/ring_blocking.c#L111) · [ring_blocking.h:60](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring_blocking.h#L60)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_aed6be02968ea959).

<a id="purpose-framing"></a>
## Frames, synchronization and errors

**Arguments:** `err` — Error code to store; the no-argument getter returns the last error.

- [`audio\modem\quiet_get_last_error`](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_f56657d99d0acccc)

  Get last error set by libquiet

  **Call form `quiet_get_last_error`:** C99 f() does not establish the argument contract

  Source: [quiet.h:32](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L32) · [quiet.h:39](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L39)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_f56657d99d0acccc).

- [`audio\modem\quiet_set_last_error`](../../docs/core_catalog/bindings/audio.lm2#L50394)

  **Call shape [`quiet_set_last_error`](../../docs/core_catalog/bindings/audio.lm2#L50394):**

  ```lm2
  audio\modem\quiet\quiet_set_last_error(input_err)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [error.h:7](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/error.h#L7)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_d204261396b003a6).

<a id="purpose-configuration"></a>
## Modem contexts and options

| Arguments | Meaning and use |
| --- | --- |
| `r`, `p`, `adv` | Ring buffer, available region and byte count for advancing a position. |
| `src`, `dst`, `length` | Source/destination buffers and copy length in bytes. |
| `f`, `fname`, `input`, `numkeys`, `opt` | Profile source, number of discovered keys and modem options. |

- [`audio\modem\ofdm_subcarriers_create`](../../docs/core_catalog/bindings/audio.lm2#L50360)

  **Call shape [`ofdm_subcarriers_create`](../../docs/core_catalog/bindings/audio.lm2#L50360):**

  ```lm2
  audio\modem\quiet\ofdm_subcarriers_create(input_opt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [common.h:38](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/common.h#L38)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_f4085ccd11cfc023).

- [`audio\modem\quiet_profile_keys_file`](../../docs/core_catalog/bindings/audio.lm2#L50619)

  Get list of profile keys from file

  **Result:** an array of strings with key names or NULL if JSON parsing failed.
  must be freed by caller (with free()). the length of this array will be
  written to numkeys.

  **Call shape [`quiet_profile_keys_file`](../../docs/core_catalog/bindings/audio.lm2#L50619):**

  ```lm2
  audio\modem\quiet\quiet_profile_keys_file(input_f input_numkeys)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [quiet.h:655](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L655) · [quiet.h:668](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L668)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_46a44a880fe38e18).

- [`audio\modem\quiet_profile_keys_filename`](../../docs/core_catalog/bindings/audio.lm2#L50411)

  Get list of profile keys from filename

  **Result:** an array of strings with key names or NULL if JSON parsing failed.
  must be freed by caller (with free()). the length of this array will be
  written to numkeys.

  **Call shape [`quiet_profile_keys_filename`](../../docs/core_catalog/bindings/audio.lm2#L50411):**

  ```lm2
  audio\modem\quiet\quiet_profile_keys_filename(input_fname input_numkeys)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [quiet.h:670](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L670) · [quiet.h:684](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L684)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_8a4f9dcad6189c63).

- [`audio\modem\quiet_profile_keys_str`](../../docs/core_catalog/bindings/audio.lm2#L50427)

  Get list of profile keys from string

  **Result:** an array of strings with key names or NULL if JSON parsing failed.
  must be freed by caller (with free()). the length of this array will be
  written to numkeys.

  **Call shape [`quiet_profile_keys_str`](../../docs/core_catalog/bindings/audio.lm2#L50427):**

  ```lm2
  audio\modem\quiet\quiet_profile_keys_str(input_input input_numkeys)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [quiet.h:686](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L686) · [quiet.h:699](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet.h#L699)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_69f4f83cb92fc607).

- [`audio\modem\ring_calculate_advance`](../../docs/core_catalog/bindings/audio.lm2#L50544)

  **Call shape [`ring_calculate_advance`](../../docs/core_catalog/bindings/audio.lm2#L50544):**

  ```lm2
  audio\modem\quiet\ring_calculate_advance(input_r input_p input_adv)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ring.h:17](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring.h#L17)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_3fc302e92b57ec10).

- [`audio\modem\ring_calculate_distance`](../../docs/core_catalog/bindings/audio.lm2#L50530)

  **Call shape [`ring_calculate_distance`](../../docs/core_catalog/bindings/audio.lm2#L50530):**

  ```lm2
  audio\modem\quiet\ring_calculate_distance(input_r input_src input_dst)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ring.h:16](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring.h#L16)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_d19f3a99be573f06).

- [`audio\modem\ring_close`](../../docs/core_catalog/bindings/audio.lm2#L51178)

  must be called with lock held

  **Call shape [`ring_close`](../../docs/core_catalog/bindings/audio.lm2#L51178):**

  ```lm2
  audio\modem\quiet\ring_close(input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ring_blocking.c:346](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/src/ring_blocking.c#L346) · [ring_blocking.h:47](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring_blocking.h#L47)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_82672a658ef653fe).

- [`audio\modem\ring_create`](../../docs/core_catalog/bindings/audio.lm2#L51230)

  **Call shape [`ring_create`](../../docs/core_catalog/bindings/audio.lm2#L51230):**

  ```lm2
  audio\modem\quiet\ring_create(input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ring.h:14](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring.h#L14)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_4b09f9d6e2f37df2).

- [`audio\modem\ring_destroy`](../../docs/core_catalog/bindings/audio.lm2#L51184)

  pointers equal -- can write all, read none write == read - 1 -- can read all, write none

  **Call shape [`ring_destroy`](../../docs/core_catalog/bindings/audio.lm2#L51184):**

  ```lm2
  audio\modem\quiet\ring_destroy(input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ring.c:19](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/src/ring.c#L19) · [ring.h:15](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring.h#L15)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_7b4316fe0baabaf9).

- [`audio\modem\ring_is_closed`](../../docs/core_catalog/bindings/audio.lm2#L51160)

  must be called with lock held

  **Call shape [`ring_is_closed`](../../docs/core_catalog/bindings/audio.lm2#L51160):**

  ```lm2
  audio\modem\quiet\ring_is_closed(input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ring_blocking.c:358](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/src/ring_blocking.c#L358) · [ring_blocking.h:49](https://github.com/quiet/quiet/blob/b64a058ed40a49a8ff777bfb526f2989480eb1ec/include/quiet/ring_blocking.h#L49)

  [Full method reference](../../docs/core_catalog/bindings/help/acoustic_quiet.md#method-capi_3cd48b2be2d8226b).

[All operator groups](../operators.en.md)
